# -*- coding: utf-8 -*-
"""第 9 章插图：语义信息带到 IR、增量检查范围。运行：python books/code/semantics/ch09/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, save)

# --- 图 9-1 降级时带过去的语义信息 ---------------------------------------
fig, ax = diagram(6.8, 3.0, xlim=(0, 100), ylim=(3, 39))

box(ax, 3.0, 26.0, 30.0, 12.0, "AST\n每个节点标着类型", fc=DEEP_BG, ec=DEEP_L, fs=7.6)
box(ax, 3.0, 8.0, 30.0, 11.0, "类型表\n字段偏移与大小", fc=GOLD_L, ec=GOLD, fs=7.6)
box(ax, 40.0, 17.0, 22.0, 12.0, "降级", fc=WHITE, ec=DEEP, fs=8.4, weight="bold")
box(ax, 69.0, 26.0, 28.0, 12.0, "IR\n转换已显式化", fc=DEEP_XL, ec=DEEP_L, fs=7.6)
box(ax, 69.0, 8.0, 28.0, 11.0, "IR 元数据\n调用约定与布局", fc=DEEP_XL, ec=DEEP_L, fs=7.2)

arrow(ax, (33.5, 32.0), (39.5, 26.0), color=DEEP_L, lw=1.0, mutation=8)
arrow(ax, (33.5, 14.0), (39.5, 20.0), color=GOLD, lw=1.0, mutation=8)
arrow(ax, (62.5, 26.5), (68.5, 30.0), color=DEEP_L, lw=1.0, mutation=8)
arrow(ax, (62.5, 19.5), (68.5, 15.5), color=GOLD, lw=1.0, mutation=8)
label(ax, 50.0, 4.2, "类型检查的结论不能丢，后面的每一步都要用", fs=7.2, color=GRAY)

save(fig, "semantics", "09", "fig09-1.png")

# --- 图 9-2 增量检查的传播范围 -------------------------------------------
fig, ax = diagram(6.8, 2.8, xlim=(0, 100), ylim=(3, 35))

box(ax, 4.0, 20.0, 26.0, 12.0, "改动一个\n函数签名", fc=GOLD_L, ec=GOLD, fs=7.6)
box(ax, 37.0, 20.0, 26.0, 12.0, "查依赖图\n找出调用方", fc=DEEP_XL, ec=DEEP_L, fs=7.6)
box(ax, 70.0, 20.0, 26.0, 12.0, "只重查\n受影响部分", fc=DEEP_BG, ec=DEEP_L, fs=7.6)
arrow(ax, (30.5, 26.0), (36.5, 26.0), color=GOLD, lw=1.0, mutation=8)
arrow(ax, (63.5, 26.0), (69.5, 26.0), color=DEEP_L, lw=1.0, mutation=8)
label(ax, 50.0, 12.0, "依赖图裁得越准，重查的面越小", fs=7.2, color=GRAY)
label(ax, 50.0, 5.0, "其余文件沿用上次的结论", fs=7.0, color=GRAY)

save(fig, "semantics", "09", "fig09-2.png")
