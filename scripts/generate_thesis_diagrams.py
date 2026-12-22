#!/usr/bin/env python3
"""
Generate three clean, publication-grade IEEE-style architecture & pipeline diagrams
for the FL-IoT-IDS Prototype thesis (matching thesis_report_prototype/DIAGRAM_SPECS.md).
"""

from __future__ import annotations

import math
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (
    Circle,
    Ellipse,
    FancyArrowPatch,
    FancyBboxPatch,
    Polygon,
    Rectangle,
    Wedge,
)

# ==============================================================================
# Palette & Typography
# ==============================================================================
NAVY = "#183A66"
NAVY_BG = "#EEF3F9"
BLUE = "#2471A3"
BLUE_BG = "#EBF5FB"
GREEN = "#1E8449"
GREEN_BG = "#EAFAF1"
ORANGE = "#CA6F1E"
ORANGE_BG = "#FEF5E7"
SLATE = "#455A64"
SLATE_BG = "#F1F4F6"
RED = "#B03A2E"
RED_BG = "#FDEDEC"
GRAY_BG = "#F6F8FA"
BORDER_MUTED = "#B0BEC5"
TEXT_DARK = "#1C2833"
TEXT_MUTED = "#566573"
WHITE = "#FFFFFF"

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Liberation Sans", "DejaVu Sans"]
plt.rcParams["mathtext.fontset"] = "dejavusans"


# ==============================================================================
# Low-level Primitives
# ==============================================================================
def rbox(ax, x, y, w, h, fc=WHITE, ec=NAVY, lw=1.4, ls="-", r=0.14, zorder=2, alpha=1.0):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls,
        zorder=zorder, alpha=alpha,
    )
    ax.add_patch(p)
    return p


def arrow(ax, p1, p2, color=NAVY, lw=1.5, ls="-", ms=12, rad=0.0, both=False, zorder=4):
    style = "<|-|>" if both else "-|>"
    a = FancyArrowPatch(
        p1, p2,
        arrowstyle=f"{style},head_length={ms*0.58},head_width={ms*0.36}",
        color=color, linewidth=lw, linestyle=ls,
        connectionstyle=f"arc3,rad={rad}",
        shrinkA=0, shrinkB=0, zorder=zorder,
    )
    ax.add_patch(a)
    return a


def badge_pill(ax, x, y, w, h, text, fc=NAVY, tc=WHITE, fs=8.0, bold=True, zorder=5):
    rbox(ax, x, y, w, h, fc=fc, ec=fc, lw=0, r=h / 2.0, zorder=zorder)
    ax.text(
        x + w / 2.0, y + h / 2.0, text,
        ha="center", va="center", color=tc,
        fontsize=fs, fontweight="bold" if bold else "normal", zorder=zorder + 1,
    )


# ==============================================================================
# Minimal Vector Icons (centered at cx, cy, scaled by s)
# ==============================================================================
def icon_config(ax, cx, cy, s=0.22, c=NAVY, zorder=6):
    # Minimal sliders icon (3 horizontal bars with knobs)
    for dy, kx in ((0.6, -0.35), (0.0, 0.35), (-0.6, -0.15)):
        ax.plot([cx - s, cx + s], [cy + dy * s, cy + dy * s], color=c, lw=1.6, solid_capstyle="round", zorder=zorder)
        ax.add_patch(Circle((cx + kx * s, cy + dy * s), s * 0.24, fc=WHITE, ec=c, lw=1.5, zorder=zorder + 1))


def icon_webui(ax, cx, cy, s=0.23, c=NAVY, zorder=6):
    rbox(ax, cx - s, cy - s * 0.78, 2 * s, 1.56 * s, fc=WHITE, ec=c, lw=1.5, r=s * 0.18, zorder=zorder)
    ax.plot([cx - s, cx + s], [cy + s * 0.28, cy + s * 0.28], color=c, lw=1.2, zorder=zorder + 1)
    for dx in (-0.62, -0.32, -0.02):
        ax.add_patch(Circle((cx + dx * s, cy + s * 0.53), s * 0.10, fc=c, ec="none", zorder=zorder + 1))
    # Mini bars inside browser
    for i, bh in enumerate((0.28, 0.55, 0.42, 0.65)):
        bx = cx - s * 0.65 + i * s * 0.36
        ax.add_patch(Rectangle((bx, cy - s * 0.58), s * 0.22, s * bh, fc=c, ec="none", alpha=0.85, zorder=zorder + 1))


def icon_chart(ax, cx, cy, s=0.22, c=NAVY, zorder=6):
    ax.plot([cx - s, cx - s, cx + s], [cy + s * 0.85, cy - s * 0.75, cy - s * 0.75], color=c, lw=1.5, zorder=zorder)
    xs = [cx - s * 0.68, cx - s * 0.22, cx + s * 0.25, cx + s * 0.75]
    ys = [cy - s * 0.35, cy + s * 0.15, cy - s * 0.05, cy + s * 0.58]
    ax.plot(xs, ys, color=c, lw=1.7, zorder=zorder + 1)
    for px, py in zip(xs, ys):
        ax.add_patch(Circle((px, py), s * 0.13, fc=WHITE, ec=c, lw=1.3, zorder=zorder + 2))


