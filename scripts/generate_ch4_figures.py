#!/usr/bin/env python3
"""
Generate two clean, publication-grade IEEE-style result figures for Chapter IV
directly from the verified 19/19 JSON outputs in reports/thesis_suite_colab/.
"""

from __future__ import annotations

import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY = "#183A66"
BLUE = "#2471A3"
GREEN = "#1E8449"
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
DATA_DIR = os.path.join(REPO, "reports", "thesis_suite_colab")
OUT_DIR = os.path.join(REPO, "thesis_report_prototype", "figures")
os.makedirs(OUT_DIR, exist_ok=True)


def load_sc(name: str) -> dict:
    p = os.path.join(DATA_DIR, name)
    tm = json.load(open(os.path.join(p, "test_results.json"), encoding="utf-8"))
    rh = json.load(open(os.path.join(p, "round_history.json"), encoding="utf-8"))
    gf_path = os.path.join(p, "local_global_class_gap_report.json")
    alerts = 0
    if os.path.exists(gf_path):
        alerts = int(json.load(open(gf_path, encoding="utf-8")).get("summary", {}).get("total_alerts", 0))
    return {"tm": tm, "rh": rh, "alerts": alerts}


def clean_ax(ax):
    ax.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def build_env_credibility() -> str:
    scs = [
        ("Centralized\n(00)", load_sc("00_centralized_upper_bound")),
        ("FedAvg IID\n(01)", load_sc("01_fedavg_iid_baseline")),
        ("Dirichlet\nα=0.5 (02)", load_sc("02_fedavg_noniid_a05")),
        ("Dirichlet\nα=0.1 (03)", load_sc("03_mod1_dirichlet_a01")),
        ("LabelShard\nm=3 (04)", load_sc("04_mod1_label_shard_m3")),
    ]
    labels = [x[0] for x in scs]
    f1s = [x[1]["tm"]["macro_f1"] * 100 for x in scs]
    alerts = [x[1]["alerts"] for x in scs]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.4), dpi=300, gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.patch.set_facecolor(WHITE)

    # Panel (a): Upper bound -> IID -> Non-IID + Class-Gap Alerts
    x = np.arange(len(labels))
    bar_colors = [NAVY, BLUE, "#5499C7", ORANGE, RED]
    bars = ax1.bar(x, f1s, width=0.58, color=bar_colors, edgecolor="none", zorder=3)
    for b, v in zip(bars, f1s):
        ax1.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}%", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=NAVY)
    ax1.set_ylim(0, 96)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.0)
    ax1.set_ylabel("Test Macro-F1 (%)", fontsize=9.0, fontweight="bold", color=NAVY)
    ax1.set_title("(a) Credibility Bounds & Statistical Skew (M1)", fontsize=10.0, fontweight="bold", color=NAVY, pad=10)
    clean_ax(ax1)

    ax1r = ax1.twinx()
    ax1r.plot(x, alerts, color="#7D3C98", marker="o", linewidth=2.0, markersize=6, label="Class-Gap Alerts", zorder=5)
    for xi, ai in zip(x, alerts):
        ax1r.text(xi, ai + 3.2, f"{ai}", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#7D3C98",
                  bbox=dict(boxstyle="round,pad=0.14", fc=WHITE, ec="none", alpha=0.88))
    ax1r.set_ylim(0, 72)
    ax1r.set_ylabel("Class-Gap Alerts (#)", fontsize=9.0, fontweight="bold", color="#7D3C98")
    ax1r.spines["top"].set_visible(False)

    # Panel (b): Systems Heterogeneity (01 vs 05 vs 06)
    m2 = [
        ("Homog.\nFedAvg (01)", load_sc("01_fedavg_iid_baseline")),
        ("Het. 5-Tier\nFedAvg (05)", load_sc("05_mod2_het_profiles_fedavg")),
        ("Het. 5-Tier\nFedProx (06)", load_sc("06_mod2_het_profiles_fedprox")),
    ]
    x2 = np.arange(len(m2))
    sim_t = [sum(d["rh"]["simulated_round_duration_sec"]) for _, d in m2]
    drifts = [d["rh"]["drift_l2"][-1] for _, d in m2]
    w = 0.36
    b1 = ax2.bar(x2 - w / 2, sim_t, width=w, color=SLATE, label="Sim Total Time (s)", zorder=3)
    for b, v in zip(b1, sim_t):
        ax2.text(b.get_x() + b.get_width() / 2, v + 4, f"{v:.1f}s", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=SLATE)
    ax2.set_ylim(0, 220)
    ax2.set_xticks(x2)
    ax2.set_xticklabels([n for n, _ in m2], fontsize=8.0)
    ax2.set_ylabel("Simulated Total Time (s)", fontsize=9.0, fontweight="bold", color=SLATE)
    ax2.set_title("(b) Systems Heterogeneity & FedProx Drift (M2)", fontsize=10.0, fontweight="bold", color=NAVY, pad=10)
    clean_ax(ax2)

    ax2r = ax2.twinx()
    b2 = ax2r.bar(x2 + w / 2, drifts, width=w, color=GREEN, label="Last-Round Drift L2", zorder=3)
    for b, v in zip(b2, drifts):
        ax2r.text(b.get_x() + b.get_width() / 2, v + 0.12, f"{v:.2f}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=GREEN)
    ax2r.set_ylim(0, 5.2)
    ax2r.set_ylabel("Last-Round Drift L2", fontsize=9.0, fontweight="bold", color=GREEN)
    ax2r.spines["top"].set_visible(False)

    h1, l1 = ax2.get_legend_handles_labels()
    h2, l2 = ax2r.get_legend_handles_labels()
    ax2.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=7.6, frameon=True, facecolor=WHITE, edgecolor=GRID)

    fig.tight_layout(w_pad=2.6)
    out = os.path.join(OUT_DIR, "fig_ch4_env_credibility.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.14, facecolor=WHITE)
    plt.close(fig)
    return out


def build_operational_modules() -> str:
    fig, axes = plt.subplots(2, 2, figsize=(12.4, 7.6), dpi=300)
    fig.patch.set_facecolor(WHITE)

    # Panel (a): M3 Communication Efficiency @ 0.5 Mbps
    ax = axes[0, 0]
    m3 = [
        ("NoOp FP32\n(07a)", load_sc("07a_mod3_comm_noop_05mbps")),
        ("FP16\n(07)", load_sc("07_mod3_comm_fp16")),
        ("LayerAdaptive\n(08)", load_sc("08_mod3_comm_layer_adaptive")),
    ]
    x = np.arange(len(m3))
    w = 0.27
    comm_s = [sum(d["rh"]["simulated_comm_overhead_sec"]) for _, d in m3]
    f1 = [d["tm"]["macro_f1"] * 100 for _, d in m3]
    fp = [d["tm"]["per_class_recall"]["Fingerprinting"] * 100 for _, d in m3]
    b1 = ax.bar(x - w, f1, width=w, color=BLUE, label="Macro-F1 (%)", zorder=3)
    b2 = ax.bar(x, fp, width=w, color=GREEN, label="Fingerprinting Recall (%)", zorder=3)
    for b, v in zip(b1, f1):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=BLUE)
    for b, v in zip(b2, fp):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=GREEN)
    ax.set_ylim(0, 95)
    ax.set_ylabel("Classification Score (%)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_xticks(x)
    ax.set_xticklabels([n for n, _ in m3], fontsize=8.0)
    ax.set_title("(a) M3: Compression @ 0.5 Mbps (07a vs 07 vs 08)", fontsize=9.6, fontweight="bold", color=NAVY, pad=8)
    clean_ax(ax)

    axr = ax.twinx()
    b3 = axr.bar(x + w, comm_s, width=w, color=SLATE, label="SimComm (s)", zorder=3)
    for b, v in zip(b3, comm_s):
        axr.text(b.get_x() + b.get_width() / 2, v + 0.9, f"{v:.1f}s", ha="center", va="bottom", fontsize=6.9, fontweight="bold", color=SLATE)
    axr.set_ylim(0, 52)
    axr.set_ylabel("SimComm Time (s)", fontsize=8.5, fontweight="bold", color=SLATE)
    axr.spines["top"].set_visible(False)
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = axr.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper right", fontsize=6.8, frameon=True, facecolor=WHITE, edgecolor=GRID, ncol=2)

    # Panel (b): M4 Stragglers & Participation
    ax = axes[0, 1]
    m4 = [
        ("Het. Full\nNoDrop (05)", load_sc("05_mod2_het_profiles_fedavg")),
        ("Deadline 10s\nDrop 20% (09)", load_sc("09_mod4_straggler_deadline_drop")),
        ("K=10 Partial\nfrac=0.5 (10)", load_sc("10_mod4_partial_participation")),
    ]
    x = np.arange(len(m4))
    w = 0.27
    f1 = [d["tm"]["macro_f1"] * 100 for _, d in m4]
    mitm = [d["tm"]["per_class_recall"]["MITM"] * 100 for _, d in m4]
    simt = [sum(d["rh"]["simulated_round_duration_sec"]) for _, d in m4]
    b1 = ax.bar(x - w, f1, width=w, color=BLUE, label="Macro-F1 (%)", zorder=3)
    b2 = ax.bar(x, mitm, width=w, color=ORANGE, label="MITM Recall (%)", zorder=3)
    for b, v in zip(b1, f1):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=BLUE)
    for b, v in zip(b2, mitm):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=ORANGE)
    ax.set_ylim(0, 82)
    ax.set_ylabel("Classification Score (%)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_xticks(x)
    ax.set_xticklabels([n for n, _ in m4], fontsize=7.9)
    ax.set_title("(b) M4: Straggler Deadline & Partial Participation", fontsize=9.6, fontweight="bold", color=NAVY, pad=8)
    clean_ax(ax)

    axr = ax.twinx()
    b3 = axr.bar(x + w, simt, width=w, color=SLATE, label="SimTotal (s)", zorder=3)
    for b, v in zip(b3, simt):
        axr.text(b.get_x() + b.get_width() / 2, v + 3.5, f"{v:.0f}s", ha="center", va="bottom", fontsize=6.9, fontweight="bold", color=SLATE)
    axr.set_ylim(0, 220)
    axr.set_ylabel("SimTotal Time (s)", fontsize=8.5, fontweight="bold", color=SLATE)
    axr.spines["top"].set_visible(False)
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = axr.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper right", fontsize=6.8, frameon=True, facecolor=WHITE, edgecolor=GRID)

    # Panel (c): M5 Security (SignFlip 20% vs 60% > K/2)
    ax = axes[1, 0]
    m5 = [
        ("Clean α=0.1\nFedAvg (03)", load_sc("03_mod1_dirichlet_a01")),
        ("1/5 (20%)\nFedAvg (11)", load_sc("11_mod5_sec_1of5_fedavg")),
        ("1/5 (20%)\nMedian (12)", load_sc("12_mod5_sec_1of5_fedmedian")),
        ("1/5 (20%)\nTrimmed (13)", load_sc("13_mod5_sec_1of5_fedtrimmed")),
        ("3/5 (60%)\nMedian (14)", load_sc("14_mod5_sec_3of5_fedmedian")),
    ]
    x = np.arange(len(m5))
    f1 = [d["tm"]["macro_f1"] * 100 for _, d in m5]
    dr = [d["rh"]["drift_l2"][-1] for _, d in m5]
    cols = [BLUE, RED, GREEN, "#27AE60", "#7B241C"]
    bars = ax.bar(x, f1, width=0.56, color=cols, zorder=3)
    for b, v in zip(bars, f1):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.4, f"{v:.1f}%", ha="center", va="bottom", fontsize=7.4, fontweight="bold", color=NAVY)
    ax.set_ylim(0, 74)
    ax.set_ylabel("Test Macro-F1 (%)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_xticks(x)
    ax.set_xticklabels([n for n, _ in m5], fontsize=7.4)
    ax.set_title("(c) M5: SignFlip Attack (20% vs 60% > K/2 Threshold)", fontsize=9.6, fontweight="bold", color=NAVY, pad=8)
    clean_ax(ax)

    axr = ax.twinx()
    axr.plot(x, dr, color=ORANGE, marker="s", linewidth=1.9, markersize=5.5, label="Drift L2", zorder=5)
    for xi, di in zip(x, dr):
        axr.text(xi, di + 0.9, f"{di:.1f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=ORANGE,
                 bbox=dict(boxstyle="round,pad=0.12", fc=WHITE, ec="none", alpha=0.88))
    axr.set_ylim(0, 32)
    axr.set_ylabel("Last-Round Drift L2", fontsize=8.5, fontweight="bold", color=ORANGE)
    axr.spines["top"].set_visible(False)
    axr.legend(loc="upper left", fontsize=7.2, frameon=True, facecolor=WHITE, edgecolor=GRID)

    # Panel (d): M6 Privacy Protection
    ax = axes[1, 1]
    m6 = [
        ("Clean α=0.5\nNoOp (02)", load_sc("02_fedavg_noniid_a05")),
        ("GaussianDP\nσ=0.01 (15)", load_sc("15_mod6_privacy_gaussian_dp")),
        ("AGC-DP\nσ=0.01 (16)", load_sc("16_mod6_privacy_agc_dp")),
    ]
    x = np.arange(len(m6))
    w = 0.27
    f1 = [d["tm"]["macro_f1"] * 100 for _, d in m6]
    mitm = [d["tm"]["per_class_recall"]["MITM"] * 100 for _, d in m6]
    fp = [d["tm"]["per_class_recall"]["Fingerprinting"] * 100 for _, d in m6]
    b1 = ax.bar(x - w, f1, width=w, color=BLUE, label="Macro-F1 (%)", zorder=3)
    b2 = ax.bar(x, mitm, width=w, color=ORANGE, label="MITM Recall (%)", zorder=3)
    b3 = ax.bar(x + w, fp, width=w, color=GREEN, label="Fingerprinting Recall (%)", zorder=3)
    for bs, col in ((b1, BLUE), (b2, ORANGE), (b3, GREEN)):
        for b in bs:
            v = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=col)
    ax.set_ylim(0, 118)
    ax.set_ylabel("Classification Score (%)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_xticks(x)
    ax.set_xticklabels([n for n, _ in m6], fontsize=8.0)
    ax.set_title("(d) M6: Differential Privacy Trade-off (α=0.5)", fontsize=9.6, fontweight="bold", color=NAVY, pad=8)
    ax.legend(loc="upper center", fontsize=6.9, frameon=True, facecolor=WHITE, edgecolor=GRID, ncol=3)
    clean_ax(ax)

    fig.tight_layout(h_pad=2.4, w_pad=2.4)
    out = os.path.join(OUT_DIR, "fig_ch4_modules_m3_m6.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.14, facecolor=WHITE)
    plt.close(fig)
    return out


def main() -> None:
    print("SAVED:", build_env_credibility())
    print("SAVED:", build_operational_modules())


if __name__ == "__main__":
    main()
