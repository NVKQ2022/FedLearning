"""
Unified Config-Driven Experiment & Simulation Runner for FL-IoT-IDS.

Connects declarative YAML/JSON ExperimentConfig (`client_profiles`) to:
1. Leakage-free multi-dataset preprocessing (`CICIoT2023`, `Edge-IIoTset`, `TON_IoT`, or synthetic demo)
2. Lightweight Flower Ray VCE simulation + FedScale hardware/network/OOM emulation (default),
   plus `in_process` fast mode and legacy `grpc` compatibility
3. Automated global holdout evaluation, plots, and Local–Global Class Gap diagnostics
4. Optional multi-seed aggregation (`mean ± std`)
"""

import argparse
import copy
import importlib.util
import json
import logging
import os
from typing import Any, Dict, List, Optional

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler
from sklearn.utils.class_weight import compute_class_weight

from src.evaluation.class_gap import generate_local_global_class_gap_report
from src.utils.config import ExperimentConfig
from src.utils.seed import set_seed

logger = logging.getLogger(__name__)


def is_ray_available() -> bool:
    """Checks whether Ray is installed for Flower Virtual Client Engine simulation."""
    return importlib.util.find_spec("ray") is not None


def resolve_execution_backend(requested_mode: str = "simulation") -> str:
    """Resolves the execution mode, defaulting to Ray Simulation (with in-process fallback)."""
    mode = str(requested_mode or "simulation").lower().strip()
    if mode in ("auto", "simulation"):
        return "simulation" if is_ray_available() else "in_process"
    if mode in ("in_process", "grpc"):
        return mode
    raise ValueError(
        f"Unsupported execution mode '{requested_mode}'. Choose from: simulation, in_process, grpc."
    )


def detect_execution_environment() -> Dict[str, Any]:
    """Compatibility helper reporting available lightweight simulation capabilities."""
    has_ray = is_ray_available()
    return {
        "ray_available": has_ray,
        "recommended_backend": resolve_execution_backend("simulation"),
    }

CICIOT_CLASS_NAMES: List[str] = [
    "Benign",
    "Brute-force",
    "DDoS",
    "DoS",
    "Mirai",
    "Recon",
    "Spoof",
    "Web-based",
]


