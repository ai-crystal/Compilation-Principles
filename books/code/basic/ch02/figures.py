# -*- coding: utf-8 -*-
"""第 2 章插图：发展时间轴、语言层级与自动机的对应。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

# ------------------------------------------------------------------ 图 2-1
fig, ax = diagram(6.8, 3.1, xlim=(0, 100), ylim=(0, 45))

X0, X1 = 5.0, 94.0
Y0 = 22.0
YEAR0, YEAR1 = 1954, 2021


def px(year: float) -> float:
    return X0 + (year - YEAR0) * (X1 - X0) / (YEAR1 - YEAR0)


line(ax, (X0 - 1.0, Y0), (X1 + 1.0, Y0), color=GRAY, lw=1.1)
arrow(ax, (X1 + 0.8, Y0), (X1 + 3.2, Y0), color=GRAY, lw=1.1, mutation=7)
for yr in (1960, 1980, 2000, 2020):
    line(ax, (px(yr), Y0 - 0.9), (px(yr), Y0 + 0.9), color=GRAY, lw=0.9)
    label(ax, px(yr), Y0 - 3.6, str(yr), fs=6.4, color=GRAY)

ITEMS = [
    (1954, "FORTRAN 立项", 31.0),
    (1960, "ALGOL 60 与 BNF", 39.0),
    (1965, "LR 分析法", 11.0),
    (1975, "yacc 与 lex", 31.0),
    (1981, "图着色寄存器分配", 39.0),
    (1987, "GCC", 11.0),
    (1991, "SSA 构造算法", 31.0),
    (1995, "Java 与 JIT", 39.0),
    (2003, "LLVM", 11.0),
    (2009, "CompCert 形式验证", 31.0),
    (2019, "MLIR 与 Wasm", 39.0),
]

for year, text, y in ITEMS:
    x = px(year)
    above = y > Y0
    line(ax, (x, Y0 + (1.0 if above else -1.0)), (x, y - (3.0 if above else -3.0)),
         color=LGRAY, lw=0.8)
    ax.plot([x], [Y0], marker="o", markersize=3.2, color=DEEP, zorder=6)
    ha = "right" if x > 86 else ("left" if x < 12 else "center")
    label(ax, x, y, text, fs=6.6, color=INK, ha=ha)

label(ax, 50.0, 2.8, "同一时期往往有多项进展，图中只标出与本书主线关系最直接的节点",
      fs=6.4, color=GRAY)

save(fig, "basic", "02", "fig02-1.png")

# ------------------------------------------------------------------ 图 2-2
fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 47))

label(ax, 21.0, 43.4, "语言成分", fs=7.4, color=DEEP, weight="bold")
label(ax, 78.0, 43.4, "对应的机器模型", fs=7.4, color=DEEP, weight="bold")

rows = [
    (32.5, "词法：正则文法", "有限自动机", DEEP_XL, "按字符逐个走，只要记住当前状态"),
    (21.5, "语法：上下文无关文法", "下推自动机", DEEP_XL, "多一个栈，才能记住括号和嵌套"),
    (10.5, "语义与类型", "没有现成的自动机", GOLD_L, "要靠符号表、类型规则和推理"),
]
for y, left, right, fc, note in rows:
    box(ax, 4.0, y, 34.0, 8.0, left, fc=WHITE, ec=GRAY, fs=7.6)
    box(ax, 62.0, y, 34.0, 8.0, right, fc=fc, ec=DEEP_L, fs=7.6)
    arrow(ax, (38.6, y + 4.0), (61.4, y + 4.0), color=GRAY, lw=1.0, mutation=7)
    label(ax, 50.0, y - 2.0, note, fs=6.4, color=GRAY)

save(fig, "basic", "02", "fig02-2.png")
