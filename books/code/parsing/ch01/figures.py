# -*- coding: utf-8 -*-
"""第 1 章插图：扫描流水线与词法单元类别。运行：python books/code/parsing/ch01/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# 图 1-1　从字符流到语法树
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 20))

names = [
    ("字符流", "源文件字节", WHITE, GRAY),
    ("扫描器", "正则规则", DEEP_XL, DEEP_L),
    ("记号流", "类型与位置", DEEP_BG, DEEP_L),
    ("分析器", "上下文无关文法", GOLD_L, GOLD),
    ("语法树", "结构", WHITE, GRAY),
]
xs = [1.5, 21.0, 40.5, 60.0, 79.5]
for (title, sub, fc, ec), x in zip(names, xs):
    box(ax, x, 8.2, 16.5, 7.4, "", fc=fc, ec=ec)
    label(ax, x + 8.25, 13.2, title, fs=8.6, color=INK, weight="bold")
    label(ax, x + 8.25, 10.2, sub, fs=6.6, color=GRAY)

for x in xs[:-1]:
    arrow(ax, (x + 17.0, 11.9), (x + 19.2, 11.9), color=DEEP, mutation=7, lw=0.9, shrinkA=0.0, shrinkB=0.0)

label(ax, 50.0, 3.2, "每一层只处理一种抽象，越往后越接近程序的结构", fs=7.0, color=GRAY)

save(fig, "parsing", "01", "fig01-1.png")

# 图 1-2　词法单元的六种类别
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 22))

cats = [
    ("关键字", "int  if  else  while"),
    ("标识符", "count  _tmp"),
    ("字面量", "30  0x1F  \"hi\""),
    ("运算符", "=  ==  +  *"),
    ("注释", "// 与 /* */"),
    ("空白", "空格  制表  换行"),
]
pos = [(2.0, 12.4), (35.5, 12.4), (69.0, 12.4),
       (2.0, 2.6), (35.5, 2.6), (69.0, 2.6)]
for i, ((name, sample), (x, y)) in enumerate(zip(cats, pos)):
    fc = DEEP_BG if i % 2 == 0 else WHITE
    box(ax, x, y, 29.0, 7.4, "", fc=fc, ec=DEEP_L, lw=0.8)
    label(ax, x + 14.5, y + 5.0, name, fs=8.2, color=DEEP, weight="bold")
    label(ax, x + 14.5, y + 1.9, sample, fs=6.7, color=INK)

save(fig, "parsing", "01", "fig01-2.png")
