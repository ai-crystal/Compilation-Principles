# -*- coding: utf-8 -*-
"""第 4 章插图：记号切分、词法自动机。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import matplotlib.pyplot as plt
from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

# ------------------------------------------------------------------ 图 4-1
fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 47))

box(ax, 3.0, 34.0, 94.0, 7.0, "", fc="#fbfbf8", ec=LGRAY)
ax.text(5.0, 37.5, "int sum(int n) {  // sum", fontsize=8.4, color=INK,
        family="monospace", va="center", ha="left")

tokens = [("int", "关键字", DEEP_XL, DEEP_L), ("sum", "标识符", WHITE, GRAY),
          ("(", "分隔符", WHITE, GRAY), ("int", "关键字", DEEP_XL, DEEP_L),
          ("n", "标识符", WHITE, GRAY), (")", "分隔符", WHITE, GRAY),
          ("{", "分隔符", WHITE, GRAY), ("// sum", "注释，丢弃", "#f2f2f2", LGRAY)]
w, gap = 10.6, 1.4
for i, (text, kind, fc, ec) in enumerate(tokens):
    x = 3.0 + i * (w + gap)
    box(ax, x, 20.0, w, 6.4, text, fc=fc, ec=ec, fs=7.0)
    label(ax, x + w / 2, 16.6, kind, fs=6.0, color=GRAY)
    if i < len(tokens) - 1:
        arrow(ax, (x + w / 2, 33.6), (x + w / 2, 26.8), color=LGRAY, lw=0.7,
              mutation=5, zorder=1)

label(ax, 50.0, 9.4, "空白在切分时起分隔作用，本身不产生记号；注释整段丢弃",
      fs=6.6, color=GRAY)
label(ax, 50.0, 5.4, "每个记号带上类别与行列位置，语法分析只看类别",
      fs=6.6, color=GRAY)

save(fig, "basic", "04", "fig04-1.png")

# ------------------------------------------------------------------ 图 4-2
fig, ax = diagram(6.8, 2.9, xlim=(0, 100), ylim=(0, 42))


def node(x, y, text, accept=False):
    ax.add_patch(plt.Circle((x, y), 5.0, facecolor=WHITE, edgecolor=DEEP, lw=1.2, zorder=4))
    if accept:
        ax.add_patch(plt.Circle((x, y), 3.8, facecolor="none", edgecolor=DEEP, lw=0.9, zorder=5))
    label(ax, x, y, text, fs=8.0, color=INK, zorder=6)


node(12.0, 21.0, "1")
node(48.0, 30.0, "2", accept=True)
node(48.0, 10.0, "3", accept=True)

arrow(ax, (2.0, 21.0), (6.6, 21.0), color=GRAY, lw=1.0, mutation=7)
label(ax, 4.4, 23.4, "开始", fs=6.2, color=GRAY)

arrow(ax, (16.6, 24.2), (43.2, 28.6), color=DEEP, lw=1.0, mutation=7)
label(ax, 29.0, 29.6, "字母或下划线", fs=6.4, color=DEEP)

arrow(ax, (16.6, 17.8), (43.2, 11.4), color=GOLD, lw=1.0, mutation=7)
label(ax, 29.0, 11.0, "数字", fs=6.4, color=GOLD)

ax.annotate("", xy=(53.4, 27.6), xytext=(53.4, 32.4), zorder=6,
            arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-1.5",
                            color=DEEP, lw=1.0, shrinkA=0, shrinkB=0, mutation_scale=8))
label(ax, 60.2, 30.0, "字母、数字、下划线", fs=6.4, color=DEEP, ha="left")

ax.annotate("", xy=(53.4, 7.6), xytext=(53.4, 12.4), zorder=6,
            arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-1.5",
                            color=GOLD, lw=1.0, shrinkA=0, shrinkB=0, mutation_scale=8))
label(ax, 60.2, 10.0, "数字", fs=6.4, color=GOLD, ha="left")

label(ax, 63.0, 36.4, "双圈表示接受状态", fs=6.2, color=GRAY, ha="left")
label(ax, 63.0, 3.4, "读到别的字符就退回一格，输出记号", fs=6.2, color=GRAY, ha="left")

save(fig, "basic", "04", "fig04-2.png")
