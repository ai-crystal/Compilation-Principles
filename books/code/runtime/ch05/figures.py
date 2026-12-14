# -*- coding: utf-8 -*-
"""第 5 章插图。运行：python books/code/runtime/ch05/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (BG, DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY,
                      GREEN, INK, LGRAY, RED, WHITE, arrow, box, canvas, diagram,
                      label, line, rect, save)

# ---------------------------------------------------------------- 图 5-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

heads = [(18.0, "switch 分派", DEEP), (51.0, "令牌线程化", DEEP_L), (84.0, "直接线程化", GOLD)]
for x, text, col in heads:
    label(ax, x, 45.5, text, fs=7.8, color=col, weight="bold")

mid = ["范围检查\n查跳转表", "读下标\n查地址表", "取地址\n直接跳"]
for i, x in enumerate((3.0, 35.0, 67.0)):
    box(ax, x, 31.0, 30.0, 9.0, mid[i], fc=DEEP_XL if i < 2 else GOLD_L,
        ec=DEEP_L if i < 2 else GOLD, fs=7.4)
    box(ax, x, 16.0, 30.0, 8.0, "处理器代码", fc=WHITE, ec=GRAY, fs=7.6)
    arrow(ax, (x + 15.0, 30.6), (x + 15.0, 24.4), color=DEEP if i < 2 else GOLD, mutation=8)

label(ax, 50.0, 8.0, "三种写法的差别在于每条指令要多做几步才找到下一个处理器", fs=7.2, color=GRAY)

save(fig, "runtime", "05", "fig05-1.png")

# ---------------------------------------------------------------- 图 5-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

box(ax, 3.0, 26.0, 28.0, 9.0, "单态", fc=DEEP_XL, ec=DEEP_L, fs=8.2)
box(ax, 36.0, 26.0, 28.0, 9.0, "多态", fc=GOLD_L, ec=GOLD, fs=8.2)
box(ax, 69.0, 26.0, 28.0, 9.0, "超多态", fc=BG, ec=GRAY, fs=8.2)

arrow(ax, (31.4, 30.5), (35.6, 30.5), color=DEEP, mutation=8)
arrow(ax, (64.4, 30.5), (68.6, 30.5), color=GOLD, mutation=8)

label(ax, 17.0, 38.5, "一种类型", fs=7.2, color=GRAY)
label(ax, 50.0, 38.5, "两到四种", fs=7.2, color=GRAY)
label(ax, 83.0, 38.5, "再多就换查法", fs=7.2, color=GRAY)

label(ax, 17.0, 19.5, "直接命中", fs=7.2, color=GRAY)
label(ax, 50.0, 19.5, "逐个比较", fs=7.2, color=GRAY)
label(ax, 83.0, 19.5, "哈希查找", fs=7.2, color=GRAY)

label(ax, 50.0, 9.0, "状态只升级不降级，退回单态要额外判断", fs=7.2, color=GRAY)

save(fig, "runtime", "05", "fig05-2.png")
