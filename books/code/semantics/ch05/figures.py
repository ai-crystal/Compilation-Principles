# -*- coding: utf-8 -*-
"""第 5 章插图：三种泛型实现的取舍。运行：python books/code/semantics/ch05/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

xs = [3.0, 36.0, 69.0]
w = 28.0
heads = ["C++ 模板", "Java 泛型", "C# 泛型"]
colors = [DEEP, GOLD, DEEP_L]
for x, t, c in zip(xs, heads, colors):
    label(ax, x + w / 2, 44.0, t, fs=8.8, color=c, weight="bold")

box(ax, xs[0], 28.0, w, 10.0, "每种类型组合\n各生成一份代码", fc=DEEP_BG, ec=DEEP_L, fs=7.6)
box(ax, xs[1], 28.0, w, 10.0, "所有类型共用\n同一份代码", fc=GOLD_L, ec=GOLD, fs=7.6)
box(ax, xs[2], 28.0, w, 10.0, "运行时带着\n类型实参", fc=DEEP_XL, ec=DEEP_L, fs=7.6)

box(ax, xs[0], 14.0, w, 9.0, "编译期全部确定", fc=WHITE, ec=GRAY, fs=7.4)
box(ax, xs[1], 14.0, w, 9.0, "编译期抹掉类型", fc=WHITE, ec=GRAY, fs=7.4)
box(ax, xs[2], 14.0, w, 9.0, "运行时才实例化", fc=WHITE, ec=GRAY, fs=7.4)

tips = ["体积与编译时间上升", "基本类型无法入参", "值类型免于装箱"]
for x, t in zip(xs, tips):
    label(ax, x + w / 2, 7.0, t, fs=7.0, color=GRAY)

save(fig, "semantics", "05", "fig05-1.png")
