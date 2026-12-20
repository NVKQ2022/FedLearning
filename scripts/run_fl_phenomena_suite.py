#!/usr/bin/env python3
"""
Reproducible FL Phenomena & Pathology Diagnostic Suite for FL-IoT-IDS Prototype.

Generates standalone, versionable YAML configurations under `configs/fl_phenomena/` and executes
them through the prototype's real Flower Simulation (Ray VCE) + FedScale hardware/network emulator
+ Centralized baseline + Local-Global Class Gap diagnostic pipeline (`experiment_runner.py`).

Every scenario stores complete reproducible artifacts under `scenarios/fl_phenomena/` and compiles
cross-scenario quantitative findings + multi-panel figures under `reports/fl_phenomena_suite/`.
"""

import argparse
import copy
import json
import os
import sys
import time
from typing import Any, Dict, List, Optional

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from src.federated.experiment_runner import run_experiment_suite
from src.utils.config import ExperimentConfig


BASE_DATA_CFG: Dict[str, Dict[str, Any]] = {
    "edge_iiotset": {
        "dataset_name": "edge_iiotset",
        "target_col": "Attack_type",
        "target_csv_path": "datasets/Edge-IIoTset/ML-EdgeIIoT-dataset.csv",
        "sample_size": 60000,
        "test_size": 0.3,
        "val_size": 0.1,
        "scaler_type": "robust",
        "batch_size": 64,
    },
    "ton_iot": {
        "dataset_name": "ton_iot",
        "target_col": "type",
        "target_csv_path": "datasets/TON_IoT/train_test_network.csv",
        "sample_size": 60000,
        "test_size": 0.3,
        "val_size": 0.1,
        "scaler_type": "robust",
        "batch_size": 64,
    },
    "ciciot2023": {
        "dataset_name": "ciciot2023",
        "target_col": "group_class_name",
        "target_csv_path": "datasets/CICIOT2023/merged_CICIOT2023_data.csv",
        "sample_size": 100000,
        "test_size": 0.3,
        "val_size": 0.1,
        "scaler_type": "robust",
        "batch_size": 64,
    },
}

BASE_MODEL_CFG: Dict[str, Dict[str, Any]] = {
    "edge_resnet": {
        "model_type": "tabular_resnet",
        "input_dim": 56,
        "hidden_dims": [128, 128],
        "num_classes": 15,
        "dropout_rate": 0.2,
    },
    "edge_cnn1d": {
        "model_type": "tabular_cnn1d",
        "input_dim": 56,
        "hidden_dims": [64, 64],
        "num_classes": 15,
        "dropout_rate": 0.2,
    },
    "ton_cnn1d": {
        "model_type": "tabular_cnn1d",
        "input_dim": 97,
        "hidden_dims": [64, 64],
        "num_classes": 10,
        "dropout_rate": 0.2,
    },
    "ciciot_mlp": {
        "model_type": "tabular_mlp",
        "input_dim": 39,
        "hidden_dims": [128, 64],
        "num_classes": 8,
        "dropout_rate": 0.2,
    },
}

ASYMMETRIC_EDGE_PROFILES: Dict[Any, Dict[str, Any]] = {
    "default": {
        "memory_limit": "768m",
        "cpu_limit": 1.0,
        "bandwidth_mbps": 10.0,
        "latency_ms": 25.0,
        "jitter_ms": 5.0,
        "packet_loss_pct": 0.5,
    },
    0: {
        "name": "fast_gateway_wired",
        "device": "cpu",
        "num_threads": 4,
        "batch_size": 128,
        "local_epochs": 5,
        "memory_limit": "1024m",
        "cpu_limit": 2.0,
        "bandwidth_mbps": 50.0,
        "latency_ms": 5.0,
        "jitter_ms": 1.0,
        "packet_loss_pct": 0.0,
    },
    1: {
        "name": "fast_edge_server",
        "device": "cpu",
        "num_threads": 4,
        "batch_size": 128,
        "local_epochs": 5,
        "memory_limit": "1024m",
        "cpu_limit": 2.0,
        "bandwidth_mbps": 50.0,
        "latency_ms": 5.0,
        "jitter_ms": 1.0,
        "packet_loss_pct": 0.0,
    },
    2: {
        "name": "medium_rpi4_wifi",
        "device": "cpu",
        "num_threads": 2,
        "batch_size": 64,
        "local_epochs": 2,
        "memory_limit": "768m",
        "cpu_limit": 1.0,
        "bandwidth_mbps": 10.0,
        "latency_ms": 25.0,
        "jitter_ms": 5.0,
        "packet_loss_pct": 0.5,
    },
    3: {
        "name": "weak_sensor_lte",
        "device": "cpu",
        "num_threads": 1,
        "batch_size": 16,
        "local_epochs": 1,
        "memory_limit": "384m",
        "cpu_limit": 0.35,
        "bandwidth_mbps": 0.5,
        "latency_ms": 80.0,
        "jitter_ms": 15.0,
        "packet_loss_pct": 2.5,
    },
    4: {
        "name": "constrained_iiot_node",
        "device": "cpu",
        "num_threads": 1,
        "batch_size": 16,
        "local_epochs": 1,
        "memory_limit": "384m",
        "cpu_limit": 0.35,
        "bandwidth_mbps": 0.5,
        "latency_ms": 80.0,
        "jitter_ms": 15.0,
        "packet_loss_pct": 2.5,
    },
}


