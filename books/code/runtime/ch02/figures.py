# -*- coding: utf-8 -*-
"""第 2 章插图。运行：python books/code/runtime/ch02/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# ---------------------------------------------------------------- 图 2-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 5.0, 38.0, 40.0, 7.5, "栈式", fc=DEEP_XL, ec=DEEP_L, fs=8.6, weight="bold")
box(ax, 55.0, 38.0, 40.0, 7.5, "寄存器式", fc=GOLD_L, ec=GOLD, fs=8.6, weight="bold")

stack_ops = ["PUSH  a", "PUSH  b", "MUL", "PUSH  c", "ADD"]
for i, op in enumerate(stack_ops):
    label(ax, 8.0, 33.0 - i * 5.2, op, fs=8.0, color=INK, ha="left")

reg_ops = ["MUL  r2, a, b", "ADD  r3, r2, c"]
for i, op in enumerate(reg_ops):
    label(ax, 58.0, 33.0 - i * 5.2, op, fs=8.0, color=INK, ha="left")

label(ax, 25.0, 7.0, "五条指令", fs=7.4, color=GRAY)
label(ax, 75.0, 7.0, "两条指令", fs=7.4, color=GRAY)
label(ax, 25.0, 2.5, "隐含栈顶，编码短", fs=7.0, color=GRAY)
label(ax, 75.0, 2.5, "写明寄存器，编码长", fs=7.0, color=GRAY)

line(ax, (50.0, 8.0), (50.0, 36.0), color=LGRAY, lw=0.8, ls=(0, (2, 3)))

save(fig, "runtime", "02", "fig02-1.png")

# ---------------------------------------------------------------- 图 2-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

stage = [("执行到引用", DEEP_XL, DEEP_L),
         ("按符号名查找", WHITE, GRAY),
         ("得到直接指针", WHITE, GRAY),
         ("回填缓存槽", GOLD_L, GOLD)]

xs = [2.0, 28.0, 54.0, 80.0]
for (text, fc, ec), x in zip(stage, xs):
    box(ax, x, 31.0, 18.0, 9.0, text, fc=fc, ec=ec, fs=7.8)

for i in range(3):
    x0 = xs[i] + 18.0
    arrow(ax, (x0 + 0.4, 35.5), (xs[i + 1] - 0.4, 35.5), color=DEEP, mutation=8)

label(ax, 11.0, 25.0, "第一次", fs=7.2, color=GRAY)
label(ax, 89.0, 25.0, "之后命中", fs=7.2, color=GRAY)

arrow(ax, (88.0, 29.6), (12.0, 29.6), color=GOLD, mutation=8, rad=-0.22, ls=(0, (4, 3)))
label(ax, 50.0, 14.0, "后续执行直接命中缓存", fs=7.4, color=GOLD)

label(ax, 50.0, 6.0, "解析推迟到第一次执行，结果留在运行时常量池里", fs=7.2, color=GRAY)

save(fig, "runtime", "02", "fig02-2.png")
