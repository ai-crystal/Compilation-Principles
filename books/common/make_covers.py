# -*- coding: utf-8 -*-
"""从 E:/Study/0-logo 取底图，为六册生成 images/cover.jpg（1800x1011）。

封面只放底图，书名与作者由 bookkit 叠加（repos.json 里 cover_overlay=true），
所以这里不做任何排字，只负责裁切与轻微压暗。
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parents[2]
LOGO = Path(r"E:\Study\0-logo")

COVERS = {
    "basic": "logo1.png",
    "parsing": "logo3.png",
    "semantics": "logo24.png",
    "ir": "logo28.png",
    "codegen": "logo27.png",
    "runtime": "logo22.png",
}

W, H = 1800, 1011


def crop_cover(src: Path, dst: Path) -> None:
    im = Image.open(src).convert("RGB")
    sw, sh = im.size
    scale = max(W / sw, H / sh)
    im = im.resize((round(sw * scale), round(sh * scale)), Image.LANCZOS)
    left = (im.width - W) // 2
    top = (im.height - H) // 3
    im = im.crop((left, top, left + W, top + H))
    im = ImageEnhance.Brightness(im).enhance(0.94)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, quality=88, optimize=True)
    print("cover", dst.relative_to(ROOT), im.size)


def main() -> None:
    for book, name in COVERS.items():
        src = LOGO / name
        if not src.exists():
            print("缺少底图", src)
            continue
        crop_cover(src, ROOT / "books" / book / "images" / "cover.jpg")


if __name__ == "__main__":
    main()