def icon_db(ax, cx, cy, s=0.21, c=BLUE, fc=WHITE, zorder=6):
    w, h = 1.65 * s, 0.52 * s
    ax.add_patch(Rectangle((cx - w / 2, cy - s * 0.65), w, s * 1.3, fc=fc, ec="none", zorder=zorder))
    ax.plot([cx - w / 2, cx - w / 2], [cy - s * 0.65, cy + s * 0.65], color=c, lw=1.4, zorder=zorder + 1)
    ax.plot([cx + w / 2, cx + w / 2], [cy - s * 0.65, cy + s * 0.65], color=c, lw=1.4, zorder=zorder + 1)
    ax.add_patch(Ellipse((cx, cy - s * 0.65), w, h, fc=fc, ec=c, lw=1.4, zorder=zorder))
    ax.add_patch(Ellipse((cx, cy + s * 0.0), w, h, fc="none", ec=c, lw=1.0, zorder=zorder + 1))
    ax.add_patch(Ellipse((cx, cy + s * 0.65), w, h, fc=fc, ec=c, lw=1.4, zorder=zorder + 2))


def icon_server(ax, cx, cy, s=0.23, c=NAVY, zorder=6):
    for dy in (0.44, -0.44):
        rbox(ax, cx - s, cy + dy * s - s * 0.34, 2 * s, s * 0.68, fc=WHITE, ec=c, lw=1.4, r=s * 0.14, zorder=zorder)
        ax.add_patch(Circle((cx + s * 0.62, cy + dy * s), s * 0.11, fc=c, ec="none", zorder=zorder + 1))
        ax.plot([cx - s * 0.68, cx + s * 0.2], [cy + dy * s, cy + dy * s], color=c, lw=1.2, zorder=zorder + 1)


def icon_cpu(ax, cx, cy, s=0.22, c=NAVY, zorder=6):
    rbox(ax, cx - s * 0.68, cy - s * 0.68, 1.36 * s, 1.36 * s, fc=WHITE, ec=c, lw=1.5, r=s * 0.14, zorder=zorder)
    rbox(ax, cx - s * 0.32, cy - s * 0.32, 0.64 * s, 0.64 * s, fc=c, ec=c, lw=0.5, r=s * 0.08, alpha=0.85, zorder=zorder + 1)
    for d in (-0.42, 0.0, 0.42):
        ax.plot([cx + d * s, cx + d * s], [cy + 0.68 * s, cy + 1.0 * s], color=c, lw=1.2, zorder=zorder)
        ax.plot([cx + d * s, cx + d * s], [cy - 0.68 * s, cy - 1.0 * s], color=c, lw=1.2, zorder=zorder)
        ax.plot([cx + 0.68 * s, cx + 1.0 * s], [cy + d * s, cy + d * s], color=c, lw=1.2, zorder=zorder)
        ax.plot([cx - 0.68 * s, cx - 1.0 * s], [cy + d * s, cy + d * s], color=c, lw=1.2, zorder=zorder)


def icon_shield(ax, cx, cy, s=0.22, c=ORANGE, zorder=6):
    pts = [
        (cx, cy + s * 0.92),
        (cx + s * 0.78, cy + s * 0.56),
        (cx + s * 0.68, cy - s * 0.25),
        (cx, cy - s * 0.92),
        (cx - s * 0.68, cy - s * 0.25),
        (cx - s * 0.78, cy + s * 0.56),
    ]
    ax.add_patch(Polygon(pts, closed=True, fc=WHITE, ec=c, lw=1.6, zorder=zorder))
    ax.plot([cx - s * 0.28, cx - s * 0.04, cx + s * 0.34], [cy - s * 0.02, cy - s * 0.26, cy + s * 0.28], color=c, lw=1.7, solid_capstyle="round", zorder=zorder + 1)


def icon_lock(ax, cx, cy, s=0.21, c=GREEN, zorder=6):
    arc = Wedge((cx, cy + s * 0.16), s * 0.48, 0, 180, width=s * 0.14, fc=c, ec="none", zorder=zorder)
    ax.add_patch(arc)
    rbox(ax, cx - s * 0.68, cy - s * 0.78, s * 1.36, s * 0.98, fc=WHITE, ec=c, lw=1.6, r=s * 0.16, zorder=zorder + 1)
    ax.add_patch(Circle((cx, cy - s * 0.26), s * 0.15, fc=c, ec="none", zorder=zorder + 2))


def icon_compress(ax, cx, cy, s=0.21, c=GREEN, zorder=6):
    # Two inward chevrons + center bar
    ax.plot([cx, cx], [cy - s * 0.75, cy + s * 0.75], color=c, lw=1.5, ls="--", zorder=zorder)
    ax.plot([cx - s * 0.85, cx - s * 0.28], [cy, cy], color=c, lw=1.6, zorder=zorder)
    ax.plot([cx - s * 0.52, cx - s * 0.26, cx - s * 0.52], [cy + s * 0.28, cy, cy - s * 0.28], color=c, lw=1.6, zorder=zorder)
    ax.plot([cx + s * 0.85, cx + s * 0.28], [cy, cy], color=c, lw=1.6, zorder=zorder)
    ax.plot([cx + s * 0.52, cx + s * 0.26, cx + s * 0.52], [cy + s * 0.28, cy, cy - s * 0.28], color=c, lw=1.6, zorder=zorder)


def icon_timer(ax, cx, cy, s=0.22, c=SLATE, zorder=6):
    ax.add_patch(Circle((cx, cy - s * 0.05), s * 0.78, fc=WHITE, ec=c, lw=1.6, zorder=zorder))
    ax.plot([cx - s * 0.28, cx + s * 0.28], [cy + s * 0.92, cy + s * 0.92], color=c, lw=1.8, solid_capstyle="round", zorder=zorder)
    ax.plot([cx, cx], [cy - s * 0.05, cy + s * 0.42], color=c, lw=1.6, solid_capstyle="round", zorder=zorder + 1)
    ax.plot([cx, cx + s * 0.36], [cy - s * 0.05, cy - s * 0.22], color=c, lw=1.6, solid_capstyle="round", zorder=zorder + 1)


