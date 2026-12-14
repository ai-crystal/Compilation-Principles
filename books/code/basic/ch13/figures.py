# -*- coding: utf-8 -*-
"""第 13、14 章插图。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, INK,
                      LGRAY, WHITE, arrow, box, diagram, label, line, save)

# ------------------------------------------------------------------ 图 13-1
fig, ax = diagram(6.8, 2.9, xlim=(0, 100), ylim=(0, 42))

rows = [
    (33.0, "单元测试", "词法、语法、单个优化 pass", DEEP_XL, DEEP_L),
    (24.0, "编译测试", "输入 IR，比对输出的文本", DEEP_XL, DEEP_L),
    (15.0, "执行测试", "编译并运行，比对运行结果", GOLD_L, GOLD),
    (6.0, "差分与模糊测试", "多编译器、多优化级别、随机输入", GOLD_L, GOLD),
]
for y, name, note, fc, ec in rows:
    box(ax, 4.0, y, 30.0, 7.0, name, fc=fc, ec=ec, fs=7.0)
    label(ax, 37.0, y + 3.5, note, fs=6.4, color=GRAY, ha="left")

label(ax, 4.0, 40.0, "越往下越接近真实使用，成本也越高", fs=6.8, color=GRAY, ha="left")

save(fig, "basic", "13", "fig13-1.png")

# ------------------------------------------------------------------ 图 14-1
fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 46))

layers = [
    (34.0, "高层方言", "张量、算子、循环结构", DEEP_XL, DEEP_L),
    (24.0, "中层方言", "并行、内存层级、分块", DEEP_BG, DEEP_L),
    (14.0, "低层方言", "标量指令、寄存器、向量", GOLD_L, GOLD),
    (4.0, "目标代码", "汇编与机器码", WHITE, GRAY),
]
for y, name, note, fc, ec in layers:
    box(ax, 8.0, y, 34.0, 7.4, name, fc=fc, ec=ec, fs=7.2)
    label(ax, 46.0, y + 3.7, note, fs=6.4, color=GRAY, ha="left")
    if y > 4.0:
        arrow(ax, (25.0, y - 0.4), (25.0, y - 2.8), color=GRAY, lw=0.9, mutation=6)


save(fig, "basic", "14", "fig14-1.png")
