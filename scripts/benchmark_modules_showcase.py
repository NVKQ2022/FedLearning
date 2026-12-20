#!/usr/bin/env python3
"""
Lightweight Cross-Module Experiment Showcase on Edge-IIoTset & TON_IoT.

Exercises all pluggable research modules (`Non-IID`, `Heterogeneity`, `Communication`,
`Systems`, `Security`, `Privacy`) end-to-end via Flower Ray VCE simulation:
- Communication: FP16Compressor & LayerAdaptiveQuantizer
- Systems:       DeadlineDropPolicy under asymmetric client_profiles (+ straggler/dropped telemetry)
- Security:      SignFlipAttack under FedAvg vs Byzantine-robust FedMedian
- Privacy:       GaussianDP vs AdaptiveGaussianClippingDP

Outputs:
- reports/modules_showcase/modules_showcase_results.json
- reports/modules_showcase/modules_showcase_results.md
- reports/modules_showcase/modules_showcase_overview.png
"""

import copy
import json
import os
import sys
import tempfile
import time
from typing import Any, Dict, List, Optional

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from src.base import (
    AdaptiveGaussianClippingDP,
    DeadlineDropPolicy,
    FLModules,
    FP16Compressor,
    GaussianDP,
    LayerAdaptiveQuantizer,
    SignFlipAttack,
)
from src.federated.experiment_runner import run_single_experiment
from src.utils.config import ExperimentConfig


ASYMMETRIC_EDGE_PROFILES: Dict[Any, Dict[str, Any]] = {
    0: {"name": "fast_gateway", "num_threads": 4, "batch_size": 128, "local_epochs": 3, "cpu_limit": 2.0, "bandwidth_mbps": 50.0, "latency_ms": 5.0},
    1: {"name": "fast_edge", "num_threads": 4, "batch_size": 128, "local_epochs": 3, "cpu_limit": 2.0, "bandwidth_mbps": 50.0, "latency_ms": 5.0},
    2: {"name": "medium_rpi4", "num_threads": 2, "batch_size": 64, "local_epochs": 2, "cpu_limit": 1.0, "bandwidth_mbps": 10.0, "latency_ms": 20.0},
    3: {"name": "slow_sensor_lte", "num_threads": 1, "batch_size": 16, "local_epochs": 2, "cpu_limit": 0.25, "bandwidth_mbps": 0.4, "latency_ms": 80.0, "packet_loss_pct": 2.0},
    4: {"name": "slow_iiot_node", "num_threads": 1, "batch_size": 16, "local_epochs": 2, "cpu_limit": 0.25, "bandwidth_mbps": 0.4, "latency_ms": 80.0, "packet_loss_pct": 2.0},
}