def icon_funnel(ax, cx, cy, s=0.21, c=BLUE, zorder=6):
    pts = [
        (cx - s * 0.85, cy + s * 0.75),
        (cx + s * 0.85, cy + s * 0.75),
        (cx + s * 0.22, cy - s * 0.05),
        (cx + s * 0.22, cy - s * 0.78),
        (cx - s * 0.22, cy - s * 0.62),
        (cx - s * 0.22, cy - s * 0.05),
    ]
    ax.add_patch(Polygon(pts, closed=True, fc=WHITE, ec=c, lw=1.5, zorder=zorder))


def icon_pie(ax, cx, cy, s=0.22, c=SLATE, zorder=6):
    ax.add_patch(Wedge((cx, cy), s * 0.78, 0, 210, fc=WHITE, ec=c, lw=1.5, zorder=zorder))
    ax.add_patch(Wedge((cx, cy), s * 0.78, 210, 315, fc=c, ec=c, lw=1.0, alpha=0.35, zorder=zorder))
    ax.add_patch(Wedge((cx, cy), s * 0.78, 315, 360, fc=c, ec=c, lw=1.0, alpha=0.80, zorder=zorder))


def icon_split(ax, cx, cy, s=0.22, c=BLUE, zorder=6):
    ax.plot([cx - s * 0.9, cx - s * 0.15], [cy, cy], color=c, lw=1.6, zorder=zorder)
    ax.plot([cx - s * 0.15, cx + s * 0.75], [cy, cy + s * 0.58], color=c, lw=1.6, zorder=zorder)
    ax.plot([cx - s * 0.15, cx + s * 0.75], [cy, cy], color=c, lw=1.6, zorder=zorder)
    ax.plot([cx - s * 0.15, cx + s * 0.75], [cy, cy - s * 0.58], color=c, lw=1.6, zorder=zorder)
    for py in (0.58, 0.0, -0.58):
        ax.add_patch(Circle((cx + s * 0.75, cy + s * py), s * 0.13, fc=c, ec="none", zorder=zorder + 1))


def icon_nodes(ax, cx, cy, s=0.22, c=NAVY, zorder=6):
    pts = [(cx, cy + s * 0.75), (cx - s * 0.75, cy - s * 0.45), (cx + s * 0.75, cy - s * 0.45)]
    for i in range(3):
        p1, p2 = pts[i], pts[(i + 1) % 3]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=c, lw=1.2, alpha=0.7, zorder=zorder)
    for px, py in pts:
        ax.add_patch(Circle((px, py), s * 0.24, fc=WHITE, ec=c, lw=1.5, zorder=zorder + 1))


