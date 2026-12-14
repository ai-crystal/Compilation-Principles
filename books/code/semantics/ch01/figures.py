# -*- coding: utf-8 -*-
"""第 1 章插图：编译期与运行期的检查分工。运行：python books/code/semantics/ch01/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

label(ax, 24.0, 45.5, "编译期可以做", fs=8.8, color=DEEP, weight="bold")
label(ax, 76.0, 45.5, "只能留到运行期", fs=8.8, color=GOLD, weight="bold")

line(ax, (50.0, 4.0), (50.0, 41.0), color=LGRAY, lw=0.9, ls=(0, (3, 3)))

left = ["名字没有声明", "类型对不上", "同一层重复定义"]
right = ["除零", "空指针解引用", "数组下标越界"]

for i, t in enumerate(left):
    y = 30.0 - i * 11.0
    box(ax, 4.0, y, 40.0, 8.4, t, fc=DEEP_BG, ec=DEEP_L, fs=8.2)

for i, t in enumerate(right):
    y = 30.0 - i * 11.0
    box(ax, 56.0, y, 40.0, 8.4, t, fc=GOLD_L, ec=GOLD, fs=8.2)

label(ax, 24.0, 3.4, "只看代码，不需要输入", fs=7.0, color=GRAY)
label(ax, 76.0, 3.4, "取决于具体的输入与内存状态", fs=7.0, color=GRAY)

save(fig, "semantics", "01", "fig01-1.png")
