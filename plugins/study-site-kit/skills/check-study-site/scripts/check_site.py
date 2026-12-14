#!/usr/bin/env python3
"""Check a Rehearsal study site folder before it is published.

    python check_site.py <site-folder> [--shots <folder>] [--no-browser]

1. Static checks (no browser needed):
   - every script in index.html exists, and every data-*.js file parses (needs node on PATH)
   - every page reference ("L1-04") in the data files points to a deck in DECKS and a page that exists in slides/
   - every lesson picture slot (img: "name") has img/<name>.webp, or is reported as still empty
   - owner-specific values copied from the reference site are flagged (analytics id, report form key, old names)
2. Browser check (needs: python -m pip install playwright && python -m playwright install chromium):
   - serves the folder, opens it, clicks every mode button in the header and records console errors
   - saves a screenshot of each mode to --shots (default <site>/.check-shots)

Exit code 0 = no errors (warnings are printed but do not fail).
"""
import functools
import http.server
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import threading

REF = re.compile(r"\b([A-Za-z][A-Za-z0-9]{0,5})-(\d{1,3})\b")
REF_FIELDS = re.compile(r"\b(src|see|slides)\s*:\s*\"([^\"]*)\"")

# Values that belong to the reference sites (CP Rehearsal / FM Rehearsal). A new site must use its own.
OWNER_VALUES = {
    "ed14ecc6-8ea1-46a4-a7ba-a7fa8559afd0": "Umami analytics website id of CP Rehearsal (index.html): make your own at umami.is or delete the tag",
    "046fd50d-8d93-403d-9a6c-e08eaa75d25e": "Web3Forms key of CP Rehearsal (report.js tag): mistake reports would go to the CP owner's inbox",
    "CP Rehearsal": "old app name",
    "FM Rehearsal": "old app name",
    "6SENG006C": "old module code",
    "6SENG005W": "old module code",
    "concurrentprogramming.vercel.app": "old site address",
    "formal-methods.vercel.app": "old site address",
}

errors, warnings = [], []


def err(m):
    errors.append(m)


def warn(m):
    warnings.append(m)