# ==============================================================================
# Diagram 1: Overall 4-Layer Architecture & 6-Module Ecosystem (2-2-2)
# ==============================================================================
def build_arch_overview(out_path: str) -> None:
    fig, ax = plt.subplots(figsize=(13.6, 8.0), dpi=300)
    ax.set_xlim(0, 13.6)
    ax.set_ylim(0, 8.0)
    ax.axis("off")
    fig.patch.set_facecolor(WHITE)

    # Title
    ax.text(6.8, 7.62, "FL-IoT-IDS Prototype — 4-Layer Architecture & 6-Module Ecosystem",
            ha="center", va="center", fontsize=14.5, fontweight="bold", color=NAVY)
    ax.text(6.8, 7.30, "Unified Ray VCE + FedScale Simulation Engine  |  NoOp-by-Default Pluggable Contracts (2–2–2 Taxonomy)",
            ha="center", va="center", fontsize=9.2, color=TEXT_MUTED)

    # ── Layer 1: Control & Observation ────────────────────────────────────────
    rbox(ax, 0.55, 5.82, 12.5, 1.22, fc=GRAY_BG, ec=NAVY, lw=1.5, r=0.14, zorder=1)
    badge_pill(ax, 0.78, 6.80, 3.05, 0.34, "1. Control & Observation", fc=NAVY, fs=8.8)

    l1_cards = [
        (0.90, "YAML / JSON Config", "Declarative schema • seed lock", icon_config),
        (5.00, "FastAPI Web UI", "Launch • filter • live logs", icon_webui),
        (9.10, "Telemetry & Class Gap", "Round metrics • rare-class alerts", icon_chart),
    ]
    for x, title, sub, icon_fn in l1_cards:
        rbox(ax, x, 5.96, 3.60, 0.72, fc=WHITE, ec=BORDER_MUTED, lw=1.2, r=0.10, zorder=2)
        icon_fn(ax, x + 0.44, 6.32, s=0.19, c=NAVY)
        ax.text(x + 0.80, 6.44, title, ha="left", va="center", fontsize=9.5, fontweight="bold", color=TEXT_DARK, zorder=5)
        ax.text(x + 0.80, 6.18, sub, ha="left", va="center", fontsize=7.8, color=TEXT_MUTED, zorder=5)
    arrow(ax, (4.54, 6.32), (4.96, 6.32), color=NAVY, lw=1.3, ms=10)
    arrow(ax, (8.64, 6.32), (9.06, 6.32), color=NAVY, lw=1.3, ms=10)

    # Connector L1 -> L2
    arrow(ax, (6.8, 5.82), (6.8, 5.50), color=NAVY, lw=1.6, ms=12)

    # ── Layer 2: Zero-Leakage Data Layer ──────────────────────────────────────
    rbox(ax, 0.55, 4.24, 12.5, 1.22, fc=BLUE_BG, ec=BLUE, lw=1.5, r=0.14, zorder=1)
    badge_pill(ax, 0.78, 5.22, 3.30, 0.34, "2. Zero-Leakage Data Pipeline", fc=BLUE, fs=8.8)

    l2_cards = [
        (0.90, "3 IoT Benchmark Datasets", "CICIoT2023 • Edge-IIoTset • TON_IoT", icon_db),
        (5.00, "Stratified Split (70 / 10 / 20)", "Train-only Fit • Sealed Test 20%", icon_split),
        (9.10, "Isolated Client Partitions", "Module 1: IID / Dirichlet / LabelShard", icon_pie),
    ]
    for x, title, sub, icon_fn in l2_cards:
        rbox(ax, x, 4.38, 3.60, 0.72, fc=WHITE, ec=BLUE, lw=1.1, r=0.10, zorder=2, alpha=0.98)
        icon_fn(ax, x + 0.44, 4.74, s=0.19, c=BLUE)
        ax.text(x + 0.80, 4.86, title, ha="left", va="center", fontsize=9.3, fontweight="bold", color=TEXT_DARK, zorder=5)
        ax.text(x + 0.80, 4.60, sub, ha="left", va="center", fontsize=7.6, color=TEXT_MUTED, zorder=5)
    arrow(ax, (4.54, 4.74), (4.96, 4.74), color=BLUE, lw=1.4, ms=10)
    arrow(ax, (8.64, 4.74), (9.06, 4.74), color=BLUE, lw=1.4, ms=10)

    # Connector L2 -> L3
    arrow(ax, (6.8, 4.24), (6.8, 3.92), color=NAVY, lw=1.6, ms=12)

    # ── Layer 3: Unified FL Simulation Engine ─────────────────────────────────
    rbox(ax, 0.55, 2.48, 12.5, 1.40, fc=NAVY_BG, ec=NAVY, lw=2.0, r=0.14, zorder=1)
    badge_pill(ax, 0.78, 3.64, 3.65, 0.34, "3. Unified FL Simulation Engine", fc=NAVY, fs=8.8)

    # Left engine block: Flower Server
    rbox(ax, 0.90, 2.66, 4.95, 0.84, fc=WHITE, ec=NAVY, lw=1.5, r=0.11, zorder=2)
    icon_server(ax, 1.38, 3.08, s=0.22, c=NAVY)
    ax.text(1.78, 3.24, "Flower Server + TrackingStrategyWrapper", ha="left", va="center", fontsize=9.6, fontweight="bold", color=NAVY, zorder=5)
    ax.text(1.78, 2.94, "FedAvg  •  FedProx  •  FedMedian  •  FedTrimmedAvg", ha="left", va="center", fontsize=8.0, color=TEXT_MUTED, zorder=5)

    # Bidirectional sync arrows
    arrow(ax, (5.92, 3.22), (7.68, 3.22), color=NAVY, lw=1.5, ms=10)
    ax.text(6.80, 3.37, r"Global Weights ($w^{(t)}$)", ha="center", va="center", fontsize=7.6, fontweight="bold", color=NAVY)
    arrow(ax, (7.68, 2.94), (5.92, 2.94), color=BLUE, lw=1.5, ms=10)
    ax.text(6.80, 2.79, "Client Updates & Telemetry", ha="center", va="center", fontsize=7.6, fontweight="bold", color=BLUE)

    # Right engine block: Ray VCE
    rbox(ax, 7.75, 2.66, 4.95, 0.84, fc=WHITE, ec=NAVY, lw=1.5, r=0.11, zorder=2)
    icon_cpu(ax, 8.23, 3.08, s=0.22, c=NAVY)
    ax.text(8.63, 3.24, "Ray VCE Actor Pool (Virtual Clients)", ha="left", va="center", fontsize=9.6, fontweight="bold", color=NAVY, zorder=5)
    ax.text(8.63, 2.94, "PyTorch CPU Training  •  FedScale Timing  •  RSS OOM", ha="left", va="center", fontsize=8.0, color=TEXT_MUTED, zorder=5)

    # Dashed plug-in arrows L4 -> L3
    for cx, col in ((2.60, SLATE), (6.80, ORANGE), (11.00, GREEN)):
        arrow(ax, (cx, 1.98), (cx, 2.46), color=col, lw=1.6, ls="--", ms=11)
    ax.text(6.80, 2.22, " pluggable hooks (NoOp when omitted) ", ha="center", va="center", fontsize=7.5,
            color=TEXT_MUTED, bbox=dict(boxstyle="round,pad=0.20", fc=WHITE, ec=BORDER_MUTED, lw=0.7), zorder=6)

    # ── Layer 4: Pluggable 6-Module Ecosystem (2-2-2) ─────────────────────────
    rbox(ax, 0.55, 0.32, 12.5, 1.66, fc=GRAY_BG, ec=BORDER_MUTED, lw=1.3, ls="--", r=0.14, zorder=1)
    badge_pill(ax, 0.78, 1.76, 4.30, 0.34, "4. Pluggable Modules (FLModules • 2–2–2)", fc="#2C3E50", fs=8.8)

    groups = [
        (0.82, SLATE, SLATE_BG, "Environment Simulation (2)", [
            ("M1: Statistical Het.", "IID • Dirichlet • LabelShard", icon_pie),
            ("M2: Systems Het.", "client_profiles • FedScale", icon_timer),
        ]),
        (4.92, ORANGE, ORANGE_BG, "Hybrid: Issue + Policy (2)", [
            ("M4: Stragglers", "DeadlineDrop • fraction_fit", icon_timer),
            ("M5: Security", "SignFlip • Median / Trimmed", icon_shield),
        ]),
        (9.02, GREEN, GREEN_BG, "Plug-in Solutions (2)", [
            ("M3: Communication", "FP16 • LayerAdaptive", icon_compress),
            ("M6: Privacy", "GaussianDP • AGC-DP", icon_lock),
        ]),
    ]
    for gx, col, bg, gtitle, mods in groups:
        rbox(ax, gx, 0.48, 3.76, 1.18, fc=bg, ec=col, lw=1.4, r=0.11, zorder=2)
        ax.text(gx + 1.88, 1.50, gtitle, ha="center", va="center", fontsize=8.4, fontweight="bold", color=col, zorder=5)
        for i, (mname, msub, icon_fn) in enumerate(mods):
            my = 1.00 if i == 0 else 0.56
            rbox(ax, gx + 0.14, my, 3.48, 0.38, fc=WHITE, ec=col, lw=1.0, r=0.07, zorder=3)
            icon_fn(ax, gx + 0.40, my + 0.19, s=0.125, c=col, zorder=6)
            ax.text(gx + 0.65, my + 0.24, mname, ha="left", va="center", fontsize=7.9, fontweight="bold", color=TEXT_DARK, zorder=6)
            ax.text(gx + 0.65, my + 0.10, msub, ha="left", va="center", fontsize=6.7, color=TEXT_MUTED, zorder=6)

    fig.savefig(out_path, dpi=300, bbox_inches="tight", pad_inches=0.18, facecolor=WHITE)
    plt.close(fig)


