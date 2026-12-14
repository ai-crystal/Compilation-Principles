# -*- coding: utf-8 -*-
"""第 6 章插图：从约束到替换。运行：python books/code/semantics/ch06/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, save)

fig, ax = diagram(6.8, 3.0, xlim=(0, 100), ylim=(5, 40))

xs = [2.0, 26.5, 51.0, 75.5]
w, h, y = 21.0, 11.0, 26.0
texts = ["遍历表达式\n收集约束", "合一检查\n两边能否对齐", "得到替换\nα 取什么", "代回\n算出类型"]
fcs = [(DEEP_BG, DEEP_L), (DEEP_XL, DEEP_L), (GOLD_L, GOLD), (WHITE, GRAY)]
for x, t, (fc, ec) in zip(xs, texts, fcs):
    box(ax, x, y, w, h, t, fc=fc, ec=ec, fs=7.6)
for x in xs[:-1]:
    arrow(ax, (x + w + 0.5, y + h / 2), (x + w + 4.0, y + h / 2),
          color=DEEP_L, lw=1.0, mutation=8)

notes = ["α = int", "α = β → bool", "α 绑定到 int", "int → bool"]
for x, t in zip(xs, notes):
    label(ax, x + w / 2, 19.5, t, fs=7.2, color=DEEP)

label(ax, 50.0, 9.0, "有一处对不上，整个推导就失败，报错要指回那个子表达式",
      fs=7.2, color=GRAY)

save(fig, "semantics", "06", "fig06-1.png")
