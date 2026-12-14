# -*- coding: utf-8 -*-
"""第 7 章插图：ELF 文件的节与加载时的段。运行：python books/code/codegen/ch07/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

rows = [(41.0, "ELF 头", WHITE, GRAY),
        (34.5, ".text 指令", DEEP_XL, DEEP_L),
        (28.0, ".rodata 常量", DEEP_BG, DEEP_L),
        (21.5, ".data 已初始化", DEEP_BG, DEEP_L),
        (15.0, ".bss 未初始化", GOLD_L, GOLD),
        (8.5, ".symtab / .rela", WHITE, GRAY),
        (2.0, "节头表", WHITE, GRAY)]
for y, t, fc, ec in rows:
    box(ax, 8.0, y, 46.0, 5.0, t, fc=fc, ec=ec, fs=7.4)

arrow(ax, (54.0, 24.0), (62.0, 27.0), color=DEEP, mutation=8)
box(ax, 62.0, 20.0, 32.0, 14.0, "程序头\n映射到内存", fc=GOLD_L, ec=GOLD,
    fs=7.8)
label(ax, 62.0, 10.0, ".bss 在文件里不占字节", fs=7.0, color=GRAY, ha="left")

save(fig, "codegen", "07", "fig07-1.png")
