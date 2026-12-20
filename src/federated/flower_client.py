"""
Flower NumPyClient for Decentralized IoT Network Intrusion Detection (FL-IoT-IDS).

Implements the Federated Client Layer defined in the thesis proposal:
"Xây dựng và đánh giá prototype hệ thống phát hiện xâm nhập IoT sử dụng
Federated Learning trong môi trường dữ liệu non-IID" (Nguyễn Việt Kỳ Quân, 2026).

Responsibilities:
1. Receives global model parameters from central Flower server via gRPC.
2. Performs local training on private client partition with optional FedProx proximal penalty (mu).
3. Measures local training wall-clock time and parameter drift (||w_local - w_global||_2).
4. Returns updated weights, sample count, and training diagnostics back to the server.
5. Runs either in Flower simulation mode or as an independent OS process over localhost/network.
"""
from __future__ import annotations

import argparse
import copy
import json
import logging
import os
import time
from typing import Dict, List, Optional, Tuple, Union, Any

import numpy as np

try:
    import torch
    import torch.nn as nn
    from torch.utils.data import DataLoader
    HAS_TORCH = True
except ImportError:
    HAS_TORCH = False
    nn = object
    DataLoader = object

try:
    import flwr as fl
    from flwr.common import Scalar
    HAS_FLWR = True
except ImportError:
    HAS_FLWR = False
    # Mock base class if flwr is not yet imported
    class _MockNumPyClient:
        pass
    fl = object
    Scalar = Any

logger = logging.getLogger(__name__)


def _read_single_int_file(path: str) -> Optional[int]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read().strip()
        if raw.isdigit():
            return int(raw)
    except OSError:
        return None
    return None


