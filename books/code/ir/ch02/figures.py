# -*- coding: utf-8 -*-
"""第 2 章插图：表达式树与 DAG。运行：python books/code/ir/ch02/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

label(ax, 24.0, 46.0, "表达式树", fs=8.6, color=DEEP, weight="bold")
label(ax, 74.0, 46.0, "DAG", fs=8.6, color=GOLD, weight="bold")

# ---- 左：树。x = (a*b) + (a*b)
box(ax, 19.0, 35.0, 10.0, 6.6, "+", fc=DEEP_XL, ec=DEEP_L, fs=8.4)
box(ax, 7.0, 23.0, 10.0, 6.6, "*", fc=DEEP_XL, ec=DEEP_L, fs=8.4)
box(ax, 31.0, 23.0, 10.0, 6.6, "*", fc=DEEP_XL, ec=DEEP_L, fs=8.4)
box(ax, 3.0, 10.0, 7.6, 6.0, "a", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 13.4, 10.0, 7.6, 6.0, "b", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 27.0, 10.0, 7.6, 6.0, "a", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 37.4, 10.0, 7.6, 6.0, "b", fc=WHITE, ec=GRAY, fs=8.0)
arrow(ax, (24.0, 34.8), (14.0, 29.8), color=DEEP_L, lw=0.9, mutation=7)
arrow(ax, (24.0, 34.8), (34.0, 29.8), color=DEEP_L, lw=0.9, mutation=7)
arrow(ax, (11.0, 22.8), (6.8, 16.2), color=GRAY, lw=0.8, mutation=6)
arrow(ax, (13.0, 22.8), (17.2, 16.2), color=GRAY, lw=0.8, mutation=6)
arrow(ax, (35.0, 22.8), (30.8, 16.2), color=GRAY, lw=0.8, mutation=6)
arrow(ax, (37.0, 22.8), (41.2, 16.2), color=GRAY, lw=0.8, mutation=6)
label(ax, 24.0, 4.0, "乘法算了两遍", fs=7.2, color=GRAY)

line(ax, (50.0, 8.0), (50.0, 43.0), color=LGRAY, lw=0.8, ls=(0, (2, 3)))

# ---- 右：DAG，乘法共用
box(ax, 69.0, 35.0, 10.0, 6.6, "+", fc=GOLD_L, ec=GOLD, fs=8.4)
box(ax, 69.0, 22.0, 10.0, 6.6, "*", fc=GOLD_L, ec=GOLD, fs=8.4)
box(ax, 64.6, 9.0, 7.6, 6.0, "a", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 75.8, 9.0, 7.6, 6.0, "b", fc=WHITE, ec=GRAY, fs=8.0)
arrow(ax, (71.0, 34.8), (70.2, 28.8), color=GOLD, lw=0.9, mutation=7)
arrow(ax, (77.0, 34.8), (77.8, 28.8), color=GOLD, lw=0.9, mutation=7, rad=0.0)
arrow(ax, (72.0, 21.8), (68.4, 15.2), color=GRAY, lw=0.8, mutation=6)
arrow(ax, (76.0, 21.8), (79.6, 15.2), color=GRAY, lw=0.8, mutation=6)
label(ax, 74.0, 4.0, "算一次，用两次", fs=7.2, color=GRAY)

label(ax, 90.0, 39.0, "两条边\n指向\n同一节点", fs=6.9, color=GRAY, ha="left")
line(ax, (86.0, 37.4), (89.4, 37.4), color=LGRAY, lw=0.7, ls=(0, (2, 2)))

save(fig, "ir", "02", "fig02-1.png")
