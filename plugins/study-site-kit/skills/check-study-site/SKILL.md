---
name: check-study-site
description: Check a Rehearsal study site before it is shared or deployed - scripts load, data files parse, every slide page reference exists, picture slots are filled, no values left over from the reference site, and every tab opens without console errors. Use after writing or changing content, after adapting the engine, and before every deploy.
---

# Check a study site

## 1. Static checks

```bash
python ${CLAUDE_SKILL_DIR}/scripts/check_site.py <site-folder> --no-browser
```

Needs Python 3.9+ and, for the JavaScript checks, Node.js. It reports:

- **errors** (must fix): a script in `index.html` that doesn't exist, a JavaScript file that doesn't parse, a page reference such as `L3-07` with no deck or no slide picture, a deck whose page count doesn't match `slides/`
- **warnings**: empty picture slots, and values copied from the reference sites that must change (analytics id, mistake-report key, old app name, module code or address)

## 2. Browser check

Open every tab and look for errors. Either:

- **Automatic** (Playwright): `python -m pip install playwright` and `python -m playwright install chromium` once (ask the user first), then run the script without `--no-browser`. It serves the folder, clicks every mode button, records console errors, and saves a screenshot of each tab in `<site>/.check-shots/` (don't commit that folder).
- **With Claude in Chrome**: run `python -m http.server 8000` in the site folder, open `http://localhost:8000` in a new tab, click each mode in the header, read the console messages, and look at each tab. Check: the first lesson shows its points and slide thumbnails; a slide opens in the viewer; a dotted word shows its popup; the drill shows options; the search box finds a word; the Eng | සිං switch works if Sinhala exists; a phone-sized window still works.

Ignore errors about `/_vercel/`, `/api/`, analytics and fonts on a local server: those only work on the live site.

## 3. Content spot check

Pick three lessons at random and, for each, open two of its points' source pages. The page must say what the point says. Report any mismatch to the user instead of silently rewriting the lesson.

Report the result in plain words: what passed, what failed, and what you fixed.
