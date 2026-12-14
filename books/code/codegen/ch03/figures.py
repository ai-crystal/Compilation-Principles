# -*- coding: utf-8 -*-
"""第 3 章插图：一棵表达式树被两块 tile 覆盖。运行：python books/code/codegen/ch03/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 覆盖范围先画，节点后画，避免遮挡
rect(ax, 11.0, 8.0, 36.0, 25.5, fc="none", ec=GOLD, lw=0.9, ls=(0, (3, 2)))
rect(ax, 42.0, 34.5, 16.0, 11.0, fc="none", ec=DEEP, lw=0.9, ls=(0, (3, 2)))

# 树边
line(ax, (46.0, 37.5), (31.6, 31.6), color=GRAY, lw=0.9)
line(ax, (54.0, 37.5), (68.4, 31.6), color=GRAY, lw=0.9)
line(ax, (28.0, 24.5), (21.4, 17.6), color=GRAY, lw=0.9)
line(ax, (32.0, 24.5), (38.6, 17.6), color=GRAY, lw=0.9)

# 节点
box(ax, 45.0, 37.5, 10.0, 7.0, "*", fc=WHITE, ec=DEEP_L, fs=9.2)
box(ax, 25.0, 24.5, 10.0, 7.0, "+", fc=WHITE, ec=GOLD, fs=9.2)
box(ax, 65.0, 24.5, 10.0, 7.0, "b", fc=WHITE, ec=DEEP_L, fs=9.2)
box(ax, 15.0, 10.5, 10.0, 7.0, "a", fc=WHITE, ec=DEEP_L, fs=9.2)
box(ax, 35.0, 10.5, 10.0, 7.0, "4", fc=WHITE, ec=DEEP_L, fs=9.2)

label(ax, 30.0, 3.0, "一块 tile 换成一条 lea", fs=7.2, color=GOLD)
label(ax, 66.0, 40.0, "imul", fs=8.0, color=DEEP)

save(fig, "codegen", "03", "fig03-1.png")
