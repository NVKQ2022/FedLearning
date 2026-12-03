#!/usr/bin/env python3
"""
Generate publication-grade minimalist 2-panel comparison figure:
  (a) Global Holdout Macro-F1: Local-Only Clients (Mean ± Std) vs. FedAvg & FedProx (mu=0.001)
  (b) Local Illusion under Severe Non-IID (alpha=0.1): Per-Client Local Test Acc vs. Global Holdout Metrics

Reads 100% of metrics dynamically from scenarios/local_only_* and scenarios/flower_*.
Output: thesis_report/figures/local_only_vs_fl_comparison.png
"""

import json
import os
import numpy as np
import matplotlib.pyplot as plt

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT_DIR)

regimes = [
    ("IID\n(K=5)", "local_only_iid", "flower_e2_fedavg_iid", "flower_e2_fedprox_mu=0.001_iid"),
    ("Dirichlet\nα=1.0", "local_only_dirichlet_alpha=1.0", "flower_e3_fedavg_dirichlet_alpha=1.0", "flower_e3_fedprox_mu=0.001_dirichlet_alpha=1.0"),
    ("Dirichlet\nα=0.5", "local_only_dirichlet_alpha=0.5", "flower_e4_fedavg_dirichlet_alpha=0.5", "flower_e4_fedprox_mu=0.001_dirichlet_alpha=0.5"),
    ("Dirichlet\nα=0.1", "local_only_dirichlet_alpha=0.1", "flower_e5_fedavg_dirichlet_alpha=0.1", "flower_e5_fedprox_mu=0.001_dirichlet_alpha=0.1"),
]

labels, lo_mean, lo_std, fa_vals, fp_vals = [], [], [], [], []
for lbl, lo_s, fa_s, fp_s in regimes:
    lo = json.load(open(f"scenarios/{lo_s}/server/metrics.json"))
    fa = json.load(open(f"scenarios/{fa_s}/server/metrics.json"))
    fp = json.load(open(f"scenarios/{fp_s}/server/metrics.json"))
    labels.append(lbl)
    lo_mean.append(lo["global_macro_f1"]["mean"] * 100.0)
    lo_std.append(lo["global_macro_f1"]["std"] * 100.0)
    fa_vals.append(fa["macro_f1"] * 100.0)
    fp_vals.append(fp["macro_f1"] * 100.0)

lo_a01 = json.load(open("scenarios/local_only_dirichlet_alpha=0.1/server/metrics.json"))["per_client_summary"]
c_labels = [f"Client {c['client_id']}\n(n={c['train_samples']:,})" for c in lo_a01]
c_loc_acc = [c["local_acc"] * 100.0 for c in lo_a01]
c_glob_acc = [c["global_acc"] * 100.0 for c in lo_a01]
c_glob_f1 = [c["global_macro_f1"] * 100.0 for c in lo_a01]

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 10
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.2), dpi=300)

# Panel (a): Global Holdout Macro-F1 Comparison
x = np.arange(len(labels))
w = 0.25
b1 = ax1.bar(x - w, lo_mean, w, yerr=lo_std, capsize=3.5, label="Local-Only (Mean ± Std)", color="#95a5a6", edgecolor="black", linewidth=0.7)
b2 = ax1.bar(x, fa_vals, w, label="FedAvg (μ=0.0)", color="#1f77b4", edgecolor="black", linewidth=0.7)
b3 = ax1.bar(x + w, fp_vals, w, label="FedProx (μ=0.001 Pareto)", color="#2ca02c", edgecolor="black", linewidth=0.7)

for bars, errs in [(b1, lo_std), (b2, [0]*4), (b3, [0]*4)]:
    for bar, err in zip(bars, errs):
        h = bar.get_height()
        ax1.annotate(f"{h:.1f}", xy=(bar.get_x() + bar.get_width()/2, h + err), xytext=(0, 3),
                     textcoords="offset points", ha="center", va="bottom", fontsize=8.0, fontweight="bold")

ax1.set_xticks(x)
ax1.set_xticklabels(labels, fontsize=9.5)
ax1.set_ylabel("Global Holdout Macro-F1 (%)", fontweight="bold")
ax1.set_title("(a) Collaborative FL Gain vs. Local-Only Clients", fontweight="bold", pad=10)
ax1.set_ylim(0, 88)
ax1.set_yticks([0, 20, 40, 60, 80])
ax1.grid(axis="y", linestyle="--", alpha=0.5)
ax1.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.95, fontsize=8.8)

# Panel (b): Local Personalization Illusion under Severe Non-IID (alpha=0.1)
xc = np.arange(len(c_labels))
wc = 0.25
cb1 = ax2.bar(xc - wc, c_loc_acc, wc, label="Local Test Acc (20% Private)", color="#ff7f0e", edgecolor="black", linewidth=0.7)
cb2 = ax2.bar(xc, c_glob_acc, wc, label="Global Holdout Acc (30% Unseen)", color="#1f77b4", edgecolor="black", linewidth=0.7)
cb3 = ax2.bar(xc + wc, c_glob_f1, wc, label="Global Holdout Macro-F1", color="#d62728", edgecolor="black", linewidth=0.7)

for bars in [cb1, cb2, cb3]:
    for bar in bars:
        h = bar.get_height()
        ax2.annotate(f"{h:.1f}", xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 3),
                     textcoords="offset points", ha="center", va="bottom", fontsize=7.8)

ax2.set_xticks(xc)
ax2.set_xticklabels(c_labels, fontsize=8.2)
ax2.set_ylabel("Classification Score (%)", fontweight="bold")
ax2.set_title(r"(b) Local Illusion vs. Global Collapse ($\alpha=0.1$, Local-Only)", fontweight="bold", pad=10)
ax2.set_ylim(0, 130)
ax2.set_yticks([0, 20, 40, 60, 80, 100])
ax2.grid(axis="y", linestyle="--", alpha=0.5)
ax2.legend(loc="upper right", ncol=2, frameon=True, facecolor="white", framealpha=0.95, fontsize=8.0)

plt.tight_layout()
out_path = os.path.join("thesis_report", "figures", "local_only_vs_fl_comparison.png")
plt.savefig(out_path, dpi=300)
print(f"✅ Saved figure to: {out_path}")
