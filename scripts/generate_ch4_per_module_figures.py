#!/usr/bin/env python3
"""
Generate 6 clean, dedicated IEEE-style charts — one per FL module (M1-M6) —
directly from the verified 22/22 JSON outputs of BOTH training setups:
  - Set A: reports/module_ablation/edge_iiotset_resnet_focal_adamw/
  - Set B: reports/module_ablation/ton_iot_cnn1d_focal_adamw/
"""

from __future__ import annotations

import csv
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY = "#183A66"
BLUE = "#2471A3"
TEAL = "#16A085"
GRID = "#E5E8E8"
WHITE = "#FFFFFF"
TEXT_MUTED = "#4A5568"

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Liberation Sans", "DejaVu Sans"]
plt.rcParams["axes.edgecolor"] = "#B0BEC5"
plt.rcParams["axes.linewidth"] = 0.8

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EDGE_CSV = os.path.join(REPO, "reports", "module_ablation", "edge_iiotset_resnet_focal_adamw", "module_ablation_summary.csv")
TON_CSV = os.path.join(REPO, "reports", "module_ablation", "ton_iot_cnn1d_focal_adamw", "module_ablation_summary.csv")
OUT_DIR = os.path.join(REPO, "thesis_report_prototype", "figures")
os.makedirs(OUT_DIR, exist_ok=True)


def load_csv(path: str) -> dict[str, dict[str, float]]:
    out: dict[str, dict[str, float]] = {}
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            name = row["scenario"]
            out[name] = {k: float(v) for k, v in row.items() if k not in ("scenario", "source")}
    return out


EDGE = load_csv(EDGE_CSV)
TON = load_csv(TON_CSV)


def style_ax(ax, ylabel: str, title: str, ylim_top: float | None = None) -> None:
    ax.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_ylabel(ylabel, fontsize=8.4, fontweight="bold", color=NAVY)
    ax.set_title(title, fontsize=9.3, fontweight="bold", color=NAVY, pad=8)
    if ylim_top is not None:
        ax.set_ylim(0, ylim_top)


def grouped_bars(ax, labels, vals_a, vals_b, fmt="{:.1f}", fs=7.2, pad=None, width=0.36):
    x = np.arange(len(labels))
    b1 = ax.bar(x - width / 2, vals_a, width=width, color=BLUE, label="Edge-IIoTset (ResNet)", zorder=3)
    b2 = ax.bar(x + width / 2, vals_b, width=width, color=TEAL, label="TON_IoT (1D-CNN)", zorder=3)
    vmax = max(max(vals_a), max(vals_b), 1e-6)
    dy = pad if pad is not None else vmax * 0.025
    for b, col in ((b1, BLUE), (b2, TEAL)):
        for rect in b:
            v = rect.get_height()
            ax.text(
                rect.get_x() + rect.get_width() / 2, v + dy,
                fmt.format(v), ha="center", va="bottom",
                fontsize=fs, fontweight="bold", color=col,
            )
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7.8)
    return vmax


def save_dual_panel(fname: str, cfg_left: dict, cfg_right: dict, figsize=(10.2, 3.25)) -> str:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize, dpi=300)
    fig.patch.set_facecolor(WHITE)

    for ax, cfg in ((ax1, cfg_left), (ax2, cfg_right)):
        keys = cfg["keys"]
        labels = cfg["labels"]
        metric = cfg["metric"]
        va = [EDGE[k][metric] for k in keys]
        vb = [TON[k][metric] for k in keys]
        vmax = grouped_bars(
            ax, labels, va, vb,
            fmt=cfg.get("fmt", "{:.1f}"),
            fs=cfg.get("fs", 7.1),
            width=cfg.get("width", 0.36),
        )
        style_ax(ax, cfg["ylabel"], cfg["title"], ylim_top=cfg.get("ylim_top", vmax * 1.24))

    # Single shared legend centered cleanly at the top
    handles, leg_labels = ax1.get_legend_handles_labels()
    fig.legend(
        handles, leg_labels, loc="upper center", ncol=2,
        fontsize=8.2, frameon=True, facecolor=WHITE, edgecolor=GRID,
        bbox_to_anchor=(0.5, 1.03),
    )
    fig.tight_layout(rect=[0, 0, 1, 0.93], w_pad=2.4)
    out = os.path.join(OUT_DIR, fname)
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.10, facecolor=WHITE)
    plt.close(fig)
    return out


