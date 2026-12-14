# Engine map: what every file in a Rehearsal site does

A Rehearsal site is plain HTML, CSS and JavaScript with no build step. `index.html` loads the data files first (they define global constants such as `LESSONS`), then `app.js`, then the helper scripts. Everything the student sees comes from the data files.

The two reference sites, both in the `iit-se-study-hub` GitHub organisation:

| Site | Repository | Best base for |
|---|---|---|
| CP Rehearsal (Concurrent Programming, Java) | `iit-se-study-hub/concurrent-programming-tool-iit-l6` | modules with code: the newest engine, with the AI explainer, code examples and device hand-off |
| FM Rehearsal (Formal Methods, B-Method) | `iit-se-study-hub/formal-methods-tool-iit-l6` | modules full of notation and symbols, and an "AI prompt" tab that exports the course as one knowledge-base file |

Start from CP unless the module is mostly notation. Check the newest commit of each before choosing: the engine keeps improving.

## 1. Shared engine: copy and keep

These files are the same (or almost the same) on both sites. Copy them unchanged unless a value below needs to change.

| File | What it does | Change for a new site |
|---|---|---|
| `search.js` | search box in the top bar (`/`), jumps to the matching lesson point | nothing |
| `zoom.js`, `imgview.js` | click a block to zoom it; slide and picture viewer with pinch zoom | nothing |
| `focus.js` | focus mode (timed session with a goal) | storage prefix (see below) |
| `ink.js` | pen drawing over lessons and drill | storage prefix |
| `topbar.js`, `topicnav.js`, `navtoggle.js`, `fullscreen.js` | header layout, topic scrubber, floating controls, full screen | nothing |
| `pwa.js`, `sw.js`, `manifest.webmanifest`, icons | installable offline app | `sw.js`: new `VERSION` prefix (for example `os-v1`), `SHELL` list = the files the new site really loads. Manifest: name, short name, description. New icons. |
| `i18n.js` | small loader for `fullscreen.js` and `pwa.js` | storage prefix |
| `report.js` | "Report a mistake" form, sent by Web3Forms to the owner's email | the `data-key` on its script tag: the new owner makes a free key at web3forms.com. Never reuse the reference site's key: reports would go to someone else. |
| `mobile.css` | phone layout | nothing |

## 2. App core: copy and adapt

