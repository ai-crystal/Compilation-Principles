# -*- coding: utf-8 -*-
"""第 9 章插图：差分测试的回路。运行：python books/code/codegen/ch09/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 3.0, 20.0, 20.0, 10.0, "随机程序生成", fc=WHITE, ec=GRAY, fs=7.4)
box(ax, 30.0, 33.0, 26.0, 9.0, "编译器 A", fc=DEEP_XL, ec=DEEP_L, fs=8.0)
box(ax, 30.0, 8.0, 26.0, 9.0, "编译器 B", fc=DEEP_BG, ec=DEEP_L, fs=8.0)
box(ax, 62.0, 20.0, 18.0, 10.0, "比对输出", fc=GOLD_L, ec=GOLD, fs=7.8)
box(ax, 85.0, 20.0, 12.0, 10.0, "报差异", fc=WHITE, ec=RED, fs=7.4)

arrow(ax, (23.0, 27.0), (30.0, 36.0), color=DEEP, mutation=8)
arrow(ax, (23.0, 23.0), (30.0, 13.0), color=DEEP, mutation=8)
arrow(ax, (56.0, 37.0), (62.0, 27.0), color=DEEP_L, mutation=8)
arrow(ax, (56.0, 13.0), (62.0, 23.0), color=DEEP_L, mutation=8)
arrow(ax, (80.0, 25.0), (85.0, 25.0), color=GOLD, mutation=8)

label(ax, 46.0, 3.0, "不一致的地方就是嫌疑点", fs=7.0, color=GRAY)

save(fig, "codegen", "09", "fig09-1.png")