def _json_safe(obj: Any) -> Any:
    """Recursively converts NumPy types/arrays into JSON-serializable Python types."""
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, dict):
        return {str(k): _json_safe(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_json_safe(v) for v in obj]
    return obj


def generate_synthetic_ids_split(
    seed: int = 42,
    input_dim: int = 39,
    num_samples: int = 4000,
    test_size: float = 0.3,
    val_size: float = 0.1,
) -> Dict[str, Any]:
    """
    Generates a deterministic, leakage-free synthetic 8-class imbalanced IDS split
    mimicking CICIoT2023 schema for fast live demos and smoke verification.
    """
    rng = np.random.default_rng(seed)
    class_probs = np.array([0.22, 0.015, 0.34, 0.14, 0.07, 0.12, 0.075, 0.02], dtype=np.float64)
    class_probs /= class_probs.sum()

    counts = rng.multinomial(num_samples, class_probs)
    # Guarantee every class has >= 10 samples so stratified 60/10/30 split never fails
    min_per_class = 10
    deficit = 0
    for idx in range(len(counts)):
        if counts[idx] < min_per_class:
            deficit += min_per_class - counts[idx]
            counts[idx] = min_per_class
    while deficit > 0:
        max_idx = int(np.argmax(counts))
        counts[max_idx] -= 1
        deficit -= 1

    # Distinct synthetic signatures per class (separable enough to trigger local vs global dynamics)
    class_centers = np.zeros((len(CICIOT_CLASS_NAMES), input_dim), dtype=np.float32)
    for c_idx in range(len(CICIOT_CLASS_NAMES)):
        class_centers[c_idx, (c_idx * 4) % input_dim] = 2.8
        class_centers[c_idx, (c_idx * 4 + 1) % input_dim] = -2.2

    X_parts = []
    y_parts = []
    for c_idx, cnt in enumerate(counts):
        noise = rng.normal(0.0, 0.75, size=(int(cnt), input_dim)).astype(np.float32)
        X_parts.append(class_centers[c_idx] + noise)
        y_parts.append(np.full((int(cnt),), c_idx, dtype=np.int64))

    X_all = np.vstack(X_parts)
    y_all = np.concatenate(y_parts)
    perm = rng.permutation(len(y_all))
    X_all = X_all[perm]
    y_all = y_all[perm]

    X_dev, X_test, y_dev, y_test = train_test_split(
        X_all, y_all, test_size=test_size, stratify=y_all, random_state=seed
    )
    if val_size > 0.0:
        val_count = max(len(CICIOT_CLASS_NAMES), int(round(len(y_all) * val_size)))
        val_count = min(val_count, len(y_dev) - len(CICIOT_CLASS_NAMES))
        X_train, X_val, y_train, y_val = train_test_split(
            X_dev, y_dev, test_size=val_count, stratify=y_dev, random_state=seed
        )
    else:
        X_train, y_train = X_dev, y_dev
        X_val = np.empty((0, input_dim), dtype=np.float32)
        y_val = np.empty((0,), dtype=np.int64)

    # Fit scaler strictly on training split
    scaler = RobustScaler()
    X_train = scaler.fit_transform(X_train).astype(np.float32)
    if len(X_val) > 0:
        X_val = scaler.transform(X_val).astype(np.float32)
    X_test = scaler.transform(X_test).astype(np.float32)

    weights = compute_class_weight(
        class_weight="balanced",
        classes=np.arange(len(CICIOT_CLASS_NAMES)),
        y=y_train,
    ).astype(np.float32)

    feature_names = [f"feat_{i:02d}" for i in range(input_dim)]
    return {
        "X_train": np.ascontiguousarray(X_train, dtype=np.float32),
        "y_train": np.ascontiguousarray(y_train, dtype=np.int64),
        "X_val": np.ascontiguousarray(X_val, dtype=np.float32),
        "y_val": np.ascontiguousarray(y_val, dtype=np.int64),
        "X_test": np.ascontiguousarray(X_test, dtype=np.float32),
        "y_test": np.ascontiguousarray(y_test, dtype=np.int64),
        "class_names": list(CICIOT_CLASS_NAMES),
        "feature_names": feature_names,
        "input_dim": int(input_dim),
        "num_classes": len(CICIOT_CLASS_NAMES),
        "class_weights": weights,
    }


def _summarize_metric(values: List[float]) -> Dict[str, float]:
    arr = np.asarray(values, dtype=np.float64)
    std_val = float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0
    return {
        "mean": round(float(np.mean(arr)), 6),
        "std": round(std_val, 6),
        "min": round(float(np.min(arr)), 6),
        "max": round(float(np.max(arr)), 6),
    }


def aggregate_multi_seed_results(
    seed_results: List[Dict[str, Any]],
    output_dir: str,
    experiment_name: str,
) -> Dict[str, Any]:
    """Aggregates multi-seed experiment results into mean ± std JSON and Markdown tables."""
    if not seed_results:
        raise ValueError("seed_results cannot be empty.")

    os.makedirs(output_dir, exist_ok=True)
    minority_keys = sorted({k for r in seed_results for k in (r.get("minority_recall") or {}).keys()})
    metric_series: Dict[str, List[float]] = {
        "accuracy": [float(r.get("accuracy", 0.0)) for r in seed_results],
        "macro_f1": [float(r.get("macro_f1", 0.0)) for r in seed_results],
    }
    if "Web-based" in minority_keys:
        metric_series["web_based_recall"] = [float((r.get("minority_recall") or {}).get("Web-based", 0.0)) for r in seed_results]
    if "Brute-force" in minority_keys:
        metric_series["brute_force_recall"] = [float((r.get("minority_recall") or {}).get("Brute-force", 0.0)) for r in seed_results]
    for mk in minority_keys:
        slug = mk.lower().replace("-", "_").replace(" ", "_")
        if mk not in ("Web-based", "Brute-force"):
            metric_series[f"{slug}_recall"] = [float((r.get("minority_recall") or {}).get(mk, 0.0)) for r in seed_results]
    metric_series["comm_cost_mb"] = [float(r.get("comm_cost_mb", 0.0)) for r in seed_results]
    metric_series["drift_l2"] = [float(r.get("drift_l2", 0.0)) for r in seed_results]

    summary = {
        "experiment_name": experiment_name,
        "num_seeds": len(seed_results),
        "seeds": [int(r["seed"]) for r in seed_results],
        "minority_classes": minority_keys,
        "metrics": {k: _summarize_metric(v) for k, v in metric_series.items()},
        "runs": _json_safe(seed_results),
    }

    json_path = os.path.join(output_dir, f"{experiment_name}_multi_seed_summary.json")
    md_path = os.path.join(output_dir, f"{experiment_name}_multi_seed_summary.md")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    m = summary["metrics"]
    md_lines = [
        f"# 📊 Multi-Seed Evaluation Summary: `{experiment_name}` ({len(seed_results)} seeds)\n",
        "## 1. Tổng hợp Mean ± Std",
        "| Metric | Mean | Std | Min | Max |",
        "| :--- | :---: | :---: | :---: | :---: |",
        f"| **Test Accuracy (%)** | {m['accuracy']['mean']*100:.2f}% | ± {m['accuracy']['std']*100:.2f}% | {m['accuracy']['min']*100:.2f}% | {m['accuracy']['max']*100:.2f}% |",
        f"| **Macro-F1 (%)** | **{m['macro_f1']['mean']*100:.2f}%** | ± {m['macro_f1']['std']*100:.2f}% | {m['macro_f1']['min']*100:.2f}% | {m['macro_f1']['max']*100:.2f}% |",
    ]
    for mk in minority_keys:
        m_key = "web_based_recall" if mk == "Web-based" else ("brute_force_recall" if mk == "Brute-force" else f"{mk.lower().replace('-', '_').replace(' ', '_')}_recall")
        md_lines.append(
            f"| **{mk} Recall (%)** | {m[m_key]['mean']*100:.2f}% | ± {m[m_key]['std']*100:.2f}% | {m[m_key]['min']*100:.2f}% | {m[m_key]['max']*100:.2f}% |"
        )
    md_lines.extend([
        f"| **Comm Cost (MB)** | {m['comm_cost_mb']['mean']:.2f} | ± {m['comm_cost_mb']['std']:.2f} | {m['comm_cost_mb']['min']:.2f} | {m['comm_cost_mb']['max']:.2f} |",
        f"| **Client Drift (L2)** | {m['drift_l2']['mean']:.4f} | ± {m['drift_l2']['std']:.4f} | {m['drift_l2']['min']:.4f} | {m['drift_l2']['max']:.4f} |\n",
        "## 2. Chi tiết Từng Seed",
        "| Seed | Accuracy (%) | Macro-F1 (%) | " + " | ".join(f"{mk} (%)" for mk in minority_keys) + (" | " if minority_keys else " | ") + "Comm (MB) | Drift L2 | Class-Gap Alerts |",
        "| :---: | :---: | :---: | " + " | ".join(":---:" for _ in minority_keys) + (" | " if minority_keys else " | ") + ":---: | :---: | :---: |",
    ])
    for r in seed_results:
        min_r = r.get("minority_recall") or {}
        min_cells = " | ".join(f"{min_r.get(mk, 0.0)*100:.2f}%" for mk in minority_keys)
        row_mid = f"{min_cells} | " if minority_keys else ""
        md_lines.append(
            f"| {r['seed']} | {r.get('accuracy', 0.0)*100:.2f}% | {r.get('macro_f1', 0.0)*100:.2f}% | "
            f"{row_mid}{r.get('comm_cost_mb', 0.0):.2f} | {r.get('drift_l2', 0.0):.4f} | {r.get('class_gap_alerts', 0)} |"
        )

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")

    return {"summary": summary, "json_path": json_path, "markdown_path": md_path}


def _resolve_device(device_spec: str) -> str:
    if device_spec != "auto":
        return device_spec
    import torch
    return "cuda" if torch.cuda.is_available() else "cpu"


def _load_data_for_config(
    config: ExperimentConfig,
    data_path: Optional[str],
    synthetic_demo: bool,
) -> Dict[str, Any]:
    if synthetic_demo:
        return generate_synthetic_ids_split(
            seed=config.seed,
            input_dim=config.model.input_dim,
            num_samples=int(config.data.sample_size or 4000),
            test_size=config.data.test_size,
            val_size=config.data.val_size,
        )

    from src.data.preprocessor import DATASET_PROFILES, load_and_preprocess_dataset

    ds_name = getattr(config.data, "dataset_name", "ciciot2023")
    profile = DATASET_PROFILES.get(ds_name.lower().strip().replace("-", "_"), {})
    csv_candidates = [
        data_path,
        getattr(config.data, "target_csv_path", None),
        getattr(config.data, "gdrive_csv", None),
        getattr(config.data, "alt_gdrive_csv", None),
    ]
    resolved_csv = next((p for p in csv_candidates if p and os.path.exists(p)), None)
    if resolved_csv is None:
        raise FileNotFoundError(
            "Dataset CSV not found in --data-path or config.data paths. "
            "Pass --data-path <csv> or run with --synthetic-demo."
        )

    return load_and_preprocess_dataset(
        csv_path=resolved_csv,
        dataset_name=ds_name,
        target_col=getattr(config.data, "target_col", None) or profile.get("target_col"),
        test_size=config.data.test_size,
        val_size=config.data.val_size,
        sample_size=config.data.sample_size,
        scaler_type=config.data.scaler_type,
        batch_size=config.data.batch_size,
        random_state=config.seed,
    )


def _save_test_artifacts(server_dir: str, test_metrics: Dict[str, Any]) -> None:
    os.makedirs(server_dir, exist_ok=True)
    serializable = _json_safe(test_metrics)
    for fname in ("test_results.json", "metrics.json"):
        with open(os.path.join(server_dir, fname), "w", encoding="utf-8") as f:
            json.dump(serializable, f, indent=2)


def run_single_experiment(
    config: ExperimentConfig,
    output_root: str = "scenarios",
    data_path: Optional[str] = None,
    synthetic_demo: bool = False,
    execution_mode: str = "simulation",
    port: int = 8080,
    quiet: bool = False,
    ray_num_cpus: Optional[int] = None,
    emulate_network: bool = True,
    pace_network_sleep: bool = False,
    modules: Optional[Any] = None,
) -> Dict[str, Any]:
    """Executes one complete centralized or federated scenario end-to-end from config."""
    import torch
    from torch.utils.data import DataLoader, TensorDataset

    from src.evaluation.evaluator import evaluate_comprehensive
    from src.federated.flower_server import run_flower_in_process
    from src.federated.grpc_runner import run_flower_grpc
    from src.federated.scenario import (
        create_centralized_scenario,
        create_federated_scenario,
        export_scenario_summary_and_plots,
    )
    from src.federated.simulation_runner import run_flower_simulation
    from src.data.preprocessor import detect_minority_classes
    from src.losses.focal_loss import build_loss_function
    from src.models.factory import build_model
    from src.optimizers.optimizer import build_optimizer
    from src.base.modules import build_modules_from_config, resolve_data_distribution
    from src.training.centralized_trainer import CentralizedTrainer

    set_seed(config.seed)
    device = _resolve_device(config.device)
    data = _load_data_for_config(config, data_path=data_path, synthetic_demo=synthetic_demo)

    X_train, y_train = data["X_train"], data["y_train"]
    X_val, y_val = data["X_val"], data["y_val"]
    X_test, y_test = data["X_test"], data["y_test"]
    class_names = data["class_names"]
    feature_names = data["feature_names"]
    config.model.input_dim = int(data["input_dim"])
    config.model.num_classes = int(data["num_classes"])
    minority_classes = data.get("minority_classes") or detect_minority_classes(y_train, class_names)

    test_ds = TensorDataset(torch.from_numpy(X_test), torch.from_numpy(y_test))
    test_loader = DataLoader(test_ds, batch_size=max(config.data.batch_size, 128), shuffle=False)

    model = build_model(
        model_type=getattr(config.model, "model_type", "tabular_mlp"),
        input_dim=data["input_dim"],
        hidden_dims=tuple(config.model.hidden_dims),
        num_classes=data["num_classes"],
        dropout_rate=config.model.dropout_rate,
    )
    use_weights = bool(config.loss.use_class_weights and config.loss.class_weight_strategy != "none")
    criterion = build_loss_function(
        loss_type=config.loss.loss_type,
        class_weights=data.get("class_weights") if use_weights else None,
        gamma=config.loss.focal_gamma,
        device=device,
    )

    scenario_name = config.experiment_name
    if config.is_centralized:
        scen_dir = create_centralized_scenario(
            scenario_name=scenario_name,
            X_train=X_train,
            y_train=y_train,
            X_val=X_val,
            y_val=y_val,
            X_test=X_test,
            y_test=y_test,
            class_names=class_names,
            feature_names=feature_names,
            config=config.to_dict(),
            base_dir=output_root,
            generate_plots=True,
        )
        server_dir = os.path.join(scen_dir, "server")
        train_ds = TensorDataset(torch.from_numpy(X_train), torch.from_numpy(y_train))
        train_loader = DataLoader(train_ds, batch_size=config.data.batch_size, shuffle=True)
        val_ds = TensorDataset(torch.from_numpy(X_val), torch.from_numpy(y_val))
        val_loader = DataLoader(val_ds, batch_size=config.data.batch_size, shuffle=False)

        optimizer = build_optimizer(
            model,
            optimizer_type=config.optimizer.optimizer_type,
            lr=config.optimizer.learning_rate,
            weight_decay=config.optimizer.weight_decay,
        )
        trainer = CentralizedTrainer(
            model=model,
            optimizer=optimizer,
            criterion=criterion,
            device=device,
            max_grad_norm=config.optimizer.max_grad_norm,
        )
        cent_cfg = config.centralized
        epochs = cent_cfg.epochs if cent_cfg is not None else config.optimizer.epochs
        patience = cent_cfg.patience if cent_cfg is not None else config.optimizer.patience
        monitor = cent_cfg.monitor_metric if cent_cfg is not None else config.optimizer.monitor_metric
        save_top_k = cent_cfg.save_top_k if cent_cfg is not None else config.optimizer.save_top_k

        history = trainer.fit(
            train_loader=train_loader,
            val_loader=val_loader,
            epochs=epochs,
            patience=patience,
            monitor=monitor,
            save_top_k=save_top_k,
            verbose=not quiet,
        )
        if trainer.top_k_checkpoints:
            trainer.load_checkpoint_by_rank(rank=1)

        with open(os.path.join(server_dir, "round_history.json"), "w", encoding="utf-8") as f:
            json.dump(_json_safe(history), f, indent=2)

        test_metrics = evaluate_comprehensive(
            model=model,
            dataloader=test_loader,
            class_names=class_names,
            criterion=criterion,
            minority_classes=minority_classes,
            device=device,
        )
        _save_test_artifacts(server_dir, test_metrics)
        artifacts = export_scenario_summary_and_plots(
            scen_dir,
            test_results=test_metrics,
            round_history=history,
            class_names=class_names,
            minority_classes=minority_classes,
            scenarios_root=output_root,
        )
        return {
            "seed": int(config.seed),
            "scenario_dir": scen_dir,
            "accuracy": float(test_metrics["accuracy"]),
            "macro_f1": float(test_metrics["macro_f1"]),
            "minority_recall": _json_safe(test_metrics.get("minority_recall", {})),
            "comm_cost_mb": 0.0,
            "drift_l2": 0.0,
            "class_gap_alerts": 0,
            "artifacts": artifacts,
        }

    # Federated scenario via pluggable Data Distribution module hook
    fed_cfg = config.federated
    num_clients = fed_cfg.num_clients
    resolved_modules = modules
    if resolved_modules is None and getattr(config, "modules", None):
        resolved_modules = build_modules_from_config(config.modules, seed=int(config.seed))
    min_samples = min(100, max(20, len(y_train) // (num_clients * 5))) if synthetic_demo else 100
    data_dist_mod = resolve_data_distribution(
        modules=resolved_modules,
        partition_type=fed_cfg.partition_type,
        dirichlet_alpha=fed_cfg.dirichlet_alpha,
        min_samples_per_client=min_samples,
    )
    partitions = data_dist_mod.partition(
        y_train,
        num_clients=num_clients,
        seed=config.seed,
        min_samples_per_client=min_samples,
    )

    scen_dir = create_federated_scenario(
        scenario_name=scenario_name,
        client_partitions=partitions,
        X_train=X_train,
        y_train=y_train,
        X_val=X_val,
        y_val=y_val,
        X_test=X_test,
        y_test=y_test,
        class_names=class_names,
        config=config,
        base_dir=output_root,
        generate_plots=True,
        client_val_ratio=fed_cfg.client_val_ratio,
        client_test_ratio=fed_cfg.client_test_ratio,
    )
    server_dir = os.path.join(scen_dir, "server")

    effective_mode = resolve_execution_backend(execution_mode)
    logger.info(f"Execution mode selected: {effective_mode} (requested: {execution_mode})")
    if effective_mode == "in_process":
        round_history = run_flower_in_process(
            scenario_dir=scen_dir,
            num_clients=fed_cfg.num_clients,
            num_rounds=fed_cfg.num_rounds,
            strategy_name=fed_cfg.federated_strategy,
            mu=float(fed_cfg.mu),
            local_epochs=fed_cfg.local_epochs,
            fraction_fit=fed_cfg.fraction_fit,
            fraction_evaluate=fed_cfg.fraction_evaluate,
            batch_size=config.data.batch_size,
            learning_rate=config.optimizer.learning_rate,
            device=device,
        )
    elif effective_mode == "grpc":
        round_history = run_flower_grpc(
            scenario_name=scenario_name,
            federated_config=fed_cfg,
            batch_size=config.data.batch_size,
            learning_rate=config.optimizer.learning_rate,
            port=port,
            scenarios_dir=output_root,
            device=device,
            stream_logs=not quiet,
        )
    else:
        round_history = run_flower_simulation(
            scenario_dir=scen_dir,
            federated_config=fed_cfg,
            batch_size=config.data.batch_size,
            learning_rate=config.optimizer.learning_rate,
            device=device,
            ray_num_cpus=ray_num_cpus,
            emulate_network=emulate_network,
            pace_network_sleep=pace_network_sleep,
            seed=int(config.seed),
            modules=resolved_modules,
        )

    best_ckpt = os.path.join(server_dir, "flower_best_weights.npz")
    if os.path.exists(best_ckpt):
        with np.load(best_ckpt) as npz:
            weights = [npz[k] for k in npz.files]
        model.set_weights(weights)

    test_metrics = evaluate_comprehensive(
        model=model,
        dataloader=test_loader,
        class_names=class_names,
        criterion=criterion,
        minority_classes=minority_classes,
        device=device,
    )
    _save_test_artifacts(server_dir, test_metrics)
    artifacts = export_scenario_summary_and_plots(
        scen_dir,
        test_results=test_metrics,
        round_history=round_history,
        class_names=class_names,
        minority_classes=minority_classes,
        scenarios_root=output_root,
    )

    alerts_count = 0
    if "class_gap_json" in artifacts and os.path.exists(artifacts["class_gap_json"]):
        with open(artifacts["class_gap_json"], "r", encoding="utf-8") as f:
            alerts_count = int(json.load(f).get("summary", {}).get("total_alerts", 0))
    else:
        gap_out = generate_local_global_class_gap_report(scen_dir)
        alerts_count = int(gap_out["report"]["summary"]["total_alerts"])

    comm_list = round_history.get("comm_cost_mb") or [0.0]
    drift_list = round_history.get("drift_l2") or [0.0]
    durations = round_history.get("round_duration_sec") or []
    comm_overheads = round_history.get("comm_overhead_sec") or []
    sim_durations = round_history.get("simulated_round_duration_sec") or []
    sim_comm_overheads = round_history.get("simulated_comm_overhead_sec") or []
    peak_rss_list = round_history.get("max_client_peak_rss_mb") or []
    return {
        "seed": int(config.seed),
        "scenario_dir": scen_dir,
        "execution_mode": effective_mode,
        "accuracy": float(test_metrics["accuracy"]),
        "macro_f1": float(test_metrics["macro_f1"]),
        "minority_recall": _json_safe(test_metrics.get("minority_recall", {})),
        "comm_cost_mb": float(comm_list[-1]),
        "drift_l2": float(drift_list[-1]),
        "total_round_duration_sec": float(sum(durations)) if durations else 0.0,
        "total_comm_overhead_sec": float(sum(comm_overheads)) if comm_overheads else 0.0,
        "total_simulated_round_duration_sec": float(sum(sim_durations)) if sim_durations else 0.0,
        "total_simulated_comm_overhead_sec": float(sum(sim_comm_overheads)) if sim_comm_overheads else 0.0,
        "max_client_peak_rss_mb": float(max(peak_rss_list)) if peak_rss_list else 0.0,
        "class_gap_alerts": alerts_count,
        "artifacts": artifacts,
    }


def run_experiment_suite(
    config_path: str,
    output_root: str = "scenarios",
    data_path: Optional[str] = None,
    synthetic_demo: bool = False,
    execution_mode: str = "simulation",
    seeds: Optional[List[int]] = None,
    port: int = 8080,
    quiet: bool = False,
    ray_num_cpus: Optional[int] = None,
    emulate_network: bool = True,
    pace_network_sleep: bool = False,
    modules: Optional[Any] = None,
) -> Dict[str, Any]:
    """Loads a YAML/JSON config and executes single-seed or multi-seed experiments."""
    base_cfg = ExperimentConfig.load(config_path)
    target_seeds = seeds if seeds else [int(base_cfg.seed)]

    runs: List[Dict[str, Any]] = []
    for idx, s in enumerate(target_seeds):
        run_cfg = copy.deepcopy(base_cfg)
        run_cfg.seed = int(s)
        if len(target_seeds) > 1:
            run_cfg.experiment_name = f"{base_cfg.experiment_name}_seed{s}"
            if run_cfg.federated is not None:
                run_cfg.federated.scenario_name = run_cfg.experiment_name
            if run_cfg.centralized is not None:
                run_cfg.centralized.scenario_name = run_cfg.experiment_name

        res = run_single_experiment(
            config=run_cfg,
            output_root=output_root,
            data_path=data_path,
            synthetic_demo=synthetic_demo,
            execution_mode=execution_mode,
            port=port + idx * 10,
            quiet=quiet,
            ray_num_cpus=ray_num_cpus,
            emulate_network=emulate_network,
            pace_network_sleep=pace_network_sleep,
        )
        runs.append(res)

    output: Dict[str, Any] = {"runs": runs}
    if len(runs) > 1:
        output["multi_seed"] = aggregate_multi_seed_results(
            seed_results=runs,
            output_dir=output_root,
            experiment_name=base_cfg.experiment_name,
        )
    return output


def build_cli_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="FL-IoT-IDS Lightweight Simulation & Experiment Runner."
    )
    parser.add_argument("--config", type=str, required=True, help="Path to YAML or JSON ExperimentConfig file.")
    parser.add_argument("--output-root", type=str, default="scenarios", help="Root folder for generated scenario artifacts.")
    parser.add_argument("--data-path", type=str, default=None, help="Optional CSV path overriding config.data dataset paths.")
    parser.add_argument(
        "--synthetic-demo",
        action="store_true",
        help="Use deterministic synthetic 8-class imbalanced IDS data for fast live demo execution.",
    )
    parser.add_argument(
        "--execution-mode",
        type=str,
        default="simulation",
        choices=["simulation", "in_process", "grpc", "auto"],
        help="Execution engine: 'simulation' (Ray VCE + FedScale timing, default), 'in_process', or legacy 'grpc'.",
    )
    parser.add_argument(
        "--ray-num-cpus",
        type=int,
        default=None,
        help="CPU workers for Ray when --execution-mode=simulation.",
    )
    parser.add_argument(
        "--no-emulate-network",
        action="store_true",
        help="Disable FedScale-style network/OOM timing emulation in simulation mode.",
    )
    parser.add_argument(
        "--pace-network-sleep",
        action="store_true",
        help="Actually sleep simulated comm delays during simulation rounds for live pacing demos.",
    )
    parser.add_argument(
        "--seeds",
        type=str,
        default=None,
        help="Optional comma-separated seeds (e.g. '42,123,456') to produce multi-seed mean ± std reports.",
    )
    parser.add_argument("--port", type=int, default=8080, help="Starting TCP port when running legacy '--execution-mode grpc'.")
    parser.add_argument("--quiet", action="store_true", help="Suppress verbose training logs.")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    parser = build_cli_parser()
    args = parser.parse_args(argv)

    parsed_seeds: Optional[List[int]] = None
    if args.seeds:
        parsed_seeds = [int(s.strip()) for s in args.seeds.split(",") if s.strip()]

    result = run_experiment_suite(
        config_path=args.config,
        output_root=args.output_root,
        data_path=args.data_path,
        synthetic_demo=args.synthetic_demo,
        execution_mode=args.execution_mode,
        seeds=parsed_seeds,
        port=args.port,
        quiet=args.quiet,
        ray_num_cpus=args.ray_num_cpus,
        emulate_network=not args.no_emulate_network,
        pace_network_sleep=args.pace_network_sleep,
    )

    print("\n" + "=" * 72)
    print("EXECUTION COMPLETE")
    for r in result["runs"]:
        min_r = r.get("minority_recall", {})
        min_str = " | ".join(f"{k}={v*100:.2f}%" for k, v in min_r.items())
        min_part = f" | {min_str}" if min_str else ""
        print(
            f"  Seed {r['seed']}: Acc={r['accuracy']*100:.2f}% | Macro-F1={r['macro_f1']*100:.2f}%{min_part} | "
            f"Class-Gap Alerts={r['class_gap_alerts']} | Dir={r['scenario_dir']}"
        )
    if "multi_seed" in result:
        print(f"  Multi-Seed Summary: {result['multi_seed']['markdown_path']}")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