SCENARIO_SPECS: List[Dict[str, Any]] = [
    # --- Axis 1: Centralized vs IID vs Non-IID Statistical Skew ---
    {
        "filename": "01_edge_centralized_upper_bound.yaml",
        "axis": "Axis 1: Statistical Skew",
        "description": "Centralized empirical upper bound on Edge-IIoTset 60k (no sharding, no drift, zero comm).",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "centralized": {"epochs": 20, "patience": 5, "monitor_metric": "val_loss", "save_top_k": 3},
    },
    {
        "filename": "02_edge_fedavg_iid_baseline.yaml",
        "axis": "Axis 1: Statistical Skew",
        "description": "FedAvg IID baseline (K=5, T=12, E=2) isolating pure FL aggregation overhead vs Centralized.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {"algorithm": {"name": "fedavg"}, "num_clients": 5, "num_rounds": 12, "local_epochs": 2, "partition_type": "iid"},
    },
    {
        "filename": "03_edge_fedavg_noniid_alpha05.yaml",
        "axis": "Axis 1: Statistical Skew",
        "description": "FedAvg moderate Non-IID (Dirichlet alpha=0.5, K=5, T=12, E=2).",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {"algorithm": {"name": "fedavg"}, "num_clients": 5, "num_rounds": 12, "local_epochs": 2, "partition_type": "dirichlet", "dirichlet_alpha": 0.5},
    },
    {
        "filename": "04_edge_fedavg_noniid_alpha01.yaml",
        "axis": "Axis 1: Statistical Skew",
        "description": "FedAvg severe Non-IID (Dirichlet alpha=0.1, K=5, T=12, E=2) exposing client drift & Class Gap.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {"algorithm": {"name": "fedavg"}, "num_clients": 5, "num_rounds": 12, "local_epochs": 2, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },

    # --- Axis 2: Client Drift Explosion (E=5) & FedProx Regularization Pareto ---
    {
        "filename": "05_edge_fedavg_alpha01_e5_drift.yaml",
        "axis": "Axis 2: Drift & FedProx",
        "description": "FedAvg under severe Non-IID (alpha=0.1) + high local epochs (E=5): exposes client drift spike & loss oscillation.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "seeds": [42, 123, 456],
        "federated": {"algorithm": {"name": "fedavg"}, "num_clients": 5, "num_rounds": 12, "local_epochs": 5, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
    {
        "filename": "06_edge_fedprox_alpha01_e5_mu001.yaml",
        "axis": "Axis 2: Drift & FedProx",
        "description": "FedProx sweet spot (mu=0.001, alpha=0.1, E=5): tames local drift while preserving rare-class plasticity.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "seeds": [42, 123, 456],
        "federated": {"algorithm": {"name": "fedprox", "mu": 0.001}, "num_clients": 5, "num_rounds": 12, "local_epochs": 5, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
    {
        "filename": "07_edge_fedprox_alpha01_e5_mu01.yaml",
        "axis": "Axis 2: Drift & FedProx",
        "description": "FedProx stronger penalty (mu=0.01, alpha=0.1, E=5) along the stability-plasticity frontier.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {"algorithm": {"name": "fedprox", "mu": 0.01}, "num_clients": 5, "num_rounds": 12, "local_epochs": 5, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
    {
        "filename": "08_edge_fedprox_alpha01_e5_mu50_overreg.yaml",
        "axis": "Axis 2: Drift & FedProx",
        "description": "FedProx over-regularization trap (mu=0.5, alpha=0.1, E=5): freezes drift near zero & starves learning.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {"algorithm": {"name": "fedprox", "mu": 0.5}, "num_clients": 5, "num_rounds": 12, "local_epochs": 5, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },

    # --- Axis 3: Robust Aggregator Benign Non-IID Pathology & Class-Weight Distortion ---
    {
        "filename": "09_edge_fedavg_k7_alpha01_ref.yaml",
        "axis": "Axis 3: Aggregation & Imbalance",
        "description": "K=7 Non-IID (alpha=0.1) FedAvg reference for robust aggregator comparison.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {"algorithm": {"name": "fedavg"}, "num_clients": 7, "num_rounds": 12, "local_epochs": 2, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
    {
        "filename": "10_edge_fedmedian_k7_noniid_outlier_drop.yaml",
        "axis": "Axis 3: Aggregation & Imbalance",
        "description": "FedMedian under benign Non-IID (K=7, alpha=0.1): exposes how coordinate-wise median discards rare-class minority client signals as outliers.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {"algorithm": {"name": "fedmedian"}, "num_clients": 7, "num_rounds": 12, "local_epochs": 2, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
    {
        "filename": "11_edge_fedtrimmed_k7_noniid.yaml",
        "axis": "Axis 3: Aggregation & Imbalance",
        "description": "FedTrimmedAvg under benign Non-IID (K=7, alpha=0.1): examines trimmed-mean distortion vs FedAvg & FedMedian.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {"algorithm": {"name": "fedtrimmedmean", "trim_fraction": 0.2}, "num_clients": 7, "num_rounds": 12, "local_epochs": 2, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
    {
        "filename": "12_edge_fedavg_weighted_loss_alpha01.yaml",
        "axis": "Axis 3: Aggregation & Imbalance",
        "description": "Balanced inverse-frequency class weights under Non-IID (K=5, alpha=0.1): contrasts local sensitivity vs global false-positive distortion.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "loss": {"loss_type": "focal_loss", "class_weight_strategy": "balanced", "focal_gamma": 2.0, "use_class_weights": True},
        "federated": {"algorithm": {"name": "fedavg"}, "num_clients": 5, "num_rounds": 12, "local_epochs": 2, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },

    # --- Axis 4: System Heterogeneity, Objective Inconsistency, Network Stragglers & OOM Watchdog ---
    {
        "filename": "13_edge_hetero_unbalanced_resnet.yaml",
        "axis": "Axis 4: System & Network Hetero",
        "description": "TabularResNet + FedAvg with extreme asymmetric client_profiles (E_k in {5,2,1}, cpu 2.0->0.35, 50->0.5 Mbps, 384m RAM): exposes Objective Inconsistency, Network Straggler bottleneck & OOM watchdog alerts.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {
            "algorithm": {"name": "fedavg"},
            "num_clients": 5,
            "num_rounds": 12,
            "local_epochs": 2,
            "partition_type": "dirichlet",
            "dirichlet_alpha": 0.1,
            "client_profiles": ASYMMETRIC_EDGE_PROFILES,
        },
    },
    {
        "filename": "14_edge_hetero_mitigated_cnn1d_fedprox.yaml",
        "axis": "Axis 4: System & Network Hetero",
        "description": "Lightweight Tabular1DCNN + FedProx (mu=0.01) under identical asymmetric client_profiles: cuts slow-link network wait while damping mismatched-E_k drift.",
        "data_key": "edge_iiotset",
        "model_key": "edge_cnn1d",
        "federated": {
            "algorithm": {"name": "fedprox", "mu": 0.01},
            "num_clients": 5,
            "num_rounds": 12,
            "local_epochs": 2,
            "partition_type": "dirichlet",
            "dirichlet_alpha": 0.1,
            "client_profiles": ASYMMETRIC_EDGE_PROFILES,
        },
    },

    # --- Axis 5: Partial Participation Variance & K=25 Shard Fragmentation ---
    {
        "filename": "15_edge_scale_k25_partial_alpha01.yaml",
        "axis": "Axis 5: Scaling & Partial Sampling",
        "description": "Partial client sampling (K=25, fraction_fit=0.24 -> 6 active/rnd, alpha=0.1): exposes round-to-round oscillation & minority-client omission.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {
            "algorithm": {"name": "fedprox", "mu": 0.001},
            "num_clients": 25,
            "num_rounds": 12,
            "local_epochs": 2,
            "partition_type": "dirichlet",
            "dirichlet_alpha": 0.1,
            "fraction_fit": 0.24,
            "min_fit_clients": 6,
            "min_available_clients": 25,
        },
    },
    {
        "filename": "16_edge_scale_k25_full_alpha01.yaml",
        "axis": "Axis 5: Scaling & Partial Sampling",
        "description": "Full participation at K=25 (fraction_fit=1.0, alpha=0.1): isolates shard fragmentation & Class-Gap multiplication from partial-sampling noise.",
        "data_key": "edge_iiotset",
        "model_key": "edge_resnet",
        "federated": {
            "algorithm": {"name": "fedprox", "mu": 0.001},
            "num_clients": 25,
            "num_rounds": 12,
            "local_epochs": 2,
            "partition_type": "dirichlet",
            "dirichlet_alpha": 0.1,
            "fraction_fit": 1.0,
            "min_fit_clients": 25,
            "min_available_clients": 25,
        },
    },

    # --- Axis 6: Cross-Dataset Generalization (TON_IoT & CICIoT2023) ---
    {
        "filename": "17_ton_iot_fedavg_alpha01.yaml",
        "axis": "Axis 6: Cross-Dataset",
        "description": "TON_IoT 60k (10 classes, mitm=0.49%) FedAvg under Non-IID alpha=0.1 with Tabular1DCNN.",
        "data_key": "ton_iot",
        "model_key": "ton_cnn1d",
        "federated": {"algorithm": {"name": "fedavg"}, "num_clients": 5, "num_rounds": 10, "local_epochs": 3, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
    {
        "filename": "18_ton_iot_fedprox_mu001_alpha01.yaml",
        "axis": "Axis 6: Cross-Dataset",
        "description": "TON_IoT 60k (10 classes, mitm=0.49%) FedProx mu=0.001 under Non-IID alpha=0.1 with Tabular1DCNN.",
        "data_key": "ton_iot",
        "model_key": "ton_cnn1d",
        "federated": {"algorithm": {"name": "fedprox", "mu": 0.001}, "num_clients": 5, "num_rounds": 10, "local_epochs": 3, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
    {
        "filename": "19_ciciot2023_fedavg_alpha01.yaml",
        "axis": "Axis 6: Cross-Dataset",
        "description": "CICIoT2023 100k stratified subset (8 classes, Web-based & Brute-force <1%) FedAvg alpha=0.1 with TabularIoTMLP.",
        "data_key": "ciciot2023",
        "model_key": "ciciot_mlp",
        "federated": {"algorithm": {"name": "fedavg"}, "num_clients": 5, "num_rounds": 10, "local_epochs": 3, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
    {
        "filename": "20_ciciot2023_fedprox_mu001_alpha01.yaml",
        "axis": "Axis 6: Cross-Dataset",
        "description": "CICIoT2023 100k stratified subset (8 classes, Web-based & Brute-force <1%) FedProx mu=0.001 alpha=0.1 with TabularIoTMLP.",
        "data_key": "ciciot2023",
        "model_key": "ciciot_mlp",
        "federated": {"algorithm": {"name": "fedprox", "mu": 0.001}, "num_clients": 5, "num_rounds": 10, "local_epochs": 3, "partition_type": "dirichlet", "dirichlet_alpha": 0.1},
    },
]


def build_yaml_payload(spec: Dict[str, Any]) -> Dict[str, Any]:
    """Builds a validated ExperimentConfig YAML dictionary from a concise spec."""
    exp_name = spec["filename"].replace(".yaml", "")
    # Guard against 'centralized' substring triggering centralized branch in federated configs
    if "centralized" not in spec and "centralized" in exp_name.lower():
        raise ValueError(f"Federated scenario name must not contain 'centralized': {exp_name}")

    payload: Dict[str, Any] = {
        "experiment_name": exp_name,
        "seed": 42,
        "device": "cpu",
        "data": copy.deepcopy(BASE_DATA_CFG[spec["data_key"]]),
        "model": copy.deepcopy(BASE_MODEL_CFG[spec["model_key"]]),
        "loss": copy.deepcopy(spec.get("loss", {
            "loss_type": "focal_loss",
            "class_weight_strategy": "none",
            "focal_gamma": 2.0,
            "use_class_weights": False,
        })),
        "optimizer": {
            "optimizer_type": "adamw",
            "learning_rate": 0.001,
            "weight_decay": 0.0001,
            "epochs": 2,
            "patience": 3,
            "max_grad_norm": 5.0,
        },
    }
    if "centralized" in spec:
        cent = copy.deepcopy(spec["centralized"])
        cent["scenario_name"] = exp_name
        payload["centralized"] = cent
        payload["optimizer"]["epochs"] = cent["epochs"]
        payload["optimizer"]["patience"] = cent["patience"]
    else:
        fed = {
            "fraction_fit": 1.0,
            "fraction_evaluate": 0.0,
            "client_val_ratio": 0.2,
            "client_test_ratio": 0.0,
        }
        fed.update(copy.deepcopy(spec["federated"]))
        k_val = int(fed["num_clients"])
        fed.setdefault("min_fit_clients", k_val)
        fed.setdefault("min_available_clients", k_val)
        payload["federated"] = fed
    return payload


def write_all_yaml_configs(configs_dir: str) -> List[str]:
    """Writes standalone YAML configs to `configs/fl_phenomena/` and validates each via ExperimentConfig."""
    os.makedirs(configs_dir, exist_ok=True)
    written_paths: List[str] = []
    for spec in SCENARIO_SPECS:
        payload = build_yaml_payload(spec)
        out_path = os.path.join(configs_dir, spec["filename"])
        header = (
            f"# {spec['axis']}\n"
            f"# {spec['description']}\n"
            f"# Reproduce: ./venv/bin/fl-ids-sim --config configs/fl_phenomena/{spec['filename']} "
            f"--output-root scenarios/fl_phenomena\n"
        )
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(header)
            yaml.safe_dump(payload, f, sort_keys=False, default_flow_style=False)
        # Strict validation using prototype parser
        ExperimentConfig.load(out_path)
        written_paths.append(out_path)
    return written_paths


def _extract_scenario_metrics(spec: Dict[str, Any], scenario_dir: str, wall_sec: float) -> Dict[str, Any]:
    """Reads rich server & Class-Gap telemetry directly from persisted scenario artifacts."""
    server_dir = os.path.join(scenario_dir, "server")
    with open(os.path.join(server_dir, "test_results.json"), "r", encoding="utf-8") as f:
        tr = json.load(f)
    with open(os.path.join(server_dir, "round_history.json"), "r", encoding="utf-8") as f:
        rh = json.load(f)

    gap_json_path = os.path.join(server_dir, "local_global_class_gap_report.json")
    gap_data: Dict[str, Any] = {}
    if os.path.exists(gap_json_path):
        with open(gap_json_path, "r", encoding="utf-8") as f:
            gap_data = json.load(f)

    val_losses = [float(x) for x in (rh.get("val_loss") or []) if x is not None]
    tail_losses = val_losses[-5:] if len(val_losses) >= 5 else val_losses
    loss_osc_std = float(np.std(tail_losses, ddof=1)) if len(tail_losses) > 1 else 0.0

    drift_list = [float(x) for x in (rh.get("drift_l2") or []) if x is not None]
    comm_list = [float(x) for x in (rh.get("comm_cost_mb") or []) if x is not None]
    sim_rnd = [float(x) for x in (rh.get("simulated_round_duration_sec") or []) if x is not None]
    sim_comp = [float(x) for x in (rh.get("simulated_compute_max_sec") or []) if x is not None]
    sim_comm = [float(x) for x in (rh.get("simulated_comm_overhead_sec") or []) if x is not None]
    sim_oom = [int(x) for x in (rh.get("simulated_oom_exceeded_count") or []) if x is not None]
    rss_list = [float(x) for x in (rh.get("max_client_peak_rss_mb") or []) if x is not None]
    fl_wall_sec = round(float(sum(rh.get("round_duration_sec") or [])), 2)

    alerts = gap_data.get("alerts") or []
    final_alerts = gap_data.get("final_round_alerts") or []
    top_alert = max(alerts, key=lambda a: a.get("recall_gap", 0.0)) if alerts else None
    top_final_alert = max(final_alerts, key=lambda a: a.get("recall_gap", 0.0)) if final_alerts else None

    return {
        "id": spec["filename"].replace(".yaml", ""),
        "axis": spec["axis"],
        "yaml": f"configs/fl_phenomena/{spec['filename']}",
        "scenario_dir": os.path.relpath(scenario_dir, REPO_ROOT),
        "description": spec["description"],
        "accuracy_pct": round(float(tr["accuracy"]) * 100.0, 2),
        "macro_f1_pct": round(float(tr["macro_f1"]) * 100.0, 2),
        "macro_recall_pct": round(float(tr.get("macro_recall", 0.0)) * 100.0, 2),
        "weighted_f1_pct": round(float(tr.get("weighted_f1", 0.0)) * 100.0, 2),
        "minority_recall_pct": {k: round(float(v) * 100.0, 2) for k, v in (tr.get("minority_recall") or {}).items()},
        "per_class_recall_pct": {k: round(float(v) * 100.0, 2) for k, v in (tr.get("per_class_recall") or {}).items()},
        "comm_cost_mb": round(comm_list[-1] if comm_list else 0.0, 2),
        "drift_l2_mean": round(float(np.mean(drift_list)) if drift_list else 0.0, 4),
        "drift_l2_final": round(drift_list[-1] if drift_list else 0.0, 4),
        "val_loss_osc_std5": round(loss_osc_std, 4),
        "val_macro_f1_curve": [round(float(x) * 100.0, 2) for x in (rh.get("val_macro_f1") or [])],
        "val_loss_curve": [round(float(x), 4) for x in val_losses],
        "drift_l2_curve": [round(float(x), 4) for x in drift_list],
        "sim_round_avg_sec": round(float(np.mean(sim_rnd)) if sim_rnd else 0.0, 3),
        "sim_comp_avg_sec": round(float(np.mean(sim_comp)) if sim_comp else 0.0, 3),
        "sim_net_avg_sec": round(float(np.mean(sim_comm)) if sim_comm else 0.0, 3),
        "sim_oom_alerts": int(sum(sim_oom)),
        "max_worker_rss_mb": round(max(rss_list) if rss_list else 0.0, 1),
        "class_gap_total_alerts": int((gap_data.get("summary") or {}).get("total_alerts", 0)),
        "class_gap_final_alerts": int((gap_data.get("summary") or {}).get("final_round_alerts_count", 0)),
        "class_gap_affected_classes": (gap_data.get("summary") or {}).get("affected_classes", []),
        "top_dilution_example": top_alert,
        "top_final_round_dilution": top_final_alert,
        "fl_wall_sec": fl_wall_sec,
        "wall_clock_sec": round(float(wall_sec) if wall_sec > 0 else fl_wall_sec, 2),
    }


def _plot_all_phenomena(records: Dict[str, Dict[str, Any]], multi_seed: Dict[str, Any], fig_dir: str) -> List[str]:
    """Generates 4 publication-grade diagnostic multi-panel figures."""
    os.makedirs(fig_dir, exist_ok=True)
    saved: List[str] = []

    # Figure 1: Drift, Convergence Curves & FedProx Mu Pareto Curve
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=160)
    curve_specs = [
        ("02_edge_fedavg_iid_baseline", "FedAvg (IID, E=2)", "#2b6cb0", "-"),
        ("03_edge_fedavg_noniid_alpha05", "FedAvg (α=0.5, E=2)", "#38a169", "--"),
        ("04_edge_fedavg_noniid_alpha01", "FedAvg (α=0.1, E=2)", "#dd6b20", "-."),
        ("05_edge_fedavg_alpha01_e5_drift", "FedAvg (α=0.1, E=5 Drift)", "#e53e3e", "-"),
        ("06_edge_fedprox_alpha01_e5_mu001", "FedProx (μ=0.001, α=0.1, E=5)", "#805ad5", "-"),
    ]
    for sid, label, col, ls in curve_specs:
        if sid in records:
            c = records[sid]["val_macro_f1_curve"]
            ax1.plot(range(len(c)), c, label=label, color=col, linestyle=ls, linewidth=2.0, marker="o", markersize=3.5)
    if "01_edge_centralized_upper_bound" in records:
        cent_f1 = records["01_edge_centralized_upper_bound"]["macro_f1_pct"]
        ax1.axhline(cent_f1, color="#1a202c", linestyle=":", linewidth=1.8, label=f"Centralized ({cent_f1:.1f}%)")
    ax1.set_title("Heterogeneity & High-E Drift Curves (Edge-IIoTset)", fontweight="bold")
    ax1.set_xlabel("Communication Round (0 = Init)")
    ax1.set_ylabel("Central Val Macro-F1 (%)")
    ax1.grid(True, linestyle="--", alpha=0.4)
    ax1.legend(fontsize=7.8, loc="lower right")

    mu_ids = [
        ("05_edge_fedavg_alpha01_e5_drift", "0 (FedAvg)"),
        ("06_edge_fedprox_alpha01_e5_mu001", "0.001"),
        ("07_edge_fedprox_alpha01_e5_mu01", "0.01"),
        ("08_edge_fedprox_alpha01_e5_mu50_overreg", "0.5 (Over-reg)"),
    ]
    mu_labels = [lbl for sid, lbl in mu_ids if sid in records]
    f1_vals = [records[sid]["macro_f1_pct"] for sid, _ in mu_ids if sid in records]
    drift_vals = [records[sid]["drift_l2_mean"] for sid, _ in mu_ids if sid in records]
    x_pos = np.arange(len(mu_labels))
    bars = ax2.bar(x_pos, f1_vals, width=0.45, color="#3182ce", alpha=0.85, label="Holdout Macro-F1 (%)")
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(mu_labels, fontsize=9)
    ax2.set_ylabel("Holdout Macro-F1 (%)", color="#2b6cb0")
    ax2.set_ylim(0, max(f1_vals + [10]) * 1.25)
    ax2.set_title("FedProx μ: Stability–Plasticity Trade-off (α=0.1, E=5)", fontweight="bold")
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    for b, val in zip(bars, f1_vals):
        ax2.text(b.get_x() + b.get_width() / 2.0, val + 1.2, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax2_twin = ax2.twinx()
    ax2_twin.plot(x_pos, drift_vals, color="#e53e3e", marker="D", linewidth=2.2, label="Mean L2 Drift")
    ax2_twin.set_ylabel("Mean Client L2 Drift", color="#e53e3e")
    ax2.legend(loc="upper left", fontsize=8)
    ax2_twin.legend(loc="upper right", fontsize=8)
    plt.tight_layout()
    p1 = os.path.join(fig_dir, "phenomenon_1_drift_and_fedprox_pareto.png")
    plt.savefig(p1, bbox_inches="tight")
    plt.close(fig)
    saved.append(p1)

    # Figure 2: Benign Non-IID Over-Trimming (FedAvg vs FedMedian vs FedTrimmedMean vs Weighted) & Class Gap
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=160)
    agg_specs = [
        ("09_edge_fedavg_k7_alpha01_ref", "FedAvg (K=7)"),
        ("10_edge_fedmedian_k7_noniid_outlier_drop", "FedMedian (K=7)"),
        ("11_edge_fedtrimmed_k7_noniid", "FedTrimmedAvg (K=7)"),
        ("04_edge_fedavg_noniid_alpha01", "FedAvg (K=5)"),
        ("12_edge_fedavg_weighted_loss_alpha01", "Weighted-FedAvg (K=5)"),
    ]
    a_labels = [lbl for sid, lbl in agg_specs if sid in records]
    a_f1 = [records[sid]["macro_f1_pct"] for sid, _ in agg_specs if sid in records]
    a_mitm = [records[sid]["minority_recall_pct"].get("MITM", 0.0) for sid, _ in agg_specs if sid in records]
    a_fing = [records[sid]["minority_recall_pct"].get("Fingerprinting", 0.0) for sid, _ in agg_specs if sid in records]
    xa = np.arange(len(a_labels))
    w = 0.25
    ax1.bar(xa - w, a_f1, width=w, label="Macro-F1 (%)", color="#2b6cb0")
    ax1.bar(xa, a_mitm, width=w, label="MITM Recall (%)", color="#dd6b20")
    ax1.bar(xa + w, a_fing, width=w, label="Fingerprinting Recall (%)", color="#e53e3e")
    ax1.set_xticks(xa)
    ax1.set_xticklabels(a_labels, rotation=16, ha="right", fontsize=8.5)
    ax1.set_ylabel("Percentage (%)")
    ax1.set_ylim(0, 122)
    ax1.set_title("Aggregator Pathology & Class-Weight Effect (α=0.1)", fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.legend(fontsize=8, ncol=3, loc="upper center")

    cg_ids = [
        ("02_edge_fedavg_iid_baseline", "FedAvg IID (K=5)"),
        ("04_edge_fedavg_noniid_alpha01", "FedAvg α=0.1 (K=5)"),
        ("05_edge_fedavg_alpha01_e5_drift", "FedAvg E=5 (K=5)"),
        ("10_edge_fedmedian_k7_noniid_outlier_drop", "FedMedian (K=7)"),
        ("15_edge_scale_k25_partial_alpha01", "Partial K=25"),
        ("16_edge_scale_k25_full_alpha01", "Full K=25"),
    ]
    c_labels = [lbl for sid, lbl in cg_ids if sid in records]
    c_alerts = [records[sid]["class_gap_total_alerts"] for sid, _ in cg_ids if sid in records]
    xc = np.arange(len(c_labels))
    cb = ax2.bar(xc, c_alerts, width=0.52, color="#805ad5")
    ax2.set_xticks(xc)
    ax2.set_xticklabels(c_labels, rotation=18, ha="right", fontsize=8.5)
    ax2.set_ylabel("Total Local–Global Class Gap Alerts")
    ax2.set_title("Minority-Client Dilution Alerts Across Regimes", fontweight="bold")
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    for b, val in zip(cb, c_alerts):
        ax2.text(b.get_x() + b.get_width() / 2.0, val + max(c_alerts + [1]) * 0.02, f"{val}", ha="center", va="bottom", fontsize=8.5)
    plt.tight_layout()
    p2 = os.path.join(fig_dir, "phenomenon_2_minority_dilution_and_robust_agg.png")
    plt.savefig(p2, bbox_inches="tight")
    plt.close(fig)
    saved.append(p2)

    # Figure 3: Asymmetric Hardware/Network Straggler vs Partial Participation (K=25)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=160)
    het_ids = [
        ("13_edge_hetero_unbalanced_resnet", "ResNet + FedAvg\n(Asymmetric E_k)"),
        ("14_edge_hetero_mitigated_cnn1d_fedprox", "1D-CNN + FedProx\n(Asymmetric E_k)"),
    ]
    h_lbls = [lbl for sid, lbl in het_ids if sid in records]
    h_comp = [records[sid]["sim_comp_avg_sec"] for sid, _ in het_ids if sid in records]
    h_net = [records[sid]["sim_net_avg_sec"] for sid, _ in het_ids if sid in records]
    h_f1 = [records[sid]["macro_f1_pct"] for sid, _ in het_ids if sid in records]
    xh = np.arange(len(h_lbls))
    ax1.bar(xh, h_comp, width=0.42, label="Compute Bottleneck (s/rnd)", color="#2b6cb0")
    ax1.bar(xh, h_net, bottom=h_comp, width=0.42, label="Slow-Link Net Wait (s/rnd)", color="#dd6b20")
    for idx, (c_val, n_val, f1_v) in enumerate(zip(h_comp, h_net, h_f1)):
        ax1.text(idx, c_val + n_val + 0.15, f"Total {c_val+n_val:.2f}s/rnd\nMacro-F1: {f1_v:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax1.set_xticks(xh)
    ax1.set_xticklabels(h_lbls, fontsize=9)
    ax1.set_ylabel("Simulated Round Bottleneck Time (s)")
    ax1.set_ylim(0, max([c + n for c, n in zip(h_comp, h_net)] + [1.0]) * 1.32)
    ax1.set_title("Hardware/Network Bottleneck: Payload Compression", fontweight="bold")
    ax1.legend(fontsize=8)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)

    part_specs = [
        ("15_edge_scale_k25_partial_alpha01", "K=25 Partial (frac=0.24, 6/25)", "#d69e2e", "--"),
        ("16_edge_scale_k25_full_alpha01", "K=25 Full (frac=1.0, 25/25)", "#2f855a", "-"),
    ]
    for sid, lbl, col, ls in part_specs:
        if sid in records:
            c = records[sid]["val_macro_f1_curve"]
            ax2.plot(range(len(c)), c, label=lbl, color=col, linestyle=ls, linewidth=2.1, marker="s", markersize=3.8)
    ax2.set_title("Partial vs Full Participation Dynamics (K=25, α=0.1)", fontweight="bold")
    ax2.set_xlabel("Communication Round")
    ax2.set_ylabel("Central Val Macro-F1 (%)")
    ax2.grid(True, linestyle="--", alpha=0.4)
    if ax2.get_legend_handles_labels()[0]:
        ax2.legend(fontsize=8.5)
    plt.tight_layout()
    p3 = os.path.join(fig_dir, "phenomenon_3_hetero_straggler_and_partial_k25.png")
    plt.savefig(p3, bbox_inches="tight")
    plt.close(fig)
    saved.append(p3)

    # Figure 4: Cross-Dataset Validation (Edge-IIoTset, TON_IoT, CICIoT2023) & Multi-Seed Error Bars
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=160)
    ds_pairs = [
        ("Edge-IIoTset\n(ResNet, 15 cls)", "04_edge_fedavg_noniid_alpha01", "06_edge_fedprox_alpha01_e5_mu001"),
        ("TON_IoT\n(1D-CNN, 10 cls)", "17_ton_iot_fedavg_alpha01", "18_ton_iot_fedprox_mu001_alpha01"),
        ("CICIoT2023\n(MLP, 8 cls)", "19_ciciot2023_fedavg_alpha01", "20_ciciot2023_fedprox_mu001_alpha01"),
    ]
    ds_labels = [lbl for lbl, fa, fp in ds_pairs if fa in records and fp in records]
    fa_scores = [records[fa]["macro_f1_pct"] for _, fa, fp in ds_pairs if fa in records and fp in records]
    fp_scores = [records[fp]["macro_f1_pct"] for _, fa, fp in ds_pairs if fa in records and fp in records]
    xd = np.arange(len(ds_labels))
    ax1.bar(xd - 0.18, fa_scores, width=0.34, label="FedAvg (α=0.1)", color="#dd6b20")
    ax1.bar(xd + 0.18, fp_scores, width=0.34, label="FedProx (μ=0.001, α=0.1)", color="#2b6cb0")
    for idx, (v1, v2) in enumerate(zip(fa_scores, fp_scores)):
        ax1.text(idx - 0.18, v1 + 0.8, f"{v1:.1f}%", ha="center", va="bottom", fontsize=8)
        ax1.text(idx + 0.18, v2 + 0.8, f"{v2:.1f}%", ha="center", va="bottom", fontsize=8)
    ax1.set_xticks(xd)
    ax1.set_xticklabels(ds_labels, fontsize=9)
    ax1.set_ylabel("Holdout Macro-F1 (%)")
    ax1.set_ylim(0, max(fa_scores + fp_scores + [10]) * 1.2)
    ax1.set_title("Cross-Dataset Generalization under Severe Non-IID", fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.legend(fontsize=8.5)

    ms_keys = [
        ("05_edge_fedavg_alpha01_e5_drift", "FedAvg (α=0.1, E=5)"),
        ("06_edge_fedprox_alpha01_e5_mu001", "FedProx μ=0.001 (α=0.1, E=5)"),
    ]
    ms_labels = [lbl for k, lbl in ms_keys if k in multi_seed]
    ms_acc_m = [multi_seed[k]["metrics"]["accuracy"]["mean"] * 100.0 for k, _ in ms_keys if k in multi_seed]
    ms_acc_s = [multi_seed[k]["metrics"]["accuracy"]["std"] * 100.0 for k, _ in ms_keys if k in multi_seed]
    ms_f1_m = [multi_seed[k]["metrics"]["macro_f1"]["mean"] * 100.0 for k, _ in ms_keys if k in multi_seed]
    ms_f1_s = [multi_seed[k]["metrics"]["macro_f1"]["std"] * 100.0 for k, _ in ms_keys if k in multi_seed]
    xm = np.arange(len(ms_labels))
    ax2.bar(xm - 0.18, ms_acc_m, yerr=ms_acc_s, capsize=5, width=0.34, label="Accuracy (Mean±Std)", color="#319795")
    ax2.bar(xm + 0.18, ms_f1_m, yerr=ms_f1_s, capsize=5, width=0.34, label="Macro-F1 (Mean±Std)", color="#805ad5")
    for idx, (am, asd, fm, fsd) in enumerate(zip(ms_acc_m, ms_acc_s, ms_f1_m, ms_f1_s)):
        ax2.text(idx - 0.18, am + asd + 1.0, f"{am:.2f}±{asd:.2f}", ha="center", va="bottom", fontsize=7.8)
        ax2.text(idx + 0.18, fm + fsd + 1.0, f"{fm:.2f}±{fsd:.2f}", ha="center", va="bottom", fontsize=7.8)
    ax2.set_xticks(xm)
    ax2.set_xticklabels(ms_labels, fontsize=9)
    ax2.set_ylabel("Holdout Score (%)")
    ax2.set_ylim(0, max(ms_acc_m + ms_f1_m + [10]) * 1.34)
    ax2.set_title("Multi-Seed Reproducibility (Seeds 42, 123, 456)", fontweight="bold")
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.legend(fontsize=8, loc="upper right")
    plt.tight_layout()
    p4 = os.path.join(fig_dir, "phenomenon_4_cross_dataset_and_multiseed.png")
    plt.savefig(p4, bbox_inches="tight")
    plt.close(fig)
    saved.append(p4)

    return saved


def _write_markdown_report(
    records: Dict[str, Dict[str, Any]],
    multi_seed: Dict[str, Any],
    report_path: str,
    fig_paths: List[str],
) -> None:
    """Writes a publication-grade analytical Markdown report covering all FL phenomena observed."""
    lines: List[str] = [
        "# 🔬 FL-IoT-IDS Prototype: Báo cáo Thực nghiệm Chẩn đoán Các Vấn đề Cốt lõi của Federated Learning\n",
        "- **Động cơ mô phỏng:** `Flower Simulation (Ray VCE)` + `FedScale Hardware/Network Emulator` (`experiment_runner.py`)\n"
        "- **Tái lập mọi kịch bản:** Toàn bộ cấu hình đóng gói tại `configs/fl_phenomena/*.yaml`; "
        "lệnh tái lập bất kỳ kịch bản nào: `./venv/bin/fl-ids-sim --config <yaml> --output-root scenarios/fl_phenomena`\n",
        "## 1. Bảng Tổng hợp Toàn bộ 20 Kịch bản Chẩn đoán\n",
        "| ID | Axis | Acc (%) | Macro-F1 (%) | Minority Recall (%) | Mean L2 Drift | Loss Osc Std5 | Comm (MB) | Sim Rnd (s) | Class-Gap Alerts | FL Wall (s) |",
        "| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for spec in SCENARIO_SPECS:
        sid = spec["filename"].replace(".yaml", "")
        if sid not in records:
            continue
        r = records[sid]
        min_str = ", ".join(f"{k}:{v:.1f}%" for k, v in r["minority_recall_pct"].items()) or "—"
        lines.append(
            f"| `{sid}` | {r['axis']} | {r['accuracy_pct']:.2f} | **{r['macro_f1_pct']:.2f}** | "
            f"{min_str} | {r['drift_l2_mean']:.4f} | {r['val_loss_osc_std5']:.4f} | "
            f"{r['comm_cost_mb']:.2f} | {r['sim_round_avg_sec']:.3f} | {r['class_gap_total_alerts']} | {r['fl_wall_sec']:.1f} |"
        )

    lines.extend([
        "\n## 2. Phân tích Chuyên sâu Từng Vấn đề Của Federated Learning\n",
        "### Vấn đề 1 & 2: Dị biệt Dữ liệu (Non-IID), Trôi dạt Trọng số (Client Drift) và Bẫy Over-Regularization (`FedProx` $\\mu$)",
        "- **Trần Centralized vs IID vs Non-IID ($\\alpha \\in \\{0.5, 0.1\\}$):** Cho thấy khoảng cách mất mát do phân mảnh dữ liệu và chi phí giao tiếp.",
        "- **Hiện tượng Drift khi $E=5$ & Đánh đổi Pareto $\\mu \\in \\{0, 0.001, 0.01, 0.5\\}$:** Khi tăng local epochs lên $E=5$ ở $\\alpha=0.1$, mỗi client tiến xa khỏi global optimum làm tăng mạnh `drift_l2`; `FedProx` ($\\mu=0.001/0.01$) kéo ổn định quỹ đạo, còn $\\mu=0.5$ khóa chặt tham số khiến học tập đóng băng (`drift_l2 -> ~0`).",
        "![Phenomenon 1](figures/phenomenon_1_drift_and_fedprox_pareto.png)\n",
        "### Vấn đề 3: Pha loãng Lớp Thiểu số (`Local-Global Class Gap`) & Hệ quả Ngược của `FedMedian` / `FedTrimmedAvg` / Class Weighting",
        "- Dưới phân phối Non-IID nặng ($\\alpha=0.1$), chỉ 1--2 client nắm đa số mẫu tấn công hiếm (`MITM`, `Fingerprinting`, `mitm`, `Web-based`), đạt recall cục bộ cao nhưng bị pha loãng khi gộp toàn cục.",
        "- Khi thay `FedAvg` bằng các chiến lược kháng ngoại lai theo tọa độ (`FedMedian`, `FedTrimmedAvg` trên $K=7$ không có nút độc hại), chính tín hiệu cập nhật từ client chứa lớp thiểu số bị coi là ngoại lai và bị cắt bỏ!",
        "\n#### Ví dụ định lượng Pha loãng Client (Worst Local–Global Class Gap Alerts):",
        "| Scenario | Round | Dilution Case (`local_global_class_gap_report.json`) |",
        "| :--- | :---: | :--- |",
    ])
    for sid in ("04_edge_fedavg_noniid_alpha01", "05_edge_fedavg_alpha01_e5_drift", "10_edge_fedmedian_k7_noniid_outlier_drop", "15_edge_scale_k25_partial_alpha01", "16_edge_scale_k25_full_alpha01", "17_ton_iot_fedavg_alpha01", "19_ciciot2023_fedavg_alpha01"):
        if sid in records:
            ex = records[sid].get("top_final_round_dilution") or records[sid].get("top_dilution_example")
            if ex:
                lines.append(f"| `{sid}` | Round {ex['round']} | {ex['reason']} |")

    lines.extend([
        "\n![Phenomenon 2](figures/phenomenon_2_minority_dilution_and_robust_agg.png)\n",
        "### Vấn đề 4 & 5: Bất đồng nhất Phần cứng (`E_k`, `cpu_limit`, `memory_limit`), Nghẽn Mạng & Tham gia Bán phần ($K=25$)",
        "| Scenario | Model | Acc (%) | Macro-F1 (%) | Comp Max (s/rnd) | Net Wait (s/rnd) | Total Sim (s/rnd) | Soft OOM Alerts | Class-Gap Alerts |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ])
    model_map = {
        "13_edge_hetero_unbalanced_resnet": "tabular_resnet (FedAvg)",
        "14_edge_hetero_mitigated_cnn1d_fedprox": "tabular_cnn1d (FedProx)",
        "15_edge_scale_k25_partial_alpha01": "tabular_resnet (K=25, frac=0.24)",
        "16_edge_scale_k25_full_alpha01": "tabular_resnet (K=25, frac=1.0)",
    }
    for sid, mlabel in model_map.items():
        if sid in records:
            r = records[sid]
            lines.append(
                f"| `{sid}` | `{mlabel}` | "
                f"{r['accuracy_pct']:.2f} | {r['macro_f1_pct']:.2f} | {r['sim_comp_avg_sec']:.3f} | "
                f"{r['sim_net_avg_sec']:.3f} | {r['sim_round_avg_sec']:.3f} | {r['sim_oom_alerts']} | {r['class_gap_total_alerts']} |"
            )

    lines.extend([
        "\n![Phenomenon 3](figures/phenomenon_3_hetero_straggler_and_partial_k25.png)\n",
        "### Vấn đề 6: Tổng quát Đa Bộ Dữ liệu (`Edge-IIoTset`, `TON_IoT`, `CICIoT2023`) & Độ ổn định Đa Hạt giống (`Seeds 42, 123, 456`)",
        "| Multi-Seed Scenario (Seeds 42, 123, 456) | Accuracy Mean ± Std | Macro-F1 Mean ± Std | Comm (MB) | Mean L2 Drift |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ])
    for sid, ms in multi_seed.items():
        m = ms["metrics"]
        lines.append(
            f"| `{sid}` | {m['accuracy']['mean']*100:.2f}% ± {m['accuracy']['std']*100:.2f}% | "
            f"**{m['macro_f1']['mean']*100:.2f}% ± {m['macro_f1']['std']*100:.2f}%** | "
            f"{m['comm_cost_mb']['mean']:.2f} | {m['drift_l2']['mean']:.4f} |"
        )
    lines.append("\n![Phenomenon 4](figures/phenomenon_4_cross_dataset_and_multiseed.png)\n")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run reproducible FL phenomena diagnostic campaign.")
    parser.add_argument("--configs-only", action="store_true", help="Only generate/validate YAMLs under configs/fl_phenomena/ without running simulations.")
    parser.add_argument("--configs-dir", type=str, default=os.path.join(REPO_ROOT, "configs", "fl_phenomena"))
    parser.add_argument("--scenarios-root", type=str, default=os.path.join(REPO_ROOT, "scenarios", "fl_phenomena"))
    parser.add_argument("--reports-dir", type=str, default=os.path.join(REPO_ROOT, "reports", "fl_phenomena_suite"))
    parser.add_argument("--ray-num-cpus", type=int, default=2)
    parser.add_argument("--skip-existing", action="store_true", help="Skip scenario if server/test_results.json already exists (useful to resume).")
    parser.add_argument("--only", type=str, default=None, help="Comma-separated filename prefixes (e.g. '01,05,13') to run a subset.")
    args = parser.parse_args()

    yaml_paths = write_all_yaml_configs(args.configs_dir)
    print(f"Generated and validated {len(yaml_paths)} YAML configs in {args.configs_dir}")
    if args.configs_only:
        return 0

    only_prefixes = [p.strip() for p in args.only.split(",") if p.strip()] if args.only else None
    os.makedirs(args.scenarios_root, exist_ok=True)
    os.makedirs(args.reports_dir, exist_ok=True)
    fig_dir = os.path.join(args.reports_dir, "figures")

    records: Dict[str, Dict[str, Any]] = {}
    multi_seed_summaries: Dict[str, Any] = {}

    for spec in SCENARIO_SPECS:
        sid = spec["filename"].replace(".yaml", "")
        if only_prefixes and not any(spec["filename"].startswith(p) for p in only_prefixes):
            continue

        yaml_path = os.path.join(args.configs_dir, spec["filename"])
        seeds = spec.get("seeds")
        seed0_dir = os.path.join(args.scenarios_root, f"{sid}_seed{seeds[0]}" if seeds and len(seeds) > 1 else sid)
        existing_test = os.path.join(seed0_dir, "server", "test_results.json")

        if args.skip_existing and os.path.exists(existing_test):
            print(f"[SKIP EXISTING] {sid}")
            records[sid] = _extract_scenario_metrics(spec, seed0_dir, wall_sec=0.0)
            ms_json = os.path.join(args.scenarios_root, f"{sid}_multi_seed_summary.json")
            if os.path.exists(ms_json):
                with open(ms_json, "r", encoding="utf-8") as f:
                    multi_seed_summaries[sid] = json.load(f)
            continue

        print(f"\n{'='*76}\n>>> RUNNING SCENARIO: {spec['filename']} ({spec['axis']})\n    {spec['description']}\n{'='*76}")
        t0 = time.perf_counter()
        out = run_experiment_suite(
            config_path=yaml_path,
            output_root=args.scenarios_root,
            execution_mode="simulation",
            seeds=seeds,
            ray_num_cpus=args.ray_num_cpus,
            emulate_network=True,
            quiet=True,
        )
        wall = time.perf_counter() - t0
        primary_dir = out["runs"][0]["scenario_dir"]
        rec = _extract_scenario_metrics(spec, primary_dir, wall_sec=wall)
        records[sid] = rec
        if "multi_seed" in out:
            multi_seed_summaries[sid] = out["multi_seed"]["summary"]

        print(
            f"[DONE] {sid}: Acc={rec['accuracy_pct']:.2f}% | Macro-F1={rec['macro_f1_pct']:.2f}% | "
            f"Drift={rec['drift_l2_mean']:.4f} | SimRnd={rec['sim_round_avg_sec']:.3f}s | "
            f"OOM={rec['sim_oom_alerts']} | Gap={rec['class_gap_total_alerts']} | Wall={wall:.1f}s"
        )

    master_json_path = os.path.join(args.reports_dir, "master_phenomena_summary.json")
    master_md_path = os.path.join(args.reports_dir, "master_phenomena_summary.md")
    with open(master_json_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "configs_dir": os.path.relpath(args.configs_dir, REPO_ROOT),
                "scenarios_root": os.path.relpath(args.scenarios_root, REPO_ROOT),
                "records": records,
                "multi_seed": multi_seed_summaries,
            },
            f,
            indent=2,
        )

    figs = _plot_all_phenomena(records, multi_seed_summaries, fig_dir)
    _write_markdown_report(records, multi_seed_summaries, master_md_path, figs)
    print(f"\nSaved Master JSON: {master_json_path}")
    print(f"Saved Master MD:   {master_md_path}")
    for fp in figs:
        print(f"Saved Figure:      {fp}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
