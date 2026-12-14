# -*- coding: utf-8 -*-
"""第 5 章插图：φ 函数与合流点。运行：python books/code/ir/ch05/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 34.0, 36.5, 30.0, 7.5, "B1  if (c)", fc=WHITE, ec=GRAY, fs=7.6)
box(ax, 6.0, 22.0, 28.0, 7.5, "B2  x1 = 1", fc=DEEP_BG, ec=DEEP_L, fs=7.6)
box(ax, 64.0, 22.0, 30.0, 7.5, "B3  x2 = 2", fc=DEEP_BG, ec=DEEP_L, fs=7.6)
box(ax, 26.0, 5.0, 46.0, 8.5, "B4  x3 = φ(x1, x2)", fc=GOLD_L, ec=GOLD,
    fs=7.6, weight="bold")

arrow(ax, (43.0, 36.3), (24.0, 29.8), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (55.0, 36.3), (74.0, 29.8), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (24.0, 21.8), (40.0, 13.9), color=GOLD, lw=1.0, mutation=8)
arrow(ax, (74.0, 21.8), (58.0, 13.9), color=GOLD, lw=1.0, mutation=8)

label(ax, 50.0, 33.6, "两条路径", fs=7.0, color=GRAY)
label(ax, 14.0, 15.0, "x1 走这里", fs=6.9, color=GOLD, ha="left")
label(ax, 66.0, 15.0, "x2 走这里", fs=6.9, color=GOLD, ha="left")

label(ax, 50.0, 47.6, "合流点需要一个新名字", fs=7.4, color=GRAY)

save(fig, "ir", "05", "fig05-1.png")