def read(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


NODE_DECKS = r"""
const fs = require("fs"), vm = require("vm");
const ctx = vm.createContext({ console: { log() {}, warn() {}, error() {} }, window: {}, self: {}, navigator: {}, location: { hostname: "" } });
for (const f of process.argv.slice(1)) {
  try { vm.runInContext(fs.readFileSync(f, "utf8").replace(/^(const|let) /gm, "var "), ctx, { filename: f }); } catch (e) { /* a file that needs the page is skipped */ }
}
const d = ctx.DECKS || {};
process.stdout.write(JSON.stringify(Object.fromEntries(Object.entries(d).map(([k, v]) => [k, v && v.n]))));
"""


def load_decks(site, files, node):
    """DECKS as {code: page count}. With node, runs the data files in load order, so decks added later
    (Object.assign(DECKS, ...) or DECKS.X = ...) count too. Without node, reads the DECKS block in data-lessons.js."""
    paths = [os.path.join(site, f) for f in files if os.path.exists(os.path.join(site, f))]
    if node and paths:
        r = subprocess.run([node, "-e", NODE_DECKS] + paths, capture_output=True, text=True)
        try:
            return {k: int(v) for k, v in json.loads(r.stdout or "{}").items() if v}
        except (ValueError, TypeError):
            pass
    decks = {}
    lessons = os.path.join(site, "data-lessons.js")
    if os.path.exists(lessons):
        block = re.search(r"const DECKS\s*=\s*\{(.*?)\n\};", read(lessons), re.S)
        if block:
            for code, n in re.findall(r"^\s*([A-Za-z][A-Za-z0-9]*)\s*:\s*\{[^}]*?\bn\s*:\s*(\d+)", block.group(1), re.M):
                decks[code] = int(n)
    return decks


def static_checks(site):
    index = os.path.join(site, "index.html")
    if not os.path.exists(index):
        err("no index.html in " + site)
        return
    html = read(index)
    scripts = [s for s in re.findall(r'<script[^>]*\ssrc="([^"]+)"', html) if not s.startswith(("http:", "https:", "//"))]
    for s in scripts:
        if not os.path.exists(os.path.join(site, s.lstrip("/"))):
            err("index.html loads %s, which does not exist" % s)

    node = shutil.which("node")
    data_files = sorted(f for f in os.listdir(site) if re.fullmatch(r"data-[\w-]+\.js", f))
    if node:
        for f in data_files + [s.lstrip("/") for s in scripts if s.endswith(".js") and not s.startswith("data-")]:
            p = os.path.join(site, f)
            if os.path.exists(p):
                r = subprocess.run([node, "--check", p], capture_output=True, text=True)
                if r.returncode:
                    err("%s does not parse: %s" % (f, (r.stderr.strip().splitlines() or ["?"])[-1]))
    else:
        warn("node is not installed, so the JavaScript files were not syntax-checked")

    decks = load_decks(site, [s.lstrip("/") for s in scripts if re.fullmatch(r"/?data-[\w-]+\.js", s)] or data_files, node)
    if not decks:
        err("could not read DECKS from the data files")

    slides_dir = os.path.join(site, "slides")
    have_slides = set(os.listdir(slides_dir)) if os.path.isdir(slides_dir) else set()
    for code, n in decks.items():
        for i in range(1, n + 1):
            if "%s-%02d.webp" % (code, i) not in have_slides:
                err("DECKS says %s has %d pages, but slides/%s-%02d.webp is missing" % (code, n, code, i))
                break

    bad_refs = {}
    for f in data_files:
        if f == "data-si.js":
            continue
        for field, val in REF_FIELDS.findall(read(os.path.join(site, f))):
            for code, page in REF.findall(val):
                ok = code in decks and 1 <= int(page) <= decks[code]
                if not ok:
                    bad_refs.setdefault("%s-%s" % (code, page), set()).add(f)
    for r, fs in sorted(bad_refs.items()):
        err("page reference %s (in %s) has no matching deck page" % (r, ", ".join(sorted(fs))))

    img_dir = os.path.join(site, "img")
    empty = []
    for f in data_files:
        for name in re.findall(r"\bimg\s*:\s*\"([\w./-]+)\"", read(os.path.join(site, f))):
            if "/" in name or name.endswith(".webp"):
                continue
            if not os.path.exists(os.path.join(img_dir, name + ".webp")):
                empty.append(name)
    if empty:
        warn("%d picture slots are still empty (the page shows the prompt instead): %s" % (len(empty), ", ".join(sorted(set(empty))[:12]) + (" ..." if len(set(empty)) > 12 else "")))

    skip_dirs = {".git", "node_modules", "text", "slides", "img", "i18n-work", "vendor", ".check-shots", "tools"}
    for root, dirs, files in os.walk(site):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for f in files:
            if not f.endswith((".js", ".html", ".webmanifest", ".json", ".md")):
                continue
            text = read(os.path.join(root, f))
            for val, why in OWNER_VALUES.items():
                if val in text:
                    warn("%s contains %r: %s" % (os.path.relpath(os.path.join(root, f), site), val, why))


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def browser_check(site, shots):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        warn("playwright is not installed, so the page was not opened in a browser (python -m pip install playwright && python -m playwright install chromium)")
        return
    port = free_port()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=site)
    handler.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    os.makedirs(shots, exist_ok=True)
    problems = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            ctx = b.new_context(viewport={"width": 1366, "height": 900}, service_workers="block")
            page = ctx.new_page()
            page.on("console", lambda m: problems.append("console %s: %s" % (m.type, m.text)) if m.type == "error" else None)
            page.on("pageerror", lambda e: problems.append("page error: %s" % e))
            page.goto("http://127.0.0.1:%d/index.html" % port, wait_until="load")
            page.wait_for_timeout(1500)
            page.screenshot(path=os.path.join(shots, "00-start.png"))
            modes = page.eval_on_selector_all("[data-mode]", "els => els.map(e => e.dataset.mode)")
            for i, m in enumerate(dict.fromkeys(modes), 1):
                before = len(problems)
                try:
                    page.evaluate("m => { const b = document.querySelector('[data-mode=\"' + m + '\"]'); if (b) b.click(); }", m)
                    page.wait_for_timeout(600)
                    page.screenshot(path=os.path.join(shots, "%02d-%s.png" % (i, m)))
                except Exception as e:  # keep going through the other modes
                    problems.append("mode %s: %s" % (m, e))
                for j in range(before, len(problems)):
                    problems[j] += "  (after opening mode %s)" % m
            b.close()
    finally:
        srv.shutdown()
    ignore = ("/_vercel/", "cloud.umami.is", "fonts.g", "/api/", "favicon", "net::ERR_")
    for q in problems:
        if any(s in q for s in ignore):
            continue
        err(q)
    print("screenshots: %s" % shots)


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        print(__doc__)
        sys.exit(2)
    site = os.path.abspath(args[0])
    shots = os.path.join(site, ".check-shots")
    if "--shots" in args:
        shots = os.path.abspath(args[args.index("--shots") + 1])
    static_checks(site)
    if "--no-browser" not in args:
        browser_check(site, shots)
    for w in warnings:
        print("warning: " + w)
    for e in errors:
        print("ERROR: " + e)
    print("%d errors, %d warnings" % (len(errors), len(warnings)))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
