# -*- coding: utf-8 -*-
"""第 8 章插图：别名分析的精度阶梯。运行：python books/code/ir/ch08/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 3.0, 28.0, 28.0, 12.0, "流不敏感\n整个函数一个解", fc=WHITE, ec=GRAY,
    fs=6.9)
box(ax, 36.0, 28.0, 28.0, 12.0, "流敏感\n每个程序点一个解", fc=DEEP_BG, ec=DEEP_L,
    fs=6.9)
box(ax, 69.0, 28.0, 28.0, 12.0, "上下文敏感\n每次调用一个解", fc=DEEP_XL, ec=DEEP_L,
    fs=6.9)

arrow(ax, (32.2, 34.0), (35.8, 34.0), color=GRAY, lw=1.0, mutation=8)
arrow(ax, (65.2, 34.0), (68.8, 34.0), color=GRAY, lw=1.0, mutation=8)

arrow(ax, (4.0, 21.0), (96.0, 21.0), color=GRAY, lw=0.9, mutation=8)
label(ax, 50.0, 17.0, "证明的别名越少，能改的地方越多，分析本身也越贵",
      fs=7.0, color=GRAY)

box(ax, 3.0, 3.0, 94.0, 8.0, "精度的每一步都要付编译时间的账", fc=GOLD_L,
    ec=GOLD, fs=7.4)

save(fig, "ir", "08", "fig08-1.png")
