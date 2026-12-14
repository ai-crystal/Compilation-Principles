# -*- coding: utf-8 -*-
"""第 7 章插图。运行：python books/code/runtime/ch07/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# ---------------------------------------------------------------- 图 7-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

label(ax, 22.0, 45.0, "优化栈帧", fs=7.8, color=DEEP, weight="bold")
label(ax, 78.0, 45.0, "解释器帧", fs=7.8, color=GOLD, weight="bold")

left = ["寄存器里的 x", "常量 42", "对象字段散着"]
right = ["槽位 1 得到 x", "槽位 2 得到 42", "对象重新分配"]
ys = [33.0, 23.0, 13.0]
for text, y in zip(left, ys):
    box(ax, 4.0, y, 36.0, 7.5, text, fc=DEEP_XL, ec=DEEP_L, fs=7.4)
for text, y in zip(right, ys):
    box(ax, 60.0, y, 36.0, 7.5, text, fc=GOLD_L, ec=GOLD, fs=7.4)
for y in ys:
    arrow(ax, (40.4, y + 3.75), (59.6, y + 3.75), color=DEEP, mutation=8)

label(ax, 50.0, 5.0, "去优化点的描述表决定每个槽位填什么", fs=7.2, color=GRAY)

save(fig, "runtime", "07", "fig07-1.png")

# ---------------------------------------------------------------- 图 7-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

steps = [("解释器", 4.0, 6.0, BG, GRAY),
         ("Sparkplug", 28.0, 14.0, DEEP_XL, DEEP_L),
         ("Maglev", 52.0, 22.0, DEEP_XL, DEEP_L),
         ("TurboFan", 76.0, 30.0, GOLD_L, GOLD)]
for text, x, y, fc, ec in steps:
    box(ax, x, y, 20.0, 7.5, text, fc=fc, ec=ec, fs=7.0)

arrow(ax, (24.4, 10.5), (27.6, 16.0), color=DEEP, mutation=8)
arrow(ax, (48.4, 18.5), (51.6, 24.0), color=DEEP, mutation=8)
arrow(ax, (72.4, 26.5), (75.6, 32.0), color=GOLD, mutation=8)

label(ax, 50.0, 44.5, "越往上，编译越贵，代码越好", fs=7.4, color=GRAY)
label(ax, 14.0, 2.5, "编译便宜", fs=7.0, color=GRAY)

save(fig, "runtime", "07", "fig07-2.png")
