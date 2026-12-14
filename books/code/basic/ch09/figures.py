# -*- coding: utf-8 -*-
"""第 9 章插图：干扰图、栈帧布局。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import matplotlib.pyplot as plt
from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

# ------------------------------------------------------------------ 图 9-1
fig, ax = diagram(6.8, 2.8, xlim=(0, 100), ylim=(0, 42))

ax.add_patch(plt.Circle((26.0, 22.0), 6.2, facecolor=DEEP_XL, edgecolor=DEEP_L, lw=1.2))
ax.add_patch(plt.Circle((52.0, 34.0), 6.2, facecolor=WHITE, edgecolor=GRAY, lw=1.2))
ax.add_patch(plt.Circle((52.0, 10.0), 6.2, facecolor=WHITE, edgecolor=GRAY, lw=1.2))
label(ax, 26.0, 22.0, "a", fs=9.0, color=INK)
label(ax, 52.0, 34.0, "b", fs=9.0, color=INK)
label(ax, 52.0, 10.0, "c", fs=9.0, color=INK)

line(ax, (31.6, 24.6), (46.6, 31.4), color=INK, lw=1.0)
line(ax, (31.6, 19.4), (46.6, 12.6), color=INK, lw=1.0)

label(ax, 76.0, 34.0, "a 与 b：冲突", fs=7.0, color=GRAY, ha="left")
label(ax, 76.0, 10.0, "b 与 c：冲突", fs=7.0, color=GRAY, ha="left")
label(ax, 76.0, 22.0, "a 与 c：可以同色", fs=7.0, color=DEEP, ha="left")

label(ax, 50.0, 1.6, "两种颜色即可着色，等于用两个寄存器放下三个值", fs=6.6, color=GRAY)

save(fig, "basic", "09", "fig09-1.png")

# ------------------------------------------------------------------ 图 9-2
fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 46))

rows = [
    (36.0, "调用者的参数区、返回地址", WHITE, GRAY),
    (28.0, "保存的帧指针、被调用者保存的寄存器", DEEP_XL, DEEP_L),
    (20.0, "局部变量", DEEP_XL, DEEP_L),
    (12.0, "临时空间、传参区", WHITE, GRAY),
]
for y, text, fc, ec in rows:
    box(ax, 20.0, y, 56.0, 6.6, text, fc=fc, ec=ec, fs=6.8)

arrow(ax, (12.0, 42.0), (12.0, 9.0), color=GRAY, lw=1.0, mutation=7)
label(ax, 10.0, 30.0, "栈向低地址增长", fs=6.4, color=GRAY, rotation=90)

label(ax, 84.0, 39.0, "高地址", fs=6.4, color=GRAY, ha="center")
label(ax, 84.0, 12.0, "低地址", fs=6.4, color=GRAY, ha="center")
label(ax, 48.0, 6.0, "栈指针指向栈顶，帧指针指向本帧的固定位置", fs=6.4, color=GRAY)

save(fig, "basic", "09", "fig09-2.png")
