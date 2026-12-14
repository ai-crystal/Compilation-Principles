# -*- coding: utf-8 -*-
"""第 7 章插图：控制流图、φ 函数。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

# ------------------------------------------------------------------ 图 7-1
fig, ax = diagram(6.8, 3.3, xlim=(0, 100), ylim=(0, 48))

blocks = [
    (18.0, 34.0, "B1　初始化\ni = 0, s = 0", WHITE, GRAY),
    (18.0, 20.0, "B2　判断\ni < n ?", DEEP_XL, DEEP_L),
    (18.0, 6.0, "B3　循环体\ns = s + i\ni = i + 1", DEEP_XL, DEEP_L),
    (60.0, 20.0, "B4　返回\nreturn s", GOLD_L, GOLD),
]
for x, y, text, fc, ec in blocks:
    box(ax, x, y, 30.0, 9.0, text, fc=fc, ec=ec, fs=6.8)

arrow(ax, (33.0, 33.6), (33.0, 29.4), color=GRAY, lw=1.0, mutation=7)
arrow(ax, (33.0, 19.6), (33.0, 15.4), color=DEEP, lw=1.0, mutation=7)
label(ax, 35.0, 17.4, "真", fs=6.2, color=DEEP, ha="left")

# 回边
arrow(ax, (18.0, 10.5), (6.0, 10.5), color=GOLD, lw=1.0, mutation=7)
line(ax, (6.0, 10.5), (6.0, 24.5), color=GOLD, lw=1.0)
arrow(ax, (6.0, 24.5), (17.6, 24.5), color=GOLD, lw=1.0, mutation=7)
label(ax, 6.8, 17.0, "回边", fs=6.2, color=GOLD, ha="left", rotation=90)

arrow(ax, (48.4, 24.5), (59.6, 24.5), color=GRAY, lw=1.0, mutation=7)
label(ax, 54.0, 26.6, "假", fs=6.2, color=GRAY)

label(ax, 77.0, 34.0, "B2 是循环头", fs=6.4, color=DEEP, ha="center")
label(ax, 77.0, 30.4, "B3 有一条边回到 B2", fs=6.4, color=GRAY, ha="center")

save(fig, "basic", "07", "fig07-1.png")

# ------------------------------------------------------------------ 图 7-2
fig, ax = diagram(6.8, 2.8, xlim=(0, 100), ylim=(5, 43))

box(ax, 6.0, 30.0, 26.0, 8.0, "入口", fc=WHITE, ec=GRAY, fs=7.4)
box(ax, 42.0, 34.0, 24.0, 7.0, "x1 = 1", fc=DEEP_XL, ec=DEEP_L, fs=7.4)
box(ax, 42.0, 22.0, 24.0, 7.0, "x2 = 2", fc=DEEP_XL, ec=DEEP_L, fs=7.4)
box(ax, 72.0, 28.0, 24.0, 8.4, "x3 = φ(x1, x2)", fc=GOLD_L, ec=GOLD, fs=6.6)

arrow(ax, (32.4, 34.6), (41.6, 37.0), color=GRAY, lw=0.9, mutation=6)
arrow(ax, (32.4, 33.4), (41.6, 26.0), color=GRAY, lw=0.9, mutation=6)
label(ax, 37.2, 39.4, "条件真", fs=6.0, color=GRAY)
label(ax, 37.2, 21.4, "条件假", fs=6.0, color=GRAY)

arrow(ax, (66.4, 37.5), (71.6, 33.6), color=DEEP, lw=0.9, mutation=6)
arrow(ax, (66.4, 25.5), (71.6, 30.4), color=DEEP, lw=0.9, mutation=6)

label(ax, 84.0, 20.0, "下游只看到 x3", fs=6.4, color=GRAY)
label(ax, 50.0, 8.0, "φ 不是机器指令，它只是记录“这个值来自哪条路径”", fs=6.6, color=GRAY)

save(fig, "basic", "07", "fig07-2.png")
