# -*- coding: utf-8 -*-
"""第 9 章插图：pass 管线与分析缓存。运行：python books/code/ir/ch09/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      LGRAY, RED, WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 3.0, 32.0, 28.0, 9.0, "变换 pass A", fc=DEEP_XL, ec=DEEP_L, fs=7.4,
    weight="bold")
box(ax, 36.0, 32.0, 28.0, 9.0, "变换 pass B", fc=DEEP_XL, ec=DEEP_L, fs=7.4,
    weight="bold")
box(ax, 69.0, 32.0, 28.0, 9.0, "变换 pass C", fc=DEEP_XL, ec=DEEP_L, fs=7.4,
    weight="bold")

arrow(ax, (31.2, 36.5), (35.8, 36.5), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (64.2, 36.5), (68.8, 36.5), color=DEEP, lw=1.0, mutation=8)

box(ax, 3.0, 8.0, 94.0, 11.0, "分析结果缓存：支配树、别名、循环结构",
    fc=BG, ec=DEEP_L, fs=7.4)

for x in (17.0, 50.0, 83.0):
    arrow(ax, (x, 19.4), (x, 31.6), color=DEEP_L, lw=0.9, mutation=7,
          ls=(0, (3, 2)))
label(ax, 50.0, 25.5, "按需计算，供查询", fs=6.9, color=DEEP_L)

arrow(ax, (24.0, 31.6), (24.0, 19.4), color=RED, lw=1.0, mutation=7)
label(ax, 26.0, 25.5, "代码一改就失效", fs=6.9, color=RED, ha="left")

save(fig, "ir", "09", "fig09-1.png")
