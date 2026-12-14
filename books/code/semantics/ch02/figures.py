# -*- coding: utf-8 -*-
"""第 2 章插图：作用域嵌套与作用域栈。运行：python books/code/semantics/ch02/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      LGRAY, GREEN, WHITE, arrow, box, canvas, diagram, label,
                      line, rect, save)

# --- 图 2-1 作用域嵌套 ---------------------------------------------------
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

rect(ax, 2.0, 2.0, 96.0, 46.0, ec=LGRAY, lw=0.9, ls=(0, (3, 3)))
rect(ax, 9.0, 5.0, 86.0, 33.0, ec=DEEP_L, lw=0.9, ls=(0, (3, 3)))
rect(ax, 16.0, 8.0, 44.0, 21.0, ec=GOLD, lw=1.0)

box(ax, 5.0, 39.5, 24.0, 6.5, "int x", fc=DEEP_XL, ec=DEEP_L, fs=7.6)
box(ax, 12.0, 30.5, 24.0, 6.5, "bool y", fc=DEEP_XL, ec=DEEP_L, fs=7.6)
box(ax, 19.0, 17.0, 24.0, 6.5, "int x", fc=GOLD_L, ec=GOLD, fs=7.6)

label(ax, 95.0, 43.0, "全局", fs=7.4, color=GRAY, ha="right")
label(ax, 92.0, 34.0, "函数 f", fs=7.4, color=DEEP_L, ha="right")
label(ax, 57.0, 11.5, "块 { }", fs=7.4, color=GOLD, ha="right")

label(ax, 58.0, 43.0, "两个 x 各占一份存储", fs=7.2, color=GRAY)

save(fig, "semantics", "02", "fig02-1.png")

# --- 图 2-2 作用域栈的进出 -----------------------------------------------
fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 50))

x0, w = 26.0, 34.0
cells = [("全局层", 30.0, DEEP_BG, DEEP_L),
         ("函数层", 20.0, DEEP_XL, DEEP_L),
         ("块层", 10.0, GOLD_L, GOLD)]
for text, y, fc, ec in cells:
    rect(ax, x0, y, w, 8.5, fc=fc, ec=ec, lw=0.9)
    label(ax, x0 + w / 2, y + 4.25, text, fs=8.0)
label(ax, x0 - 3.0, 34.25, "先压入的在上", fs=7.0, color=GRAY, ha="right")

arrow(ax, (66.0, 30.0), (66.0, 14.2), color=GOLD, lw=1.0, mutation=8)
label(ax, 68.0, 22.0, "进入块时压入", fs=7.2, color=GOLD, ha="left")
arrow(ax, (12.0, 14.0), (12.0, 24.0), color=DEEP, lw=1.0, mutation=8)
label(ax, 10.0, 19.0, "离开块时弹出", fs=7.2, color=DEEP, ha="right")
label(ax, 50.0, 4.6, "弹出时整层丢弃，名字随之失效", fs=7.0, color=GRAY)

save(fig, "semantics", "02", "fig02-2.png")
