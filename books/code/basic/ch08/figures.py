# -*- coding: utf-8 -*-
"""第 8 章插图：循环不变量外提前后。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.1, xlim=(0, 100), ylim=(0, 46))

box(ax, 3.0, 5.0, 42.0, 38.0, "", fc="#fbfbf8", ec=LGRAY)
box(ax, 55.0, 5.0, 42.0, 38.0, "", fc="#fbfbf8", ec=LGRAY)

label(ax, 24.0, 39.4, "优化前", fs=7.6, color=GRAY, weight="bold")
label(ax, 76.0, 39.4, "优化后", fs=7.6, color=DEEP, weight="bold")

before = [
    (33.0, "for (i = 0; i < n; i++) {", INK),
    (27.0, "    t = a * b;", GOLD),
    (21.0, "    s = s + t + i;", INK),
    (15.0, "}", INK),
]
after = [
    (33.0, "t = a * b;", DEEP),
    (27.0, "for (i = 0; i < n; i++) {", INK),
    (21.0, "    s = s + t + i;", INK),
    (15.0, "}", INK),
]
for y, text, color in before:
    ax.text(5.5, y, text, fontsize=7.2, family="monospace", color=color, va="center")
for y, text, color in after:
    ax.text(57.5, y, text, fontsize=7.2, family="monospace", color=color, va="center")

arrow(ax, (45.8, 24.0), (54.2, 24.0), color=GRAY, lw=1.2, mutation=9)
label(ax, 50.0, 27.0, "外提", fs=6.6, color=GRAY)

label(ax, 24.0, 10.0, "每轮重算一次乘法", fs=6.6, color=GRAY)
label(ax, 76.0, 10.0, "全程只算一次", fs=6.6, color=GRAY)

label(ax, 50.0, 1.6, "前提：循环体内没有修改 a 与 b，且 a * b 不会翻越循环边界产生副作用",
      fs=6.4, color=GRAY)

save(fig, "basic", "08", "fig08-1.png")
