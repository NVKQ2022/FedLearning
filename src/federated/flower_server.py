"""
Flower Server and Strategy Orchestration for FL-IoT-IDS.

Implements the Federated Server Layer defined in the thesis proposal:
"Xây dựng và đánh giá prototype hệ thống phát hiện xâm nhập IoT sử dụng
Federated Learning trong môi trường dữ liệu non-IID" (Nguyễn Việt Kỳ Quân, 2026).

Responsibilities:
1. Coordinates edge clients over gRPC (client selection, broadcast, aggregation).
2. Supports FedAvg (McMahan et al., 2017) and FedProx (Li et al., 2020) aggregation.
3. Centralized server-side evaluation after every round (Macro-F1, Minority Recall, Loss).
4. Tracks system performance metrics defined in thesis Section 9:
   - Convergence rounds and best model checkpointing.
   - Cumulative communication cost in megabytes: 2 * sum(m_t * B).
   - Round execution wall-clock time and client parameter drift.
5. Operates in standalone gRPC process mode or programmatic simulation runner.
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import time
from typing import Callable, Dict, List, Optional, Tuple, Union, Any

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
    from flwr.common import (
        Code,
        DisconnectRes,
        EvaluateIns,
        EvaluateRes,
        FitIns,
        FitRes,
        GetParametersIns,
        GetParametersRes,
        GetPropertiesIns,
        GetPropertiesRes,
        Metrics,
        NDArrays,
        Parameters,
        ReconnectIns,
        Scalar,
        Status,
        ndarrays_to_parameters,
        parameters_to_ndarrays,
    )
    from flwr.server import Server, SimpleClientManager
    from flwr.server.client_proxy import ClientProxy
    from flwr.server.strategy import FedAvg, FedProx
    HAS_FLWR = True
except ImportError:
    HAS_FLWR = False
    fl = object
    FedAvg = object
    FedProx = object
    Server = object
    SimpleClientManager = object
    Code = Any
    Status = Any
    Parameters = Any
    NDArrays = Any
    Scalar = Any
    FitIns = Any
    FitRes = Any
    EvaluateIns = Any
    EvaluateRes = Any
    GetParametersIns = Any
    GetParametersRes = Any
    GetPropertiesIns = Any
    GetPropertiesRes = Any
    ReconnectIns = Any
    DisconnectRes = Any
    Metrics = Any
    ClientProxy = Any

logger = logging.getLogger(__name__)


def aggregate_weighted_metrics(metrics: List[Tuple[int, Dict[str, Scalar]]]) -> Dict[str, Scalar]:
    """
    Computes sample-weighted average across client-reported training metrics.
    Aggregates local loss, accuracy, parameter drift, and client execution time.
    """
    if not metrics:
        return {}

    total_samples = sum(num_samples for num_samples, _ in metrics)
    if total_samples == 0:
        return {}

    aggregated: Dict[str, Scalar] = {}
    keys = metrics[0][1].keys()

    for key in keys:
        if isinstance(metrics[0][1].get(key), (int, float, np.floating, np.integer)):
            weighted_sum = sum(num_samples * float(m.get(key, 0.0)) for num_samples, m in metrics)
            aggregated[key] = float(weighted_sum / total_samples)

    aggregated["total_samples"] = int(total_samples)
    return aggregated



class TrackingStrategyWrapper(fl.server.strategy.Strategy if HAS_FLWR else object):
    """
    A Wrapper Strategy that wraps ANY built-in Flower Strategy (FedAvg, FedProx, FedAdam, etc.)
    and injects publication-grade tracking without rewriting aggregation math.
    """
    def __init__(
        self,
        base_strategy: 'fl.server.strategy.Strategy',
        model_size_bytes: float = 55584.0,
        checkpoint_dir: str = "checkpoints"
    ):
        self.base_strategy = base_strategy
        self.model_size_bytes = model_size_bytes
        self.checkpoint_dir = checkpoint_dir
        os.makedirs(self.checkpoint_dir, exist_ok=True)

        self.round_history: Dict[str, Any] = {
            "round": [], "train_loss": [], "train_acc": [], "val_loss": [], "val_acc": [],
            "val_macro_f1": [], "round_duration_sec": [], "client_compute_max_sec": [],
            "comm_overhead_sec": [], "max_client_peak_rss_mb": [],
            "simulated_round_duration_sec": [], "simulated_compute_max_sec": [],
            "simulated_comm_overhead_sec": [], "simulated_oom_exceeded_count": [],
            "client_time_avg_sec": [], "client_time_p95_sec": [],
            "straggler_p95_to_avg_ratio": [], "dropped_count": [], "dropped_ratio": [],
            "comm_cost_mb": [], "drift_l2": [],
            "val_per_class_recall": {}, "client_eval": {}, "client_accuracies": {}
        }
        self.best_macro_f1 = -1.0
        self.best_round = 0
        self.cumulative_comm_bytes = 0.0
        self.cumulative_effective_upload_bytes = 0.0
        self._round_start_time = 0.0

    def initialize_parameters(self, client_manager: ClientProxy) -> Optional[Parameters]:
        return self.base_strategy.initialize_parameters(client_manager)

    def configure_fit(self, server_round: int, parameters: Parameters, client_manager: ClientProxy) -> List[Tuple[ClientProxy, FitIns]]:
        self._round_start_time = time.perf_counter()
        return self.base_strategy.configure_fit(server_round, parameters, client_manager)

    def aggregate_fit(
        self, server_round: int, results: List[Tuple[ClientProxy, FitRes]], failures: List[Union[Tuple[ClientProxy, FitRes], BaseException]]
    ) -> Tuple[Optional[Parameters], Dict[str, Scalar]]:
        if failures:
            logger.warning(f"[Server Round {server_round:02d}] ⚠️ {len(failures)} client(s) failed during fit.")

        active_results = [(cp, fr) for cp, fr in results if getattr(fr, "num_examples", 0) > 0]
        if not active_results:
            logger.warning(f"[Server Round {server_round:02d}] ⚠️ All {len(results)} client(s) were dropped (0 valid updates); keeping previous weights.")
            aggregated_parameters, aggregated_metrics = None, {}
        else:
            aggregated_parameters, aggregated_metrics = self.base_strategy.aggregate_fit(server_round, active_results, failures)
        round_duration = time.perf_counter() - self._round_start_time
        num_participating = len(results)
        round_comm_bytes = 2.0 * num_participating * self.model_size_bytes
        self.cumulative_comm_bytes += round_comm_bytes
        cumulative_comm_mb = self.cumulative_comm_bytes / (1024.0 ** 2)

        upload_bytes_list = [
            float(fit_res.metrics["comm_payload_bytes"])
            for _, fit_res in results
            if fit_res.metrics and "comm_payload_bytes" in fit_res.metrics
        ]
        round_eff_upload = sum(upload_bytes_list) if upload_bytes_list else (num_participating * self.model_size_bytes)
        self.cumulative_effective_upload_bytes += round_eff_upload
        self.round_history.setdefault("effective_upload_mb", []).append(
            float(self.cumulative_effective_upload_bytes / (1024.0 ** 2))
        )

        train_loss = aggregated_metrics.get("loss", 0.0)
        train_acc = aggregated_metrics.get("accuracy", 0.0)
        drift_l2 = aggregated_metrics.get("drift_l2", 0.0)

        client_train_times = [
            float(fit_res.metrics["train_time_sec"])
            for _, fit_res in results
            if fit_res.metrics and "train_time_sec" in fit_res.metrics
        ]
        compute_max = max(client_train_times) if client_train_times else 0.0
        comm_overhead = max(0.0, round_duration - compute_max) if client_train_times else 0.0
        client_peak_rss = [
            float(fit_res.metrics["peak_rss_mb"])
            for _, fit_res in results
            if fit_res.metrics and "peak_rss_mb" in fit_res.metrics
        ]
        max_peak_rss = max(client_peak_rss) if client_peak_rss else 0.0

        # Compute effective round bottleneck over kept (non-dropped) clients when available
        # so dropped stragglers do not inflate simulated round/comm times.
        kept_for_timing = active_results if active_results else results
        active_sim_pairs = [
            (
                float(fit_res.metrics.get("sim_total_sec", 0.0)),
                float(fit_res.metrics.get("sim_compute_sec", 0.0)),
                float(fit_res.metrics.get("sim_comm_sec", 0.0)),
            )
            for _, fit_res in kept_for_timing
            if fit_res.metrics and "sim_total_sec" in fit_res.metrics
        ]
        sim_pairs = [
            (
                float(fit_res.metrics.get("sim_total_sec", 0.0)),
                float(fit_res.metrics.get("sim_compute_sec", 0.0)),
                float(fit_res.metrics.get("sim_comm_sec", 0.0)),
            )
            for _, fit_res in results
            if fit_res.metrics and "sim_total_sec" in fit_res.metrics
        ]
        if active_sim_pairs:
            bottleneck = max(active_sim_pairs, key=lambda t: t[0])
            sim_round_dur, _, sim_comm_overhead = bottleneck
            sim_comp_max = max(t[1] for t in active_sim_pairs)
            sim_oom_count = sum(
                1 for _, fit_res in results
                if fit_res.metrics and bool(fit_res.metrics.get("sim_oom_exceeded", False))
            )
            self.round_history.setdefault("simulated_round_duration_sec", []).append(float(sim_round_dur))
            self.round_history.setdefault("simulated_compute_max_sec", []).append(float(sim_comp_max))
            self.round_history.setdefault("simulated_comm_overhead_sec", []).append(float(sim_comm_overhead))
            self.round_history.setdefault("simulated_oom_exceeded_count", []).append(int(sim_oom_count))

        # Lightweight straggler (P95 / avg) & dropped-client ratio telemetry
        time_samples = [t[0] for t in sim_pairs] if sim_pairs else client_train_times
        if time_samples:
            t_avg = float(np.mean(time_samples))
            t_p95 = float(np.percentile(time_samples, 95))
            straggler_ratio = float(t_p95 / t_avg) if t_avg > 0.0 else 1.0
        else:
            t_avg, t_p95, straggler_ratio = 0.0, 0.0, 0.0

        dropped_in_results = sum(
            1 for _, fit_res in results
            if fit_res.metrics and bool(fit_res.metrics.get("dropped", False))
        )
        dropped_total = int(dropped_in_results + len(failures))
        total_attempts = int(len(results) + len(failures))
        dropped_ratio = float(dropped_total / total_attempts) if total_attempts > 0 else 0.0

        self.round_history.setdefault("client_time_avg_sec", []).append(t_avg)
        self.round_history.setdefault("client_time_p95_sec", []).append(t_p95)
        self.round_history.setdefault("straggler_p95_to_avg_ratio", []).append(straggler_ratio)
        self.round_history.setdefault("dropped_count", []).append(dropped_total)
        self.round_history.setdefault("dropped_ratio", []).append(dropped_ratio)

        self.round_history["round"].append(server_round)
        self.round_history["train_loss"].append(float(train_loss))
        self.round_history["train_acc"].append(float(train_acc))
        self.round_history["drift_l2"].append(float(drift_l2))
        self.round_history["comm_cost_mb"].append(float(cumulative_comm_mb))
        self.round_history["round_duration_sec"].append(float(round_duration))
        self.round_history.setdefault("client_compute_max_sec", []).append(float(compute_max))
        self.round_history.setdefault("comm_overhead_sec", []).append(float(comm_overhead))
        self.round_history.setdefault("max_client_peak_rss_mb", []).append(float(max_peak_rss))

        logger.info(
            f"[Server Round {server_round:02d} Aggregation] "
            f"Train Loss: {train_loss:.4f} | Train Acc: {train_acc*100:5.2f}% | "
            f"Drift L2: {drift_l2:.4f} | Comm Cost: {cumulative_comm_mb:.2f} MB | "
            f"Time: {round_duration:.2f}s (ComputeMax: {compute_max:.2f}s, Net/Wait: {comm_overhead:.2f}s) | "
            f"MaxPeakRSS: {max_peak_rss:.1f} MB"
        )
        return aggregated_parameters, aggregated_metrics

    def configure_evaluate(self, server_round: int, parameters: Parameters, client_manager: ClientProxy) -> List[Tuple[ClientProxy, EvaluateIns]]:
        return self.base_strategy.configure_evaluate(server_round, parameters, client_manager)

    def aggregate_evaluate(
        self, server_round: int, results: List[Tuple[ClientProxy, EvaluateRes]], failures: List[Union[Tuple[ClientProxy, EvaluateRes], BaseException]]
    ) -> Tuple[Optional[float], Dict[str, Scalar]]:
        agg_loss, agg_metrics = self.base_strategy.aggregate_evaluate(server_round, results, failures)
        if not results:
            return agg_loss, agg_metrics

        client_metrics = {}
        for proxy, eval_res in results:
            cid = eval_res.metrics.get("client_id", proxy.cid)
            try: cid_key = int(cid)
            except: cid_key = str(cid)
            client_metrics[cid_key] = {
                "accuracy": float(eval_res.metrics.get("accuracy", 0.0)),
                "loss": float(eval_res.loss if eval_res.loss is not None else eval_res.metrics.get("loss", 0.0)),
                "samples": int(eval_res.num_examples)
            }

        sorted_clients = sorted(client_metrics.items(), key=lambda x: str(x[0]))
        rnd_label = f"ROUND {server_round:02d}" if server_round > 0 else "ROUND 0 (Initial Model)"
        print(f"\n┌────────────────────────────────────────────────────────────────────────┐")
        print(f"│ 📊 {rnd_label:^66} │")
        print(f"│ 🌐 DECENTRALIZED CLIENT LOCAL VALIDATION COMPARISON TABLE              │")
        print(f"├──────────┬──────────────┬──────────────┬───────────────────────────────┤")
        print(f"│ Client   │ Accuracy (%) │ Loss         │ Val Samples                   │")
        print(f"├──────────┼──────────────┼──────────────┼───────────────────────────────┤")
        for cid, m in sorted_clients:
            c_label = f"Client {cid}" if isinstance(cid, int) else f"Client {str(cid)[:5]}"
            print(f"│ {c_label:<8} │ {m['accuracy']*100:10.2f}%  │ {m['loss']:12.4f} │ {m['samples']:29,d} │")
        print(f"├──────────┴──────────────┴──────────────┴───────────────────────────────┤")
        acc_values = [m['accuracy'] for _, m in sorted_clients]
        if acc_values:
            print(f"│ Mean Acc: {float(np.mean(acc_values))*100:5.2f}% | Min: {float(np.min(acc_values))*100:5.2f}% | Max: {float(np.max(acc_values))*100:5.2f}% │")
        print(f"└────────────────────────────────────────────────────────────────────────┘\n")

        if "client_eval" not in self.round_history: self.round_history["client_eval"] = {}
        self.round_history["client_eval"][str(server_round)] = {str(cid): m for cid, m in client_metrics.items()}
        
        if "client_accuracies" not in self.round_history: self.round_history["client_accuracies"] = {}
        for cid, m in client_metrics.items():
            if str(cid) not in self.round_history["client_accuracies"]:
                self.round_history["client_accuracies"][str(cid)] = []
            self.round_history["client_accuracies"][str(cid)].append(m["accuracy"])

        return agg_loss, agg_metrics

    def evaluate(self, server_round: int, parameters: Parameters) -> Optional[Tuple[float, Dict[str, Scalar]]]:
        eval_res = self.base_strategy.evaluate(server_round, parameters)
        if eval_res is None:
            return None
            
        loss, metrics = eval_res
        acc = metrics.get("accuracy", 0.0)
        macro_f1 = metrics.get("macro_f1", 0.0)

        self.round_history["val_loss"].append(float(loss))
        self.round_history["val_acc"].append(float(acc))
        self.round_history["val_macro_f1"].append(float(macro_f1))

        per_class_recall_json = metrics.get("per_class_recall_json")
        if isinstance(per_class_recall_json, str):
            try:
                parsed_recalls = json.loads(per_class_recall_json)
                if isinstance(parsed_recalls, dict):
                    self.round_history.setdefault("val_per_class_recall", {})[str(server_round)] = parsed_recalls
            except json.JSONDecodeError:
                pass

        is_best = macro_f1 > self.best_macro_f1
        if is_best:
            self.best_macro_f1 = macro_f1
            self.best_round = server_round

            best_weights = parameters_to_ndarrays(parameters)
            ckpt_path = os.path.join(self.checkpoint_dir, f"flower_best_weights.npz")
            np.savez(ckpt_path, *best_weights)
            logger.info(f"⭐ New best server model (Macro-F1: {macro_f1*100:.2f}%) saved to {ckpt_path}")

        star = "⭐ (Best)" if is_best else ""
        logger.info(
            f"[Server Round {server_round:02d} Central Eval] "
            f"Val Loss: {loss:.4f} | Val Acc: {acc*100:5.2f}% | Val Macro-F1: {macro_f1*100:5.2f}% {star}"
        )
        return eval_res

    def save_round_history(self, filepath: str) -> None:
        try:
            with open(filepath, "w") as f:
                json.dump(self.round_history, f, indent=2)
            logger.info(f"Round history saved to {filepath}")
        except Exception as e:
            logger.error(f"Failed to save round history to {filepath}: {e}")

def build_flower_server_eval_fn(
    model: Any,
    val_loader: Any,
    class_names: List[str],
    device: Union[str, Any]
) -> Callable:
    """
    Returns a Flower evaluate_fn for centralized (Global Test) evaluation.
    This function is called by Flower after every aggregation round on the Server side.
    """
    def evaluate(server_round: int, parameters: fl.common.NDArrays, config: Dict[str, fl.common.Scalar]) -> Optional[Tuple[float, Dict[str, fl.common.Scalar]]]:
        if not HAS_TORCH:
            return None
        
        # Update server's global model with aggregated parameters
        model.set_weights(parameters)
        model.to(device)
        model.eval()

        from sklearn.metrics import accuracy_score, f1_score
        import torch.nn as nn

        criterion = nn.CrossEntropyLoss()
        total_loss = 0.0
        all_preds = []
        all_labels = []

        with torch.no_grad():
            for X_batch, y_batch in val_loader:
                X_batch = X_batch.to(device, non_blocking=True)
                y_batch = y_batch.to(device, non_blocking=True)
                outputs = model(X_batch)
                loss = criterion(outputs, y_batch)
                total_loss += loss.item() * len(y_batch)
                
                preds = torch.argmax(outputs, dim=1)
                all_preds.extend(preds.cpu().numpy())
                all_labels.extend(y_batch.cpu().numpy())

        avg_loss = total_loss / len(val_loader.dataset)
        all_preds_arr = np.asarray(all_preds, dtype=np.int64)
        all_labels_arr = np.asarray(all_labels, dtype=np.int64)
        acc = accuracy_score(all_labels_arr, all_preds_arr)
        macro_f1 = f1_score(all_labels_arr, all_preds_arr, average='macro', zero_division=0)

        from src.evaluation.evaluator import compute_per_class_recall_and_support
        cls_names = class_names or [
            f"Class_{i}" for i in range(int(getattr(model, "num_classes", 8)))
        ]
        per_class_recalls, _ = compute_per_class_recall_and_support(
            all_preds=all_preds_arr,
            all_targets=all_labels_arr,
            class_names=cls_names,
        )

        metrics = {
            "accuracy": float(acc),
            "macro_f1": float(macro_f1),
            "per_class_recall_json": json.dumps(per_class_recalls),
        }
        return float(avg_loss), metrics

    return evaluate

def _resolve_server_strategy(
    strategy: Optional[Any] = None,
    strategy_name: str = "fedavg",
    mu: float = 0.0,
    fraction_fit: float = 1.0,
    fraction_evaluate: float = 0.0,
    min_fit_clients: int = 2,
    min_evaluate_clients: int = 2,
    min_available_clients: int = 2,
    local_epochs: int = 2,
    model_size_bytes: float = 55584.0,
    evaluate_fn: Optional[Callable] = None,
    partitions_dir: Optional[str] = None,
    scenario_dir: Optional[str] = None,
    history_save_path: Optional[str] = None,
) -> Tuple[Any, Optional[str]]:
    """Builds the Flower TrackingStrategyWrapper and resolves history path."""
    checkpoint_dir = "checkpoints"
    if scenario_dir and os.path.exists(scenario_dir):
        server_dir = os.path.join(scenario_dir, "server") if os.path.exists(os.path.join(scenario_dir, "server")) else scenario_dir
        checkpoint_dir = server_dir
        if partitions_dir is None:
            partitions_dir = server_dir
        if history_save_path is None:
            history_save_path = os.path.join(server_dir, "round_history.json")

    if evaluate_fn is None and partitions_dir and os.path.exists(partitions_dir):
        meta_path = os.path.join(partitions_dir, "meta.json")
        val_path = os.path.join(partitions_dir, "val_data.npz")
        if not os.path.exists(val_path):
            val_path = os.path.join(partitions_dir, "server_val.npz")

        if os.path.exists(meta_path) and os.path.exists(val_path):
            with open(meta_path) as f:
                meta = json.load(f)
            val_npz = np.load(val_path)
            from src.federated.scenario import resolve_scenario_model_kwargs
            from src.models.factory import build_model
            from torch.utils.data import TensorDataset, DataLoader
            eval_model_kwargs = resolve_scenario_model_kwargs(meta, scenario_dir=scenario_dir)
            eval_model = build_model(**eval_model_kwargs)
            model_size_bytes = float(eval_model.get_num_parameters(trainable_only=False) * 4)
            eval_ds = TensorDataset(torch.from_numpy(val_npz["X"]), torch.from_numpy(val_npz["y"]))
            eval_loader = DataLoader(eval_ds, batch_size=128, shuffle=False)
            eval_device = "cuda" if torch.cuda.is_available() else "cpu"
            evaluate_fn = build_flower_server_eval_fn(
                model=eval_model,
                val_loader=eval_loader,
                class_names=meta.get("class_names", []),
                device=eval_device
            )
            logger.info(f"Loaded server holdout validation set ({len(val_npz['X']):,} samples) for evaluation.")

    if strategy is None:
        def on_fit_config(server_round: int) -> Dict[str, Scalar]:
            return {"server_round": server_round, "local_epochs": local_epochs, "mu": mu}

        def on_evaluate_config(server_round: int) -> Dict[str, Scalar]:
            return {"server_round": server_round}

        kwargs = {
            "fraction_fit": fraction_fit,
            "fraction_evaluate": fraction_evaluate,
            "min_fit_clients": min_fit_clients,
            "min_evaluate_clients": min_evaluate_clients,
            "min_available_clients": min_available_clients,
            "evaluate_fn": evaluate_fn,
            "on_fit_config_fn": on_fit_config,
            "on_evaluate_config_fn": on_evaluate_config,
            "fit_metrics_aggregation_fn": aggregate_weighted_metrics,
            "evaluate_metrics_aggregation_fn": aggregate_weighted_metrics
        }

        strategy_aliases = {
            "fedtrimmedmean": "fedtrimmedavg",
            "trimmedmean": "fedtrimmedavg",
            "median": "fedmedian",
        }
        strat_name = strategy_aliases.get(strategy_name.lower(), strategy_name.lower())
        if strat_name == "fedprox":
            base_strategy = fl.server.strategy.FedProx(proximal_mu=mu, **kwargs)
        else:
            import inspect
            strategy_classes = {name.lower(): cls for name, cls in inspect.getmembers(fl.server.strategy, inspect.isclass)}
            if strat_name in strategy_classes:
                base_strategy = strategy_classes[strat_name](**kwargs)
            else:
                base_strategy = fl.server.strategy.FedAvg(**kwargs)

        strategy = TrackingStrategyWrapper(
            base_strategy=base_strategy,
            model_size_bytes=model_size_bytes,
            checkpoint_dir=checkpoint_dir
        )

    return strategy, history_save_path


class _InMemoryClientProxy(ClientProxy if HAS_FLWR else object):
    """Flower ClientProxy dispatching directly to an in-process FlowerIoTClient."""

    def __init__(self, cid: str, client: Any):
        super().__init__(cid)
        self.client = client

    def get_properties(self, ins: GetPropertiesIns, timeout: Optional[float], group_id: Optional[int]) -> GetPropertiesRes:
        return GetPropertiesRes(status=Status(code=Code.OK, message="ok"), properties={})

    def get_parameters(self, ins: GetParametersIns, timeout: Optional[float], group_id: Optional[int]) -> GetParametersRes:
        ndarrays = self.client.get_parameters(ins.config)
        return GetParametersRes(status=Status(code=Code.OK, message="ok"), parameters=ndarrays_to_parameters(ndarrays))

    def fit(self, ins: FitIns, timeout: Optional[float], group_id: Optional[int]) -> FitRes:
        weights, num_examples, metrics = self.client.fit(parameters_to_ndarrays(ins.parameters), ins.config)
        return FitRes(
            status=Status(code=Code.OK, message="ok"),
            parameters=ndarrays_to_parameters(weights),
            num_examples=int(num_examples),
            metrics=metrics,
        )

    def evaluate(self, ins: EvaluateIns, timeout: Optional[float], group_id: Optional[int]) -> EvaluateRes:
        loss, num_examples, metrics = self.client.evaluate(parameters_to_ndarrays(ins.parameters), ins.config)
        return EvaluateRes(
            status=Status(code=Code.OK, message="ok"),
            loss=float(loss),
            num_examples=int(num_examples),
            metrics=metrics,
        )

    def reconnect(self, ins: ReconnectIns, timeout: Optional[float], group_id: Optional[int]) -> DisconnectRes:
        return DisconnectRes(reason="done")


def run_flower_in_process(
    scenario_dir: str,
    num_clients: int = 5,
    num_rounds: int = 10,
    strategy_name: str = "fedavg",
    mu: float = 0.0,
    local_epochs: int = 2,
    fraction_fit: float = 1.0,
    fraction_evaluate: float = 0.0,
    batch_size: int = 64,
    learning_rate: float = 1e-3,
    device: str = "cpu",
    history_save_path: Optional[str] = None,
) -> Dict[str, Any]:
    """Executes real Flower Server + Client orchestration in-process without TCP sockets."""
    if not HAS_FLWR:
        raise ImportError("Flower (flwr) is required to run run_flower_in_process. Run: pip install flwr")

    from src.federated.flower_client import build_flower_client_from_scenario

    resolved_strategy, resolved_history_path = _resolve_server_strategy(
        strategy_name=strategy_name,
        mu=mu,
        fraction_fit=fraction_fit,
        fraction_evaluate=fraction_evaluate,
        min_fit_clients=num_clients,
        min_evaluate_clients=num_clients,
        min_available_clients=num_clients,
        local_epochs=local_epochs,
        scenario_dir=scenario_dir,
        history_save_path=history_save_path,
    )

    client_manager = SimpleClientManager()
    for cid in range(num_clients):
        client = build_flower_client_from_scenario(
            client_id=cid,
            scenario_dir=scenario_dir,
            batch_size=batch_size,
            lr=learning_rate,
            device=device,
        )
        client_manager.register(_InMemoryClientProxy(cid=str(cid), client=client))

    server = Server(client_manager=client_manager, strategy=resolved_strategy)
    server.fit(num_rounds=num_rounds, timeout=None)

    if resolved_history_path and hasattr(resolved_strategy, "save_round_history"):
        resolved_strategy.save_round_history(resolved_history_path)

    return getattr(resolved_strategy, "round_history", {})


def start_flower_server(
    server_address: str = "0.0.0.0:8080",
    num_rounds: int = 10,
    strategy: Optional[Any] = None,
    strategy_name: str = "fedavg",
    mu: float = 0.0,
    fraction_fit: float = 1.0,
    fraction_evaluate: float = 0.0,
    min_fit_clients: int = 2,
    min_evaluate_clients: int = 2,
    min_available_clients: int = 2,
    local_epochs: int = 2,
    model_size_bytes: float = 55584.0,
    evaluate_fn: Optional[Callable] = None,
    partitions_dir: Optional[str] = None,
    scenario_dir: Optional[str] = None,
    history_save_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Configures and starts the Flower server process communicating over gRPC.
    """
    if not HAS_FLWR:
        raise ImportError("Flower (flwr) is required to run start_flower_server. Run: pip install flwr")

    strategy, history_save_path = _resolve_server_strategy(
        strategy=strategy,
        strategy_name=strategy_name,
        mu=mu,
        fraction_fit=fraction_fit,
        fraction_evaluate=fraction_evaluate,
        min_fit_clients=min_fit_clients,
        min_evaluate_clients=min_evaluate_clients,
        min_available_clients=min_available_clients,
        local_epochs=local_epochs,
        model_size_bytes=model_size_bytes,
        evaluate_fn=evaluate_fn,
        partitions_dir=partitions_dir,
        scenario_dir=scenario_dir,
        history_save_path=history_save_path,
    )

    logger.info(f"Starting Flower gRPC Server on {server_address} for {num_rounds} rounds...")
    fl.server.start_server(
        server_address=server_address,
        config=fl.server.ServerConfig(num_rounds=num_rounds),
        strategy=strategy
    )

    if history_save_path and hasattr(strategy, "save_round_history"):
        strategy.save_round_history(history_save_path)

    if hasattr(strategy, "round_history"):
        return strategy.round_history
    return {}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Start the Flower IoT Server Process.")
    parser.add_argument("--server-address", type=str, default="0.0.0.0:8080", help="gRPC bind address.")
    parser.add_argument("--rounds", type=int, default=10, help="Number of communication rounds.")
    parser.add_argument("--strategy", type=str, default="fedavg", help="FL Strategy name (e.g., fedavg, fedprox, fedadam).")
    parser.add_argument("--mu", type=float, default=0.0, help="FedProx proximal parameter mu (0.0 for FedAvg).")
    parser.add_argument("--fraction-fit", type=float, default=1.0, help="Fraction of clients selected for fit each round.")
    parser.add_argument("--fraction-evaluate", type=float, default=0.0, help="Fraction of clients evaluated each round (default: 0.0, local evaluation runs during fit).")
    parser.add_argument("--min-clients", type=int, default=2, help="Minimum connected clients.")
    parser.add_argument("--local-epochs", type=int, default=2, help="Number of local epochs per round.")
    parser.add_argument("--partitions-dir", type=str, default=None, help="Directory containing server_val.npz and meta.json.")
    parser.add_argument("--scenario-dir", type=str, default=None, help="Root directory of experimental scenario (e.g. scenarios/E5_fedprox_dirichlet_0.1).")
    parser.add_argument("--history-save-path", type=str, default=None, help="Filepath to export round history JSON.")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    print(f"Flower Server CLI: Running {args.strategy.upper()} on {args.server_address} for {args.rounds} rounds.")
    start_flower_server(
        server_address=args.server_address,
        num_rounds=args.rounds,
        strategy_name=args.strategy,
        mu=args.mu,
        fraction_fit=args.fraction_fit,
        fraction_evaluate=args.fraction_evaluate,
        min_fit_clients=args.min_clients,
        min_evaluate_clients=args.min_clients,
        min_available_clients=args.min_clients,
        local_epochs=args.local_epochs,
        partitions_dir=args.partitions_dir,
        scenario_dir=args.scenario_dir,
        history_save_path=args.history_save_path
    )
