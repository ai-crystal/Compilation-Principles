# -*- coding: utf-8 -*-
"""第 8 章插图。运行：python books/code/runtime/ch08/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# ---------------------------------------------------------------- 图 8-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 4.0, 30.0, 18.0, 8.0, "循环头", fc=DEEP_XL, ec=DEEP_L, fs=7.6)
box(ax, 26.0, 30.0, 16.0, 8.0, "取字段", fc=BG, ec=DEEP_L, fs=7.4)
box(ax, 46.0, 30.0, 16.0, 8.0, "比较", fc=BG, ec=DEEP_L, fs=7.4)
box(ax, 66.0, 30.0, 16.0, 8.0, "守卫", fc=GOLD_L, ec=GOLD, fs=7.4)

for x0, x1 in ((22.4, 25.6), (42.4, 45.6), (62.4, 65.6)):
    arrow(ax, (x0, 34.0), (x1, 34.0), color=DEEP, mutation=7)

box(ax, 70.0, 8.0, 22.0, 8.0, "侧退出", fc=WHITE, ec=GRAY, fs=7.4)
arrow(ax, (74.0, 29.6), (79.0, 16.8), color=GOLD, mutation=8)
label(ax, 68.0, 20.0, "守卫失败", fs=7.0, color=GOLD, ha="right")

arrow(ax, (66.0, 38.6), (22.0, 38.6), color=DEEP, mutation=8, rad=0.20, ls=(0, (4, 3)))
label(ax, 44.0, 47.5, "迹的末尾接回开头", fs=7.2, color=GRAY)

save(fig, "runtime", "08", "fig08-1.png")

# ---------------------------------------------------------------- 图 8-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 6.0, 34.0, 30.0, 8.0, "被解释的程序", fc=WHITE, ec=GRAY, fs=7.6)
box(ax, 60.0, 34.0, 34.0, 8.0, "生成的机器码", fc=GOLD_L, ec=GOLD, fs=7.6)
box(ax, 6.0, 18.0, 30.0, 8.0, "语言解释器", fc=DEEP_XL, ec=DEEP_L, fs=7.6)
box(ax, 60.0, 18.0, 34.0, 8.0, "追踪编译器", fc=BG, ec=GRAY, fs=7.6)

arrow(ax, (21.0, 33.6), (21.0, 26.4), color=DEEP, mutation=8)
arrow(ax, (36.4, 22.0), (59.6, 22.0), color=DEEP, mutation=8)
arrow(ax, (77.0, 26.4), (77.0, 33.6), color=GOLD, mutation=8)
arrow(ax, (59.6, 40.0), (36.4, 40.0), color=GOLD, mutation=8, rad=0.3, ls=(0, (4, 3)))

label(ax, 48.0, 12.5, "记录执行路径", fs=7.2, color=GRAY)
label(ax, 48.0, 46.5, "顶替走过的路径", fs=7.2, color=GOLD)

save(fig, "runtime", "08", "fig08-2.png")
