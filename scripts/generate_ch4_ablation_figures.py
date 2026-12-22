#!/usr/bin/env python3
"""
Generate clean, IEEE-style dual-training-set comparison figures for Chapter IV
directly from the two verified 22-scenario CSV reports in reports/module_ablation/.
"""

from __future__ import annotations

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

NAVY = "#183A66"
BLUE = "#2471A3"
TEAL = "#17A589"
ORANGE = "#CA6F1E"
SLATE = "#546E7A"
RED = "#B03A2E"
WHITE = "#FFFFFF"
GRID = "#E5E8E8"

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Liberation Sans", "DejaVu Sans"]
plt.rcParams["axes.edgecolor"] = "#B0BEC5"
plt.rcParams["axes.linewidth"] = 0.8

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EDGE_CSV = os.path.join(REPO, "reports", "module_ablation", "edge_iiotset_resnet_focal_adamw", "module_ablation_summary.csv")
TON_CSV = os.path.join(REPO, "reports", "module_ablation", "ton_iot_cnn1d_focal_adamw", "module_ablation_summary.csv")
OUT_DIR = os.path.join(REPO, "thesis_report_prototype", "figures")
os.makedirs(OUT_DIR, exist_ok=True)

df_e = pd.read_csv(EDGE_CSV).set_index("scenario")
df_t = pd.read_csv(TON_CSV).set_index("scenario")


def clean_ax(ax):
    ax.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def bar_labels(ax, bars, fmt="{:.1f}", color=NAVY, dy=1.2, fs=6.9):
    for b in bars:
        v = b.get_height()
        ax.text(
            b.get_x() + b.get_width() / 2,
            v + dy,
            fmt.format(v),
            ha="center",
            va="bottom",
            fontsize=fs,
            fontweight="bold",
            color=color,
        )


