# -*- coding: utf-8 -*-
"""第 11 章插图：源码、调试信息与机器码的映射。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.1, xlim=(0, 100), ylim=(0, 46))

label(ax, 15.0, 42.4, "源代码", fs=7.4, color=GRAY, weight="bold")
label(ax, 50.0, 42.4, "调试信息", fs=7.4, color=DEEP, weight="bold")
label(ax, 85.0, 42.4, "机器码", fs=7.4, color=GOLD, weight="bold")

src = [(34.0, "12  int f(int x) {"), (27.0, "13      return x * 2;"),
       (20.0, "14  }"), (13.0, "15  int y = f(3);")]
for y, text in src:
    ax.text(3.0, y, text, fontsize=6.8, family="monospace", color=INK, va="center")

box(ax, 38.0, 26.0, 26.0, 8.0, "行号表\n地址 → 文件:行", fc=DEEP_XL, ec=DEEP_L, fs=6.6)
box(ax, 38.0, 12.0, 26.0, 8.0, "变量位置\n地址区间 → 位置", fc=DEEP_BG, ec=DEEP_L, fs=6.6)

ins = [(34.0, "0x1010  push rbp"), (27.0, "0x1020  lea eax,[rdi*2]"),
       (20.0, "0x1024  pop rbp"), (13.0, "0x1030  call f")]
for y, text in ins:
    ax.text(68.0, y, text, fontsize=6.8, family="monospace", color=GOLD, va="center")

arrow(ax, (30.4, 27.0), (37.6, 29.6), color=GRAY, lw=0.8, mutation=5)
arrow(ax, (30.4, 13.0), (37.6, 16.4), color=GRAY, lw=0.8, mutation=5)
arrow(ax, (64.4, 30.0), (67.6, 27.4), color=DEEP, lw=0.8, mutation=5)
arrow(ax, (64.4, 16.0), (67.6, 20.0), color=DEEP, lw=0.8, mutation=5)

label(ax, 50.0, 4.6, "调试器靠这两张表把指令地址还原成源码位置与变量值", fs=6.6, color=GRAY)
label(ax, 50.0, 1.8, "优化会打乱对应关系，变量可能被拆开、搬走或消除", fs=6.4, color=GRAY)

save(fig, "basic", "11", "fig11-1.png")
