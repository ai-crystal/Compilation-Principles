# -*- coding: utf-8 -*-
"""第 6 章插图。运行：python books/code/runtime/ch06/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# ---------------------------------------------------------------- 图 6-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 26.0, 6.0, 44.0, 9.0, "解释器", fc=BG, ec=GRAY, fs=8.4)
box(ax, 26.0, 21.0, 44.0, 9.0, "基线编译器", fc=DEEP_XL, ec=DEEP_L, fs=8.4)
box(ax, 26.0, 36.0, 44.0, 9.0, "优化编译器", fc=GOLD_L, ec=GOLD, fs=8.4)

arrow(ax, (48.0, 15.4), (48.0, 20.6), color=DEEP, mutation=8)
arrow(ax, (48.0, 30.4), (48.0, 35.6), color=DEEP, mutation=8)
label(ax, 51.0, 18.0, "热度够就上一层", fs=7.2, color=GRAY, ha="left")
label(ax, 51.0, 33.0, "再热一层", fs=7.2, color=GRAY, ha="left")

line(ax, (26.0, 40.5), (16.0, 40.5), color=RED, lw=0.9, ls=(0, (4, 3)))
line(ax, (16.0, 40.5), (16.0, 10.5), color=RED, lw=0.9, ls=(0, (4, 3)))
arrow(ax, (16.0, 14.0), (16.0, 10.5), color=RED, mutation=8, ls=(0, (4, 3)))
line(ax, (16.0, 10.5), (26.0, 10.5), color=RED, lw=0.9, ls=(0, (4, 3)))
label(ax, 11.0, 25.0, "假设失效退回", fs=7.0, color=RED, rotation=90)

save(fig, "runtime", "06", "fig06-1.png")

# ---------------------------------------------------------------- 图 6-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 3.0, 27.0, 26.0, 11.0, "解释器帧\n循环执行中", fc=BG, ec=GRAY, fs=7.4)
box(ax, 37.0, 27.0, 26.0, 11.0, "触发编译\n生成入口", fc=DEEP_XL, ec=DEEP_L, fs=7.4)
box(ax, 71.0, 27.0, 26.0, 11.0, "编译后帧\n继续迭代", fc=GOLD_L, ec=GOLD, fs=7.4)

arrow(ax, (29.4, 32.5), (36.6, 32.5), color=DEEP, mutation=8)
arrow(ax, (63.4, 32.5), (70.6, 32.5), color=GOLD, mutation=8)

label(ax, 16.0, 21.5, "回边计数到阈值", fs=7.0, color=GRAY)
label(ax, 50.0, 21.5, "生成带入口的代码", fs=7.0, color=GRAY)
label(ax, 84.0, 21.5, "状态搬过去", fs=7.0, color=GRAY)

label(ax, 50.0, 10.0, "剩余迭代在机器码里跑完，返回时回到解释帧", fs=7.2, color=GRAY)

save(fig, "runtime", "06", "fig06-2.png")
