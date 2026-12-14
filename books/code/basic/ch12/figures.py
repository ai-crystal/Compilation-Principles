# -*- coding: utf-8 -*-
"""第 12 章插图：分层执行与去优化。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 46))

box(ax, 24.0, 4.0, 52.0, 8.0, "解释器：冷代码", fc=WHITE, ec=GRAY, fs=7.2)
box(ax, 24.0, 18.0, 52.0, 8.0, "基线编译器：温代码", fc=DEEP_XL, ec=DEEP_L, fs=7.2)
box(ax, 24.0, 32.0, 52.0, 8.0, "优化编译器：热代码", fc=GOLD_L, ec=GOLD, fs=7.2)

arrow(ax, (34.0, 12.4), (34.0, 17.6), color=DEEP, lw=1.0, mutation=7)
label(ax, 37.0, 15.0, "调用次数变多", fs=6.2, color=DEEP, ha="left")
arrow(ax, (34.0, 26.4), (34.0, 31.6), color=GOLD, lw=1.0, mutation=7)
label(ax, 37.0, 29.0, "循环变热", fs=6.2, color=GOLD, ha="left")

arrow(ax, (66.0, 31.6), (66.0, 26.4), color=GRAY, lw=0.9, mutation=6, ls=(0, (3, 2)))
label(ax, 63.0, 29.0, "假设失效，去优化", fs=6.2, color=GRAY, ha="right")
arrow(ax, (66.0, 17.6), (66.0, 12.4), color=GRAY, lw=0.9, mutation=6, ls=(0, (3, 2)))
label(ax, 63.0, 15.0, "退回解释执行", fs=6.2, color=GRAY, ha="right")

label(ax, 50.0, 43.0, "越往上代码越快，编译也越贵", fs=7.0, color=GRAY)
label(ax, 50.0, 1.0, "回退时要能重建解释器状态，这靠编译器预先记录的栈图", fs=6.4, color=GRAY)

save(fig, "basic", "12", "fig12-1.png")
