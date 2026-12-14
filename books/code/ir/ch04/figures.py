# -*- coding: utf-8 -*-
"""第 4 章插图：不动点迭代的循环。运行：python books/code/ir/ch04/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 8.0, 34.0, 28.0, 9.0, "① 取一块 b", fc=WHITE, ec=GRAY, fs=7.4)
box(ax, 8.0, 18.0, 28.0, 9.0, "② 重算 IN 与 OUT", fc=DEEP_XL, ec=DEEP_L,
    fs=7.0, weight="bold")
box(ax, 8.0, 2.0, 28.0, 9.0, "③ 有变化？", fc=DEEP_BG, ec=DEEP_L, fs=7.4)
box(ax, 52.0, 2.0, 28.0, 9.0, "④ 后继入队", fc=DEEP_BG, ec=DEEP_L, fs=7.4)

arrow(ax, (22.0, 33.8), (22.0, 27.2), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (22.0, 17.8), (22.0, 11.2), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (36.2, 6.5), (51.8, 6.5), color=DEEP, lw=1.0, mutation=8)
label(ax, 42.0, 9.4, "是", fs=7.0, color=DEEP)

# 回到 ①：右侧绕上去
line(ax, (80.2, 6.5), (92.0, 6.5), color=DEEP, lw=1.0)
line(ax, (92.0, 6.5), (92.0, 38.5), color=DEEP, lw=1.0)
arrow(ax, (92.0, 38.5), (36.2, 38.5), color=DEEP, lw=1.0, mutation=8)
label(ax, 62.0, 43.0, "队列空时停止", fs=7.0, color=GRAY)
label(ax, 62.0, 15.5, "不变就不入队", fs=7.0, color=GRAY)

save(fig, "ir", "04", "fig04-1.png")
