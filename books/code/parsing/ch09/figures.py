# -*- coding: utf-8 -*-
"""第 9 章插图：真实项目的路线选择、诊断的组成部分。运行：python books/code/parsing/ch09/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# 图 9-1　几个项目的解析器路线
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 22))

items = [
    (2.0, 12.5, "Clang", "手写递归下降", WHITE, GRAY),
    (35.5, 12.5, "rustc", "手写递归下降", WHITE, GRAY),
    (69.0, 12.5, "Go", "手写递归下降", WHITE, GRAY),
    (18.0, 2.8, "V8", "手写递归下降", WHITE, GRAY),
    (52.0, 2.8, "CPython", "PEG 生成", GOLD_L, GOLD),
]
for x, y, name, sub, fc, ec in items:
    box(ax, x, y, 29.0, 7.0, "", fc=fc, ec=ec)
    label(ax, x + 14.5, y + 4.9, name, fs=8.4, color=INK, weight="bold")
    label(ax, x + 14.5, y + 2.0, sub, fs=6.4, color=GRAY)

save(fig, "parsing", "09", "fig09-1.png")

# 图 9-2　一条诊断的四个部分
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 24))

rows = [
    ("要素", "例子", None),
    ("位置", "第 12 行第 8 列到第 15 列", None),
    ("原文", "return x + 1", None),
    ("说明", "表达式后缺少分号", None),
    ("建议", "在此插入 ;", "hi"),
]
lx, lw = 8.0, 26.0
rx, rw = 34.0, 60.0
rh = 3.4
top = 21.6
for r, (c0, c1, tag) in enumerate(rows):
    y = top - rh * (r + 1)
    for (x, w), txt in zip([(lx, lw), (rx, rw)], (c0, c1)):
        if r == 0:
            fc, tc, wt = DEEP_BG, DEEP, "bold"
        elif tag == "hi":
            fc, tc, wt = GOLD_L, INK, "normal"
        else:
            fc, tc, wt = WHITE, INK, "normal"
        rect(ax, x, y, w, rh, fc=fc, ec=LGRAY, lw=0.6, zorder=2)
        label(ax, x + 2.2, y + rh / 2, txt, fs=6.8, color=tc, weight=wt, ha="left")

label(ax, 50.0, 1.0, "四样齐全时，用户不需要再去猜编译器在说什么", fs=6.8, color=GRAY)

save(fig, "parsing", "09", "fig09-2.png")
