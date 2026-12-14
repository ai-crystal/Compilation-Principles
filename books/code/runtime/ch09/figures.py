# -*- coding: utf-8 -*-
"""第 9 章插图。运行：python books/code/runtime/ch09/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

label(ax, 14.0, 44.0, "单映射", fs=8.2, color=DEEP, weight="bold")
label(ax, 75.0, 44.0, "双映射", fs=8.2, color=GOLD, weight="bold")

box(ax, 4.0, 30.0, 20.0, 8.0, "可写页面", fc=DEEP_XL, ec=DEEP_L, fs=7.2)
box(ax, 4.0, 16.0, 20.0, 8.0, "可执行页面", fc=WHITE, ec=DEEP_L, fs=7.2)
arrow(ax, (10.0, 29.6), (10.0, 24.4), color=DEEP, mutation=8)
arrow(ax, (18.0, 24.4), (18.0, 29.6), color=GOLD, mutation=8, ls=(0, (4, 3)))
label(ax, 26.0, 27.0, "切换权限", fs=6.8, color=GRAY, ha="left")

box(ax, 56.0, 34.0, 38.0, 7.0, "虚拟地址可写", fc=DEEP_XL, ec=DEEP_L, fs=7.2)
box(ax, 56.0, 20.0, 38.0, 7.0, "同一块物理内存", fc=BG, ec=GRAY, fs=7.2)
box(ax, 56.0, 6.0, 38.0, 7.0, "虚拟地址可执行", fc=WHITE, ec=GOLD, fs=7.2)
arrow(ax, (75.0, 33.6), (75.0, 27.4), color=DEEP, mutation=8)
arrow(ax, (75.0, 12.6), (75.0, 19.6), color=GOLD, mutation=8)

line(ax, (48.0, 6.0), (48.0, 40.0), color=LGRAY, lw=0.8, ls=(0, (2, 3)))

label(ax, 14.0, 10.0, "生成时代价是系统调用", fs=6.8, color=GRAY)
label(ax, 50.0, 1.5, "两条路都保证同一页不会同时可写可执行", fs=7.0, color=GRAY)

save(fig, "runtime", "09", "fig09-1.png")
