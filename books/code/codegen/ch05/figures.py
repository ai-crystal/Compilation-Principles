# -*- coding: utf-8 -*-
"""第 5 章插图：一段代码的依赖图。运行：python books/code/codegen/ch05/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 4.0, 34.0, 18.0, 8.0, "load x", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 4.0, 12.0, 18.0, 8.0, "load y", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 32.0, 23.0, 16.0, 8.0, "add", fc=DEEP_XL, ec=DEEP_L, fs=8.0)
box(ax, 56.0, 23.0, 16.0, 8.0, "cmp", fc=DEEP_XL, ec=DEEP_L, fs=8.0)
box(ax, 80.0, 23.0, 16.0, 8.0, "br", fc=GOLD_L, ec=GOLD, fs=8.0)

arrow(ax, (22.0, 38.0), (32.0, 29.0), color=DEEP, mutation=8)
arrow(ax, (22.0, 16.0), (32.0, 25.0), color=DEEP, mutation=8)
arrow(ax, (48.0, 27.0), (56.0, 27.0), color=DEEP, mutation=8)
arrow(ax, (72.0, 27.0), (80.0, 27.0), color=GOLD, ls=(0, (3, 2)), mutation=8)

label(ax, 14.0, 5.0, "两条可同时发射", fs=7.2, color=GRAY)
label(ax, 42.0, 40.0, "两条边都是数据依赖", fs=7.2, color=GRAY)
label(ax, 76.0, 33.5, "控制依赖", fs=7.2, color=GOLD)

save(fig, "codegen", "05", "fig05-1.png")
