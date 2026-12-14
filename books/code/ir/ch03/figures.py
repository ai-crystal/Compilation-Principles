# -*- coding: utf-8 -*-
"""第 3 章插图：控制流图、支配树与自然循环。运行：python books/code/ir/ch03/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

# ---------------------------------------------------------------- 图 3-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 36.0, 39.0, 26.0, 7.0, "B1  i = 0", fc=WHITE, ec=GRAY, fs=7.6)
box(ax, 36.0, 25.0, 26.0, 7.0, "B2  i < n", fc=DEEP_XL, ec=DEEP_L, fs=7.6,
    weight="bold")
box(ax, 6.0, 9.0, 26.0, 7.0, "B3  i++\ns = s + i", fc=DEEP_BG, ec=DEEP_L, fs=7.0)
box(ax, 64.0, 9.0, 26.0, 7.0, "B4  return s", fc=WHITE, ec=GRAY, fs=7.6)

arrow(ax, (49.0, 38.8), (49.0, 32.2), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (40.0, 24.8), (24.0, 16.2), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (58.0, 24.8), (74.0, 16.2), color=DEEP, lw=1.0, mutation=8)
label(ax, 26.0, 22.6, "真", fs=7.2, color=GRAY)
label(ax, 72.0, 22.6, "假", fs=7.2, color=GRAY)

# 回边：从 B3 左侧绕上去，回到 B2 左边
line(ax, (5.8, 12.5), (2.6, 12.5), color=GOLD, lw=1.0)
line(ax, (2.6, 12.5), (2.6, 28.5), color=GOLD, lw=1.0)
arrow(ax, (2.6, 28.5), (35.8, 28.5), color=GOLD, lw=1.0, mutation=8)
label(ax, 19.0, 31.2, "回边", fs=7.0, color=GOLD)

save(fig, "ir", "03", "fig03-1.png")

# ---------------------------------------------------------------- 图 3-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 30.0, 36.5, 20.0, 7.0, "B1", fc=WHITE, ec=GRAY, fs=7.8)
box(ax, 30.0, 22.0, 20.0, 7.0, "B2", fc=DEEP_XL, ec=DEEP_L, fs=7.8, weight="bold")
box(ax, 8.0, 7.5, 20.0, 7.0, "B3", fc=DEEP_BG, ec=DEEP_L, fs=7.8)
box(ax, 52.0, 7.5, 20.0, 7.0, "B4", fc=WHITE, ec=GRAY, fs=7.8)

arrow(ax, (40.0, 36.3), (40.0, 29.2), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (36.0, 21.8), (22.0, 14.7), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (44.0, 21.8), (58.0, 14.7), color=DEEP, lw=1.0, mutation=8)

label(ax, 40.0, 47.6, "支配树", fs=8.4, color=DEEP, weight="bold")

box(ax, 76.0, 16.0, 21.0, 18.0, "自然循环\n{B2, B3}\n循环头 B2",
    fc=GOLD_L, ec=GOLD, fs=6.8)
arrow(ax, (75.6, 25.0), (50.4, 25.5), color=GOLD, lw=0.9, mutation=7, ls=(0, (3, 2)))

save(fig, "ir", "03", "fig03-2.png")
