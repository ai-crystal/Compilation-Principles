# -*- coding: utf-8 -*-
"""第 4 章插图：一条类型判断规则的读法。运行：python books/code/semantics/ch04/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

label(ax, 50.0, 45.0, "前提", fs=7.4, color=DEEP_L)
box(ax, 8.0, 31.0, 36.0, 9.0, "x 的类型记在 Γ 里", fc=DEEP_BG, ec=DEEP_L, fs=7.8)
box(ax, 56.0, 31.0, 36.0, 9.0, "Γ 是当前环境", fc=DEEP_BG, ec=DEEP_L, fs=7.8)

line(ax, (10.0, 26.5), (90.0, 26.5), color=DEEP, lw=1.1)
label(ax, 50.0, 23.0, "横线读作“所以”", fs=7.2, color=GRAY)

label(ax, 50.0, 20.4, "结论", fs=7.4, color=GOLD)
box(ax, 26.0, 8.5, 48.0, 9.0, "x 在 Γ 下得到类型 T", fc=GOLD_L, ec=GOLD, fs=9.0)
label(ax, 50.0, 3.8, "两行前提成立，这一行结论就成立", fs=7.2, color=GRAY)

save(fig, "semantics", "04", "fig04-1.png")
