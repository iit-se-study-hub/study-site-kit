#!/usr/bin/env python3
"""Turn downloaded pictures into the site's lesson pictures: square, 800 x 800, WebP.

    python to_webp.py <downloads-folder> <site>/img [--size 800] [--keep-aspect]

Each file in the downloads folder must already be named after its slot, such as w2-bathroom-key.png
(any of .png .jpg .jpeg .webp). The picture is cropped to a centred square (unless --keep-aspect),
resized, and saved as <site>/img/<slot>.webp. Existing files are replaced. Needs Pillow.
"""
import os
import sys

from PIL import Image


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        sys.exit(2)
    src, dst = args[0], args[1]
    size = int(args[args.index("--size") + 1]) if "--size" in args else 800
    keep = "--keep-aspect" in args
    os.makedirs(dst, exist_ok=True)
    done = 0
    for f in sorted(os.listdir(src)):
        stem, ext = os.path.splitext(f)
        if ext.lower() not in (".png", ".jpg", ".jpeg", ".webp"):
            continue
        with Image.open(os.path.join(src, f)) as im:
            im = im.convert("RGB")
            if not keep:
                w, h = im.size
                s = min(w, h)
                im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))
                im = im.resize((size, size), Image.LANCZOS)
            else:
                im.thumbnail((size, size), Image.LANCZOS)
            out = os.path.join(dst, stem + ".webp")
            im.save(out, "WEBP", quality=82, method=6)
            done += 1
            print("img/%s.webp" % stem)
    print("%d pictures saved" % done)


if __name__ == "__main__":
    main()
