# -*- coding: utf-8 -*-
"""第 1 章插图：组合爆炸与抽象层级。运行：python books/code/ir/ch01/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

# ---------------------------------------------------------------- 图 1-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

label(ax, 23.0, 46.5, "没有中间表示", fs=8.6, color=DEEP, weight="bold")
label(ax, 78.0, 46.5, "有中间表示", fs=8.6, color=GOLD, weight="bold")

langs = ["C", "Java", "Rust"]
targets = ["x86", "ARM", "GPU"]
rows_left = [34.0, 25.0, 16.0]
rows_right = [34.0, 25.0, 16.0]

# 左：9 条两两配对
for i, name in enumerate(langs):
    box(ax, 2.0, rows_left[i], 13.0, 6.4, name, fc=WHITE, ec=GRAY, fs=7.6)
for j, name in enumerate(targets):
    box(ax, 31.0, rows_left[j], 13.0, 6.4, name, fc=DEEP_BG, ec=DEEP_L, fs=7.6)
for i in range(3):
    for j in range(3):
        line(ax, (15.2, rows_left[i] + 3.2), (30.8, rows_left[j] + 3.2),
             color=LGRAY, lw=0.7, zorder=0)
label(ax, 23.0, 9.2, "9 条翻译路径", fs=7.4, color=GRAY)

# 右：语言与目标各自只连到中间表示
for i, name in enumerate(langs):
    box(ax, 54.0, rows_right[i], 13.0, 6.4, name, fc=WHITE, ec=GRAY, fs=7.6)
for j, name in enumerate(targets):
    box(ax, 87.0, rows_right[j], 12.0, 6.4, name, fc=DEEP_BG, ec=DEEP_L, fs=7.6)
box(ax, 72.0, 10.0, 11.0, 32.0, "中间\n表示", fc=GOLD_L, ec=GOLD, fs=7.8,
    weight="bold")
for i in range(3):
    arrow(ax, (67.2, rows_right[i] + 3.2), (71.8, rows_right[i] + 3.2),
          color=DEEP_L, lw=0.9, mutation=7)
    arrow(ax, (83.2, rows_right[i] + 3.2), (86.8, rows_right[i] + 3.2),
          color=GOLD, lw=0.9, mutation=7)
label(ax, 78.0, 4.6, "6 条适配", fs=7.4, color=GRAY)

line(ax, (49.0, 6.0), (49.0, 44.0), color=LGRAY, lw=0.8, ls=(0, (2, 3)))

save(fig, "ir", "01", "fig01-1.png")

# ---------------------------------------------------------------- 图 1-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

steps = [
    (2.0, "语法树\n保留嵌套", WHITE, GRAY),
    (26.0, "字节码\n栈式紧凑", DEEP_BG, DEEP_L),
    (50.0, "三地址码\n与机器无关", DEEP_XL, DEEP_L),
    (74.0, "机器指令\n寄存器与寻址", WHITE, GRAY),
]
for x, text, fc, ec in steps:
    box(ax, x, 33.0, 22.0, 11.0, text, fc=fc, ec=ec, fs=7.4, weight="bold")

arrow(ax, (3.0, 29.0), (96.0, 29.0), color=GRAY, lw=0.9, mutation=8)
label(ax, 49.5, 25.4, "越往右，结构信息越少，离机器越近", fs=7.0, color=GRAY)

box(ax, 2.0, 10.0, 94.0, 8.0, "MLIR 的 dialect 可以落在其中任意一层",
    fc=GOLD_L, ec=GOLD, fs=7.6)

save(fig, "ir", "01", "fig01-2.png")
