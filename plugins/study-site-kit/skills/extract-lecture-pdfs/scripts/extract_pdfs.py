#!/usr/bin/env python3
"""Turn a folder of lecture PDFs into the two source folders a Rehearsal study site reads.

    slides/<CODE>-<NN>.webp   one picture per PDF page (900 px wide), shown in the slide viewer
    text/<CODE>.txt           the page text, with "=== CODE-NN ===" before each page, used to write the content

Every PDF gets a short deck code (L1, T2, Q3, CW ...). Codes live in a decks.csv map:

    code,file,name,short
    L1,Week 1/Lecture 1 - Intro.pdf,Week 1 · Introduction,W1 Intro

Steps:
    python extract_pdfs.py init  <pdf-folder> <site-folder>   # writes <site-folder>/decks.csv with guessed codes
    (check and edit decks.csv: codes must be unique, letters + digits, short)
    python extract_pdfs.py build <pdf-folder> <site-folder>   # writes slides/, text/ and decks.js

decks.js holds a ready DECKS = {...} block (with page counts) to paste into data-lessons.js.

Needs Python 3.9+ and Pillow. Uses poppler (pdftoppm, pdftotext) when installed, otherwise PyMuPDF (pip install pymupdf).
"""
import csv
import os
import re
import shutil
import subprocess
import sys
import tempfile

WIDTH = 900
QUALITY = 80


def die(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(1)


def find_pdfs(src):
    out = []
    for root, _, files in os.walk(src):
        for f in files:
            if f.lower().endswith(".pdf"):
                out.append(os.path.relpath(os.path.join(root, f), src))
    return sorted(out, key=lambda p: [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p)])


def guess_code(rel):
    """L = lecture/slides, T = tutorial/lab, Q = questions/revision/exam/test, N = notes, CW = coursework, D = anything else,
    followed by the first number in the path (usually the week or lecture number)."""
    low = rel.lower()
    if "coursework" in low or re.search(r"\bcw\b", low):
        letter = "CW"
    elif re.search(r"tutorial|\blab\b|workshop|practical", low):
        letter = "T"
    elif re.search(r"question|revision|exam|test|quiz|ict|past paper", low):
        letter = "Q"
    elif re.search(r"note", low):
        letter = "N"
    elif re.search(r"lecture|slides|week|lesson", low):
        letter = "L"
    else:
        letter = "D"
    m = re.search(r"(\d+)", os.path.basename(rel)) or re.search(r"(\d+)", rel)
    return letter + (str(int(m.group(1))) if m else "")


def guess_name(rel):
    base = os.path.splitext(os.path.basename(rel))[0]
    base = re.sub(r"[_]+", " ", base)
    return re.sub(r"\s+", " ", base).strip()


def cmd_init(src, site):
    pdfs = find_pdfs(src)
    if not pdfs:
        die("no PDF files under " + src)
    os.makedirs(site, exist_ok=True)
    path = os.path.join(site, "decks.csv")
    if os.path.exists(path):
        die(path + " already exists; edit it, or delete it to guess again")
    used = {}
    rows = []
    for rel in pdfs:
        code = guess_code(rel)
        if code in used:
            used[code] += 1
            code = code + chr(ord("a") + used[code] - 1)
        else:
            used[code] = 1
        name = guess_name(rel)
        rows.append([code, rel.replace(os.sep, "/"), name, name[:16]])
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["code", "file", "name", "short"])
        w.writerows(rows)
    print("wrote %s with %d decks. Check the codes and names, then run: build" % (path, len(rows)))
    for r in rows:
        print("  %-6s %s" % (r[0], r[1]))


def read_map(site):
    path = os.path.join(site, "decks.csv")
    if not os.path.exists(path):
        die("no decks.csv in %s; run init first" % site)
    with open(path, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("code") or "").strip()]
    seen = set()
    for r in rows:
        c = r["code"].strip()
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]{0,5}", c):
            die("deck code %r: use 1-6 letters/digits, starting with a letter" % c)
        if c in seen:
            die("deck code %r is used twice in decks.csv" % c)
        seen.add(c)
    return rows


def have(tool):
    return shutil.which(tool) is not None


def page_count(pdf):
    if have("pdfinfo"):
        out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, errors="replace").stdout
        m = re.search(r"^Pages:\s+(\d+)", out, re.M)
        if m:
            return int(m.group(1))
    import fitz  # PyMuPDF
    with fitz.open(pdf) as d:
        return d.page_count


