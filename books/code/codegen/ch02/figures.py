# -*- coding: utf-8 -*-
"""第 2 章插图：一条 x86 寻址模式如何算地址。运行：python books/code/codegen/ch02/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 2.0, 36.0, 26.0, 8.0, "基址 %rbx", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 2.0, 21.0, 26.0, 11.0, "变址 %rsi\n先乘 4", fc=WHITE, ec=GRAY, fs=7.6)
box(ax, 2.0, 8.0, 26.0, 8.0, "偏移 8", fc=WHITE, ec=GRAY, fs=8.0)

box(ax, 36.0, 17.0, 16.0, 16.0, "相加", fc=DEEP_XL, ec=DEEP_L, fs=8.0)
box(ax, 58.0, 19.0, 18.0, 13.0, "有效地址", fc=DEEP_BG, ec=DEEP_L, fs=8.0)
box(ax, 83.0, 20.0, 15.0, 11.0, "访存", fc=GOLD_L, ec=GOLD, fs=8.0)

# 三条输入汇到加法器
arrow(ax, (28.0, 40.0), (36.0, 30.0), color=DEEP, mutation=8)
arrow(ax, (28.0, 26.5), (36.0, 26.5), color=DEEP, mutation=8)
arrow(ax, (28.0, 12.0), (36.0, 22.0), color=DEEP, mutation=8)

arrow(ax, (52.0, 25.0), (58.0, 25.0), color=DEEP_L, mutation=8)
arrow(ax, (76.0, 25.5), (83.0, 25.5), color=GOLD, mutation=8)

label(ax, 50.0, 3.2, "x86 一条指令算完，RISC-V 要拆成三条", fs=7.2, color=GRAY)

save(fig, "codegen", "02", "fig02-1.png")
