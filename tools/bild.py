"""Make web versions of a photo: assets/img/<namn>-<bredd>.webp (+ <namn>.jpg for link previews).

python tools/bild.py <källfil> <namn> [--bredder 640,1280,1920] [--og]
Strips all metadata (GPS included). Never upscales.
"""
import argparse
import pathlib
import sys

from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("kalla")
    p.add_argument("namn")
    p.add_argument("--bredder", default="640,1280,1920")
    p.add_argument("--og", action="store_true", help="also write <namn>.jpg, 1200 px wide, for og:image")
    a = p.parse_args()

    src = pathlib.Path(a.kalla)
    if not src.is_file():
        sys.exit(f"Hittar inte {src}")
    img = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    w, h = img.size
    OUT.mkdir(parents=True, exist_ok=True)

    widths = sorted({min(int(x), w) for x in a.bredder.split(",")})
    for old in OUT.glob(f"{a.namn}-*.webp"):
        old.unlink()
    srcset = []
    for tw in widths:
        th = round(h * tw / w)
        f = OUT / f"{a.namn}-{tw}.webp"
        img.resize((tw, th), Image.LANCZOS).save(f, "WEBP", quality=80, method=6)
        srcset.append(f"/assets/img/{f.name} {tw}w")
        print(f"{f.relative_to(ROOT)}  {tw}x{th}  {f.stat().st_size // 1024} KB")

    if a.og:
        tw = min(1200, w)
        f = OUT / f"{a.namn}.jpg"
        img.resize((tw, round(h * tw / w)), Image.LANCZOS).save(f, "JPEG", quality=82, optimize=True, progressive=True)
        print(f"{f.relative_to(ROOT)}  {f.stat().st_size // 1024} KB")

    big = widths[-1]
    print()
    print(f'src="/assets/img/{a.namn}-{widths[0]}.webp"')
    print(f'srcset="{", ".join(srcset)}"')
    print(f'width="{big}" height="{round(h * big / w)}"')


if __name__ == "__main__":
    main()