def _make_base_cfg(dataset: str, rounds: int = 8) -> ExperimentConfig:
    if dataset == "edge_iiotset":
        return ExperimentConfig.from_dict({
            "experiment_name": "edge_base",
            "seed": 42,
            "device": "cpu",
            "data": {
                "dataset_name": "edge_iiotset",
                "target_col": "Attack_type",
                "target_csv_path": "datasets/Edge-IIoTset/ML-EdgeIIoT-dataset.csv",
                "sample_size": 60000,
                "test_size": 0.3,
                "val_size": 0.1,
                "scaler_type": "robust",
                "batch_size": 64,
            },
            "model": {
                "model_type": "tabular_resnet",
                "input_dim": 56,
                "hidden_dims": [128, 128],
                "num_classes": 15,
                "dropout_rate": 0.2,
            },
            "loss": {"loss_type": "focal_loss", "use_class_weights": False, "focal_gamma": 2.0},
            "optimizer": {"optimizer_type": "adamw", "learning_rate": 0.001, "weight_decay": 0.0001, "max_grad_norm": 5.0},
            "federated": {
                "algorithm": {"name": "fedavg"},
                "num_clients": 5,
                "num_rounds": rounds,
                "local_epochs": 2,
                "partition_type": "dirichlet",
                "dirichlet_alpha": 0.1,
                "fraction_fit": 1.0,
                "min_fit_clients": 5,
                "min_available_clients": 5,
                "client_val_ratio": 0.2,
            },
        })
    return ExperimentConfig.from_dict({
        "experiment_name": "ton_base",
        "seed": 42,
        "device": "cpu",
        "data": {
            "dataset_name": "ton_iot",
            "target_col": "type",
            "target_csv_path": "datasets/TON_IoT/train_test_network.csv",
            "sample_size": 60000,
            "test_size": 0.3,
            "val_size": 0.1,
            "scaler_type": "robust",
            "batch_size": 64,
        },
        "model": {
            "model_type": "tabular_cnn1d",
            "input_dim": 97,
            "hidden_dims": [64, 64],
            "num_classes": 10,
            "dropout_rate": 0.2,
        },
        "loss": {"loss_type": "focal_loss", "use_class_weights": False, "focal_gamma": 2.0},
        "optimizer": {"optimizer_type": "adamw", "learning_rate": 0.001, "weight_decay": 0.0001, "max_grad_norm": 5.0},
        "federated": {
            "algorithm": {"name": "fedavg"},
            "num_clients": 5,
            "num_rounds": rounds,
            "local_epochs": 2,
            "partition_type": "dirichlet",
            "dirichlet_alpha": 0.1,
            "fraction_fit": 1.0,
            "min_fit_clients": 5,
            "min_available_clients": 5,
            "client_val_ratio": 0.2,
        },
    })


def _run_case(
    case_id: str,
    module_group: str,
    dataset: str,
    strategy: str,
    modules: Optional[FLModules],
    client_profiles: Optional[Dict[Any, Dict[str, Any]]],
    output_root: str,
    rounds: int = 8,
) -> Dict[str, Any]:
    cfg = _make_base_cfg(dataset=dataset, rounds=rounds)
    cfg.experiment_name = case_id
    cfg.federated.scenario_name = case_id
    cfg.federated.federated_strategy = strategy
    if client_profiles is not None:
        cfg.federated.client_profiles = client_profiles

    t0 = time.perf_counter()
    res = run_single_experiment(
        config=cfg,
        output_root=output_root,
        execution_mode="simulation",
        ray_num_cpus=2,
        emulate_network=True,
        quiet=True,
        modules=modules,
    )
    wall = time.perf_counter() - t0

    rh_path = os.path.join(res["scenario_dir"], "server", "round_history.json")
    with open(rh_path, "r", encoding="utf-8") as f:
        rh = json.load(f)

    eff_up = (rh.get("effective_upload_mb") or [0.0])[-1]
    strag_ratios = rh.get("straggler_p95_to_avg_ratio") or [0.0]
    drop_ratios = rh.get("dropped_ratio") or [0.0]
    sim_rnd = rh.get("simulated_round_duration_sec") or [0.0]

    return {
        "case_id": case_id,
        "module_group": module_group,
        "dataset": dataset,
        "strategy": strategy,
        "accuracy_pct": round(float(res["accuracy"]) * 100.0, 2),
        "macro_f1_pct": round(float(res["macro_f1"]) * 100.0, 2),
        "effective_upload_mb": round(float(eff_up), 3),
        "fp32_comm_mb": round(float(res["comm_cost_mb"]), 3),
        "drift_l2": round(float(res["drift_l2"]), 4),
        "sim_round_avg_sec": round(float(np.mean(sim_rnd)), 3),
        "straggler_p95_avg_ratio": round(float(np.mean(strag_ratios)), 3),
        "dropped_ratio_avg": round(float(np.mean(drop_ratios)), 3),
        "class_gap_alerts": int(res["class_gap_alerts"]),
        "wall_sec": round(float(wall), 2),
    }


