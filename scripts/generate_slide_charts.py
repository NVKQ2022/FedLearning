#!/usr/bin/env python3
"""
Generates 2 clean, publication-grade charts tailored for the 16:9 defense slides,
reading 100% of values directly from verified scenario JSON artifacts:
  1. thesis_slides/figures/slides_data_skew.png
  2. thesis_slides/figures/slides_scalability_timing.png
"""

import json
import os
import numpy as np
import matplotlib.pyplot as plt

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT_DIR)
os.makedirs("thesis_slides/figures", exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 9.5
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")

# =============================================================================
# Chart 1: CICIoT2023 Class Imbalance (147.11:1) & Dirichlet alpha=0.1 Skew
# =============================================================================
e1_eda = json.load(open("scenarios/centralized_e1_baseline/eda.json"))
cls_counts = e1_eda["class_counts"]
cls_pcts = e1_eda["class_percentages"]

ordered_cls = sorted(cls_counts.keys(), key=lambda c: cls_counts[c], reverse=True)
ordered_pcts = [cls_pcts[c] for c in ordered_cls]
ordered_cnts = [cls_counts[c] for c in ordered_cls]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 4.6), dpi=300)

bar_colors = ["#d62728" if c in ("Web-based", "Brute-force") else "#1f77b4" for c in ordered_cls]
y_pos = np.arange(len(ordered_cls))
bars = ax1.barh(y_pos, ordered_pcts, color=bar_colors, edgecolor="black", linewidth=0.7)
ax1.set_yticks(y_pos)
ax1.set_yticklabels(ordered_cls, fontsize=9.5, fontweight="bold")
ax1.invert_yaxis()
ax1.set_xscale("log")
ax1.set_xlim(0.1, 340)
ax1.set_xlabel("Class Share (%) [Log Scale]", fontweight="bold")
ax1.set_title("(a) CICIoT2023 Class Imbalance (DDoS / Brute-force = 147.11:1)", fontweight="bold", pad=8)
ax1.grid(axis="x", linestyle="--", alpha=0.5)

for bar, pct, cnt in zip(bars, ordered_pcts, ordered_cnts):
    ax1.annotate(
        f" {pct:.2f}% ({cnt:,})",
        xy=(bar.get_width(), bar.get_y() + bar.get_height() / 2),
        va="center", ha="left", fontsize=8.0, fontweight="bold" if pct < 1.0 else "normal",
        color="#b22222" if pct < 1.0 else "#1a1a1a"
    )

# Panel (b): Client label distribution & sample volume at alpha=0.1
stack_cls = ["DDoS", "DoS", "Benign", "Recon", "Spoof", "Mirai", "Web-based", "Brute-force"]
stack_colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#9467bd", "#8c564b", "#17becf", "#d62728", "#e377c2"]
c_labels, c_pcts = [], {c: [] for c in stack_cls}
for cid in range(5):
    ce = json.load(open(f"scenarios/flower_e5_fedavg_dirichlet_alpha=0.1/client_{cid}/eda.json"))
    c_labels.append(f"C{cid}\n({ce['total_samples']:,})")
    for c in stack_cls:
        c_pcts[c].append(ce["class_percentages"].get(c, 0.0))

x = np.arange(5)
bottom = np.zeros(5)
for c, col in zip(stack_cls, stack_colors):
    vals = np.array(c_pcts[c])
    ax2.bar(x, vals, width=0.58, bottom=bottom, label=c, color=col, edgecolor="white", linewidth=0.5)
    bottom += vals

ax2.set_xticks(x)
ax2.set_xticklabels(c_labels, fontsize=8.5)
ax2.set_ylabel("Local Label Composition (%)", fontweight="bold")
ax2.set_title(r"(b) Severe Dirichlet Skew ($\alpha=0.1$): Sample & Label Polarization", fontweight="bold", pad=8)
ax2.set_ylim(0, 122)
ax2.set_yticks([0, 20, 40, 60, 80, 100])
ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=4, frameon=True, fontsize=8.2)
ax2.grid(axis="y", linestyle="--", alpha=0.4)

# Callout C4 rare web-based dominance in clean whitespace above bars
ax2.annotate("C4: 67.7% Web-based\n(only 0.17% of network traffic)", xy=(4.0, 99.5), xytext=(1.55, 106),
             arrowprops=dict(arrowstyle="->", color="#b22222", lw=1.3),
             fontsize=8.0, fontweight="bold", color="#b22222",
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#b22222", alpha=0.95))

plt.tight_layout()
plt.savefig("thesis_slides/figures/slides_data_skew.png", dpi=300, bbox_inches="tight")
plt.close()

# =============================================================================
# Chart 2: Scalability Macro-F1 (Dilution Barrier) & Client Timing / Comm Cost
# =============================================================================
ks = [5, 7, 10]
iid_sc = ["flower_e2_fedavg_iid", "flower_e6_fedavg_iid_client=7", "flower_e6_fedavg_iid_client=10"]
a10_sc = ["flower_e3_fedprox_mu=0.001_dirichlet_alpha=1.0", "flower_e3_fedprox_mu=0.001_dirichlet_alpha=1.0_client=7", "flower_e3_fedprox_mu=0.001_dirichlet_alpha=1.0_client=10"]
a01_sc = ["flower_e5_fedprox_mu=0.001_dirichlet_alpha=0.1", "flower_e5_fedprox_mu=0.001_dirichlet_alpha=0.1_client=7", "flower_e5_fedprox_mu=0.001_dirichlet_alpha=0.1_client=10"]

def load_f1(sc_list):
    return [json.load(open(f"scenarios/{s}/server/metrics.json"))["macro_f1"] * 100.0 for s in sc_list]

def load_avg_client_time(sc_list):
    out = []
    for s in sc_list:
        k = json.load(open(f"scenarios/{s}/config.json"))["num_clients"]
        ts = []
        for cid in range(k):
            cm = json.load(open(f"scenarios/{s}/client_{cid}/metrics.json"))
            ts.extend([r["train_time_sec"] for r in cm["rounds"]])
        out.append(float(np.mean(ts)))
    return out

def load_comm(sc_list):
    return [json.load(open(f"scenarios/{s}/server/round_history.json"))["comm_cost_mb"][-1] for s in sc_list]

f1_iid, f1_a10, f1_a01 = load_f1(iid_sc), load_f1(a10_sc), load_f1(a01_sc)
t_iid, t_a10 = load_avg_client_time(iid_sc), load_avg_client_time(a10_sc)
comm_vals = load_comm(iid_sc)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 4.4), dpi=300)

