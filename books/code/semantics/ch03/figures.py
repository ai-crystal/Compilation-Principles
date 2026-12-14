# -*- coding: utf-8 -*-
"""第 3 章插图：重载决议的四个步骤。运行：python books/code/semantics/ch03/figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, DEEP_XL, GOLD, GOLD_L, GRAY, LGRAY,
                      WHITE, arrow, box, diagram, label, save)

fig, ax = diagram(6.8, 3.0, xlim=(0, 100), ylim=(5, 38))

xs = [2.0, 27.0, 52.0, 77.0]
w, h, y = 21.0, 11.0, 24.0
texts = ["同名函数\n全部收集", "按实参个数\n筛掉不可行", "比较转换\n代价排序", "取最优\n或判为歧义"]
fcs = [(DEEP_BG, DEEP_L), (DEEP_XL, DEEP_L), (DEEP_XL, DEEP_L), (GOLD_L, GOLD)]

for x, t, (fc, ec) in zip(xs, texts, fcs):
    box(ax, x, y, w, h, t, fc=fc, ec=ec, fs=7.8)

for x in xs[:-1]:
    arrow(ax, (x + w + 0.5, y + h / 2), (x + w + 4.5, y + h / 2),
          color=DEEP_L, lw=1.0, mutation=8)

tips = ["看名字可见性", "看实参能否转换", "标准转换优于用户转换", "并列即报歧义"]
for x, t in zip(xs, tips):
    label(ax, x + w / 2, 18.0, t, fs=7.0, color=GRAY)

label(ax, 50.0, 8.0, "每一步都可能失败，失败就要给出位置和候选清单",
      fs=7.2, color=DEEP)

save(fig, "semantics", "03", "fig03-1.png")
