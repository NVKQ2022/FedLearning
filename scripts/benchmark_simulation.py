#!/usr/bin/env python3
"""
Reproducible Lightweight Simulation Benchmark for FL-IoT-IDS.

Runs two compact experiments purely via Flower Ray VCE + FedScale timing/OOM emulation:
1. Edge client/network regime comparison (`clean` vs `0.5 Mbps` vs `5-tier heterogeneous`)
   comparing `Tabular1DCNN` vs `TabularResNet` (`Edge-IIoTset`, K=5, T=5 rounds).
2. Scalability sweep (`K=10, 25, 50` clients, `frac=1.0` and `frac=0.4`) measuring
   Worker/Driver RSS, FL wall time, simulated FedScale timing, comm cost, and Class-Gap alerts.

Outputs:
- reports/simulation_benchmark.json
- reports/simulation_benchmark.md
- thesis_report_prototype/figures/sim_network_regimes.png
"""

import copy
import json
import os
import sys
import tempfile
import time
from typing import Any, Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from src.federated.experiment_runner import run_single_experiment
from src.federated.flower_client import read_linux_memory_metrics
from src.utils.config import ExperimentConfig


def _run_regime(
    label: str,
    cfg: ExperimentConfig,
    output_root: str,
    synthetic_demo: bool,
    ray_num_cpus: int = 2,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    res = run_single_experiment(
        config=cfg,
        output_root=output_root,
        synthetic_demo=synthetic_demo,
        execution_mode="simulation",
        ray_num_cpus=ray_num_cpus,
        emulate_network=True,
        quiet=True,
    )
    wall = time.perf_counter() - t0
    driver_rss_mb = float(read_linux_memory_metrics().get("rss_mb", 0.0))

    rh_path = os.path.join(res["scenario_dir"], "server", "round_history.json")
    with open(rh_path, "r", encoding="utf-8") as f:
        rh = json.load(f)

    sim_rnd = rh.get("simulated_round_duration_sec") or []
    sim_comp = rh.get("simulated_compute_max_sec") or []
    sim_comm = rh.get("simulated_comm_overhead_sec") or []
    sim_oom = rh.get("simulated_oom_exceeded_count") or []
    worker_rss = rh.get("max_client_peak_rss_mb") or []
    n_r = len(sim_rnd) or 1

    return {
        "scenario": label,
        "model": cfg.model.model_type,
        "num_clients": int(cfg.federated.num_clients),
        "fraction_fit": float(cfg.federated.fraction_fit),
        "accuracy_pct": round(float(res["accuracy"]) * 100.0, 2),
        "macro_f1_pct": round(float(res["macro_f1"]) * 100.0, 2),
        "comm_mb": round(float(res["comm_cost_mb"]), 3),
        "wall_sec": round(float(wall), 2),
        "fl_wall_sec": round(float(res["total_round_duration_sec"]), 2),
        "sim_total_sec": round(float(sum(sim_rnd)), 2),
        "sim_round_avg_sec": round(float(sum(sim_rnd)) / n_r, 3),
        "sim_comp_avg_sec": round(float(sum(sim_comp)) / n_r, 3),
        "sim_net_avg_sec": round(float(sum(sim_comm)) / n_r, 3),
        "sim_oom_alerts": int(sum(sim_oom)),
        "worker_peak_rss_mb": round(float(max(worker_rss)) if worker_rss else 0.0, 2),
        "driver_rss_mb": round(float(driver_rss_mb), 2),
        "class_gap_alerts": int(res["class_gap_alerts"]),
    }


def _plot_network_regimes(rows: List[Dict[str, Any]], out_path: str) -> None:
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    labels = [r["scenario"] for r in rows]
    comp = [r["sim_comp_avg_sec"] for r in rows]
    net = [r["sim_net_avg_sec"] for r in rows]
    f1 = [r["macro_f1_pct"] for r in rows]

    x = np.arange(len(labels))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=150)

    ax1.bar(x, comp, width=0.55, label="Compute (CPU-scaled, s/rnd)", color="#2b6cb0")
    ax1.bar(x, net, bottom=comp, width=0.55, label="Network Delay (BW/RTT/Loss, s/rnd)", color="#dd6b20")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, rotation=18, ha="right", fontsize=8.5)
    ax1.set_ylabel("Simulated Round Time (s)")
    ax1.set_title("Simulated Round Latency Breakdown", fontweight="bold")
    ax1.legend(fontsize=8)
    ax1.grid(axis="y", linestyle="--", alpha=0.45)

    bars = ax2.bar(x, f1, width=0.55, color="#2f855a")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=18, ha="right", fontsize=8.5)
    ax2.set_ylabel("Holdout Macro-F1 (%)")
    ax2.set_ylim(0, max(f1) * 1.18 if f1 else 100)
    ax2.set_title("Holdout Macro-F1 Across Regimes", fontweight="bold")
    ax2.grid(axis="y", linestyle="--", alpha=0.45)
    for b, val in zip(bars, f1):
        ax2.text(b.get_x() + b.get_width() / 2.0, val + 1.0, f"{val:.1f}%", ha="center", va="bottom", fontsize=8)

    plt.tight_layout()
    plt.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    base_cfg_path = os.path.join(REPO_ROOT, "configs", "edge_simulation_demo.yaml")
    base_cfg = ExperimentConfig.load(base_cfg_path)
    csv_abs = os.path.join(REPO_ROOT, base_cfg.data.target_csv_path or "")
    use_synthetic = not os.path.exists(csv_abs)

    regime_rows: List[Dict[str, Any]] = []
    scale_rows: List[Dict[str, Any]] = []

    with tempfile.TemporaryDirectory() as tmpdir:
        # Part 1: 1D-CNN vs ResNet under clean, constrained 0.5 Mbps, and 5-tier edge profiles
        hetero_profiles = copy.deepcopy(base_cfg.federated.client_profiles)
        regime_specs = [
            ("cnn1d_clean", "tabular_cnn1d", {"default": {"cpu_limit": 1.0, "memory_limit": "1024m"}}),
            ("cnn1d_0.5mbit", "tabular_cnn1d", {"default": {"cpu_limit": 0.5, "memory_limit": "512m", "bandwidth_mbps": 0.5, "latency_ms": 50.0, "jitter_ms": 10.0, "packet_loss_pct": 1.5}}),
            ("resnet_clean", "tabular_resnet", {"default": {"cpu_limit": 1.0, "memory_limit": "1024m"}}),
            ("resnet_0.5mbit", "tabular_resnet", {"default": {"cpu_limit": 0.5, "memory_limit": "512m", "bandwidth_mbps": 0.5, "latency_ms": 50.0, "jitter_ms": 10.0, "packet_loss_pct": 1.5}}),
            ("resnet_5tier_edge", "tabular_resnet", hetero_profiles),
        ]
        for label, mtype, profs in regime_specs:
            cfg = copy.deepcopy(base_cfg)
            cfg.experiment_name = f"bench_{label}"
            cfg.model.model_type = mtype
            cfg.model.hidden_dims = (64, 64) if mtype == "tabular_cnn1d" else (128, 128)
            cfg.federated.scenario_name = cfg.experiment_name
            cfg.federated.client_profiles = profs
            regime_rows.append(_run_regime(label, cfg, tmpdir, synthetic_demo=use_synthetic))

        # Part 2: Scalability sweep K=10, 25, 50
        for label, k_val, frac in [
            ("K=10_frac=1.0", 10, 1.0),
            ("K=25_frac=1.0", 25, 1.0),
            ("K=50_frac=0.4", 50, 0.4),
            ("K=50_frac=1.0", 50, 1.0),
        ]:
            cfg = copy.deepcopy(base_cfg)
            cfg.experiment_name = f"bench_{label.replace('=', '').replace('.', '')}"
            cfg.data.sample_size = 50000 if not use_synthetic else 6000
            cfg.federated.num_clients = k_val
            cfg.federated.fraction_fit = frac
            cfg.federated.min_fit_clients = max(2, int(round(k_val * frac)))
            cfg.federated.min_available_clients = k_val
            cfg.federated.scenario_name = cfg.experiment_name
            cfg.federated.client_profiles = {
                "default": {"cpu_limit": 1.0, "memory_limit": "768m", "bandwidth_mbps": 1.0, "latency_ms": 30.0, "jitter_ms": 5.0, "packet_loss_pct": 0.5}
            }
            scale_rows.append(_run_regime(label, cfg, tmpdir, synthetic_demo=use_synthetic))

    os.makedirs(os.path.join(REPO_ROOT, "reports"), exist_ok=True)
    json_out = os.path.join(REPO_ROOT, "reports", "simulation_benchmark.json")
    md_out = os.path.join(REPO_ROOT, "reports", "simulation_benchmark.md")
    fig_out = os.path.join(REPO_ROOT, "thesis_report_prototype", "figures", "sim_network_regimes.png")

    payload = {
        "dataset": base_cfg.data.dataset_name if not use_synthetic else "synthetic_demo",
        "regime_comparison": regime_rows,
        "scalability_sweep": scale_rows,
    }
    with open(json_out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    lines = [
        "# FL-IoT-IDS Lightweight Simulation Benchmark\n",
        f"Dataset source: `{payload['dataset']}` | Engine: `Flower Ray VCE + FedScale timing/RSS watchdog`\n",
        "## 1. Edge Client & Network Regimes (`K=5, T=5`)",
        "| Scenario | Model | Acc (%) | Macro-F1 (%) | Comm (MB) | Sim Round (s) | Comp (s) | Net (s) | OOM Alerts | Class Gaps |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in regime_rows:
        lines.append(
            f"| {r['scenario']} | {r['model']} | {r['accuracy_pct']:.2f} | {r['macro_f1_pct']:.2f} | "
            f"{r['comm_mb']:.2f} | {r['sim_round_avg_sec']:.3f} | {r['sim_comp_avg_sec']:.3f} | "
            f"{r['sim_net_avg_sec']:.3f} | {r['sim_oom_alerts']} | {r['class_gap_alerts']} |"
        )
    lines.extend([
        "\n## 2. Scalability Sweep (`K=10 -> 50`, `T=5`)",
        "| Scenario | Active | Acc (%) | Macro-F1 (%) | Comm (MB) | FL Wall (s) | Sim Total (s) | Driver RSS (MB) | Worker Peak (MB) | Class Gaps |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ])
    for r in scale_rows:
        act = int(round(r["num_clients"] * r["fraction_fit"]))
        lines.append(
            f"| {r['scenario']} | {act} | {r['accuracy_pct']:.2f} | {r['macro_f1_pct']:.2f} | "
            f"{r['comm_mb']:.2f} | {r['fl_wall_sec']:.2f} | {r['sim_total_sec']:.2f} | "
            f"{r['driver_rss_mb']:.1f} | {r['worker_peak_rss_mb']:.1f} | {r['class_gap_alerts']} |"
        )

    with open(md_out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    _plot_network_regimes(regime_rows, fig_out)
    print(f"Saved: {json_out}\nSaved: {md_out}\nSaved: {fig_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