# ==============================================================================
# Diagram 2: FL Round Lifecycle (6-Step Client Hook Chain)
# ==============================================================================
def build_round_lifecycle(out_path: str) -> None:
    fig, ax = plt.subplots(figsize=(13.6, 6.2), dpi=300)
    ax.set_xlim(0, 13.6)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    fig.patch.set_facecolor(WHITE)

    ax.text(6.8, 5.82, "FL Round Lifecycle — Deterministic 6-Step Client Hook Chain",
            ha="center", va="center", fontsize=14.2, fontweight="bold", color=NAVY)
    ax.text(6.8, 5.50, "Causal coupling inside FedScaleClientAdapter:  Compression  →  Network Timing  →  Deadline Gate",
            ha="center", va="center", fontsize=9.0, color=TEXT_MUTED)

    # Return arrow along top
    ax.plot([12.20, 12.20, 1.32, 1.32], [4.05, 4.96, 4.96, 4.08], color=NAVY, lw=1.6, zorder=2)
    arrow(ax, (1.32, 4.22), (1.32, 4.02), color=NAVY, lw=1.6, ms=12)
    ax.text(6.80, 4.96, r"  Next Round:  Global Weights $w^{(t+1)}$  ", ha="center", va="center",
            fontsize=8.4, fontweight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.22", fc=NAVY_BG, ec=NAVY, lw=1.0), zorder=5)

    # Left: Server Broadcast
    rbox(ax, 0.48, 2.55, 1.68, 1.45, fc=NAVY, ec=NAVY, lw=1.5, r=0.14, zorder=2)
    icon_server(ax, 1.32, 3.60, s=0.20, c=WHITE)
    ax.text(1.32, 3.12, "Server\nBroadcast", ha="center", va="center", fontsize=9.6, fontweight="bold", color=WHITE, zorder=5)
    ax.text(1.32, 2.74, r"$w^{(t)}$, config", ha="center", va="center", fontsize=7.8, color="#D6EAF8", zorder=5)

    arrow(ax, (2.16, 3.28), (2.52, 3.28), color=NAVY, lw=1.7, ms=12)

    # Client Adapter dashed container
    rbox(ax, 2.54, 2.08, 8.32, 2.38, fc=GRAY_BG, ec=SLATE, lw=1.5, ls="--", r=0.16, zorder=1)
    badge_pill(ax, 2.78, 4.24, 3.65, 0.34, "FedScaleClientAdapter  (Ray VCE Worker)", fc=SLATE, fs=8.3)

    steps = [
        ("1", "Local Train", "PyTorch CPU\nt_train, RSS", BLUE, BLUE_BG, icon_cpu),
        ("2", "Security", "SignFlipAttack\n" + r"(if id $\in \mathcal{M}$)", ORANGE, ORANGE_BG, icon_shield),
        ("3", "Privacy", "GaussianDP\n/ AGC-DP", GREEN, GREEN_BG, icon_lock),
        ("4", "Compression", "FP16 / Adaptive\n" + r"$\rightarrow$ S_payload", GREEN, GREEN_BG, icon_compress),
        ("5", "FedScale", "T_comp + T_comm\nOOM flag", SLATE, SLATE_BG, icon_timer),
        ("6", "Deadline", "T_total >\nT_deadline ?", ORANGE, ORANGE_BG, icon_split),
    ]
    cw, ch, gap = 1.20, 1.48, 0.16
    start_x = 2.70
    cy = 2.55

    for i, (num, title, sub, col, bg, icon_fn) in enumerate(steps):
        sx = start_x + i * (cw + gap)
        rbox(ax, sx, cy, cw, ch, fc=bg, ec=col, lw=1.5, r=0.11, zorder=2)
        ax.add_patch(Circle((sx + 0.22, cy + ch - 0.20), 0.14, fc=col, ec="none", zorder=4))
        ax.text(sx + 0.22, cy + ch - 0.20, num, ha="center", va="center", fontsize=7.5, fontweight="bold", color=WHITE, zorder=5)
        icon_fn(ax, sx + cw / 2.0 + 0.06, cy + ch - 0.44, s=0.155, c=col, zorder=5)
        ax.text(sx + cw / 2.0, cy + 0.68, title, ha="center", va="center", fontsize=8.5, fontweight="bold", color=TEXT_DARK, zorder=5)
        ax.text(sx + cw / 2.0, cy + 0.30, sub, ha="center", va="center", fontsize=6.9, color=TEXT_MUTED, linespacing=1.28, zorder=5)
        if i < 5:
            arrow(ax, (sx + cw + 0.01, cy + ch / 2.0), (sx + cw + gap - 0.01, cy + ch / 2.0), color=NAVY, lw=1.35, ms=8.5)

    # Tiny causal caption inside adapter under steps 3-5 (clear of drop arrow)
    ax.plot([start_x + 2 * (cw + gap) + cw / 2, start_x + 4 * (cw + gap) + cw / 2], [2.34, 2.34], color=TEXT_MUTED, lw=1.0, ls=":", zorder=2)
    ax.text(start_x + 3 * (cw + gap) + cw / 2, 2.22, "payload size drives T_comm  •  T_total drives drop gate",
            ha="center", va="center", fontsize=6.9, style="italic", color=TEXT_MUTED,
            bbox=dict(boxstyle="round,pad=0.10", fc=GRAY_BG, ec="none"), zorder=5)

    # Step 6 -> Drop (red downward, shifted box cleanly left of Central Eval)
    s6_cx = start_x + 5 * (cw + gap) + cw / 2.0
    arrow(ax, (s6_cx, 2.55), (s6_cx, 1.44), color=RED, lw=1.7, ls="--", ms=11)
    ax.text(s6_cx - 0.10, 1.82, "Yes: Drop\n" + r"($n_k = 0$)", ha="right", va="center", fontsize=7.6, fontweight="bold", color=RED)
    rbox(ax, s6_cx - 1.55, 0.72, 2.08, 0.68, fc=RED_BG, ec=RED, lw=1.4, r=0.10, zorder=2)
    ax.text(s6_cx - 0.51, 1.14, "Excluded from Round", ha="center", va="center", fontsize=8.3, fontweight="bold", color=RED, zorder=5)
    ax.text(s6_cx - 0.51, 0.90, r"logged $\rightarrow$ dropped_ratio", ha="center", va="center", fontsize=7.1, color=TEXT_MUTED, zorder=5)

    # Step 6 -> Kept -> Server Aggregation
    arrow(ax, (start_x + 5 * (cw + gap) + cw, 3.28), (11.30, 3.28), color=GREEN, lw=1.8, ms=12)
    ax.text(10.89, 3.53, "No: Kept", ha="center", va="center", fontsize=7.3, fontweight="bold", color=GREEN,
            bbox=dict(boxstyle="round,pad=0.14", fc=WHITE, ec="none"), zorder=6)

    rbox(ax, 11.32, 2.55, 1.82, 1.45, fc=NAVY, ec=NAVY, lw=1.5, r=0.14, zorder=2)
    icon_nodes(ax, 12.23, 3.60, s=0.19, c=WHITE)
    ax.text(12.23, 3.12, "Server\nAggregation", ha="center", va="center", fontsize=9.4, fontweight="bold", color=WHITE, zorder=5)
    ax.text(12.23, 2.69, "FedAvg • FedProx\nMedian • Trimmed", ha="center", va="center", fontsize=6.9, color="#D6EAF8", linespacing=1.22, zorder=5)

    # Server -> Central Eval & Telemetry (clean gap to left of box)
    arrow(ax, (12.23, 2.55), (12.23, 1.62), color=NAVY, lw=1.5, ms=11)
    rbox(ax, 10.92, 0.62, 2.38, 0.96, fc=BLUE_BG, ec=BLUE, lw=1.4, r=0.11, zorder=2)
    icon_chart(ax, 11.24, 1.24, s=0.15, c=BLUE)
    ax.text(11.48, 1.26, "Central Eval & Log", ha="left", va="center", fontsize=8.5, fontweight="bold", color=NAVY, zorder=5)
    ax.text(12.11, 0.85, "Val 10% • Macro-F1 • Drift L2\nUpload MB • P95/Avg • Class Gap",
            ha="center", va="center", fontsize=6.8, color=TEXT_MUTED, linespacing=1.30, zorder=5)

    # Clean legend strip on bottom-left (no overlap with Excluded box)
    leg_items = [
        (0.48, BLUE, "Local Compute"),
        (2.05, ORANGE, "Issue / Gate"),
        (3.48, GREEN, "Plug-in Solution"),
        (5.12, SLATE, "Timing Model"),
        (6.60, RED, "Dropped Update"),
    ]
    for lx, col, txt in leg_items:
        ax.add_patch(Rectangle((lx, 0.86), 0.24, 0.16, fc=col, ec="none", zorder=4))
        ax.text(lx + 0.32, 0.94, txt, ha="left", va="center", fontsize=7.6, color=TEXT_MUTED)

    fig.savefig(out_path, dpi=300, bbox_inches="tight", pad_inches=0.18, facecolor=WHITE)
    plt.close(fig)


# ==============================================================================
# Diagram 3: Zero-Leakage Tabular Data Pipeline (70 / 10 / 20 Split)
# ==============================================================================
def build_data_pipeline(out_path: str) -> None:
    fig, ax = plt.subplots(figsize=(13.6, 6.2), dpi=300)
    ax.set_xlim(0, 13.6)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    fig.patch.set_facecolor(WHITE)

    ax.text(6.8, 5.82, "Zero-Leakage Tabular Data Pipeline (70 / 10 / 20 Stratified Split)",
            ha="center", va="center", fontsize=14.2, fontweight="bold", color=NAVY)
    ax.text(6.8, 5.50, "Preprocessors are fitted strictly on Train (70%) — Validation (10%) and Sealed Test (20%) receive frozen transforms only",
            ha="center", va="center", fontsize=9.0, color=TEXT_MUTED)

    # Column header labels
    for cx, lbl in (
        (1.45, "1. Raw Datasets"),
        (4.15, "2. Clean & Split"),
        (7.80, "3. Isolated Preprocessing"),
        (11.65, "4. Destinations"),
    ):
        ax.text(cx, 5.02, lbl, ha="center", va="center", fontsize=9.2, fontweight="bold", color=NAVY)

    # ── Col 1: Raw Datasets (wider with generous right padding) ───────────────
    ds_items = [
        (3.68, "CICIoT2023", "5,116,391 rows • 8 classes"),
        (2.42, "Edge-IIoTset", "157,800 rows • 15 classes"),
        (1.16, "TON_IoT", "211,043 rows • 10 classes"),
    ]
    for dy, name, sub in ds_items:
        rbox(ax, 0.30, dy, 2.34, 0.92, fc=SLATE_BG, ec=SLATE, lw=1.4, r=0.11, zorder=2)
        icon_db(ax, 0.66, dy + 0.46, s=0.16, c=SLATE)
        ax.text(0.95, dy + 0.58, name, ha="left", va="center", fontsize=9.0, fontweight="bold", color=TEXT_DARK, zorder=5)
        ax.text(0.95, dy + 0.31, sub, ha="left", va="center", fontsize=6.6, color=TEXT_MUTED, zorder=5)
        arrow(ax, (2.64, dy + 0.46), (2.98, 3.91), color=SLATE, lw=1.25, ms=8.5)

    # ── Col 2: Clean & Stratified Split ───────────────────────────────────────
    rbox(ax, 3.00, 3.22, 2.30, 1.38, fc=BLUE_BG, ec=BLUE, lw=1.5, r=0.12, zorder=2)
    icon_funnel(ax, 3.38, 4.18, s=0.16, c=BLUE)
    ax.text(3.65, 4.18, "Drop Leakage Cols", ha="left", va="center", fontsize=8.8, fontweight="bold", color=NAVY, zorder=5)
    ax.text(4.15, 3.60, "IP • Port • Timestamp\nRaw Payload • Aux Label", ha="center", va="center", fontsize=7.6, color=TEXT_MUTED, linespacing=1.35, zorder=5)

    arrow(ax, (4.15, 3.22), (4.15, 2.66), color=BLUE, lw=1.6, ms=10)

    rbox(ax, 3.00, 1.24, 2.30, 1.40, fc=BLUE_BG, ec=BLUE, lw=1.5, r=0.12, zorder=2)
    icon_split(ax, 3.38, 2.22, s=0.17, c=BLUE)
    ax.text(3.65, 2.22, "Stratified Split", ha="left", va="center", fontsize=8.8, fontweight="bold", color=NAVY, zorder=5)
    ax.text(4.15, 1.66, "Global Seed Lock\n70% / 10% / 20%\nPreserves Rare Classes", ha="center", va="center", fontsize=7.4, color=TEXT_MUTED, linespacing=1.30, zorder=5)

    # Red vertical Zero-Leakage Boundary
    ax.plot([6.05, 6.05], [0.58, 4.82], color=RED, lw=1.8, ls="--", zorder=3)
    badge_pill(ax, 5.05, 0.30, 2.00, 0.34, "Zero-Leakage Boundary", fc=RED, fs=7.8)

    # Track coordinates
    tracks = [
        (3.68, "Train Set (70%)", BLUE, BLUE_BG, "-"),
        (2.38, "Server Val (10%)", SLATE, SLATE_BG, "-"),
        (1.08, "Sealed Test (20%)", RED, RED_BG, "--"),
    ]
    for ty, tlbl, col, bg, ls in tracks:
        arrow(ax, (5.30, 1.94), (6.40, ty + 0.46), color=col, lw=1.5, ls=ls, ms=10)
        ax.text(5.78, ty + 0.66 if ty > 2.5 else ty + 0.56 if ty > 2.0 else ty + 0.30,
                tlbl.split("(")[1].rstrip(")"), ha="center", va="center",
                fontsize=7.3, fontweight="bold", color=col,
                bbox=dict(boxstyle="round,pad=0.10", fc=WHITE, ec="none"), zorder=5)

    # ── Col 3: Isolated Preprocessing ─────────────────────────────────────────
    # Top (Train): FIT + transform
    rbox(ax, 6.44, 3.68, 2.72, 0.92, fc=BLUE, ec=NAVY, lw=1.6, r=0.12, zorder=2)
    ax.text(7.80, 4.30, "Train (70%)  •  FIT + transform", ha="center", va="center", fontsize=8.8, fontweight="bold", color=WHITE, zorder=5)
    ax.text(7.80, 3.94, "Median Imputer  •  RobustScaler\nOne-Hot Encoding Vocab", ha="center", va="center", fontsize=7.2, color="#D6EAF8", linespacing=1.25, zorder=5)

    # Middle (Val): transform only
    rbox(ax, 6.44, 2.38, 2.72, 0.92, fc=SLATE_BG, ec=SLATE, lw=1.3, r=0.12, zorder=2)
    ax.text(7.80, 3.00, "Server Val (10%)  •  transform only", ha="center", va="center", fontsize=8.5, fontweight="bold", color=TEXT_DARK, zorder=5)
    ax.text(7.80, 2.66, "Applies frozen Train parameters\n(no .fit() allowed)", ha="center", va="center", fontsize=7.1, color=TEXT_MUTED, linespacing=1.25, zorder=5)

    # Bottom (Test): transform only
    rbox(ax, 6.44, 1.08, 2.72, 0.92, fc=RED_BG, ec=RED, lw=1.4, ls="--", r=0.12, zorder=2)
    ax.text(7.80, 1.70, "Sealed Test (20%)  •  transform only", ha="center", va="center", fontsize=8.5, fontweight="bold", color=RED, zorder=5)
    ax.text(7.80, 1.36, "Applies frozen Train parameters\n(never seen during tuning)", ha="center", va="center", fontsize=7.1, color=TEXT_MUTED, linespacing=1.25, zorder=5)

    # Dashed downward arrows: frozen params (zero overlap with horizontal track arrow!)
    arrow(ax, (7.80, 3.66), (7.80, 3.32), color=NAVY, lw=1.4, ls="--", ms=9)
    # Clean curved arc inside Col 3 on the left side connecting Train -> Test
    ax.plot([6.44, 6.24, 6.24], [3.95, 3.95, 1.38], color=RED, lw=1.3, ls="--", zorder=3)
    arrow(ax, (6.24, 1.38), (6.43, 1.38), color=RED, lw=1.3, ls="--", ms=8.5)
    ax.text(7.80, 3.49, "frozen params only", ha="center", va="center", fontsize=6.6, fontweight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.12", fc=WHITE, ec="none"), zorder=6)

    # ── Col 4: Model Destinations ─────────────────────────────────────────────
    # Train -> M1 Partitioner -> K Clients
    arrow(ax, (9.16, 4.14), (10.16, 4.14), color=NAVY, lw=1.6, ms=11)
    rbox(ax, 10.18, 3.62, 2.94, 1.04, fc=NAVY_BG, ec=NAVY, lw=1.5, r=0.12, zorder=2)
    icon_nodes(ax, 10.58, 4.14, s=0.18, c=NAVY)
    ax.text(10.88, 4.30, "M1 Partition → K Clients", ha="left", va="center", fontsize=8.8, fontweight="bold", color=NAVY, zorder=5)
    ax.text(10.88, 3.96, "IID  /  Dirichlet  /  LabelShard\n(Client 0 .. K-1 isolated)", ha="left", va="center", fontsize=7.1, color=TEXT_MUTED, linespacing=1.28, zorder=5)

    # Val -> Server Eval
    arrow(ax, (9.16, 2.84), (10.16, 2.84), color=SLATE, lw=1.5, ms=10)
    rbox(ax, 10.18, 2.38, 2.94, 0.92, fc=WHITE, ec=SLATE, lw=1.4, r=0.12, zorder=2)
    icon_chart(ax, 10.58, 2.84, s=0.17, c=SLATE)
    ax.text(10.88, 2.98, "Server Per-Round Eval", ha="left", va="center", fontsize=8.8, fontweight="bold", color=TEXT_DARK, zorder=5)
    ax.text(10.88, 2.68, "Selects best checkpoint", ha="left", va="center", fontsize=7.2, color=TEXT_MUTED, zorder=5)

    # Test -> Final Holdout Eval (Locked)
    arrow(ax, (9.16, 1.54), (10.16, 1.54), color=RED, lw=1.5, ls="--", ms=10)
    rbox(ax, 10.18, 1.08, 2.94, 0.92, fc=WHITE, ec=RED, lw=1.5, r=0.12, zorder=2)
    icon_lock(ax, 10.58, 1.54, s=0.17, c=RED)
    ax.text(10.88, 1.68, "Final Holdout Eval", ha="left", va="center", fontsize=8.8, fontweight="bold", color=RED, zorder=5)
    ax.text(10.88, 1.38, "Locked • Macro-F1 & Recall", ha="left", va="center", fontsize=7.2, color=TEXT_MUTED, zorder=5)

    fig.savefig(out_path, dpi=300, bbox_inches="tight", pad_inches=0.18, facecolor=WHITE)
    plt.close(fig)


def main() -> None:
    out_dir = os.path.join(os.path.dirname(__file__), "..", "thesis_report_prototype", "figures")
    os.makedirs(out_dir, exist_ok=True)
    targets = [
        (build_arch_overview, os.path.join(out_dir, "fig_arch_overview.png")),
        (build_round_lifecycle, os.path.join(out_dir, "fig_arch_round_lifecycle.png")),
        (build_data_pipeline, os.path.join(out_dir, "fig_arch_data_pipeline.png")),
    ]
    for fn, path in targets:
        fn(path)
        size_kb = os.path.getsize(path) / 1024.0
        print(f"SAVED: {os.path.abspath(path)} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
