# -*- coding: utf-8 -*-
"""第 1 章插图。运行：python books/code/runtime/ch01/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# ---------------------------------------------------------------- 图 1-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

label(ax, 24.0, 46.0, "树遍历解释", fs=8.8, color=DEEP, weight="bold")
label(ax, 76.0, 46.0, "字节码解释", fs=8.8, color=GOLD, weight="bold")

for x0, col, fc in ((6.0, DEEP_L, DEEP_XL), (58.0, GOLD, GOLD_L)):
    box(ax, x0, 37.0, 36.0, 6.5, "源程序", fc=WHITE, ec=GRAY, fs=8.0)
    box(ax, x0, 26.5, 36.0, 6.5,
        "抽象语法树" if x0 < 30 else "字节码", fc=fc, ec=col, fs=8.0)
    box(ax, x0, 16.0, 36.0, 6.5,
        "递归求值" if x0 < 30 else "分派循环", fc=fc, ec=col, fs=8.0)
    box(ax, x0, 5.5, 36.0, 6.5, "运行结果", fc=BG, ec=GRAY, fs=8.0)
    for y in (37.0, 26.5, 16.0):
        arrow(ax, (x0 + 18.0, y - 0.4), (x0 + 18.0, y - 3.6), color=col, mutation=8)

label(ax, 24.0, 2.0, "每次执行都重新看树", fs=7.0, color=GRAY)
label(ax, 76.0, 2.0, "树只读一次", fs=7.0, color=GRAY)

line(ax, (50.0, 6.0), (50.0, 42.0), color=LGRAY, lw=0.8, ls=(0, (2, 3)))

save(fig, "runtime", "01", "fig01-1.png")

# ---------------------------------------------------------------- 图 1-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 6.0, 35.0, 30.0, 7.0, "全局环境", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 6.0, 22.0, 30.0, 7.0, "外层函数帧", fc=DEEP_XL, ec=DEEP_L, fs=8.0)
box(ax, 6.0, 9.0, 30.0, 7.0, "内层函数帧", fc=DEEP_XL, ec=DEEP_L, fs=8.0)

arrow(ax, (32.0, 29.2), (32.0, 34.6), color=DEEP, mutation=8, rad=-0.0)
arrow(ax, (32.0, 16.2), (32.0, 21.6), color=DEEP, mutation=8)
label(ax, 34.5, 31.9, "父指针", fs=7.0, color=GRAY, ha="left")
label(ax, 34.5, 18.9, "父指针", fs=7.0, color=GRAY, ha="left")

box(ax, 62.0, 9.0, 22.0, 7.0, "堆上单元格", fc=GOLD_L, ec=GOLD, fs=7.6)
box(ax, 62.0, 30.0, 22.0, 9.0, "闭包\n代码 + 环境", fc=WHITE, ec=DEEP_L, fs=7.6)

arrow(ax, (36.5, 12.5), (61.4, 12.5), color=GOLD, mutation=8)
label(ax, 49.0, 15.2, "捕获", fs=7.0, color=GOLD)
arrow(ax, (73.0, 29.4), (73.0, 16.6), color=DEEP, mutation=8)
label(ax, 75.0, 23.0, "环境指针", fs=7.0, color=GRAY, ha="left")

label(ax, 21.0, 3.5, "查找名字时沿链上溯", fs=7.2, color=GRAY)

save(fig, "runtime", "01", "fig01-2.png")
