# -*- coding: utf-8 -*-
"""第 6 章插图：移进归约轨迹、LR 家族。运行：python books/code/parsing/ch06/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# 图 6-1　移进归约的前几步
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 24))

rows = [
    ("栈", "输入", "动作", None),
    ("", "id + id * id", "移进", None),
    ("id", "+ id * id", "归约 F → id", None),
    ("F", "+ id * id", "归约 T → F", None),
    ("T", "+ id * id", "归约 E → T", None),
    ("E", "+ id * id", "移进", "hi"),
]
cols = [(2.0, 24.0), (26.0, 42.0), (68.0, 30.0)]
rh = 3.0
top = 22.4
for r, (c0, c1, c2, tag) in enumerate(rows):
    y = top - rh * (r + 1)
    for (x, w), txt in zip(cols, (c0, c1, c2)):
        if r == 0:
            fc, tc, wt = DEEP_BG, DEEP, "bold"
        elif tag == "hi":
            fc, tc, wt = GOLD_L, INK, "bold"
        else:
            fc, tc, wt = WHITE, INK, "normal"
        rect(ax, x, y, w, rh, fc=fc, ec=LGRAY, lw=0.6, zorder=2)
        ha = "left" if (r > 0 and x == cols[0][0]) else "center"
        tx = x + 1.6 if ha == "left" else x + w / 2
        label(ax, tx, y + rh / 2, txt, fs=6.6, color=tc, weight=wt, ha=ha)

label(ax, 50.0, 1.0, "栈里永远是活前缀，归约只发生在栈顶", fs=6.8, color=GRAY)

save(fig, "parsing", "06", "fig06-1.png")

# 图 6-2　LR 家族
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 20))

items = [
    ("LR(0)", "不看输入", WHITE, GRAY),
    ("SLR(1)", "用 FOLLOW 集", DEEP_BG, DEEP_L),
    ("LALR(1)", "合并同心项集", DEEP_XL, DEEP_L),
    ("LR(1)", "逐项带前瞻", GOLD_L, GOLD),
]
xs = [1.5, 26.0, 50.5, 75.0]
for (name, sub, fc, ec), x in zip(items, xs):
    box(ax, x, 8.6, 21.5, 7.2, "", fc=fc, ec=ec)
    label(ax, x + 10.75, 13.2, name, fs=8.4, color=INK, weight="bold")
    label(ax, x + 10.75, 10.3, sub, fs=6.5, color=GRAY)

for x in xs[:-1]:
    arrow(ax, (x + 22.0, 12.2), (x + 24.4, 12.2), color=DEEP, mutation=7,
          lw=0.9, shrinkA=0.0, shrinkB=0.0)

label(ax, 50.0, 4.0, "能处理的文法越来越多，自动机的状态也越来越多", fs=6.9, color=GRAY)

save(fig, "parsing", "06", "fig06-2.png")
