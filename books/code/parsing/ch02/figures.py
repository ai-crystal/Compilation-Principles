# -*- coding: utf-8 -*-
"""第 2 章插图：正则到 DFA 的转换链、最小 DFA 转移表。运行：python books/code/parsing/ch02/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# 图 2-1　转换链
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 20))

steps = [
    ("正则表达式", "并 · 连接 · 闭包", WHITE, GRAY),
    ("NFA", "状态 ≤ 2|r|", DEEP_XL, DEEP_L),
    ("DFA", "最坏指数级", DEEP_BG, DEEP_L),
    ("最小 DFA", "可直接执行", GOLD_L, GOLD),
]
xs = [2.0, 27.5, 53.0, 78.5]
for (title, sub, fc, ec), x in zip(steps, xs):
    box(ax, x, 8.4, 19.5, 7.6, "", fc=fc, ec=ec)
    label(ax, x + 9.75, 13.4, title, fs=8.6, color=INK, weight="bold")
    label(ax, x + 9.75, 10.3, sub, fs=6.5, color=GRAY)

for x in xs[:-1]:
    arrow(ax, (x + 20.0, 12.2), (x + 25.2, 12.2), color=DEEP, mutation=7,
          lw=0.9, shrinkA=0.0, shrinkB=0.0)

label(ax, 50.0, 3.6, "每一步都不改变所识别的语言，只换一种更适合执行的形式", fs=7.0, color=GRAY)

save(fig, "parsing", "02", "fig02-1.png")

# 图 2-2　最小 DFA 的转移表
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 23.6))

left, width = 15.5, 23.0
rows = [("状态", "a", "b", None),
        ("A", "B", "A", None),
        ("B", "B", "C", None),
        ("C", "B", "D", None),
        ("D", "B", "A", "acc")]

top = 21.6
rh = 3.5
for r, (c0, c1, c2, tag) in enumerate(rows):
    y = top - rh * (r + 1)
    for c, txt in enumerate((c0, c1, c2)):
        x = left + width * c
        if r == 0:
            fc, tc, wt = DEEP_BG, DEEP, "bold"
        elif tag == "acc":
            fc, tc, wt = GOLD_L, INK, "normal"
        else:
            fc, tc, wt = WHITE, INK, "normal"
        rect(ax, x, y, width, rh, fc=fc, ec=LGRAY, lw=0.7, zorder=2)
        label(ax, x + width / 2, y + rh / 2, txt, fs=8.0, color=tc, weight=wt)

label(ax, 50.0, 1.3, "接受态只影响“读完之后算不算成功”，不参与转移", fs=6.8, color=GRAY)

save(fig, "parsing", "02", "fig02-2.png")
