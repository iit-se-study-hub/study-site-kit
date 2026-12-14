---
name: new-study-site
description: Build a new Rehearsal-style study site (lessons, recall, practice drill, long questions, glossary, slide viewer, Sinhala mode) for a university module from its lecture PDFs, using CP Rehearsal or FM Rehearsal as the engine. Use when the user wants a study site, revision site or "rehearsal" for a new module, or gives a folder of lecture PDFs and asks for a site like the CP or FM ones.
---

# Build a new study site from lecture PDFs

This is the main skill. It runs the others in order:

1. `extract-lecture-pdfs`: PDFs to slide pictures and page text
2. `write-study-content`: the lessons, drill, glossary and long questions
3. `make-lesson-pictures`: one picture per lesson with Google Flow
4. `translate-with-gemini`: the Sinhala mode (optional)
5. `check-study-site`: checks before sharing
6. `deploy-study-site`: GitHub and Vercel

A whole module is many hours of work. Do it in stages, and show the user the site after each stage so they can steer.

## 0. Ask for what you need

Ask only for what you can't find yourself:

- **Module**: code and name (for example `5COSC021C Operating Systems`), and which weeks to cover.
- **PDFs**: the folder that holds the lecture slides, tutorials, revision sheets and past papers. Keep the original file names.
- **Site name**: short name for the header and app (for example `OS Rehearsal`) and a folder / repository name (for example `operating-systems-tool-iit-l5`).
- **Base**: CP (modules with code) or FM (modules full of notation). See `reference/engine-map.md`. Recommend CP when unsure.
- **Sinhala mode**: yes or later.
- **Owner values**: whether they want analytics (Umami), the "Report a mistake" form (Web3Forms key) and the AI explainer (Gemini key). All three can be added later.

## 1. Start from the reference engine

```bash
git clone --depth 1 https://github.com/iit-se-study-hub/concurrent-programming-tool-iit-l6.git base-cp
mkdir <site-folder>
```

Copy into `<site-folder>` the shared engine and app core files listed in sections 1 and 2 of `reference/engine-map.md`, plus `.gitignore` and `.vercelignore`. Do not copy the reference site's content (`data-*.js`, `slides/`, `text/`, `img/`, `i18n-work/out/`), and do not copy `.git`: the new site gets its own history.

Then copy the kit's starter data over the top: `cp <kit>/templates/starter-data/*.js <site-folder>/`. These seven files define every global the app needs, with one sample lesson, so the page opens before any real content exists.

## 2. Strip what the new module doesn't need

Work through section 4 of `reference/engine-map.md`. For each extra you drop:

- remove its `<script>` tag from `index.html`,
- remove its mode button (`m-…`) and its section (`v-…`) from `index.html`,
- remove the code in `app.js` that uses it (the map names the block to search for),
- remove the file from `SHELL` in `sw.js`.

Leaving a `<script>` tag for a file that no longer exists, or a call such as `window.CP_PLAY(...)` with `play.js` gone, stops the whole page. Run `python <kit>/plugins/study-site-kit/skills/check-study-site/scripts/check_site.py <site-folder> --no-browser` after each removal.

## 3. Replace the owner values

Every value that belongs to the reference site's owner must change or go. The map lists them; the main ones:

| Value | Where | New site |
|---|---|---|
| storage prefix `cpr:` or `fmr:` | `app.js`, `focus.js`, `game.js`, `handoff.js`, `i18n.js`, `ink.js`, `index.html` | a new prefix such as `osr:`, everywhere (`grep -rn "cpr:" .`) |
| Umami `data-website-id` | `index.html` | the user's own id, or delete the tag |
| Web3Forms `data-key` | `report.js` tag in `index.html` | the user's own free key from web3forms.com, or remove the report button |
| `data-app`, `data-module` | `ask.js` tag in `index.html` | the new site's name and module |
| `ALLOWED` addresses | `api/ask.js` (and `api/handoff.js`, `api/sync.js` if kept) | add the new site's address |
| names and icons | `manifest.webmanifest`, `<title>`, header brand, `apple-touch-icon.png`, `icon-*.png` | the new site's |
| `VERSION` | `sw.js` | a new prefix, starting at `-v1` |

Also rewrite `README.md` for the new module, and copy `<kit>/templates/site-CLAUDE.md` to `<site-folder>/CLAUDE.md` and fill it in, so any later Claude session knows the rules of this site.

## 4. Extract the PDFs

Run the `extract-lecture-pdfs` skill. Paste the `DECKS` block it prints into `data-lessons.js`, and set `WEEKS`.

## 5. Write the content

Run the `write-study-content` skill, one week at a time. After each week: run the check, open the site locally (`python -m http.server 8000` in the site folder, then `http://localhost:8000`) and let the user look before moving on.

## 6. Pictures

Run the `make-lesson-pictures` skill once the lessons are settled, since each picture belongs to a lesson.

## 7. Sinhala (optional)

Run the `translate-with-gemini` skill only when the English for the covered weeks is final. Each later English change needs a small rework batch.

## 8. Check and deploy

Run `check-study-site` with the browser check, then `deploy-study-site`.

## Rules for the life of the site

- **Append, never insert or delete.** The Sinhala text, bookmarks and progress refer to lessons, points and questions by their position. Add new items at the end of an array; hide an unwanted point with `dup: true` instead of deleting it.
- **Every point names its page.** `src: "L3-07"` means deck L3, page 7. The slide viewer opens that page.
- **Never reuse a deck code** for a different PDF.
- **Don't edit `data-si.js` by hand**: it is generated by the translation pipeline.
- **Ask before anything leaves the computer**: creating repositories, making them public, deploying, adding keys.
