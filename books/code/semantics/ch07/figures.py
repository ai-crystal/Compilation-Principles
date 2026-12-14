# -*- coding: utf-8 -*-
"""第 7 章插图：数组协变带来的运行时检查。运行：python books/code/semantics/ch07/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      RED, WHITE, arrow, box, diagram, label, save)

fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 50))

xs = [2.0, 26.5, 51.0, 75.5]
w, h, y = 21.0, 12.0, 25.0
texts = ["String[] s\n静态类型", "当成 Object[]\n交给函数", "往里写\n一个 Integer", "运行期\n抛异常"]
fcs = [(DEEP_BG, DEEP_L), (DEEP_XL, DEEP_L), (GOLD_L, GOLD), ("#F0DEDA", RED)]
for x, t, (fc, ec) in zip(xs, texts, fcs):
    box(ax, x, y, w, h, t, fc=fc, ec=ec, fs=7.6)
for x in xs[:-1]:
    arrow(ax, (x + w + 0.5, y + h / 2), (x + w + 4.0, y + h / 2),
          color=DEEP_L, lw=1.0, mutation=8)

label(ax, 11.5, 18.0, "String 是 Object 的子类", fs=7.0, color=GRAY)
label(ax, 61.5, 18.0, "编译器看着合法", fs=7.0, color=GRAY)
label(ax, 86.0, 18.0, "存进去的东西类型不对", fs=7.0, color=RED)

label(ax, 50.0, 9.0, "数组协变把错误从编译期推到了运行期，代价是每次写入都要查",
      fs=7.2, color=DEEP)

save(fig, "semantics", "07", "fig07-1.png")
