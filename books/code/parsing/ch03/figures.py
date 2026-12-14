# -*- coding: utf-8 -*-
"""第 3 章插图：扫描循环、字节到字符类的映射。运行：python books/code/parsing/ch03/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# 图 3-1　一次扫描的四步
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 20))

steps = [
    ("跳过空白与注释", WHITE, GRAY),
    ("按首字符分派", DEEP_XL, DEEP_L),
    ("循环吞字符", DEEP_BG, DEEP_L),
    ("回退并输出", GOLD_L, GOLD),
]
xs = [1.5, 26.5, 51.5, 76.5]
for (title, fc, ec), x in zip(steps, xs):
    box(ax, x, 10.6, 21.5, 6.4, "", fc=fc, ec=ec)
    label(ax, x + 10.75, 13.8, title, fs=7.8, color=INK, weight="bold")

for x in xs[:-1]:
    arrow(ax, (x + 22.0, 13.8), (x + 24.9, 13.8), color=DEEP, mutation=7,
          lw=0.9, shrinkA=0.0, shrinkB=0.0)

label(ax, 50.0, 5.0, "每调用一次只产出一个记号，读到哪一步由最长匹配决定", fs=7.0, color=GRAY)

save(fig, "parsing", "03", "fig03-1.png")

# 图 3-2　字节值到字符类的映射
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 22))

CONTROL = LGRAY
CLASS_OF = {}
for b in range(256):
    if b < 32 or b == 127:
        CLASS_OF[b] = (CONTROL, "控制")
    else:
        CLASS_OF[b] = (WHITE, "其他")
for b in (9, 10, 13, 32):
    CLASS_OF[b] = (DEEP_XL, "空白")
for b in range(48, 58):
    CLASS_OF[b] = (GOLD_L, "数字")
for b in range(65, 91):
    CLASS_OF[b] = (DEEP_L, "大写")
for b in range(97, 123):
    CLASS_OF[b] = (DEEP, "小写")
for b in range(128, 256):
    CLASS_OF[b] = (DEEP_BG, "扩展")

cw, ch = 2.72, 1.52
x0, y0 = 3.0, 8.6
for b in range(256):
    row, col = b // 32, b % 32
    fc = CLASS_OF[b][0]
    rect(ax, x0 + col * cw, y0 + (7 - row) * ch, cw, ch,
         fc=fc, ec=LGRAY, lw=0.35, zorder=2)

label(ax, 1.4, y0 + 7.6 * ch + 0.9, "0", fs=6.4, color=GRAY, ha="center")
label(ax, 96.4, y0 + 7.6 * ch + 0.9, "255", fs=6.4, color=GRAY, ha="center")

legend = [
    (CONTROL, "控制"),
    (DEEP_XL, "空白"),
    (GOLD_L, "数字"),
    (DEEP_L, "大写"),
    (DEEP, "小写"),
    (WHITE, "其他"),
    (DEEP_BG, "扩展"),
]
lx = 13.0
for fc, name in legend:
    rect(ax, lx, 4.9, 2.6, 1.15, fc=fc, ec=GRAY, lw=0.5, zorder=2)
    label(ax, lx + 3.6, 5.45, name, fs=6.6, color=INK, ha="left")
    lx += 11.6

save(fig, "parsing", "03", "fig03-2.png")
