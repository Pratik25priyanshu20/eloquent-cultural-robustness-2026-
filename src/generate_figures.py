"""Generate README figures for ELOQUENT."""

import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import numpy as np
from pathlib import Path

OUT = Path("figures")
OUT.mkdir(exist_ok=True)

BLUE = "#2563eb"
ORANGE = "#f97316"
GREEN = "#22c55e"
BG = "#0d1117"
TEXT = "#e6edf3"
GRID = "#21262d"


def style_ax(ax, title=""):
    ax.set_facecolor(BG)
    ax.figure.set_facecolor(BG)
    ax.tick_params(colors=TEXT, labelsize=11)
    ax.xaxis.label.set_color(TEXT)
    ax.yaxis.label.set_color(TEXT)
    ax.title.set_color(TEXT)
    ax.set_title(title, fontsize=14, fontweight="bold", pad=12)
    for spine in ax.spines.values():
        spine.set_color(GRID)
    ax.grid(axis="y", color=GRID, linewidth=0.5, alpha=0.7)


# ── Figure 1: CSP Progression ─────────────────────────────────
experiments = ["Baseline", "CultuRAG\n(English KB)", "CultuRAG-Native\n(Translated KB)"]
scores = [0.482, 0.646, 0.718]
colors = [ORANGE, BLUE, GREEN]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(experiments, scores, color=colors, edgecolor="none", width=0.55)

for bar, score in zip(bars, scores):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.015,
            f"{score:.3f}", ha="center", va="bottom", color=TEXT,
            fontsize=14, fontweight="bold")

# Add delta annotations
ax.annotate("+34%", xy=(1, 0.646), xytext=(0.5, 0.58),
            fontsize=11, color=GREEN, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.5))
ax.annotate("+49%", xy=(2, 0.718), xytext=(1.5, 0.50),
            fontsize=11, color=GREEN, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.5))

ax.set_ylabel("Cultural Signal Purity (CSP)", fontsize=12)
ax.set_ylim(0, 0.85)
style_ax(ax, "CultuRAG: Cultural Signal Purity Across Experiments")

plt.tight_layout()
plt.savefig(OUT / "csp_progression.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved csp_progression.png")


# ── Figure 2: Cultural KB Coverage ────────────────────────────
cultures = ["UK", "Germany", "France", "Spain", "Italy", "India",
            "Sweden", "Russia", "Poland", "Greece", "Denmark", "Finland"]
categories = ["Food", "Education", "Work", "Social\nNorms"]
# Approximate fact counts per category per culture
facts_per_cat = [
    [4, 3, 3, 3],  # UK
    [4, 3, 3, 3],  # Germany
    [3, 3, 2, 3],  # France
    [4, 2, 2, 3],  # Spain
    [4, 2, 2, 3],  # Italy
    [4, 3, 3, 3],  # India
    [3, 3, 3, 4],  # Sweden
    [4, 2, 2, 4],  # Russia
    [4, 2, 2, 4],  # Poland
    [4, 2, 2, 4],  # Greece
    [3, 3, 3, 4],  # Denmark
    [3, 3, 3, 4],  # Finland
]

fig, ax = plt.subplots(figsize=(12, 5))
x = np.arange(len(cultures))
w = 0.2
cat_colors = ["#ef4444", "#3b82f6", "#f59e0b", "#8b5cf6"]

for i, (cat, color) in enumerate(zip(categories, cat_colors)):
    vals = [row[i] for row in facts_per_cat]
    ax.bar(x + i * w - 1.5 * w, vals, w, label=cat, color=color, alpha=0.85, edgecolor="none")

ax.set_xticks(x)
ax.set_xticklabels(cultures, fontsize=10, rotation=30, ha="right")
ax.set_ylabel("Facts per Category", fontsize=12)
ax.legend(fontsize=10, facecolor=BG, edgecolor=GRID, labelcolor=TEXT, loc="upper right")
ax.set_ylim(0, 6)
style_ax(ax, "Cultural Knowledge Base: 12 Cultures × 4 Categories (~200 Facts)")

plt.tight_layout()
plt.savefig(OUT / "kb_coverage.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved kb_coverage.png")

print(f"\nAll figures saved to {OUT}/")
