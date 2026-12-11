#!/usr/bin/env python3
"""Figure 1: schematic of neutral morphological masking (drawn, no data)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, RegularPolygon, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__)); FIG = os.path.join(HERE, "..", "figures")
A_COL, B_COL, K_EXP, K_BUR = "#c9daf2", "#f6d7b0", "#2b8a3e", "#9a9a9a"
plt.rcParams.update({"font.size": 7.5, "font.family": "DejaVu Sans"})
fig, axes = plt.subplots(1, 3, figsize=(6.7, 2.6), dpi=300)

def subunit_A(ax, bump):
    pts = [(0.5, 1), (2.0, 1), (2.0, 2.0)] + ([(2.45, 2.25), (2.45, 2.75), (2.0, 3.0)] if bump else []) + [(2.0, 4), (0.5, 4)]
    ax.add_patch(Polygon(pts, closed=True, fc=A_COL, ec="k", lw=0.8)); ax.text(1.2, 2.5, "A", fontsize=11, ha="center", va="center")

def subunit_B(ax, recess, x0):
    face = [(x0, 4), (x0, 3.0), (x0 + 0.45, 2.75), (x0 + 0.45, 2.25), (x0, 2.0), (x0, 1)] if recess else [(x0, 4), (x0, 1)]
    pts = face + [(x0 + 1.5, 1), (x0 + 1.5, 4)]
    ax.add_patch(Polygon(pts, closed=True, fc=B_COL, ec="k", lw=0.8)); ax.text(x0 + 0.95, 1.5, "B", fontsize=11, ha="center", va="center")

def lys(ax, x, y, buried=False):
    ax.add_patch(Circle((x, y), 0.17, fc=K_BUR if buried else K_EXP, ec="k", lw=0.5))
    ax.text(x, y, "K", color="w", fontsize=6, ha="center", va="center", fontweight="bold")

def glucose(ax, x, y):
    ax.add_patch(RegularPolygon((x, y), 6, radius=0.2, fc="#e8590c", ec="k", lw=0.5))

for ax in axes:
    ax.set_xlim(-0.2, 5.2); ax.set_ylim(0, 5.7); ax.set_aspect("equal"); ax.axis("off")

ax = axes[0]; subunit_A(ax, True); subunit_B(ax, False, 2.9)
ax.text(2.68, 2.5, "×", color="#c92a2a", fontsize=14, ha="center", va="center", fontweight="bold")
lys(ax, 2.9 + 0.17, 2.9); lys(ax, 1.0, 4.17); glucose(ax, 3.9, 4.6)
ax.text(2.6, 5.15, "Neutral protrusion clashes", ha="center", fontweight="bold")
ax.text(2.6, 0.35, "unmasked: purged", ha="center", color="#c92a2a")

ax = axes[1]; subunit_A(ax, True); subunit_B(ax, True, 2.0)
lys(ax, 2.0 + 0.62, 2.5, buried=True); lys(ax, 1.0, 4.17); glucose(ax, 3.9, 4.6)
ax.text(2.6, 5.15, "Complementary recess masks it", ha="center", fontweight="bold")
ax.text(2.6, 0.35, "tolerated; a lysine is buried (q)", ha="center")

ax = axes[2]; subunit_A(ax, True); subunit_B(ax, True, 2.0)
lys(ax, 2.0 + 0.62, 2.5, buried=True); lys(ax, 1.0, 4.17); glucose(ax, 1.0, 4.52); glucose(ax, 4.2, 2.5)
ax.text(1.35, 4.52, "glycated", fontsize=6.5, va="center", color="#e8590c")
ax.add_patch(FancyArrowPatch((4.0, 2.5), (2.95, 2.5), arrowstyle="-|>", mutation_scale=7, color="0.5", lw=0.8, ls="--"))
ax.text(4.25, 2.05, "no access", ha="center", fontsize=6.5, color="0.35")
ax.text(2.6, 5.15, "Ratchet and by-product", ha="center", fontweight="bold")
ax.text(2.6, 0.35, "reverting either side re-exposes the clash;\nonly exposed lysines are glycated", ha="center", va="center", fontsize=6.5)
for a, l in zip(axes, "abc"):
    a.text(-0.1, 5.45, l, fontweight="bold", fontsize=10)
fig.tight_layout()
for ext in ("png", "tif"):
    fig.savefig(os.path.join(FIG, f"Figure1_masking_schematic.{ext}"), dpi=800 if ext == "tif" else 300,
                pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
