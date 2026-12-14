# -*- coding: utf-8 -*-
"""第 4 章插图：语法树、Chomsky 层级。运行：python books/code/parsing/ch04/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# 图 4-1　a + b * c 的语法树
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 23))

nodes = [
    (45.0, 16.6, "+", GOLD_L, GOLD),
    (23.0, 9.4, "a", WHITE, GRAY),
    (63.0, 9.4, "*", GOLD_L, GOLD),
    (53.0, 2.2, "b", WHITE, GRAY),
    (73.0, 2.2, "c", WHITE, GRAY),
]
for x, y, txt, fc, ec in nodes:
    box(ax, x, y, 10.0, 4.4, "", fc=fc, ec=ec, lw=0.8)
    label(ax, x + 5.0, y + 2.2, txt, fs=8.6, color=INK, weight="bold")

line(ax, (47.6, 16.6), (32.2, 13.8), color=GRAY, lw=0.8, zorder=1)
line(ax, (52.4, 16.6), (67.8, 13.8), color=GRAY, lw=0.8, zorder=1)
line(ax, (65.6, 9.4), (60.2, 6.6), color=GRAY, lw=0.8, zorder=1)
line(ax, (70.4, 9.4), (77.8, 6.6), color=GRAY, lw=0.8, zorder=1)

label(ax, 84.0, 12.4, "更深的子树先结合", fs=6.8, color=GRAY, ha="left")

save(fig, "parsing", "04", "fig04-1.png")

# 图 4-2　Chomsky 层级
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 23))

bands = [
    (17.6, "0 型　无限制文法", "图灵机", WHITE, GRAY),
    (13.0, "1 型　上下文有关", "线性有界自动机", WHITE, GRAY),
    (8.4, "2 型　上下文无关", "下推自动机", DEEP_BG, DEEP_L),
    (3.8, "3 型　正则文法", "有限自动机", GOLD_L, GOLD),
]
for y, name, machine, fc, ec in bands:
    rect(ax, 6.0, y, 88.0, 3.9, fc=fc, ec=ec, lw=0.8, zorder=2)
    label(ax, 11.0, y + 1.95, name, fs=7.8, color=INK, ha="left", weight="bold")
    label(ax, 89.0, y + 1.95, machine, fs=7.2, color=GRAY, ha="right")

label(ax, 50.0, 1.4, "限制越强，能描述的语言越少，分析算法越快", fs=6.8, color=GRAY)

save(fig, "parsing", "04", "fig04-2.png")
