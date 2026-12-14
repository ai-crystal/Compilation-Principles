# -*- coding: utf-8 -*-
"""第 8 章插图：类型能表达的性质。运行：python books/code/semantics/ch08/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.0, xlim=(0, 100), ylim=(4, 38))

line(ax, (4.0, 14.0), (96.0, 14.0), color=LGRAY, lw=1.4)
arrow(ax, (93.0, 14.0), (98.0, 14.0), color=GRAY, lw=1.2, mutation=9)
label(ax, 50.0, 7.5, "能表达的性质越来越多，写程序的负担也随之上升",
      fs=7.2, color=GRAY)

items = [("值参与类型", 11.0, DEEP_BG, DEEP_L),
         ("可用的操作", 30.0, DEEP_XL, DEEP_L),
         ("资源的使用", 49.0, GOLD_L, GOLD),
         ("副作用", 68.0, DEEP_XL, DEEP_L),
         ("交互顺序", 87.0, GOLD_L, GOLD)]
w = 16.0
for text, cx, fc, ec in items:
    box(ax, cx - w / 2, 18.0, w, 9.0, text, fc=fc, ec=ec, fs=7.6)
    label(ax, cx, 13.0, "", fs=6.0, color=GRAY)

names = ["依赖类型", "trait 约束", "线性类型", "效果系统", "会话类型"]
for (text, cx, fc, ec), nm in zip(items, names):
    label(ax, cx, 33.0, nm, fs=7.4, color=DEEP)
    arrow(ax, (cx, 31.0), (cx, 27.6), color=DEEP_L, lw=0.9, mutation=7)

save(fig, "semantics", "08", "fig08-1.png")
