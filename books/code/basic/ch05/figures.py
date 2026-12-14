# -*- coding: utf-8 -*-
"""第 5 章插图：语法树、自顶向下与自底向上。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import matplotlib.pyplot as plt
from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

# ------------------------------------------------------------------ 图 5-1
fig, ax = diagram(6.8, 2.9, xlim=(0, 100), ylim=(0, 42))


def node(x, y, text, fc=WHITE, ec=GRAY, w=13.0, h=6.4, fs=8.2):
    box(ax, x - w / 2, y - h / 2, w, h, text, fc=fc, ec=ec, fs=fs)


def link(x1, y1, x2, y2):
    line(ax, (x1, y1), (x2, y2), color=LGRAY, lw=0.9, zorder=1)


# 树：+ (1, * (2, 3))
node(50.0, 35.0, "+", fc=DEEP_XL, ec=DEEP_L)
node(30.0, 20.0, "1")
node(70.0, 20.0, "*", fc=GOLD_L, ec=GOLD)
node(60.0, 6.0, "2")
node(80.0, 6.0, "3")
link(50.0, 31.8, 30.0, 23.2)
link(50.0, 31.8, 70.0, 23.2)
link(70.0, 16.8, 60.0, 9.2)
link(70.0, 16.8, 80.0, 9.2)

label(ax, 8.0, 35.0, "根节点是加法", fs=7.0, color=DEEP, ha="left")
label(ax, 88.0, 20.0, "乘法先算", fs=7.0, color=GOLD, ha="right")
label(ax, 50.0, 1.0, "括号 (1 + 2) * 3 只需把根换成乘号，叶子重新排列", fs=6.6, color=GRAY)

save(fig, "basic", "05", "fig05-1.png")

# ------------------------------------------------------------------ 图 5-2
fig, ax = diagram(6.8, 3.0, xlim=(0, 100), ylim=(0, 44))

label(ax, 25.0, 41.0, "自顶向下：不断展开", fs=7.6, color=DEEP, weight="bold")
label(ax, 75.0, 41.0, "自底向上：不断归约", fs=7.6, color=GOLD, weight="bold")

left = ["expr", "expr + term", "term + term", "factor + term", "1 + term"]
right = ["1 + 2 * 3", "factor + 2 * 3", "term + 2 * 3", "expr + 2 * 3", "expr + term"]

for i, t in enumerate(left):
    y = 34.0 - i * 7.4
    box(ax, 3.0, y, 44.0, 5.6, t, fc=DEEP_XL if i < 2 else WHITE,
        ec=DEEP_L if i < 2 else LGRAY, fs=7.0)
    if i:
        arrow(ax, (25.0, y + 7.4), (25.0, y + 5.9), color=LGRAY, lw=0.8, mutation=5)

for i, t in enumerate(right):
    y = 34.0 - i * 7.4
    box(ax, 53.0, y, 44.0, 5.6, t, fc=GOLD_L if i >= 2 else WHITE,
        ec=GOLD if i >= 2 else LGRAY, fs=7.0)
    if i:
        arrow(ax, (75.0, y + 7.4), (75.0, y + 5.9), color=LGRAY, lw=0.8, mutation=5)

line(ax, (50.0, 4.0), (50.0, 37.0), color=LGRAY, lw=0.7, ls=(0, (2, 3)))
label(ax, 25.0, 1.4, "每步都在选规则", fs=6.4, color=GRAY)
label(ax, 75.0, 1.4, "每步都在找可归约的栈顶", fs=6.4, color=GRAY)

save(fig, "basic", "05", "fig05-2.png")
