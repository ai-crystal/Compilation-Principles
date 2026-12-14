# -*- coding: utf-8 -*-
"""第 4 章插图：四变量的干扰图与三寄存器着色。运行：python books/code/codegen/ch04/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 干扰边
edges = [((43.0, 41.0), (20.0, 25.0)), ((43.0, 41.0), (66.0, 25.0)),
         ((20.0, 25.0), (66.0, 25.0)), ((20.0, 25.0), (43.0, 9.0)),
         ((66.0, 25.0), (43.0, 9.0))]
for p0, p1 in edges:
    line(ax, p0, p1, color=GRAY, lw=1.0)

nodes = [((43.0, 41.0), "t1\nr1", DEEP_XL, DEEP_L),
         ((20.0, 25.0), "t2\nr3", GOLD_L, GOLD),
         ((66.0, 25.0), "t3\nr2", DEEP_BG, DEEP_L),
         ((43.0, 9.0), "t4\nr1", DEEP_XL, DEEP_L)]
for (cx, cy), txt, fc, ec in nodes:
    box(ax, cx - 8.0, cy - 5.0, 16.0, 10.0, txt, fc=fc, ec=ec, fs=7.8, rounded=3.0)

label(ax, 50.0, 1.4, "t1 与 t4 之间没有边，共用 r1", fs=7.2, color=GRAY)

save(fig, "codegen", "04", "fig04-1.png")
