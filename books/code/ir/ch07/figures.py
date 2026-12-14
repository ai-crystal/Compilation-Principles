# -*- coding: utf-8 -*-
"""第 7 章插图：循环不变量外提。运行：python books/code/ir/ch07/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 4.0, 35.0, 26.0, 7.5, "preheader", fc=WHITE, ec=GRAY, fs=7.4)
box(ax, 40.0, 35.0, 34.0, 7.5, "t = a * b 外提", fc=GOLD_L, ec=GOLD, fs=7.2,
    weight="bold")
box(ax, 4.0, 20.0, 26.0, 7.5, "循环头", fc=DEEP_XL, ec=DEEP_L, fs=7.4,
    weight="bold")
box(ax, 4.0, 5.0, 26.0, 7.5, "循环体\nx = x + t", fc=DEEP_BG, ec=DEEP_L, fs=7.0)

arrow(ax, (17.0, 34.8), (17.0, 27.8), color=DEEP, lw=1.0, mutation=8)
arrow(ax, (17.0, 19.8), (17.0, 12.8), color=DEEP, lw=1.0, mutation=8)

# 回边：从循环体左侧绕回循环头
line(ax, (3.8, 8.7), (1.4, 8.7), color=DEEP, lw=1.0)
line(ax, (1.4, 8.7), (1.4, 23.7), color=DEEP, lw=1.0)
arrow(ax, (1.4, 23.7), (3.8, 23.7), color=DEEP, lw=1.0, mutation=8)

# 外提：从循环体跳到 preheader 旁边
arrow(ax, (30.2, 10.5), (39.8, 36.5), color=GOLD, lw=1.1, mutation=9,
      ls=(0, (4, 3)), rad=-0.25)
label(ax, 68.0, 24.0, "每轮都要算\n现在只算一次", fs=7.0, color=GOLD, ha="left")
label(ax, 22.0, 47.0, "外提：搬出循环", fs=7.4, color=GRAY)

save(fig, "ir", "07", "fig07-1.png")