def _plot_showcase(rows: List[Dict[str, Any]], out_path: str) -> None:
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    edge_rows = [r for r in rows if r["dataset"] == "edge_iiotset"]
    ton_rows = [r for r in rows if r["dataset"] == "ton_iot"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.6), dpi=150)

    labels1 = [r["case_id"].replace("edge_", "") for r in edge_rows]
    f1_1 = [r["macro_f1_pct"] for r in edge_rows]
    colors1 = ["#4a5568" if "baseline" in r["case_id"] else "#2b6cb0" if "comm" in r["case_id"] else "#805ad5" if "sys" in r["case_id"] else "#e53e3e" if "fedavg" in r["case_id"] and "sec" in r["case_id"] else "#2f855a" if "sec" in r["case_id"] else "#dd6b20" for r in edge_rows]
    x1 = np.arange(len(labels1))
    b1 = ax1.bar(x1, f1_1, width=0.58, color=colors1)
    ax1.set_xticks(x1)
    ax1.set_xticklabels(labels1, rotation=24, ha="right", fontsize=8.2)
    ax1.set_ylabel("Holdout Macro-F1 (%)")
    ax1.set_ylim(0, max(f1_1 + [10]) * 1.22)
    ax1.set_title("Edge-IIoTset (60k, ResNet, α=0.1, T=8): Module Impact", fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    for bar, val in zip(b1, f1_1):
        ax1.text(bar.get_x() + bar.get_width() / 2.0, val + 1.0, f"{val:.1f}%", ha="center", va="bottom", fontsize=8)

    labels2 = [r["case_id"].replace("ton_", "") for r in ton_rows]
    f1_2 = [r["macro_f1_pct"] for r in ton_rows]
    acc_2 = [r["accuracy_pct"] for r in ton_rows]
    x2 = np.arange(len(labels2))
    ax2.bar(x2 - 0.18, acc_2, width=0.34, label="Accuracy (%)", color="#319795")
    ax2.bar(x2 + 0.18, f1_2, width=0.34, label="Macro-F1 (%)", color="#2b6cb0")
    for idx, (a, f) in enumerate(zip(acc_2, f1_2)):
        ax2.text(idx - 0.18, a + 1.0, f"{a:.1f}%", ha="center", va="bottom", fontsize=8)
        ax2.text(idx + 0.18, f + 1.0, f"{f:.1f}%", ha="center", va="bottom", fontsize=8)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(labels2, rotation=15, ha="right", fontsize=8.5)
    ax2.set_ylabel("Holdout Score (%)")
    ax2.set_ylim(0, max(acc_2 + f1_2 + [10]) * 1.24)
    ax2.set_title("TON_IoT (60k, 1D-CNN, α=0.1, T=8): Cross-Dataset Check", fontweight="bold")
    ax2.legend(fontsize=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()
    plt.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    clean_net = {"default": {"cpu_limit": 1.0, "bandwidth_mbps": 10.0, "latency_ms": 10.0}}
    specs = [
        # Edge-IIoTset (60k, TabularResNet, alpha=0.1, T=8)
        ("edge_baseline_noop", "Baseline (NoOp)", "edge_iiotset", "fedavg", FLModules(), clean_net),
        ("edge_comm_fp16", "Communication (FP16Compressor)", "edge_iiotset", "fedavg", FLModules(compressor=FP16Compressor()), clean_net),
        ("edge_comm_layer_quant", "Communication (LayerAdaptiveQuantizer)", "edge_iiotset", "fedavg", FLModules(compressor=LayerAdaptiveQuantizer()), clean_net),
        ("edge_sys_deadline_drop", "Systems (DeadlineDropPolicy 4.5s)", "edge_iiotset", "fedavg", FLModules(client_policy=DeadlineDropPolicy(deadline_sec=4.5)), ASYMMETRIC_EDGE_PROFILES),
        ("edge_sec_signflip_fedavg", "Security (SignFlipAttack + FedAvg)", "edge_iiotset", "fedavg", FLModules(attack=SignFlipAttack(malicious_client_ids=[1], scale=2.0)), clean_net),
        ("edge_sec_signflip_fedmedian", "Security (SignFlipAttack + FedMedian)", "edge_iiotset", "fedmedian", FLModules(attack=SignFlipAttack(malicious_client_ids=[1], scale=2.0)), clean_net),
        ("edge_priv_gaussian_dp", "Privacy (GaussianDP)", "edge_iiotset", "fedavg", FLModules(privacy=GaussianDP(clip_norm=1.0, noise_multiplier=0.05, seed=42)), clean_net),
        ("edge_priv_adaptive_dp", "Privacy (AdaptiveGaussianClippingDP)", "edge_iiotset", "fedavg", FLModules(privacy=AdaptiveGaussianClippingDP(clip_norm=1.0, noise_multiplier=0.05, adapt_rate=0.25, seed=42)), clean_net),
        # TON_IoT (60k, Tabular1DCNN, alpha=0.1, T=8)
        ("ton_baseline_noop", "Baseline (NoOp)", "ton_iot", "fedavg", FLModules(), clean_net),
        ("ton_comm_priv_combo", "Comm+Privacy (LayerQuant + AdaptiveDP)", "ton_iot", "fedavg", FLModules(compressor=LayerAdaptiveQuantizer(), privacy=AdaptiveGaussianClippingDP(clip_norm=1.0, noise_multiplier=0.05, adapt_rate=0.25, seed=42)), clean_net),
        ("ton_sec_signflip_fedmedian", "Security (SignFlipAttack + FedMedian)", "ton_iot", "fedmedian", FLModules(attack=SignFlipAttack(malicious_client_ids=[1], scale=2.0)), clean_net),
    ]

    rows: List[Dict[str, Any]] = []
    with tempfile.TemporaryDirectory() as tmpdir:
        for cid, mgrp, ds, strat, mods, profs in specs:
            print(f">>> Running {cid} [{mgrp}] on {ds}...")
            row = _run_case(cid, mgrp, ds, strat, mods, profs, output_root=tmpdir, rounds=8)
            rows.append(row)
            print(
                f"    Acc={row['accuracy_pct']:.2f}% | F1={row['macro_f1_pct']:.2f}% | "
                f"EffUp={row['effective_upload_mb']:.2f}MB | StragP95/Avg={row['straggler_p95_avg_ratio']:.2f} | "
                f"Drop={row['dropped_ratio_avg']:.2f} | Gap={row['class_gap_alerts']} | Wall={row['wall_sec']:.1f}s"
            )

    out_dir = os.path.join(REPO_ROOT, "reports", "modules_showcase")
    os.makedirs(out_dir, exist_ok=True)
    json_path = os.path.join(out_dir, "modules_showcase_results.json")
    md_path = os.path.join(out_dir, "modules_showcase_results.md")
    fig_path = os.path.join(out_dir, "modules_showcase_overview.png")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({"results": rows}, f, indent=2)

    lines = [
        "# FL-IoT-IDS Pluggable Modules Showcase (`Edge-IIoTset` & `TON_IoT`)\n",
        "| Case ID | Module | Dataset | Strategy | Acc (%) | Macro-F1 (%) | Eff Upload (MB) | Sim Rnd (s) | P95/Avg Ratio | Drop Ratio | Class Gaps |",
        "| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in rows:
        lines.append(
            f"| `{r['case_id']}` | {r['module_group']} | `{r['dataset']}` | `{r['strategy']}` | "
            f"{r['accuracy_pct']:.2f} | **{r['macro_f1_pct']:.2f}** | {r['effective_upload_mb']:.2f} | "
            f"{r['sim_round_avg_sec']:.3f} | {r['straggler_p95_avg_ratio']:.2f} | {r['dropped_ratio_avg']:.2f} | {r['class_gap_alerts']} |"
        )
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    _plot_showcase(rows, fig_path)
    print(f"\nSaved: {json_path}\nSaved: {md_path}\nSaved: {fig_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
