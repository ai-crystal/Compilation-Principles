# -*- coding: utf-8 -*-
"""第 8 章插图：warp 遇到分支时的两路串行。运行：python books/code/codegen/ch08/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 3.0, 21.0, 22.0, 9.0, "warp 32 线程", fc=WHITE, ec=GRAY, fs=7.8)
box(ax, 30.0, 21.0, 16.0, 9.0, "分支语句", fc=DEEP_XL, ec=DEEP_L, fs=7.8)
box(ax, 55.0, 34.0, 40.0, 8.0, "A 组执行，B 组屏蔽", fc=GOLD_L, ec=GOLD, fs=7.4)
box(ax, 55.0, 13.0, 40.0, 8.0, "B 组执行，A 组屏蔽", fc=DEEP_BG, ec=DEEP_L, fs=7.4)

arrow(ax, (25.0, 25.5), (30.0, 25.5), color=DEEP, mutation=8)
arrow(ax, (46.0, 24.0), (55.0, 37.0), color=GOLD, mutation=8)
arrow(ax, (46.0, 23.0), (55.0, 17.5), color=DEEP_L, mutation=8)

label(ax, 27.0, 8.5, "两路串行，总时间接近两路之和", fs=7.0, color=GRAY)
label(ax, 75.0, 45.5, "同一时刻只有一路在动", fs=7.0, color=GOLD)

save(fig, "codegen", "08", "fig08-1.png")
