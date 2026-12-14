# -*- coding: utf-8 -*-
"""第 8 章插图：解析技术谱系、增量解析复用。运行：python books/code/parsing/ch08/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# 图 8-1　几种解析技术
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 22))

items = [
    (2.0, 12.5, "LL(k)", "看前面几个记号", WHITE, GRAY),
    (35.5, 12.5, "LR(1)", "看状态，要求无冲突", DEEP_BG, DEEP_L),
    (69.0, 12.5, "GLR", "多路径并行", DEEP_XL, DEEP_L),
    (18.0, 2.8, "Earley / CYK", "任意上下文无关文法", WHITE, GRAY),
    (52.0, 2.8, "PEG", "顺序选择，无二义", GOLD_L, GOLD),
]
for x, y, name, sub, fc, ec in items:
    box(ax, x, y, 29.0, 7.0, "", fc=fc, ec=ec)
    label(ax, x + 14.5, y + 4.9, name, fs=8.2, color=INK, weight="bold")
    label(ax, x + 14.5, y + 2.0, sub, fs=6.4, color=GRAY)

save(fig, "parsing", "08", "fig08-1.png")

# 图 8-2　增量解析只重建受影响的部分
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 22))

box(ax, 36.0, 16.6, 28.0, 4.6, "文件", fc=WHITE, ec=GRAY, fs=8.2)
box(ax, 6.0, 9.4, 28.0, 4.4, "函数 A", fc=GOLD_L, ec=GOLD, fs=8.2)
box(ax, 66.0, 9.4, 28.0, 4.4, "函数 B", fc=DEEP_XL, ec=DEEP_L, fs=8.2)
box(ax, 3.0, 2.0, 16.0, 4.0, "语句 1", fc=GOLD_L, ec=GOLD, fs=6.8)
box(ax, 22.0, 2.0, 16.0, 4.0, "语句 2", fc=GOLD_L, ec=GOLD, fs=6.8)

line(ax, (47.0, 16.6), (25.0, 13.8), color=GRAY, lw=0.8)
line(ax, (53.0, 16.6), (75.0, 13.8), color=GRAY, lw=0.8)
line(ax, (17.0, 9.4), (11.0, 6.0), color=GRAY, lw=0.8)
line(ax, (23.0, 9.4), (29.0, 6.0), color=GRAY, lw=0.8)

label(ax, 20.0, 17.4, "整棵保留", fs=6.6, color=GOLD)
label(ax, 80.0, 17.4, "只重建这一支", fs=6.6, color=DEEP)

save(fig, "parsing", "08", "fig08-2.png")
