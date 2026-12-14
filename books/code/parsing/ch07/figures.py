# -*- coding: utf-8 -*-
"""第 7 章插图：生成链、冲突调试步骤。运行：python books/code/parsing/ch07/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# 图 7-1　两条生成链
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 24))

box(ax, 2.0, 15.0, 22.0, 7.0, ".y 文件", fc=WHITE, ec=GRAY, fs=8.2)
box(ax, 33.0, 15.0, 20.0, 7.0, "bison", fc=DEEP_XL, ec=DEEP_L, fs=8.2)
box(ax, 62.0, 15.0, 26.0, 7.0, "parser.c", fc=DEEP_BG, ec=DEEP_L, fs=8.2)

box(ax, 2.0, 4.0, 22.0, 7.0, ".l 文件", fc=WHITE, ec=GRAY, fs=8.2)
box(ax, 33.0, 4.0, 20.0, 7.0, "flex", fc=GOLD_L, ec=GOLD, fs=8.2)
box(ax, 62.0, 4.0, 26.0, 7.0, "lexer.c", fc=DEEP_BG, ec=DEEP_L, fs=8.2)

arrow(ax, (24.5, 18.5), (32.4, 18.5), color=DEEP, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)
arrow(ax, (53.5, 18.5), (61.4, 18.5), color=DEEP, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)
arrow(ax, (24.5, 7.5), (32.4, 7.5), color=GOLD, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)
arrow(ax, (53.5, 7.5), (61.4, 7.5), color=GOLD, mutation=7, lw=0.9,
      shrinkA=0.0, shrinkB=0.0)

label(ax, 50.0, 0.8, "两个 C 文件一起编译链接，得到编译器本身", fs=6.9, color=GRAY)

save(fig, "parsing", "07", "fig07-1.png")

# 图 7-2　冲突调试的四个动作
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 20))

steps = [
    ("看冲突数", WHITE, GRAY),
    ("读状态表", DEEP_BG, DEEP_L),
    ("找冲突的项", DEEP_XL, DEEP_L),
    ("改文法或声明", GOLD_L, GOLD),
]
xs = [1.5, 26.0, 50.5, 75.0]
for (name, fc, ec), x in zip(steps, xs):
    box(ax, x, 8.6, 21.5, 7.0, "", fc=fc, ec=ec)
    label(ax, x + 10.75, 12.1, name, fs=7.8, color=INK, weight="bold")

for x in xs[:-1]:
    arrow(ax, (x + 22.0, 12.1), (x + 24.4, 12.1), color=DEEP, mutation=7,
          lw=0.9, shrinkA=0.0, shrinkB=0.0)

label(ax, 50.0, 4.2, "大部分时间花在第二和第三步上", fs=6.9, color=GRAY)

save(fig, "parsing", "07", "fig07-2.png")