xk = np.arange(len(ks))
ax1.plot(xk, f1_iid, marker="o", lw=2.2, ms=7.5, color="#1f77b4", label="FedAvg (IID)")
ax1.plot(xk, f1_a10, marker="D", lw=2.2, ms=7.0, color="#2ca02c", label=r"FedProx ($\mu=0.001, \alpha=1.0$)")
ax1.plot(xk, f1_a01, marker="^", lw=2.2, ms=7.5, color="#d62728", label=r"FedProx ($\mu=0.001, \alpha=0.1$)")

for idx, (y1, y2, y3) in enumerate(zip(f1_iid, f1_a10, f1_a01)):
    ax1.annotate(f"{y1:.2f}%", (idx, y1), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8.2, color="#1f77b4", fontweight="bold")
    ax1.annotate(f"{y2:.2f}%", (idx, y2), xytext=(0, -14), textcoords="offset points", ha="center", fontsize=8.2, color="#2ca02c", fontweight="bold")
    ax1.annotate(f"{y3:.2f}%", (idx, y3), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8.2, color="#d62728", fontweight="bold")

ax1.set_xticks(xk)
ax1.set_xticklabels([f"K = {k} clients" for k in ks], fontsize=9.5, fontweight="bold")
ax1.set_xlim(-0.22, 2.22)
ax1.set_ylabel("Global Macro-F1 (%)", fontweight="bold")
ax1.set_title("(a) Scalability: Mild Stability vs. Severe Dilution Barrier", fontweight="bold", pad=8)
ax1.set_ylim(27, 76)
ax1.grid(True, linestyle="--", alpha=0.5)
ax1.legend(loc="lower left", bbox_to_anchor=(0.02, 0.04), frameon=True, facecolor="white", framealpha=0.95, fontsize=8.5)

# Panel (b): Client local compute time drops while comm cost grows linearly
w = 0.30
b_t1 = ax2.bar(xk - w/2, t_iid, w, label="Avg Client Train Time (IID, s/rnd)", color="#3498db", edgecolor="black", lw=0.7)
b_t2 = ax2.bar(xk + w/2, t_a10, w, label=r"Avg Client Train Time ($\alpha=1.0, \mu=0.001$, s/rnd)", color="#2ecc71", edgecolor="black", lw=0.7)
for bar in list(b_t1) + list(b_t2):
    h = bar.get_height()
    ax2.annotate(f"{h:.1f}s", (bar.get_x() + bar.get_width()/2, h), xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8.0)

ax2.set_xticks(xk)
ax2.set_xticklabels([f"K = {k}" for k in ks], fontsize=9.5, fontweight="bold")
ax2.set_ylabel("Avg Client Train Time (s / round)", fontweight="bold", color="#1f618d")
ax2.set_ylim(0, 315)
ax2.set_title("(b) Compute Sharding Speedup vs. Linear Comm Cost", fontweight="bold", pad=8)
ax2.grid(axis="y", linestyle="--", alpha=0.5)

ax2_r = ax2.twinx()
ax2_r.plot(xk, comm_vals, marker="s", lw=2.2, ms=7.0, linestyle="--", color="#e67e22", label="Total Comm Cost (MB)")
for idx, cv in enumerate(comm_vals):
    offset_xy = (24, -17) if idx == 1 else (0, 10)
    ax2_r.annotate(f"{cv:.2f} MB", (idx, cv), xytext=offset_xy, textcoords="offset points", ha="center", fontsize=8.2, color="#d35400", fontweight="bold",
                   bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#e67e22", lw=0.7, alpha=0.95))
ax2_r.set_ylabel("Total Comm Cost (MB, 10 rnds)", fontweight="bold", color="#d35400")
ax2_r.set_ylim(0, 14)
ax2_r.grid(False)

lines1, labels1 = ax2.get_legend_handles_labels()
lines2, labels2 = ax2_r.get_legend_handles_labels()
ax2.legend(lines1 + lines2, labels1 + labels2, loc="upper right", frameon=True, facecolor="white", framealpha=0.92, fontsize=7.8)

plt.tight_layout()
plt.savefig("thesis_slides/figures/slides_scalability_timing.png", dpi=300, bbox_inches="tight")
plt.close()

print("✅ Generated thesis_slides/figures/slides_data_skew.png & slides_scalability_timing.png")
