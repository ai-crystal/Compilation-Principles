# -*- coding: utf-8 -*-
"""第 4 章插图。运行：python books/code/runtime/ch04/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# ---------------------------------------------------------------- 图 4-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 4.0, 31.0, 26.0, 9.0, "白色\n未访问", fc=WHITE, ec=GRAY, fs=7.8)
box(ax, 37.0, 31.0, 26.0, 9.0, "灰色\n已发现待扫", fc=DEEP_XL, ec=DEEP_L, fs=7.6)
box(ax, 70.0, 31.0, 26.0, 9.0, "黑色\n已扫描完", fc=DEEP, ec=DEEP, tc=WHITE, fs=7.6)

arrow(ax, (30.4, 35.5), (36.6, 35.5), color=DEEP, mutation=8)
arrow(ax, (63.4, 35.5), (69.6, 35.5), color=DEEP, mutation=8)

label(ax, 50.0, 43.5, "标记推进的方向", fs=7.4, color=GRAY)

box(ax, 6.0, 12.0, 88.0, 12.0, "黑色对象不能指向白色对象\n写屏障负责维持这条不变式",
    fc=BG, ec=DEEP_L, fs=7.6)

save(fig, "runtime", "04", "fig04-1.png")

# ---------------------------------------------------------------- 图 4-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

label(ax, 32.0, 46.5, "新生代", fs=7.6, color=DEEP, weight="bold")
label(ax, 81.0, 46.5, "老年代", fs=7.6, color=GOLD, weight="bold")

box(ax, 4.0, 32.0, 24.0, 9.0, "伊甸园", fc=DEEP_XL, ec=DEEP_L, fs=8.0)
box(ax, 31.0, 32.0, 15.0, 9.0, "存活区一", fc=DEEP_BG, ec=DEEP_L, fs=7.0)
box(ax, 48.0, 32.0, 15.0, 9.0, "存活区二", fc=DEEP_BG, ec=DEEP_L, fs=7.0)

card_x = [66.0, 73.7, 81.4, 89.1]
for i, x in enumerate(card_x):
    fc = GOLD_L if i == 1 else GOLD_L if False else WHITE
    rect(ax, x, 32.0, 7.0, 9.0, fc=fc, ec=GOLD, lw=0.8, zorder=2)
    rect(ax, x, 20.0, 7.0, 6.0, fc=GOLD_L if i == 1 else BG, ec=GRAY, lw=0.7, zorder=2)
    line(ax, (x + 3.5, 31.6), (x + 3.5, 26.4), color=GRAY, lw=0.6, ls=(0, (2, 2)))

label(ax, 62.0, 23.0, "卡表", fs=7.4, color=GRAY, ha="right")
label(ax, 63.5, 29.5, "逐块标记", fs=6.6, color=GRAY, ha="right")

label(ax, 16.0, 26.5, "新对象分配", fs=7.0, color=GRAY)
label(ax, 39.0, 26.5, "存活对象复制", fs=7.0, color=GRAY)
label(ax, 50.0, 13.0, "老年代对象指向新生代时，对应卡片标脏，回收新生代时只扫脏卡", fs=6.8, color=GRAY)

save(fig, "runtime", "04", "fig04-2.png")
