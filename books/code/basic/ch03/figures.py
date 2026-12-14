# -*- coding: utf-8 -*-
"""第 3 章插图：编译流水线、四种编译器形态。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, rect, save)

# ------------------------------------------------------------------ 图 3-1
fig, ax = diagram(6.8, 3.1, xlim=(0, 100), ylim=(4, 48))

stages = ["源码", "预处理", "词法", "语法", "语义", "IR", "优化", "后端"]
w, gap = 9.6, 2.1
x0, y, h = 2.0, 32.0, 7.4
centers = []
for i, name in enumerate(stages):
    x = x0 + i * (w + gap)
    fc = WHITE if i < 2 else (DEEP_XL if i < 5 else GOLD_L)
    ec = GRAY if i < 2 else (DEEP_L if i < 5 else GOLD)
    box(ax, x, y, w, h, name, fc=fc, ec=ec, fs=6.9)
    centers.append(x + w / 2)
    if i:
        arrow(ax, (x - gap + 0.2, y + h / 2), (x - 0.2, y + h / 2),
              color=GRAY, lw=0.9, mutation=6)


def bracket(x_from, x_to, text, color):
    yb = 27.6
    line(ax, (x_from, yb + 1.4), (x_from, yb), color=color, lw=0.9)
    line(ax, (x_from, yb), (x_to, yb), color=color, lw=0.9)
    line(ax, (x_to, yb), (x_to, yb + 1.4), color=color, lw=0.9)
    label(ax, (x_from + x_to) / 2, yb - 2.3, text, fs=6.8, color=color)


bracket(centers[2] - 4.0, centers[4] + 4.0, "前端：读懂源程序", DEEP)
bracket(centers[5] - 4.0, centers[6] + 4.0, "中端：改写", DEEP)
bracket(centers[7] - 4.6, centers[7] + 4.6, "后端", GOLD)

# 后端输出目标文件，再交给下游工具
cx = centers[7] + 4.9
line(ax, (cx, 31.0), (cx, 20.0), color=GOLD, lw=1.0)
line(ax, (cx, 20.0), (60.0, 20.0), color=GOLD, lw=1.0)
arrow(ax, (60.0, 20.0), (60.0, 15.4), color=GOLD, lw=1.0, mutation=7)
label(ax, 63.0, 21.8, "目标文件", fs=6.4, color=GRAY, ha="left")

box(ax, 54.6, 8.0, 12.4, 6.6, "汇编器", fc=WHITE, ec=GRAY, fs=6.8)
box(ax, 69.6, 8.0, 12.4, 6.6, "链接器", fc=WHITE, ec=GRAY, fs=6.8)
box(ax, 85.0, 8.0, 13.2, 6.6, "可执行文件", fc=WHITE, ec=GRAY, fs=6.8)
arrow(ax, (67.2, 11.3), (69.4, 11.3), color=GRAY, lw=0.9, mutation=6)
arrow(ax, (82.2, 11.3), (84.8, 11.3), color=GRAY, lw=0.9, mutation=6)

save(fig, "basic", "03", "fig03-1.png")

# ------------------------------------------------------------------ 图 3-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

panels = [
    (2.0, 26.0, "提前编译（AOT）", "运行前完成全部翻译", DEEP_L, DEEP_XL),
    (51.0, 26.0, "即时编译（JIT）", "运行时按热点编译", GOLD, GOLD_L),
    (2.0, 2.0, "转译（transpile）", "高级语言到高级语言", DEEP, DEEP_BG),
    (51.0, 2.0, "查询式编译", "结果缓存，只重算受影响的查询", DEEP_L, DEEP_BG),
]
for x, y, title, note, color, fc in panels:
    box(ax, x, y, 47.0, 21.0, "", fc=WHITE, ec=LGRAY, lw=0.9)
    label(ax, x + 3.0, y + 17.4, title, fs=7.4, color=color, ha="left", weight="bold")
    label(ax, x + 3.0, y + 14.2, note, fs=6.4, color=GRAY, ha="left")

# 面板里的小流程
def mini(x, y, texts, color):
    w, gap = 11.0, 3.4
    for i, t in enumerate(texts):
        bx = x + i * (w + gap)
        box(ax, bx, y, w, 5.4, t, fc="white", ec=color, fs=5.9)
        if i:
            arrow(ax, (bx - gap + 0.15, y + 2.7), (bx - 0.15, y + 2.7),
                  color=color, lw=0.9, mutation=7, zorder=6)


mini(5.0, 31.0, ["源码", "编译器", "机器码"], DEEP_L)
mini(54.0, 31.0, ["源码", "字节码", "JIT"], GOLD)
mini(5.0, 7.0, ["TS 源码", "降级", "JS 代码"], DEEP)
mini(54.0, 7.0, ["源文件", "查询图", "缓存结果"], DEEP_L)

save(fig, "basic", "03", "fig03-2.png")
