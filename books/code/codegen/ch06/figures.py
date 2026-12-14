# -*- coding: utf-8 -*-
"""第 6 章插图：x86-64 的栈帧布局。运行：python books/code/codegen/ch06/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 14.0, 42.0, 42.0, 5.5, "调用者的栈帧", fc=BG, ec=GRAY, fs=7.6)
box(ax, 14.0, 35.0, 42.0, 6.0, "参数区", fc=WHITE, ec=DEEP_L, fs=7.6)
box(ax, 14.0, 28.0, 42.0, 6.0, "返回地址", fc=GOLD_L, ec=GOLD, fs=7.6)
box(ax, 14.0, 21.0, 42.0, 6.0, "保存的 rbp", fc=DEEP_XL, ec=DEEP_L, fs=7.6)
box(ax, 14.0, 14.0, 42.0, 6.0, "局部变量", fc=DEEP_BG, ec=DEEP_L, fs=7.6)
box(ax, 14.0, 7.0, 42.0, 6.0, "对齐填充", fc=WHITE, ec=GRAY, fs=7.6)

# 栈向低地址增长
arrow(ax, (9.0, 44.0), (9.0, 8.0), color=GRAY, mutation=8)

label(ax, 62.0, 45.0, "高地址", fs=7.6, color=GRAY, ha="left")
label(ax, 62.0, 1.6, "低地址", fs=7.6, color=GRAY, ha="left")

# rbp 与 rsp 的指示
arrow(ax, (60.0, 24.0), (56.0, 24.0), color=DEEP, mutation=8)
label(ax, 61.0, 24.0, "rbp", fs=7.6, color=DEEP, ha="left")
arrow(ax, (60.0, 8.5), (56.0, 8.5), color=RED, mutation=8)
label(ax, 61.0, 8.5, "rsp", fs=7.6, color=RED, ha="left")

save(fig, "codegen", "06", "fig06-1.png")
