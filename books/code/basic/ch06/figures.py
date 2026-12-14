# -*- coding: utf-8 -*-
"""第 6 章插图：嵌套作用域与符号表栈。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 46))

# 左侧：源代码片段
box(ax, 3.0, 4.0, 40.0, 38.0, "", fc="#fbfbf8", ec=LGRAY)
code = [
    (38.0, "int g;", INK),
    (31.5, "void f(int p) {", INK),
    (25.0, "  int x;", INK),
    (18.5, "  for (...) {", INK),
    (12.0, "    int x;", DEEP),
    (5.5, "  }", INK),
]
for y, text, color in code:
    ax.text(5.5, y, text, fontsize=7.4, family="monospace", color=color, va="center")

# 右侧：三层符号表，栈顶在下方
layers = [
    (26.0, "for 块（最内层）", [("x", "int")], GOLD_L, GOLD),
    (15.0, "函数 f", [("p", "int"), ("x", "int")], DEEP_XL, DEEP_L),
    (4.0, "全局", [("g", "int")], DEEP_XL, DEEP_L),
]
for y, name, rows, fc, ec in layers:
    box(ax, 57.0, y, 40.0, 8.6, "", fc=WHITE, ec=ec)
    label(ax, 59.0, y + 6.6, name, fs=6.9, color=ec, ha="left", weight="bold")
    for i, (nm, ty) in enumerate(rows):
        label(ax, 59.0, y + 4.0 - i * 2.4, "%s : %s" % (nm, ty), fs=6.5,
              color=INK, ha="left")

label(ax, 77.0, 43.0, "符号表栈", fs=7.0, color=GRAY)

# 查找方向：从内层向外层
arrow(ax, (54.2, 7.0), (54.2, 33.0), color=GRAY, lw=1.0, mutation=6)
label(ax, 52.8, 20.0, "查找方向", fs=6.2, color=GRAY, rotation=90)
label(ax, 77.0, 38.4, "内层同名声明遮蔽外层", fs=6.3, color=GRAY)

save(fig, "basic", "06", "fig06-1.png")
