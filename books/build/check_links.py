# -*- coding: utf-8 -*-
"""站点链接体检：侧栏与分册首页里的本地链接都要落到真实文件。"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
bad = []


def check_links(md: Path, base: Path) -> None:
    text = md.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)\s']+)", text):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        t = target.split("#")[0]
        if not t:
            continue
        if t.startswith("/"):
            p = ROOT / t.lstrip("/")
        else:
            p = (md.parent / t).resolve()
        if not p.exists():
            bad.append("%s -> %s" % (md.relative_to(ROOT), target))
    for target in re.findall(r'href="([^"]+)"', text):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        t = target.split("#")[0]
        p = (md.parent / t).resolve()
        if t and not p.exists():
            bad.append("%s -> %s" % (md.relative_to(ROOT), target))


for md in [ROOT / "README.md", ROOT / "_sidebar.md", ROOT / "_coverpage.md"]:
    check_links(md, ROOT)
for book in sorted((ROOT / "books").iterdir()):
    if not (book / "book.json").exists():
        continue
    for name in ("README.md", "_sidebar.md"):
        if (book / name).exists():
            check_links(book / name, book)

print("链接问题：%d" % len(bad))
for b in bad[:40]:
    print("  -", b)
if bad:
    raise SystemExit(1)
