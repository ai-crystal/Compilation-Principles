# -*- coding: utf-8 -*-
"""第 1 章插图：后端要解决的四个子问题。运行：python books/code/codegen/ch01/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 入口
box(ax, 31.0, 42.0, 38.0, 6.4, "优化后的中间表示", fc=WHITE, ec=GRAY, fs=8.0)
arrow(ax, (50.0, 41.6), (50.0, 37.4), color=DEEP, mutation=8)

# 分发横杆
line(ax, (13.0, 37.0), (87.0, 37.0), color=DEEP, lw=1.0)

xs = [13.0, 37.7, 62.3, 87.0]
names = ["指令选择", "寄存器分配", "指令调度", "栈帧布局"]
for x, t in zip(xs, names):
    arrow(ax, (x, 36.8), (x, 32.4), color=DEEP, mutation=8)
    box(ax, x - 11.5, 22.0, 23.0, 10.0, t, fc=DEEP_XL, ec=DEEP_L, fs=8.2)
    arrow(ax, (x, 21.6), (x, 17.4), color=DEEP_L, mutation=8)

# 汇合横杆
line(ax, (13.0, 17.0), (87.0, 17.0), color=DEEP_L, lw=1.0)
arrow(ax, (50.0, 16.8), (50.0, 13.2), color=DEEP_L, mutation=8)
box(ax, 26.0, 4.6, 48.0, 8.4, "目标机器的指令序列", fc=GOLD_L, ec=GOLD, fs=8.2,
    weight="bold")

label(ax, 50.0, 1.6, "四项互相牵制，实际流程要来回迭代", fs=7.2, color=GRAY)

save(fig, "codegen", "01", "fig01-1.png")