def read_linux_memory_metrics(
    proc_status_path: str = "/proc/self/status",
    cgroup_current_path: str = "/sys/fs/cgroup/memory.current",
    cgroup_peak_path: str = "/sys/fs/cgroup/memory.peak",
) -> Dict[str, float]:
    """Reads process RSS/Peak-RSS and optional cgroup v2 memory usage in MiB."""
    out: Dict[str, float] = {}
    try:
        with open(proc_status_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith(("VmRSS:", "VmHWM:")):
                    parts = line.split()
                    if len(parts) >= 2 and parts[1].isdigit():
                        mb = float(parts[1]) / 1024.0
                        key = "rss_mb" if line.startswith("VmRSS:") else "peak_rss_mb"
                        out[key] = round(mb, 2)
    except OSError:
        pass

    cg_curr = _read_single_int_file(cgroup_current_path)
    if cg_curr is not None:
        out["cgroup_memory_mb"] = round(float(cg_curr) / (1024.0 * 1024.0), 2)
    cg_peak = _read_single_int_file(cgroup_peak_path)
    if cg_peak is not None:
        out["cgroup_memory_peak_mb"] = round(float(cg_peak) / (1024.0 * 1024.0), 2)
    return out


class FlowerIoTClient(fl.client.NumPyClient if HAS_FLWR else object):
    """
    Flower NumPyClient wrapping TabularIoTMLPModel and FederatedClientTrainer.
    Adheres strictly to the thesis client architecture:
    - In-place parameter updates via NumPy arrays
    - Local multi-epoch training with gradient clipping
    - FedProx proximal regularization: L_local(w) + (mu / 2) * ||w - w_t||^2
    - Local training duration and parameter drift tracking
    """
    def __init__(
        self,
        client_id: int,
        model: Any,
        train_loader: Any,
        val_loader: Optional[Any] = None,
        test_loader: Optional[Any] = None,
        trainer: Optional[Any] = None,
        device: Union[str, Any] = "cpu",
        metrics_path: Optional[str] = None,
        lr: float = 1e-3,
        class_names: Optional[List[str]] = None,
        num_threads: int = 1,
        local_epochs_override: Optional[int] = None,
        profile_name: Optional[str] = None,
    ):
        """
        Initializes the edge Flower IoT client.

        Args:
            client_id: Unique integer identifier for this edge client.
            model: Instance of BaseFederatedModel (e.g. TabularIoTMLPModel).
            train_loader: PyTorch DataLoader containing client's local training split.
            val_loader: Optional PyTorch DataLoader for client-side local validation.
            trainer: Instance of FederatedClientTrainer. If None, instantiates default.
            device: Computing device ('cpu', 'cuda', 'auto', or torch.device).
            metrics_path: Optional path to client's metrics.json audit log.
            lr: Local client learning rate.
            num_threads: CPU intra-op thread count when running on CPU.
            local_epochs_override: Optional per-client E_k overriding server broadcast.
            profile_name: Optional descriptive hardware tier label for logging.
        """
        if not HAS_TORCH:
            raise ImportError("PyTorch is required for FlowerIoTClient.")

        self.client_id = client_id
        self.model = model
        self.train_loader = train_loader
        self.val_loader = val_loader
        self.test_loader = test_loader

        req_device = str(device).strip().lower() if isinstance(device, str) else str(device)
        if req_device == "auto":
            req_device = "cuda" if torch.cuda.is_available() else "cpu"
        elif req_device.startswith("cuda") and not torch.cuda.is_available():
            logger.warning(
                f"[Client {client_id}] CUDA device '{req_device}' requested but unavailable; falling back to 'cpu'."
            )
            req_device = "cpu"
        self.device = torch.device(req_device)
        self.num_threads = max(1, int(num_threads))
        self.local_epochs_override = int(local_epochs_override) if local_epochs_override is not None else None
        self.profile_name = profile_name

        if self.device.type == "cpu" and HAS_TORCH:
            torch.set_num_threads(self.num_threads)

        self.metrics_path = metrics_path
        self.class_names = class_names
        self.model.to(self.device)

        if trainer is None:
            from src.optimizers.optimizer import build_optimizer
            from src.losses.focal_loss import build_loss_function
            from src.training.federated_trainer import FederatedClientTrainer

            optimizer = build_optimizer(self.model, "adamw", lr=lr, weight_decay=1e-4)
            criterion = build_loss_function("focal_loss", gamma=2.0, device=self.device)
            self.trainer = FederatedClientTrainer(
                model=self.model,
                optimizer=optimizer,
                criterion=criterion,
                device=self.device,
                max_grad_norm=5.0
            )
        else:
            self.trainer = trainer

        batch_sz = getattr(self.train_loader, "batch_size", "N/A")
        hw_tag = f" | profile='{self.profile_name}'" if self.profile_name else ""
        ep_tag = f" | E_k={self.local_epochs_override}" if self.local_epochs_override is not None else ""
        logger.info(
            f"[Client {self.client_id}] Initialized with "
            f"{len(self.train_loader.dataset)} training samples on device '{self.device}' "
            f"(threads={self.num_threads}, batch_size={batch_sz}{ep_tag}{hw_tag})."
        )

    def get_parameters(self, config: Dict[str, Scalar]) -> List[np.ndarray]:
        """
        Returns the current local model parameters as a list of NumPy arrays.
        """
        return self.model.get_weights()

    def fit(
        self,
        parameters: List[np.ndarray],
        config: Dict[str, Scalar]
    ) -> Tuple[List[np.ndarray], int, Dict[str, Scalar]]:
        """
        Executes local client training for the current communication round.

        Args:
            parameters: Global model weights broadcasted by the Flower server.
            config: Server configuration dictionary containing:
                    - 'local_epochs': Number of local training epochs (default: 2)
                    - 'mu': FedProx proximal regularization coefficient (default: 0.0)
                    - 'server_round': Current communication round index

        Returns:
            Tuple of:
            - Updated local model weights (List[np.ndarray])
            - Number of training samples processed (int)
            - Diagnostic metrics dictionary (Dict[str, Scalar])
        """
        # 1. Synchronize local model with received global weights
        self.model.set_weights(parameters)
        initial_weights = copy.deepcopy(parameters)

        # 2. Extract configuration sent by server and apply per-client hardware overrides
        if self.device.type == "cpu" and HAS_TORCH:
            torch.set_num_threads(self.num_threads)

        server_local_epochs = int(config.get("local_epochs", 2))
        local_epochs = (
            int(self.local_epochs_override)
            if self.local_epochs_override is not None
            else server_local_epochs
        )
        mu = float(config.get("mu", 0.0))
        server_round = int(config.get("server_round", 0))

        # Clone global model reference for FedProx proximal penalty calculation: (mu / 2) * ||w - w_t||^2
        global_ref = copy.deepcopy(self.model) if mu > 0.0 else None

        # 3. Execute local training and measure wall-clock time
        start_time = time.perf_counter()
        loss, acc = self.trainer.train_epochs(
            dataloader=self.train_loader,
            num_epochs=local_epochs,
            global_model=global_ref,
            mu=mu
        )
        train_duration = time.perf_counter() - start_time

        # 4. Measure client parameter drift: ||w_local - w_global||_2
        updated_weights = self.model.get_weights()
        drift_norm = float(np.sqrt(sum(
            np.sum((w_loc - w_init) ** 2)
            for w_loc, w_init in zip(updated_weights, initial_weights)
        )))

        # 4b. Evaluate local personalization on client's private validation split
        val_loss, val_acc = 0.0, 0.0
        val_samples = 0
        local_per_class_recall: Optional[Dict[str, float]] = None
        local_per_class_support: Optional[Dict[str, int]] = None
        if self.val_loader is not None and len(self.val_loader.dataset) > 0:
            from src.evaluation.evaluator import compute_per_class_recall_and_support, evaluate_model

            val_loss, val_acc, val_preds, val_targets = evaluate_model(
                model=self.model,
                dataloader=self.val_loader,
                criterion=self.trainer.criterion,
                device=self.device,
            )
            val_samples = len(self.val_loader.dataset)
            cls_names = self.class_names or [
                f"Class_{i}" for i in range(int(getattr(self.model, "num_classes", 8)))
            ]
            local_per_class_recall, local_per_class_support = compute_per_class_recall_and_support(
                all_preds=val_preds,
                all_targets=val_targets,
                class_names=cls_names,
            )

        num_samples = len(self.train_loader.dataset)
        mem_metrics = read_linux_memory_metrics()

        metrics: Dict[str, Scalar] = {
            "loss": float(loss),
            "accuracy": float(acc),
            "val_loss": float(val_loss),
            "val_accuracy": float(val_acc),
            "val_samples": int(val_samples),
            "drift_l2": float(drift_norm),
            "train_time_sec": float(train_duration),
            "client_id": int(self.client_id),
            "server_round": int(server_round),
            "local_epochs": int(local_epochs),
            "batch_size": int(getattr(self.train_loader, "batch_size", 0) or 0),
            "num_threads": int(self.num_threads),
            "device": str(self.device.type),
            **mem_metrics,
        }

        if self.metrics_path:
            try:
                from src.federated.scenario import record_client_round_metric
                disk_record: Dict[str, Any] = dict(metrics)
                if local_per_class_recall is not None:
                    disk_record["local_per_class_recall"] = local_per_class_recall
                if local_per_class_support is not None:
                    disk_record["local_per_class_support"] = local_per_class_support
                record_client_round_metric(self.metrics_path, disk_record)
            except Exception as e:
                logger.warning(f"[Client {self.client_id}] Failed recording metrics to {self.metrics_path}: {e}")

        val_log = f" | Val Acc: {val_acc*100:5.2f}%" if val_samples > 0 else ""
        logger.info(
            f"[Client {self.client_id} | Round {server_round:02d}] "
            f"Trained {local_epochs} epochs | Loss: {loss:.4f} | Acc: {acc*100:5.2f}%{val_log} | "
            f"Drift: {drift_norm:.4f} | Time: {train_duration:.2f}s"
        )

        if global_ref is not None:
            del global_ref
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

        return updated_weights, num_samples, metrics

    def evaluate(
        self,
        parameters: List[np.ndarray],
        config: Dict[str, Scalar]
    ) -> Tuple[float, int, Dict[str, Scalar]]:
        """
        Evaluates the received global model on local client validation data.
        """
        self.model.set_weights(parameters)

        # Use test_loader if available, else val_loader, else train_loader
        target_loader = self.test_loader if self.test_loader is not None else (self.val_loader if self.val_loader is not None else self.train_loader)
        loss, acc = self.trainer.evaluate(target_loader)
        num_samples = len(target_loader.dataset)

        server_round = int(config.get("server_round", 0)) if config else 0

        metrics: Dict[str, Scalar] = {
            "accuracy": float(acc),
            "loss": float(loss),
            "client_id": int(self.client_id),
            "server_round": int(server_round)
        }

        if self.metrics_path and server_round > 0:
            try:
                from src.federated.scenario import record_client_round_metric
                record_client_round_metric(self.metrics_path, {
                    "server_round": int(server_round),
                    "val_loss": float(loss),
                    "val_accuracy": float(acc),
                    "val_samples": int(num_samples)
                })
            except Exception as e:
                logger.debug(f"[Client {self.client_id}] Failed recording val metrics: {e}")

        logger.info(
            f"[Client {self.client_id} | Round {server_round:02d} Local Eval] "
            f"Val Loss: {loss:.4f} | Val Acc: {acc*100:5.2f}% ({num_samples:,} samples)"
        )

        return float(loss), num_samples, metrics


def start_flower_client(
    client_id: int,
    server_address: str = "127.0.0.1:8080",
    model: Optional[Any] = None,
    train_loader: Optional[Any] = None,
    val_loader: Optional[Any] = None,
    test_loader: Optional[Any] = None,
    trainer: Optional[Any] = None,
    device: str = "cpu",
    metrics_path: Optional[str] = None,
    lr: float = 1e-3,
    class_names: Optional[List[str]] = None,
    num_threads: int = 1,
    local_epochs_override: Optional[int] = None,
) -> None:
    """
    Connects and starts a standalone Flower client process communicating over gRPC.

    Args:
        client_id: Client integer index.
        server_address: Host and port of the central Flower server (e.g. '127.0.0.1:8080').
        model: Pre-initialized BaseFederatedModel.
        train_loader: Local client PyTorch DataLoader.
        val_loader: Optional validation DataLoader.
        trainer: Optional FederatedClientTrainer.
        device: Computing device.
        metrics_path: Optional filepath to client's metrics.json.
        lr: Local client learning rate.
        num_threads: CPU thread count if running on CPU.
        local_epochs_override: Optional per-client E_k overriding server broadcast.
    """
    if not HAS_FLWR:
        raise ImportError("Flower (flwr) is required to run start_flower_client. Please run: pip install flwr")

    client = FlowerIoTClient(
        client_id=client_id,
        model=model,
        train_loader=train_loader,
        val_loader=val_loader,
        test_loader=test_loader,
        trainer=trainer,
        device=device,
        metrics_path=metrics_path,
        lr=lr,
        class_names=class_names,
        num_threads=num_threads,
        local_epochs_override=local_epochs_override,
    )

    logger.info(f"Connecting Flower IoT Client {client_id} to server at {server_address}...")
    try:
        fl.client.start_client(
            server_address=server_address,
            client=client.to_client()
        )
    except Exception:
        fl.client.start_numpy_client(
            server_address=server_address,
            client=client
        )


def build_flower_client_from_scenario(
    client_id: int,
    scenario_dir: Optional[str] = None,
    partitions_dir: Optional[str] = None,
    batch_size: int = 64,
    lr: float = 1e-3,
    device: str = "cpu",
    num_threads: Optional[int] = None,
    local_epochs_override: Optional[int] = None,
    batch_size_override: Optional[int] = None,
    device_override: Optional[str] = None,
) -> FlowerIoTClient:
    """Loads partitioned client data/metadata and constructs a FlowerIoTClient."""
    if not HAS_TORCH:
        raise ImportError("PyTorch is required for build_flower_client_from_scenario.")

    from src.utils.config import resolve_client_hardware_profile

    metrics_path = None
    if scenario_dir and os.path.exists(scenario_dir):
        client_dir = os.path.join(scenario_dir, f"client_{client_id}")
        client_file = os.path.join(client_dir, "partition.npz")
        if not os.path.exists(client_file):
            client_file = os.path.join(scenario_dir, f"client_{client_id}.npz")

        meta_path = os.path.join(scenario_dir, "server", "meta.json")
        if not os.path.exists(meta_path):
            meta_path = os.path.join(scenario_dir, "meta.json")
        metrics_path = os.path.join(client_dir, "metrics.json")
    else:
        base_dir = partitions_dir or "checkpoints/partitions"
        meta_path = os.path.join(base_dir, "meta.json")
        client_file = os.path.join(base_dir, f"client_{client_id}.npz")

    if not os.path.exists(client_file):
        raise FileNotFoundError(f"Client partition file not found at: {client_file}")

    with open(meta_path) as f:
        meta = json.load(f)
    client_npz = np.load(client_file)

    resolved_hw = resolve_client_hardware_profile(
        client_id=client_id,
        scenario_dir=scenario_dir,
        default_device=device,
        default_num_threads=1,
        default_batch_size=batch_size,
    )
    eff_device = device_override if device_override is not None else resolved_hw["device"]
    eff_batch_size = int(batch_size_override) if batch_size_override is not None else int(resolved_hw["batch_size"])
    eff_num_threads = int(num_threads) if num_threads is not None else int(resolved_hw["num_threads"])
    eff_local_epochs = (
        int(local_epochs_override)
        if local_epochs_override is not None
        else (int(resolved_hw["local_epochs"]) if resolved_hw["local_epochs_overridden"] else None)
    )

    from src.federated.scenario import resolve_scenario_model_kwargs
    from src.models.factory import build_model
    from torch.utils.data import TensorDataset, DataLoader

    model_kwargs = resolve_scenario_model_kwargs(meta, scenario_dir=scenario_dir)
    model = build_model(**model_kwargs)

    if (eff_device.startswith("cuda") or eff_device == "auto") and torch.cuda.is_available():
        torch.backends.cudnn.benchmark = True

    X_train_data = client_npz["X_train"] if "X_train" in client_npz else client_npz["X"]
    y_train_data = client_npz["y_train"] if "y_train" in client_npz else client_npz["y"]
    train_ds = TensorDataset(torch.from_numpy(X_train_data), torch.from_numpy(y_train_data))
    train_loader = DataLoader(train_ds, batch_size=eff_batch_size, shuffle=True, pin_memory=False)

    val_loader = None
    X_val_data = None
    y_val_data = None
    if "X_val" in client_npz and "y_val" in client_npz and len(client_npz["y_val"]) > 0:
        X_val_data = client_npz["X_val"]
        y_val_data = client_npz["y_val"]
    else:
        val_file = os.path.join(os.path.dirname(client_file), "val_partition.npz")
        if os.path.exists(val_file):
            val_npz = np.load(val_file)
            X_val_data = val_npz["X_val"] if "X_val" in val_npz else val_npz["X"]
            y_val_data = val_npz["y_val"] if "y_val" in val_npz else val_npz["y"]

    if X_val_data is not None and y_val_data is not None and len(y_val_data) > 0:
        val_ds = TensorDataset(torch.from_numpy(X_val_data), torch.from_numpy(y_val_data))
        val_loader = DataLoader(val_ds, batch_size=eff_batch_size, shuffle=False, pin_memory=False)

    return FlowerIoTClient(
        client_id=client_id,
        model=model,
        train_loader=train_loader,
        val_loader=val_loader,
        device=eff_device,
        metrics_path=metrics_path,
        lr=lr,
        class_names=meta.get("class_names"),
        num_threads=eff_num_threads,
        local_epochs_override=eff_local_epochs,
        profile_name=resolved_hw.get("profile_name"),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Start a standalone Flower IoT Client Process.")
    parser.add_argument("--client-id", type=int, default=0, help="Client ID index.")
    parser.add_argument("--server-address", type=str, default="127.0.0.1:8080", help="Flower server gRPC address.")
    parser.add_argument("--device", type=str, default=None, help="Compute device ('cpu', 'cuda', or None to use scenario profile).")
    parser.add_argument("--partitions-dir", type=str, default="checkpoints/partitions", help="Directory containing client npz files.")
    parser.add_argument("--scenario-dir", type=str, default=None, help="Root directory of experimental scenario (e.g. scenarios/E2_fedavg_iid).")
    parser.add_argument("--batch-size", type=int, default=None, help="Local mini-batch size override.")
    parser.add_argument("--strategy", type=str, default="fedavg", help="Strategy name (e.g. fedavg, fedprox, fedmedian).")
    parser.add_argument("--epochs", type=int, default=2, help="Nominal local training epochs.")
    parser.add_argument("--local-epochs-override", type=int, default=None, help="Per-client E_k overriding server broadcast.")
    parser.add_argument("--num-threads", type=int, default=None, help="CPU intra-op thread limit.")
    parser.add_argument("--lr", type=float, default=1e-3, help="Client learning rate.")
    parser.add_argument("--mu", type=float, default=0.0, help="FedProx proximal parameter mu (0.0 for FedAvg).")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    print(f"Flower Client CLI: Client ID {args.client_id} connecting to {args.server_address}")

    client = build_flower_client_from_scenario(
        client_id=args.client_id,
        scenario_dir=args.scenario_dir,
        partitions_dir=args.partitions_dir,
        batch_size=args.batch_size if args.batch_size is not None else 64,
        lr=args.lr,
        device=args.device if args.device is not None else "cpu",
        num_threads=args.num_threads,
        local_epochs_override=args.local_epochs_override,
        batch_size_override=args.batch_size,
        device_override=args.device,
    )
    print(f"Flower Client CLI: Client ID {args.client_id} loaded:")
    print(f"  - Train: {len(client.train_loader.dataset):,} samples")
    if client.val_loader is not None:
        print(f"  - Val:   {len(client.val_loader.dataset):,} samples")

    logger.info(f"Connecting Flower IoT Client {args.client_id} to server at {args.server_address}...")
    try:
        fl.client.start_client(server_address=args.server_address, client=client.to_client())
    except Exception:
        fl.client.start_numpy_client(server_address=args.server_address, client=client)
