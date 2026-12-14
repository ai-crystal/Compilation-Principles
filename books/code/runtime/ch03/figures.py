# -*- coding: utf-8 -*-
"""第 3 章插图。运行：python books/code/runtime/ch03/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# ---------------------------------------------------------------- 图 3-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

rect(ax, 6.0, 32.0, 42.0, 10.0, fc=DEEP_XL, ec=DEEP_L, lw=0.9, zorder=2)
rect(ax, 48.0, 32.0, 18.0, 10.0, fc=WHITE, ec=DEEP_L, lw=0.9, zorder=2)
rect(ax, 66.0, 32.0, 28.0, 10.0, fc=BG, ec=GRAY, lw=0.9, zorder=2)

label(ax, 27.0, 37.0, "标记字", fs=8.2, color=INK, weight="bold")
label(ax, 57.0, 37.0, "类型指针", fs=8.0, color=INK)
label(ax, 80.0, 37.0, "字段区", fs=8.0, color=INK)

label(ax, 27.0, 45.0, "8 字节", fs=7.0, color=GRAY)
label(ax, 57.0, 45.0, "4 或 8 字节", fs=7.0, color=GRAY)
label(ax, 80.0, 45.0, "按字段排布", fs=7.0, color=GRAY)

parts = [("哈希", 6.0, 20.0), ("年龄", 27.5, 9.0), ("锁位", 38.0, 10.0)]
for text, x, w in parts:
    box(ax, x, 19.0, w, 7.0, text, fc=WHITE, ec=DEEP_L, fs=7.2)
    line(ax, (x + w / 2, 31.6), (x + w / 2, 26.4), color=GRAY, lw=0.7, ls=(0, (2, 2)))

label(ax, 56.0, 22.5, "同一位在不同状态下含义不同", fs=7.2, color=GRAY, ha="left")
label(ax, 44.0, 10.0, "标记字的位随对象状态改变含义", fs=7.2, color=GRAY)

save(fig, "runtime", "03", "fig03-1.png")

# ---------------------------------------------------------------- 图 3-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 10.0, 38.0, 34.0, 7.0, "调用者帧", fc=WHITE, ec=GRAY, fs=8.0)
box(ax, 10.0, 28.0, 34.0, 7.0, "帧元数据", fc=DEEP_XL, ec=DEEP_L, fs=8.0)
box(ax, 10.0, 19.0, 34.0, 7.0, "操作数栈", fc=BG, ec=DEEP_L, fs=8.0)
box(ax, 10.0, 10.0, 34.0, 7.0, "局部变量槽", fc=BG, ec=DEEP_L, fs=8.0)

arrow(ax, (27.0, 37.6), (27.0, 35.4), color=DEEP, mutation=7)
arrow(ax, (27.0, 27.6), (27.0, 26.4), color=DEEP, mutation=7)
arrow(ax, (27.0, 18.6), (27.0, 17.4), color=DEEP, mutation=7)

box(ax, 52.0, 24.5, 40.0, 14.0, "返回地址\n上一帧指针\n字节码位置", fc=WHITE, ec=GOLD, fs=7.4)
arrow(ax, (44.4, 31.5), (51.4, 31.5), color=GOLD, mutation=7)
label(ax, 72.0, 20.0, "帧元数据的内容", fs=7.0, color=GRAY)

label(ax, 27.0, 4.5, "局部变量与操作数栈的大小在编译期算好", fs=7.0, color=GRAY)

save(fig, "runtime", "03", "fig03-2.png")