def build_dual_m1_m2() -> str:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.4), dpi=300, gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.patch.set_facecolor(WHITE)

    # Panel (a): M1 Macro-F1 monotonic drop on BOTH datasets
    m1_keys = ["m1_01_iid", "m1_02_dirichlet_a10", "m1_03_dirichlet_a05", "m1_04_dirichlet_a01", "m1_05_label_shard_m3"]
    m1_lbls = ["IID\n(m1_01)", "Dir. α=1.0\n(m1_02)", "Dir. α=0.5\n(m1_03)", "Dir. α=0.1\n(m1_04)", "Shard m=3\n(m1_05)"]
    x = np.arange(len(m1_keys))
    w = 0.36
    b1 = ax1.bar(x - w / 2, [df_e.loc[k, "macro_f1"] for k in m1_keys], width=w, color=BLUE, label="Edge-IIoTset (ResNet)", zorder=3)
    b2 = ax1.bar(x + w / 2, [df_t.loc[k, "macro_f1"] for k in m1_keys], width=w, color=TEAL, label="TON_IoT (1D-CNN)", zorder=3)
    bar_labels(ax1, b1, "{:.1f}", color=BLUE, dy=1.2, fs=6.8)
    bar_labels(ax1, b2, "{:.1f}", color="#0E6251", dy=1.2, fs=6.8)
    ax1.set_ylim(0, 96)
    ax1.set_xticks(x)
    ax1.set_xticklabels(m1_lbls, fontsize=8.0)
    ax1.set_ylabel("Test Macro-F1 (%)", fontsize=9.0, fontweight="bold", color=NAVY)
    ax1.set_title("(a) M1: Statistical Skew — Monotonic F1 Drop (Both Sets)", fontsize=9.8, fontweight="bold", color=NAVY, pad=10)
    ax1.legend(loc="upper right", fontsize=7.6, frameon=True, facecolor=WHITE, edgecolor=GRID)
    clean_ax(ax1)

    # Panel (b): M2 Drift L2 under Systems Heterogeneity + FedProx
    m2_keys = ["m2_01_homogeneous", "m2_02_heterogeneous_5tier", "m2_03_fedprox_mu005"]
    m2_lbls = ["Homog. FedAvg\n(m2_01)", "Het. 5-Tier\nFedAvg (m2_02)", "Het. 5-Tier\nFedProx (m2_03)"]
    x2 = np.arange(len(m2_keys))
    b1 = ax2.bar(x2 - w / 2, [df_e.loc[k, "drift_l2"] for k in m2_keys], width=w, color=BLUE, label="Edge-IIoTset (ResNet)", zorder=3)
    b2 = ax2.bar(x2 + w / 2, [df_t.loc[k, "drift_l2"] for k in m2_keys], width=w, color=TEAL, label="TON_IoT (1D-CNN)", zorder=3)
    bar_labels(ax2, b1, "{:.2f}", color=BLUE, dy=0.08, fs=7.2)
    bar_labels(ax2, b2, "{:.2f}", color="#0E6251", dy=0.08, fs=7.2)
    ax2.set_ylim(0, 4.45)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(m2_lbls, fontsize=8.0)
    ax2.set_ylabel("Last-Round Drift L2", fontsize=9.0, fontweight="bold", color=NAVY)
    ax2.set_title("(b) M2: Systems Het. & FedProx Drift Reduction", fontsize=9.8, fontweight="bold", color=NAVY, pad=10)
    ax2.legend(loc="upper right", fontsize=7.6, frameon=True, facecolor=WHITE, edgecolor=GRID)
    clean_ax(ax2)

    fig.tight_layout(w_pad=2.5)
    out = os.path.join(OUT_DIR, "fig_ch4_dual_m1_m2.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.14, facecolor=WHITE)
    plt.close(fig)
    return out


def build_dual_m3_m6() -> str:
    fig, axes = plt.subplots(2, 2, figsize=(12.6, 7.6), dpi=300)
    fig.patch.set_facecolor(WHITE)
    w = 0.36

    # Panel (a): M3 SimComm time @ 0.5 Mbps
    ax = axes[0, 0]
    m3_keys = ["m3_01_noop_fp32", "m3_02_fp16", "m3_03_layer_adaptive"]
    m3_lbls = ["NoOp FP32\n(m3_01)", "FP16\n(m3_02)", "LayerAdaptive\n(m3_03)"]
    x = np.arange(len(m3_keys))
    b1 = ax.bar(x - w / 2, [df_e.loc[k, "sim_c_s"] for k in m3_keys], width=w, color=BLUE, label="Edge-IIoTset (ResNet)", zorder=3)
    b2 = ax.bar(x + w / 2, [df_t.loc[k, "sim_c_s"] for k in m3_keys], width=w, color=TEAL, label="TON_IoT (1D-CNN)", zorder=3)
    bar_labels(ax, b1, "{:.1f}s", color=BLUE, dy=0.8, fs=7.0)
    bar_labels(ax, b2, "{:.1f}s", color="#0E6251", dy=0.8, fs=7.0)
    ax.set_ylim(0, 48)
    ax.set_xticks(x)
    ax.set_xticklabels(m3_lbls, fontsize=8.0)
    ax.set_ylabel("Cumulative SimComm (s)", fontsize=8.6, fontweight="bold", color=NAVY)
    ax.set_title("(a) M3: Communication Time @ 0.5 Mbps (~50% Cut)", fontsize=9.6, fontweight="bold", color=NAVY, pad=8)
    ax.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor=WHITE, edgecolor=GRID)
    clean_ax(ax)

    # Panel (b): M4 SimComm cut by DeadlineDrop (20% drop) & Partial 0.6
    ax = axes[0, 1]
    m4_keys = ["m4_01_noop_policy", "m4_02_deadline_drop_10s", "m4_03_partial_participation_06"]
    m4_keys_t = ["m4_01_noop_policy", "m4_02_deadline_drop_auto", "m4_03_partial_participation_06"]
    m4_lbls = ["NoOp Policy\nHet. 5-Tier (m4_01)", "DeadlineDrop\n20% drop (m4_02)", "Partial 0.6\nHomog. (m4_03)"]
    x = np.arange(len(m4_lbls))
    b1 = ax.bar(x - w / 2, [df_e.loc[k, "sim_c_s"] for k in m4_keys], width=w, color=BLUE, label="Edge-IIoTset (ResNet)", zorder=3)
    b2 = ax.bar(x + w / 2, [df_t.loc[k, "sim_c_s"] for k in m4_keys_t], width=w, color=TEAL, label="TON_IoT (1D-CNN)", zorder=3)
    bar_labels(ax, b1, "{:.1f}s", color=BLUE, dy=1.6, fs=7.0)
    bar_labels(ax, b2, "{:.1f}s", color="#0E6251", dy=1.6, fs=7.0)
    ax.set_ylim(0, 102)
    ax.set_xticks(x)
    ax.set_xticklabels(m4_lbls, fontsize=7.8)
    ax.set_ylabel("Cumulative SimComm (s)", fontsize=8.6, fontweight="bold", color=NAVY)
    ax.set_title("(b) M4: Straggler Deadline Drop & Partial Participation", fontsize=9.6, fontweight="bold", color=NAVY, pad=8)
    ax.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor=WHITE, edgecolor=GRID)
    clean_ax(ax)

    # Panel (c): M5 Security Macro-F1 (1/5 vs 3/5 > K/2 breakdown)
    ax = axes[1, 0]
    m5_keys = [
        "m5_01_clean_fedavg",
        "m5_02_signflip_1of5_fedavg",
        "m5_03_signflip_1of5_fedmedian",
        "m5_04_signflip_1of5_fedtrimmed",
        "m5_05_signflip_3of5_fedmedian",
    ]
    m5_lbls = ["Clean\nFedAvg\n(m5_01)", "1/5 Atk\nFedAvg\n(m5_02)", "1/5 Atk\nMedian\n(m5_03)", "1/5 Atk\nTrimmed\n(m5_04)", "3/5 Atk\nMedian\n(m5_05)"]
    x = np.arange(len(m5_keys))
    b1 = ax.bar(x - w / 2, [df_e.loc[k, "macro_f1"] for k in m5_keys], width=w, color=BLUE, label="Edge-IIoTset (ResNet)", zorder=3)
    b2 = ax.bar(x + w / 2, [df_t.loc[k, "macro_f1"] for k in m5_keys], width=w, color=TEAL, label="TON_IoT (1D-CNN)", zorder=3)
    bar_labels(ax, b1, "{:.1f}", color=BLUE, dy=1.2, fs=6.6)
    bar_labels(ax, b2, "{:.1f}", color="#0E6251", dy=1.2, fs=6.6)
    ax.set_ylim(0, 96)
    ax.set_xticks(x)
    ax.set_xticklabels(m5_lbls, fontsize=7.4)
    ax.set_ylabel("Test Macro-F1 (%)", fontsize=8.6, fontweight="bold", color=NAVY)
    ax.set_title("(c) M5: SignFlip Attack (20% Recovery vs 60% Breakdown)", fontsize=9.6, fontweight="bold", color=NAVY, pad=8)
    ax.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor=WHITE, edgecolor=GRID)
    clean_ax(ax)

    # Panel (d): M6 Privacy Macro-F1
    ax = axes[1, 1]
    m6_keys = ["m6_01_noop_privacy", "m6_02_gaussian_dp", "m6_03_adaptive_gaussian_dp"]
    m6_lbls = ["NoOp Privacy\n(m6_01)", "GaussianDP\nσ=0.01 (m6_02)", "AGC-DP\nσ=0.01 (m6_03)"]
    x = np.arange(len(m6_keys))
    b1 = ax.bar(x - w / 2, [df_e.loc[k, "macro_f1"] for k in m6_keys], width=w, color=BLUE, label="Edge-IIoTset (ResNet)", zorder=3)
    b2 = ax.bar(x + w / 2, [df_t.loc[k, "macro_f1"] for k in m6_keys], width=w, color=TEAL, label="TON_IoT (1D-CNN)", zorder=3)
    bar_labels(ax, b1, "{:.1f}", color=BLUE, dy=1.2, fs=7.0)
    bar_labels(ax, b2, "{:.1f}", color="#0E6251", dy=1.2, fs=7.0)
    ax.set_ylim(0, 94)
    ax.set_xticks(x)
    ax.set_xticklabels(m6_lbls, fontsize=8.0)
    ax.set_ylabel("Test Macro-F1 (%)", fontsize=8.6, fontweight="bold", color=NAVY)
    ax.set_title("(d) M6: Differential Privacy Utility Trade-off (σ=0.01)", fontsize=9.6, fontweight="bold", color=NAVY, pad=8)
    ax.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor=WHITE, edgecolor=GRID)
    clean_ax(ax)

    fig.tight_layout(h_pad=2.3, w_pad=2.3)
    out = os.path.join(OUT_DIR, "fig_ch4_dual_m3_m6.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.14, facecolor=WHITE)
    plt.close(fig)
    return out


def main() -> None:
    print("SAVED:", build_dual_m1_m2())
    print("SAVED:", build_dual_m3_m6())


if __name__ == "__main__":
    main()
