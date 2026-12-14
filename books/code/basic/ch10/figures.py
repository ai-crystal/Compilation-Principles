# -*- coding: utf-8 -*-
"""第 10 章插图：静态链接、动态链接路径。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

# ------------------------------------------------------------------ 图 10-1
fig, ax = diagram(6.8, 3.0, xlim=(0, 100), ylim=(0, 44))

label(ax, 50.0, 41.0, "静态链接", fs=8.0, color=DEEP, weight="bold")

box(ax, 3.0, 28.0, 20.0, 7.0, "a.o", fc=WHITE, ec=GRAY, fs=7.4)
box(ax, 3.0, 18.0, 20.0, 7.0, "b.o", fc=WHITE, ec=GRAY, fs=7.4)
box(ax, 3.0, 8.0, 20.0, 7.0, "libm.a", fc=DEEP_BG, ec=DEEP_L, fs=7.4)

box(ax, 38.0, 17.0, 22.0, 12.0, "链接器", fc=DEEP_XL, ec=DEEP_L, fs=8.0, weight="bold")
box(ax, 72.0, 17.0, 24.0, 12.0, "可执行文件\n（自包含）", fc=GOLD_L, ec=GOLD, fs=7.2)

arrow(ax, (23.4, 31.5), (37.6, 26.0), color=GRAY, lw=1.0, mutation=7)
arrow(ax, (23.4, 21.5), (37.6, 22.4), color=GRAY, lw=1.0, mutation=7)
arrow(ax, (23.4, 11.5), (37.6, 19.0), color=GRAY, lw=1.0, mutation=7)
arrow(ax, (60.4, 23.0), (71.6, 23.0), color=GOLD, lw=1.1, mutation=8)

label(ax, 50.0, 4.0, "符号在这一步全部解析，运行时不再依赖外部库文件", fs=6.6, color=GRAY)

save(fig, "basic", "10", "fig10-1.png")

# ------------------------------------------------------------------ 图 10-2
fig, ax = diagram(6.8, 3.0, xlim=(0, 100), ylim=(0, 42))

box(ax, 2.0, 20.0, 20.0, 9.0, "程序代码\ncall printf", fc=WHITE, ec=GRAY, fs=6.6)
box(ax, 28.0, 20.0, 19.0, 9.0, "PLT\n中转条目", fc=DEEP_XL, ec=DEEP_L, fs=6.6)
box(ax, 53.0, 20.0, 18.0, 9.0, "GOT\n函数地址", fc=GOLD_L, ec=GOLD, fs=6.6)
box(ax, 78.0, 20.0, 19.0, 9.0, "printf\n（库代码）", fc=DEEP_BG, ec=DEEP_L, fs=6.4)
box(ax, 53.0, 4.0, 18.0, 9.0, "动态链接器", fc="#f6f6f3", ec=LGRAY, fs=6.6)

arrow(ax, (22.4, 24.5), (27.6, 24.5), color=GRAY, lw=1.0, mutation=7)
arrow(ax, (47.4, 24.5), (52.6, 24.5), color=DEEP, lw=1.0, mutation=7)
label(ax, 50.0, 27.2, "查表", fs=6.0, color=DEEP)
arrow(ax, (71.4, 24.5), (77.6, 24.5), color=GOLD, lw=1.1, mutation=7)
label(ax, 74.5, 27.2, "跳转", fs=6.0, color=GOLD)

arrow(ax, (37.5, 19.6), (52.6, 10.0), color=GRAY, lw=0.9, mutation=6, ls=(0, (3, 2)))
label(ax, 42.0, 12.4, "首次调用", fs=6.0, color=GRAY)
arrow(ax, (62.0, 13.4), (62.0, 19.6), color=GRAY, lw=0.9, mutation=6, ls=(0, (3, 2)))
label(ax, 63.4, 16.2, "填表", fs=6.0, color=GRAY, ha="left")

label(ax, 50.0, 0.8, "第一次调用经由动态链接器解析，之后直接走 GOT 中缓存好的地址",
      fs=6.4, color=GRAY)

save(fig, "basic", "10", "fig10-2.png")
