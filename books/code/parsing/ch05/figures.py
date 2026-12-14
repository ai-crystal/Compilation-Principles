# -*- coding: utf-8 -*-
"""第 5 章插图：左递归改写、表驱动分析器结构。运行：python books/code/parsing/ch05/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# 图 5-1　左递归改写
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 22))

box(ax, 24.0, 16.0, 52.0, 5.2, "A → A α  |  β", fc=WHITE, ec=GRAY, fs=8.4)
arrow(ax, (50.0, 15.6), (50.0, 13.0), color=DEEP, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)
label(ax, 56.0, 14.3, "改写", fs=6.8, color=GRAY, ha="left")

box(ax, 10.0, 6.8, 36.0, 5.2, "A → β A′", fc=DEEP_XL, ec=DEEP_L, fs=8.4)
box(ax, 54.0, 6.8, 36.0, 5.2, "A′ → α A′ | ε", fc=GOLD_L, ec=GOLD, fs=8.4)

label(ax, 50.0, 2.4, "两条规则描述同一批串，递归方向从左边换到右边", fs=6.9, color=GRAY)

save(fig, "parsing", "05", "fig05-1.png")

# 图 5-2　表驱动分析器的结构
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 24))

box(ax, 4.0, 9.5, 19.0, 7.0, "栈", fc=DEEP_BG, ec=DEEP_L, fs=8.6)
box(ax, 37.0, 9.5, 24.0, 7.0, "驱动器", fc=DEEP_XL, ec=DEEP_L, fs=8.6)
box(ax, 75.0, 9.5, 21.0, 7.0, "记号流", fc=WHITE, ec=GRAY, fs=8.2)
box(ax, 37.0, 19.2, 24.0, 4.2, "分析表", fc=GOLD_L, ec=GOLD, fs=8.2)
box(ax, 37.0, 1.4, 24.0, 4.6, "语法树", fc=WHITE, ec=GRAY, fs=8.2)

arrow(ax, (23.6, 13.0), (36.4, 13.0), color=DEEP, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)
arrow(ax, (36.4, 11.4), (23.6, 11.4), color=DEEP, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)
arrow(ax, (74.4, 13.0), (61.6, 13.0), color=DEEP, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)
arrow(ax, (49.0, 18.8), (49.0, 16.9), color=GOLD, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)
arrow(ax, (49.0, 9.1), (49.0, 6.4), color=GRAY, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)

label(ax, 30.0, 15.0, "压栈 / 弹出", fs=6.4, color=GRAY)
label(ax, 68.0, 15.0, "读记号", fs=6.4, color=GRAY)
label(ax, 52.6, 17.6, "查表", fs=6.4, color=GRAY, ha="left")
label(ax, 52.6, 7.7, "生成", fs=6.4, color=GRAY, ha="left")

save(fig, "parsing", "05", "fig05-2.png")