def main() -> None:
    specs = [
        (
            "fig_ch4_m1.png",
            dict(
                keys=["m1_01_iid", "m1_02_dirichlet_a10", "m1_03_dirichlet_a05", "m1_04_dirichlet_a01", "m1_05_label_shard_m3"],
                labels=["IID\n(m1_01)", "Dir. α=1.0\n(m1_02)", "Dir. α=0.5\n(m1_03)", "Dir. α=0.1\n(m1_04)", "Shard m=3\n(m1_05)"],
                metric="macro_f1", fmt="{:.1f}", fs=6.7, ylabel="Test Macro-F1 (%)",
                title="(a) Macro-F1 Drop Across Skew Levels", ylim_top=98,
            ),
            dict(
                keys=["m1_01_iid", "m1_02_dirichlet_a10", "m1_03_dirichlet_a05", "m1_04_dirichlet_a01", "m1_05_label_shard_m3"],
                labels=["IID\n(m1_01)", "Dir. α=1.0\n(m1_02)", "Dir. α=0.5\n(m1_03)", "Dir. α=0.1\n(m1_04)", "Shard m=3\n(m1_05)"],
                metric="gap_alerts", fmt="{:.0f}", fs=6.9, ylabel="Class-Gap Alerts (#)",
                title="(b) Rare-Class Dilution Alerts (Local–Global Gap)", ylim_top=70,
            ),
        ),
        (
            "fig_ch4_m2.png",
            dict(
                keys=["m2_01_homogeneous", "m2_02_heterogeneous_5tier", "m2_03_fedprox_mu005"],
                labels=["Homog.\nFedAvg (m2_01)", "Het. 5-Tier\nFedAvg (m2_02)", "Het. 5-Tier\nFedProx (m2_03)"],
                metric="sim_c_s", fmt="{:.1f}s", ylabel="Cumulative SimComm (s)",
                title="(a) Simulated Network Time (Het. 5-Tier)", ylim_top=105,
            ),
            dict(
                keys=["m2_01_homogeneous", "m2_02_heterogeneous_5tier", "m2_03_fedprox_mu005"],
                labels=["Homog.\nFedAvg (m2_01)", "Het. 5-Tier\nFedAvg (m2_02)", "Het. 5-Tier\nFedProx (m2_03)"],
                metric="drift_l2", fmt="{:.2f}", ylabel="Last-Round Drift L2",
                title="(b) Client Drift Reduction with FedProx", ylim_top=4.5,
            ),
        ),
        (
            "fig_ch4_m3.png",
            dict(
                keys=["m3_01_noop_fp32", "m3_02_fp16", "m3_03_layer_adaptive"],
                labels=["NoOp FP32\n(m3_01)", "FP16\n(m3_02)", "LayerAdaptive\n(m3_03)"],
                metric="upload_mb", fmt="{:.2f}", ylabel="Effective Upload (MB)",
                title="(a) Cumulative Upload Volume (~50% Cut)", ylim_top=14.4,
            ),
            dict(
                keys=["m3_01_noop_fp32", "m3_02_fp16", "m3_03_layer_adaptive"],
                labels=["NoOp FP32\n(m3_01)", "FP16\n(m3_02)", "LayerAdaptive\n(m3_03)"],
                metric="sim_c_s", fmt="{:.1f}s", ylabel="Cumulative SimComm (s)",
                title="(b) Network Time at 0.5 Mbps (~48% Cut)", ylim_top=50,
            ),
        ),
        (
            "fig_ch4_m4.png",
            dict(
                keys=["m4_01_noop_policy", "m4_02_deadline_drop_10s", "m4_03_partial_participation_06"],
                labels=["NoOp Policy\nHet. (m4_01)", "DeadlineDrop\n20% (m4_02)", "Partial 0.6\nHomog. (m4_03)"],
                metric="sim_c_s", fmt="{:.1f}s", ylabel="Cumulative SimComm (s)",
                title="(a) Simulated Network Time Reduction", ylim_top=104,
            ),
            dict(
                keys=["m4_01_noop_policy", "m4_02_deadline_drop_10s", "m4_03_partial_participation_06"],
                labels=["NoOp Policy\nHet. (m4_01)", "DeadlineDrop\n20% (m4_02)", "Partial 0.6\nHomog. (m4_03)"],
                metric="upload_mb", fmt="{:.2f}", ylabel="Effective Upload (MB)",
                title="(b) Effective Upload (40% Cut at frac=0.6)", ylim_top=14.4,
            ),
        ),
        (
            "fig_ch4_m5.png",
            dict(
                keys=["m5_01_clean_fedavg", "m5_02_signflip_1of5_fedavg", "m5_03_signflip_1of5_fedmedian", "m5_04_signflip_1of5_fedtrimmed", "m5_05_signflip_3of5_fedmedian"],
                labels=["Clean\n(m5_01)", "1/5 Avg\n(m5_02)", "1/5 Med\n(m5_03)", "1/5 Trim\n(m5_04)", "3/5 Med\n(m5_05)"],
                metric="macro_f1", fmt="{:.1f}", fs=6.6, ylabel="Test Macro-F1 (%)",
                title="(a) Recovery at 20% vs Collapse at 60%", ylim_top=98,
            ),
            dict(
                keys=["m5_01_clean_fedavg", "m5_02_signflip_1of5_fedavg", "m5_03_signflip_1of5_fedmedian", "m5_04_signflip_1of5_fedtrimmed", "m5_05_signflip_3of5_fedmedian"],
                labels=["Clean\n(m5_01)", "1/5 Avg\n(m5_02)", "1/5 Med\n(m5_03)", "1/5 Trim\n(m5_04)", "3/5 Med\n(m5_05)"],
                metric="drift_l2", fmt="{:.1f}", fs=6.5, ylabel="Last-Round Drift L2",
                title="(b) Update Divergence Under SignFlip", ylim_top=62,
            ),
        ),
        (
            "fig_ch4_m6.png",
            dict(
                keys=["m6_01_noop_privacy", "m6_02_gaussian_dp", "m6_03_adaptive_gaussian_dp"],
                labels=["NoOp Privacy\n(m6_01)", "GaussianDP\nσ=0.01 (m6_02)", "AGC-DP\nσ=0.01 (m6_03)"],
                metric="macro_f1", fmt="{:.1f}", ylabel="Test Macro-F1 (%)",
                title="(a) Privacy–Utility Trade-off (Macro-F1)", ylim_top=96,
            ),
            dict(
                keys=["m6_01_noop_privacy", "m6_02_gaussian_dp", "m6_03_adaptive_gaussian_dp"],
                labels=["NoOp Privacy\n(m6_01)", "GaussianDP\nσ=0.01 (m6_02)", "AGC-DP\nσ=0.01 (m6_03)"],
                metric="gap_alerts", fmt="{:.0f}", ylabel="Class-Gap Alerts (#)",
                title="(b) Impact on Class-Gap Alerts", ylim_top=152,
            ),
        ),
    ]

    for fname, left, right in specs:
        # Handle key naming difference in TON_IoT CSV for m4_02 (`m4_02_deadline_drop_auto`)
        if fname == "fig_ch4_m4.png":
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.25), dpi=300)
            fig.patch.set_facecolor(WHITE)
            edge_keys = ["m4_01_noop_policy", "m4_02_deadline_drop_10s", "m4_03_partial_participation_06"]
            ton_keys = ["m4_01_noop_policy", "m4_02_deadline_drop_auto", "m4_03_partial_participation_06"]
            labels = ["NoOp Policy\nHet. (m4_01)", "DeadlineDrop\n20% (m4_02)", "Partial 0.6\nHomog. (m4_03)"]
            grouped_bars(ax1, labels, [EDGE[k]["sim_c_s"] for k in edge_keys], [TON[k]["sim_c_s"] for k in ton_keys], fmt="{:.1f}s", fs=7.1)
            style_ax(ax1, "Cumulative SimComm (s)", "(a) Simulated Network Time Reduction", ylim_top=104)
            grouped_bars(ax2, labels, [EDGE[k]["upload_mb"] for k in edge_keys], [TON[k]["upload_mb"] for k in ton_keys], fmt="{:.2f}", fs=7.1)
            style_ax(ax2, "Effective Upload (MB)", "(b) Effective Upload (40% Cut at frac=0.6)", ylim_top=14.4)
            h, l = ax1.get_legend_handles_labels()
            fig.legend(h, l, loc="upper center", ncol=2, fontsize=8.2, frameon=True, facecolor=WHITE, edgecolor=GRID, bbox_to_anchor=(0.5, 1.03))
            fig.tight_layout(rect=[0, 0, 1, 0.93], w_pad=2.4)
            out = os.path.join(OUT_DIR, fname)
            fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.10, facecolor=WHITE)
            plt.close(fig)
            print("SAVED:", out)
        else:
            print("SAVED:", save_dual_panel(fname, left, right))


if __name__ == "__main__":
    main()
