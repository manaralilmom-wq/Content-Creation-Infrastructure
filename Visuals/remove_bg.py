#!/usr/bin/env python3
"""يشيل خلفية صورة أو كل الصور في مجلد.

الاستخدام:
    python3 remove_bg.py image.jpg
    python3 remove_bg.py images_folder/
الناتج: نفس الاسم بلاحقة _nobg.png
"""
import sys
from pathlib import Path

from rembg import remove
from PIL import Image

EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def process(src: Path) -> None:
    out = src.with_name(f"{src.stem}_nobg.png")
    with Image.open(src) as img:
        remove(img).save(out)
    print(f"تم: {out}")


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("الاستخدام: python3 remove_bg.py image.jpg أو مجلد")
    target = Path(sys.argv[1])
    if target.is_dir():
        files = [p for p in sorted(target.iterdir()) if p.suffix.lower() in EXTS]
        if not files:
            sys.exit("مفيش صور في المجلد")
        for f in files:
            process(f)
    elif target.is_file():
        process(target)
    else:
        sys.exit(f"مش موجود: {target}")


if __name__ == "__main__":
    main()