| File | Adapt |
|---|---|
| `index.html` | title, header brand text, the module line, the mode buttons in `<nav class="modes">` (remove the ones for dropped tabs), the matching `<section class="view" id="v-…">` blocks, the `<script>` list at the bottom, analytics tags (Umami `data-website-id` is the owner's own: make a new one or delete the tag), the theme script's storage key |
| `app.js` | the `store` prefix (`"cpr:"` / `"fmr:"`): pick a new one, such as `"osr:"`, and use it everywhere the old one appears (`grep -n 'cpr:' *.js index.html`); `LAYER` labels (CP has "The Java" and "In the week code": rename for the subject); `SHORT` (short topic labels, one per lesson id); `CHEATS` (cheat sheet posters, empty it if there are none yet); the code highlighter (`JKW`, `codeLine`, `fmtCode` are written for Java: change the keyword list for the module's language, or keep them if the module uses no code); `VIEWS` and `setMode` (remove dropped tabs); module drawings such as `statesSvg` and `poolFlowSvg` (CP only) |

## 3. Content: replace completely

Write these from the lecture PDFs. Formats: see the `write-study-content` skill's `reference/content-format.md`.

| File | Holds |
|---|---|
| `data-lessons.js` | `WEEKS`, `DECKS` (one entry per PDF), `FLAGS` (pages with mistakes), `LESSONS` |
| `data-drill.js` | `DRILL`, practice questions with worked answers |
| `data-mcq.js` | `MCQ`, four options per drill question, right one first |
| `data-words.js` | `WORDS`, the glossary |
| `data-code.js` | `CODE`, code walkthroughs (empty array if the module has no code) |
| `data-exam.js` | `EXAM`, long questions with marking points |
| `data-si.js` | `SI` and `SI_UI`, the Sinhala text (start with empty objects) |

Starter versions of all seven are in the kit's `templates/starter-data/`.

## 4. Module-only extras: drop, or rebuild for the new subject

These were made for one module. A new site starts without them. Each one needs edits in `app.js` and `index.html` when it is removed, because `app.js` refers to it.

| Extra | Site | Remove by |
|---|---|---|
| Playground simulators: `play.js` | CP | `app.js` calls `window.CP_PLAY(...)` as it loads (search `/* ── Playground`), so remove that block and every use of `PLAY`, the `m-play` button and the `v-play` section. Otherwise the page stops with an error. |
| Game tab: `game.js`, `game3d.js`, `game.css`, `data-game.js`, `vendor/` | CP | loaded only when Game opens: remove the `/* ── Game` block in `app.js`, the `m-game` button and the `v-game` section |
| Mind map: `mindmap.js` | CP | counts ICT Prep marks from `data-ict.js`; remove the script tag, the `m-map` button, the `v-map` section and the mind-map hooks in `app.js` (search `mind map`) |
| ICT Prep: `data-ict.js` | CP, FM | `app.js` checks `typeof ICT`, so it can simply be left out; also remove the `m-ict` button |
| Java basics tab: `data-basics.js` | CP | remove the `m-basics` button; lessons with ids starting `b-` live here |
| Later weeks appended: `data-w9-10.js`, `data-lessons-2.js` | CP | fold any wanted pattern into the new data files; a new site can use one file per type |
| Point pictures, casual explainers, code examples: `data-figs.js`, `data-explain.js`, `data-examples.js`, `data-si-mcq.js` | CP | optional; `app.js` checks `typeof` for most of them, so check the page after removing |
| Device hand-off and sync: `handoff.js`, `api/handoff.js`, `api/sync.js` | CP | need Upstash Redis on Vercel and the new address in their `ALLOWED` lists; drop for a first version |
| AI explainer: `ask.js`, `api/ask.js`, `api/_providers.js`, `api/_usage.js`, `api/stats.js` | CP | optional but cheap: keep, change `data-app` and `data-module` on its script tag, add the new site's address to the `ALLOWED` list at the top of `api/ask.js` (it only answers pages from listed addresses), and set `GEMINI_API_KEY` in Vercel. Without a key it falls back to a free provider. |
| Cheat sheet posters: `tools/*cheat.py`, `tools/cheatlib.py`, `img/cheat/` | CP, FM | drawn in Python for one module; empty `CHEATS` in `app.js` and add posters later |
| Animations, machines, coursework, viva, decoder, lab, simulator pages: `anim.js`, `data-anim-*.js`, `code.js`, `data-code2.js`, `data-machines.js`, `data-cw.js`, `viva.js`, `decoder/`, `learn/`, `sim/`, `study-timer.html` | FM | FM-only tabs and pages; leave them out |
| AI prompt tab: `prompt.js`, `prompt/`, `prompt.md`, `tools/build-prompt.js` | FM | worth keeping for a notation-heavy module: it exports the whole course as one file to paste into any chatbot |

## 5. Source and working folders

| Folder | Holds | On the live site? |
|---|---|---|
| `slides/` | one picture per PDF page, `<DECK>-<NN>.webp` | yes, the slide viewer shows them |
| `text/` | the PDF text, page by page, used to write the content | no (`.vercelignore`) |
| `img/` | one picture per lesson, plus `img/PROMPTS.md` with the prompt that made each | yes |
| `i18n-work/` | the Sinhala translation pipeline (`extract.js`, `chunk.js`, `collect.js`, `build-si.js`, `prompt.txt`) | no (`.vercelignore`) |
| `tools/` | checks and poster scripts | no |
| `.github/workflows/deploy.yml` | CP only: deploys on every push to `main` with a Vercel token kept in GitHub secrets | not a page; optional (see the `deploy-study-site` skill) |

## Keys the server side reads (Vercel environment variables)

Only needed for the optional parts: `GEMINI_API_KEY` (AI explainer), `UPSTASH_REDIS_REST_URL` / `UPSTASH_REDIS_REST_TOKEN` or `KV_REST_API_URL` / `KV_REST_API_TOKEN` (usage counts, hand-off, sync), `STATS_KEY` (private usage page), `DAILY_CAP`, `OWNER_IDS`. Never commit their values.