def page_texts(pdf, n):
    if have("pdftotext"):
        out = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, "-"], capture_output=True).stdout.decode("utf-8", "replace")
        pages = out.split("\f")
        pages += [""] * (n - len(pages))
        return pages[:n]
    import fitz
    with fitz.open(pdf) as d:
        return [p.get_text() for p in d]


def render_pages(pdf, code, slides_dir):
    from PIL import Image
    with tempfile.TemporaryDirectory() as tmp:
        if have("pdftoppm"):
            subprocess.run(["pdftoppm", "-png", "-scale-to-x", str(WIDTH), "-scale-to-y", "-1", pdf, os.path.join(tmp, "p")], check=True)
            pngs = sorted((f for f in os.listdir(tmp) if f.endswith(".png")), key=lambda f: int(re.findall(r"(\d+)", f)[-1]))
            paths = [os.path.join(tmp, f) for f in pngs]
        else:
            import fitz
            paths = []
            with fitz.open(pdf) as d:
                for i, p in enumerate(d):
                    zoom = WIDTH / p.rect.width
                    pix = p.get_pixmap(matrix=fitz.Matrix(zoom, zoom))
                    out = os.path.join(tmp, "p-%d.png" % (i + 1))
                    pix.save(out)
                    paths.append(out)
        for i, png in enumerate(paths, 1):
            with Image.open(png) as im:
                im.convert("RGB").save(os.path.join(slides_dir, "%s-%02d.webp" % (code, i)), "WEBP", quality=QUALITY, method=6)
        return len(paths)


def tidy(text):
    text = text.replace("\r", "")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def cmd_build(src, site):
    rows = read_map(site)
    try:
        import PIL  # noqa: F401
    except ImportError:
        die("Pillow is missing: python -m pip install pillow")
    if not (have("pdftoppm") and have("pdftotext")):
        try:
            import fitz  # noqa: F401
        except ImportError:
            die("install poppler (pdftoppm + pdftotext) or PyMuPDF (python -m pip install pymupdf)")
    slides_dir = os.path.join(site, "slides")
    text_dir = os.path.join(site, "text")
    os.makedirs(slides_dir, exist_ok=True)
    os.makedirs(text_dir, exist_ok=True)
    decks = []
    for r in rows:
        code, rel = r["code"].strip(), r["file"].strip()
        pdf = os.path.join(src, rel)
        if not os.path.exists(pdf):
            die("%s: file not found: %s" % (code, pdf))
        for old in os.listdir(slides_dir):
            if old.startswith(code + "-") and re.fullmatch(re.escape(code) + r"-\d+\.webp", old):
                os.remove(os.path.join(slides_dir, old))
        n = page_count(pdf)
        rendered = render_pages(pdf, code, slides_dir)
        texts = page_texts(pdf, n)
        with open(os.path.join(text_dir, code + ".txt"), "w", encoding="utf-8") as f:
            f.write("#### %s = %s (%d pages)\n" % (code, rel, n))
            for i, t in enumerate(texts, 1):
                body = tidy(t)
                f.write("\n=== %s-%02d ===\n%s\n" % (code, i, body if body else "(no text on this page: read the slide picture)"))
        empty = sum(1 for t in texts if not tidy(t))
        note = "  (%d pages have no text: scanned or picture-only, read the slide images)" % empty if empty else ""
        print("%-6s %3d pages  %s%s" % (code, n, rel, note))
        if rendered != n:
            print("  warning: rendered %d images for %d pages" % (rendered, n))
        decks.append((code, r.get("name") or code, r.get("short") or code, n))
    js = ["/* Paste into data-lessons.js. s = short label on page buttons, n = page count (one image per page in slides/). */",
          "const DECKS = {"]
    for i, (code, name, short, n) in enumerate(decks):
        comma = "," if i < len(decks) - 1 else ""
        js.append('  %s: { name: %s, s: %s, n: %d }%s' % (code, jsq(name), jsq(short), n, comma))
    js.append("};")
    with open(os.path.join(site, "decks.js"), "w", encoding="utf-8") as f:
        f.write("\n".join(js) + "\n")
    print("wrote slides/, text/ and decks.js for %d decks" % len(decks))


def jsq(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("init", "build"):
        print(__doc__)
        sys.exit(2)
    _, cmd, src, site = sys.argv
    if not os.path.isdir(src):
        die("not a folder: " + src)
    (cmd_init if cmd == "init" else cmd_build)(src, site)


if __name__ == "__main__":
    main()
