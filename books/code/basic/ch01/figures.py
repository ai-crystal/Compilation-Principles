# -*- coding: utf-8 -*-
"""第 1 章插图：三条翻译路线。运行：python books/code/basic/ch01/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 三列的标题
label(ax, 15.0, 45.0, "提前编译", fs=8.8, color=DEEP, weight="bold")
label(ax, 49.5, 45.0, "解释执行", fs=8.8, color=GOLD, weight="bold")
label(ax, 84.0, 45.0, "混合路线", fs=8.8, color=DEEP_L, weight="bold")

# 左列
box(ax, 2.0, 31.0, 26.0, 8.0, "源程序", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 2.0, 19.5, 26.0, 8.0, "编译器", fc=DEEP_XL, ec=DEEP_L, fs=8.0, weight="bold")
box(ax, 2.0, 8.0, 26.0, 8.0, "可执行文件", fc=DEEP_BG, ec=DEEP_L, fs=8.0)
arrow(ax, (15.0, 30.6), (15.0, 27.9), color=DEEP, mutation=8)
arrow(ax, (15.0, 19.1), (15.0, 16.4), color=DEEP, mutation=8)
label(ax, 15.0, 3.4, "运行之前全部翻译完", fs=7.0, color=GRAY)

# 中列
box(ax, 36.5, 31.0, 26.0, 8.0, "源程序", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 36.5, 19.5, 26.0, 8.0, "解释器", fc=GOLD_L, ec=GOLD, fs=8.0, weight="bold")
box(ax, 36.5, 8.0, 26.0, 8.0, "直接执行", fc=WHITE, ec=GRAY, fs=8.0)
arrow(ax, (49.5, 30.6), (49.5, 27.9), color=GOLD, mutation=8)
arrow(ax, (49.5, 19.1), (49.5, 16.4), color=GOLD, mutation=8)
label(ax, 49.5, 3.4, "运行中逐句判断、逐句执行", fs=7.0, color=GRAY)

# 右列
box(ax, 71.0, 33.5, 26.0, 7.0, "源程序", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 71.0, 24.0, 26.0, 7.0, "编译器（前端）", fc=DEEP_XL, ec=DEEP_L, fs=7.4)
box(ax, 71.0, 14.5, 26.0, 7.0, "字节码", fc=DEEP_BG, ec=DEEP_L, fs=8.0)
box(ax, 71.0, 5.0, 26.0, 7.0, "虚拟机：解释 + JIT", fc=GOLD_L, ec=GOLD, fs=7.2)
arrow(ax, (84.0, 33.1), (84.0, 31.3), color=DEEP_L, mutation=8)
arrow(ax, (84.0, 23.6), (84.0, 21.8), color=DEEP_L, mutation=8)
arrow(ax, (84.0, 14.1), (84.0, 12.3), color=GOLD, mutation=8)
label(ax, 84.0, 3.4, "热点代码才编译成机器码", fs=7.0, color=GRAY)

# 分隔线
line(ax, (33.0, 5.0), (33.0, 41.0), color=LGRAY, lw=0.8, ls=(0, (2, 3)))
line(ax, (67.5, 5.0), (67.5, 41.0), color=LGRAY, lw=0.8, ls=(0, (2, 3)))

save(fig, "basic", "01", "fig01-1.png")
