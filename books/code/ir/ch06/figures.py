# -*- coding: utf-8 -*-
"""第 6 章插图：pass 之间的接力。运行：python books/code/ir/ch06/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

xs = [2.0, 26.5, 51.0, 75.5]
names = ["内联", "常量传播", "分支折叠", "死代码消除"]
colors = [(WHITE, GRAY), (DEEP_XL, DEEP_L), (DEEP_XL, DEEP_L), (DEEP_BG, DEEP_L)]
for x, name, (fc, ec) in zip(xs, names, colors):
    box(ax, x, 28.0, 22.0, 9.0, name, fc=fc, ec=ec, fs=7.2, weight="bold")

for x in (24.2, 48.7, 73.2):
    arrow(ax, (x, 32.5), (x + 2.1, 32.5), color=DEEP, lw=1.0, mutation=8)

label(ax, 36.3, 40.5, "实参成常量", fs=6.9, color=GRAY)
label(ax, 60.8, 40.5, "条件可判定", fs=6.9, color=GRAY)
label(ax, 85.0, 40.5, "半边不可达", fs=6.9, color=GRAY)

# 第二轮：从右端绕到左下方，再回到常量传播
line(ax, (86.5, 27.8), (86.5, 16.0), color=GOLD, lw=0.9, ls=(0, (4, 3)))
line(ax, (86.5, 16.0), (37.5, 16.0), color=GOLD, lw=0.9, ls=(0, (4, 3)))
arrow(ax, (37.5, 16.0), (37.5, 27.8), color=GOLD, lw=0.9, mutation=8,
      ls=(0, (4, 3)))
label(ax, 62.0, 11.5, "第二轮又出现机会", fs=7.0, color=GOLD)

save(fig, "ir", "06", "fig06-1.png")
