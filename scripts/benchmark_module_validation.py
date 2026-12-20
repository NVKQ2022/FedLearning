#!/usr/bin/env python3
"""
Module Validation Benchmark Suite for FL-IoT-IDS Prototype.

Runs targeted, reproducible control-vs-treatment experiments across the 6 FL modules
(Statistical Heterogeneity, Systems Heterogeneity, Communication Efficiency,
Stragglers & Client Participation, Security, Privacy) and cross-module interactions
on Edge-IIoTset (60k stratified samples, TabularResNet, K=5, T=8, seed=42):

Outputs:
- reports/module_validation/module_validation_results.json
- reports/module_validation/module_validation_results.md
- reports/module_validation/module_validation_overview.png
"""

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
    DirichletDistribution,
    FLModules,
    FP16Compressor,
    GaussianDP,
    IIDDistribution,
    LabelShardDistribution,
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

CLEAN_HOMOGENEOUS_NET: Dict[Any, Dict[str, Any]] = {
    "default": {"cpu_limit": 1.0, "bandwidth_mbps": 10.0, "latency_ms": 10.0}
}


def _make_base_cfg(rounds: int = 8) -> ExperimentConfig:
    return ExperimentConfig.from_dict({
        "experiment_name": "edge_validation_base",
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


def _run_case(
    case_id: str,
    suite: str,
    description: str,
    strategy: str,
    modules: Optional[FLModules],
    client_profiles: Optional[Dict[Any, Dict[str, Any]]],
    output_root: str,
    rounds: int = 8,
    partition_type: str = "dirichlet",
    dirichlet_alpha: float = 0.1,
) -> Dict[str, Any]:
    cfg = _make_base_cfg(rounds=rounds)
    cfg.experiment_name = case_id
    cfg.federated.scenario_name = case_id
    cfg.federated.federated_strategy = strategy
    cfg.federated.partition_type = partition_type
    cfg.federated.dirichlet_alpha = float(dirichlet_alpha)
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
    sim_comp = rh.get("simulated_compute_max_sec") or [0.0]
    sim_comm = rh.get("simulated_comm_overhead_sec") or [0.0]

    return {
        "case_id": case_id,
        "suite": suite,
        "description": description,
        "strategy": strategy,
        "accuracy_pct": round(float(res["accuracy"]) * 100.0, 2),
        "macro_f1_pct": round(float(res["macro_f1"]) * 100.0, 2),
        "effective_upload_mb": round(float(eff_up), 3),
        "fp32_comm_mb": round(float(res["comm_cost_mb"]), 3),
        "drift_l2": round(float(res["drift_l2"]), 4),
        "sim_round_avg_sec": round(float(np.mean(sim_rnd)), 3),
        "sim_compute_avg_sec": round(float(np.mean(sim_comp)), 3),
        "sim_comm_avg_sec": round(float(np.mean(sim_comm)), 3),
        "straggler_p95_avg_ratio": round(float(np.mean(strag_ratios)), 3),
        "dropped_ratio_avg": round(float(np.mean(drop_ratios)), 3),
        "class_gap_alerts": int(res["class_gap_alerts"]),
        "wall_sec": round(float(wall), 2),
    }


def _plot_validation(rows: List[Dict[str, Any]], out_path: str) -> None:
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(13.6, 8.8), dpi=200)

    # Panel 1: Suite A (Stragglers + Comm Rescue)
    ax = axes[0, 0]
    s_a = [r for r in rows if r["suite"] == "Stragglers & Comm Rescue"]
    lbls = [r["case_id"].replace("strag_asym_", "") for r in s_a]
    x = np.arange(len(lbls))
    w = 0.36
    f1s = [r["macro_f1_pct"] for r in s_a]
    drops = [r["dropped_ratio_avg"] * 100.0 for r in s_a]
    b1 = ax.bar(x - w / 2, f1s, width=w, color="#2563EB", label="Macro-F1 (%)")
    b2 = ax.bar(x + w / 2, drops, width=w, color="#DC2626", label="Drop Ratio (%)")
    for bar, v in zip(b1, f1s):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 1.2, f"{v:.1f}%", ha="center", va="bottom", fontsize=7.8)
    for bar, v in zip(b2, drops):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 1.2, f"{v:.0f}%", ha="center", va="bottom", fontsize=7.8)
    ax.set_xticks(x)
    ax.set_xticklabels(lbls, rotation=16, ha="right", fontsize=8.3)
    ax.set_ylim(0, 75)
    ax.set_title("Stragglers A/B & Cross-Module Comm Rescue (Asymmetric)", fontweight="bold", fontsize=10.5)
    ax.legend(fontsize=8)
    ax.grid(axis="y", ls="--", alpha=0.4)

    # Panel 2: Suite B (Security Byzantine Breakdown)
    ax = axes[0, 1]
    s_b = [r for r in rows if r["suite"] == "Security Breakdown"]
    lbls = [r["case_id"].replace("sec_", "") for r in s_b]
    f1s = [r["macro_f1_pct"] for r in s_b]
    cols = ["#475569", "#DC2626", "#15803D", "#0D9488", "#D97706"]
    x = np.arange(len(lbls))
    bars = ax.bar(x, f1s, width=0.52, color=cols[:len(s_b)])
    for bar, v in zip(bars, f1s):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 1.2, f"{v:.1f}%", ha="center", va="bottom", fontsize=8.2)
    ax.set_xticks(x)
    ax.set_xticklabels(lbls, rotation=14, ha="right", fontsize=8.4)
    ax.set_ylim(0, 72)
    ax.set_title("Security: SignFlipAttack (20% vs 60% > K/2 Threshold)", fontweight="bold", fontsize=10.5)
    ax.set_ylabel("Holdout Macro-F1 (%)")
    ax.grid(axis="y", ls="--", alpha=0.4)

    # Panel 3: Suite C (Privacy-Utility Curve)
    ax = axes[1, 0]
    s_c = [r for r in rows if r["suite"] == "Privacy Tradeoff"]
    lbls = [r["case_id"].replace("priv_", "") for r in s_c]
    f1s = [r["macro_f1_pct"] for r in s_c]
    cols = ["#475569", "#2563EB", "#1D4ED8", "#15803D", "#166534", "#6D28D9"]
    x = np.arange(len(lbls))
    bars = ax.bar(x, f1s, width=0.52, color=cols[:len(s_c)])
    for bar, v in zip(bars, f1s):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 1.2, f"{v:.1f}%", ha="center", va="bottom", fontsize=8.0)
    ax.set_xticks(x)
    ax.set_xticklabels(lbls, rotation=16, ha="right", fontsize=8.2)
    ax.set_ylim(0, 72)
    ax.set_title("Privacy-Utility Curve: GaussianDP vs AdaptiveDP & Combo", fontweight="bold", fontsize=10.5)
    ax.set_ylabel("Holdout Macro-F1 (%)")
    ax.grid(axis="y", ls="--", alpha=0.4)

    # Panel 4: Suite D (Statistical Partition Variants)
    ax = axes[1, 1]
    s_d = [r for r in rows if r["suite"] == "Statistical Partition"]
    lbls = [r["case_id"].replace("stat_", "") for r in s_d]
    f1s = [r["macro_f1_pct"] for r in s_d]
    gaps = [r["class_gap_alerts"] for r in s_d]
    x = np.arange(len(lbls))
    b1 = ax.bar(x - 0.18, f1s, width=0.34, color="#2563EB", label="Macro-F1 (%)")
    ax2 = ax.twinx()
    b2 = ax2.bar(x + 0.18, gaps, width=0.34, color="#D97706", label="Class-Gap Alerts")
    for bar, v in zip(b1, f1s):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 1.2, f"{v:.1f}%", ha="center", va="bottom", fontsize=8.2)
    for bar, v in zip(b2, gaps):
        ax2.text(bar.get_x() + bar.get_width() / 2, v + 1.2, f"{v}", ha="center", va="bottom", fontsize=8.2)
    ax.set_xticks(x)
    ax.set_xticklabels(lbls, fontsize=8.8)
    ax.set_ylim(0, 82)
    ax2.set_ylim(0, max(gaps + [20]) * 1.28)
    ax.set_ylabel("Macro-F1 (%)")
    ax2.set_ylabel("Class-Gap Alerts")
    ax.set_title("Statistical Het.: IID vs Dirichlet(0.1) vs LabelShard(3)", fontweight="bold", fontsize=10.5)
    ax.grid(axis="y", ls="--", alpha=0.4)

    plt.tight_layout()
    plt.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    # (case_id, suite, description, strategy, modules, profiles, partition_type, alpha)
    specs = [
        # Shared Non-IID clean reference
        ("stat_dirichlet_01", "Statistical Partition", "Baseline Non-IID Dirichlet (alpha=0.1, NoOp hooks)", "fedavg", FLModules(), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("stat_iid_noop", "Statistical Partition", "IID baseline (NoOp skew)", "fedavg", FLModules(data_distribution=IIDDistribution()), CLEAN_HOMOGENEOUS_NET, "iid", 0.1),
        ("stat_labelshard_3cls", "Statistical Partition", "Pathological LabelShard (3 classes/client)", "fedavg", FLModules(data_distribution=LabelShardDistribution(classes_per_client=3)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),

        # Suite A: Stragglers A/B + Cross-module Communication Rescue
        ("strag_asym_noop", "Stragglers & Comm Rescue", "Asymmetric 5-tier + NoOpClientPolicy (wait slowest)", "fedavg", FLModules(), ASYMMETRIC_EDGE_PROFILES, "dirichlet", 0.1),
        ("strag_asym_deadline105_fp32", "Stragglers & Comm Rescue", "Asymmetric + DeadlineDrop(10.5s) + FP32", "fedavg", FLModules(client_policy=DeadlineDropPolicy(deadline_sec=10.5)), ASYMMETRIC_EDGE_PROFILES, "dirichlet", 0.1),
        ("strag_asym_deadline105_fp16", "Stragglers & Comm Rescue", "Asymmetric + DeadlineDrop(10.5s) + FP16Compressor rescue", "fedavg", FLModules(compressor=FP16Compressor(), client_policy=DeadlineDropPolicy(deadline_sec=10.5)), ASYMMETRIC_EDGE_PROFILES, "dirichlet", 0.1),
        ("strag_asym_deadline45_fp32", "Stragglers & Comm Rescue", "Asymmetric + strict DeadlineDrop(4.5s) + FP32", "fedavg", FLModules(client_policy=DeadlineDropPolicy(deadline_sec=4.5)), ASYMMETRIC_EDGE_PROFILES, "dirichlet", 0.1),

        # Suite B: Security Byzantine Breakdown Boundary
        ("sec_clean_fedavg", "Security Breakdown", "Clean FedAvg (0/5 malicious)", "fedavg", FLModules(), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("sec_1of5_fedavg", "Security Breakdown", "SignFlip 1/5 (20%) + FedAvg (collapse)", "fedavg", FLModules(attack=SignFlipAttack(malicious_client_ids=[1], scale=2.0)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("sec_1of5_fedmedian", "Security Breakdown", "SignFlip 1/5 (20%) + FedMedian (recovers)", "fedmedian", FLModules(attack=SignFlipAttack(malicious_client_ids=[1], scale=2.0)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("sec_1of5_fedtrimmed", "Security Breakdown", "SignFlip 1/5 (20%) + FedTrimmedAvg (recovers)", "fedtrimmedmean", FLModules(attack=SignFlipAttack(malicious_client_ids=[1], scale=2.0)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("sec_3of5_fedmedian", "Security Breakdown", "SignFlip 3/5 (60% > K/2) + FedMedian (breakdown)", "fedmedian", FLModules(attack=SignFlipAttack(malicious_client_ids=[1, 2, 3], scale=2.0)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),

        # Suite C: Privacy-Utility Curve + Safe Comm+Privacy Combo
        ("priv_noop", "Privacy Tradeoff", "NoOp Privacy baseline (sigma=0)", "fedavg", FLModules(), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("priv_gauss_0005", "Privacy Tradeoff", "GaussianDP (C=1.0, sigma=0.005)", "fedavg", FLModules(privacy=GaussianDP(clip_norm=1.0, noise_multiplier=0.005, seed=42)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("priv_gauss_001", "Privacy Tradeoff", "GaussianDP (C=1.0, sigma=0.01)", "fedavg", FLModules(privacy=GaussianDP(clip_norm=1.0, noise_multiplier=0.01, seed=42)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("priv_agc_0005", "Privacy Tradeoff", "AdaptiveGaussianClippingDP (C0=1.0, sigma=0.005)", "fedavg", FLModules(privacy=AdaptiveGaussianClippingDP(clip_norm=1.0, noise_multiplier=0.005, adapt_rate=0.25, seed=42)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("priv_agc_001", "Privacy Tradeoff", "AdaptiveGaussianClippingDP (C0=1.0, sigma=0.01)", "fedavg", FLModules(privacy=AdaptiveGaussianClippingDP(clip_norm=1.0, noise_multiplier=0.01, adapt_rate=0.25, seed=42)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
        ("priv_layerquant_agc001", "Privacy Tradeoff", "Combo: LayerAdaptiveQuantizer + AdaptiveDP (sigma=0.01)", "fedavg", FLModules(compressor=LayerAdaptiveQuantizer(), privacy=AdaptiveGaussianClippingDP(clip_norm=1.0, noise_multiplier=0.01, adapt_rate=0.25, seed=42)), CLEAN_HOMOGENEOUS_NET, "dirichlet", 0.1),
    ]

    rows: List[Dict[str, Any]] = []
    # Note: stat_dirichlet_01, sec_clean_fedavg, priv_noop have identical clean baseline configs;
    # run once cleanly and alias for per-suite tables to avoid wasting compute!
    shared_cache: Dict[str, Dict[str, Any]] = {}
    with tempfile.TemporaryDirectory() as tmpdir:
        for cid, suite, desc, strat, mods, profs, ptype, alpha in specs:
            if cid in ("sec_clean_fedavg", "priv_noop") and "stat_dirichlet_01" in shared_cache:
                row = dict(shared_cache["stat_dirichlet_01"])
                row["case_id"] = cid
                row["suite"] = suite
                row["description"] = desc
                rows.append(row)
                print(f">>> Reusing exact clean baseline for {cid} [F1={row['macro_f1_pct']:.2f}%]")
                continue

            print(f">>> Running {cid} [{suite}]...")
            row = _run_case(
                case_id=cid,
                suite=suite,
                description=desc,
                strategy=strat,
                modules=mods,
                client_profiles=profs,
                output_root=tmpdir,
                rounds=8,
                partition_type=ptype,
                dirichlet_alpha=alpha,
            )
            rows.append(row)
            if cid == "stat_dirichlet_01":
                shared_cache[cid] = dict(row)
            print(
                f"    Acc={row['accuracy_pct']:.2f}% | F1={row['macro_f1_pct']:.2f}% | "
                f"EffUp={row['effective_upload_mb']:.2f}MB | SimRnd={row['sim_round_avg_sec']:.2f}s | "
                f"P95/Avg={row['straggler_p95_avg_ratio']:.2f} | Drop={row['dropped_ratio_avg']:.2f} | "
                f"Gap={row['class_gap_alerts']} | Wall={row['wall_sec']:.1f}s"
            )

    out_dir = os.path.join(REPO_ROOT, "reports", "module_validation")
    os.makedirs(out_dir, exist_ok=True)
    json_path = os.path.join(out_dir, "module_validation_results.json")
    md_path = os.path.join(out_dir, "module_validation_results.md")
    fig_path = os.path.join(out_dir, "module_validation_overview.png")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({"results": rows}, f, indent=2)

    lines = [
        "# FL-IoT-IDS Module Validation Suite (`Edge-IIoTset`, 60k, TabularResNet, K=5, T=8, Seed=42)\n",
        "| Case ID | Suite | Strategy | Acc (%) | Macro-F1 (%) | Eff Upload (MB) | Sim Rnd (s) | Comp (s) | Net (s) | P95/Avg | Drop Ratio | Class Gaps |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in rows:
        lines.append(
            f"| `{r['case_id']}` | {r['suite']} | `{r['strategy']}` | "
            f"{r['accuracy_pct']:.2f} | **{r['macro_f1_pct']:.2f}** | {r['effective_upload_mb']:.2f} | "
            f"{r['sim_round_avg_sec']:.3f} | {r['sim_compute_avg_sec']:.3f} | {r['sim_comm_avg_sec']:.3f} | "
            f"{r['straggler_p95_avg_ratio']:.2f} | {r['dropped_ratio_avg']:.2f} | {r['class_gap_alerts']} |"
        )
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    _plot_validation(rows, fig_path)
    print(f"\nSaved: {json_path}\nSaved: {md_path}\nSaved: {fig_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
