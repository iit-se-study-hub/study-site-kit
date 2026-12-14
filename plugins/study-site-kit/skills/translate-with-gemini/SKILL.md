---
name: translate-with-gemini
description: Translate a Rehearsal study site's English content into Sinhala (or another language) with Gemini in Chrome, signed in with the student's university Google account, using the site's i18n-work pipeline (extract, chunk, translate, collect, build-si). Use when a study site needs its සිං mode filled or updated after the English is final.
---

# Translate a study site with Gemini

The English content is cut into numbered batches, each batch is translated in Gemini, the replies are collected, and `build-si.js` checks every block (code spans, links, bold, script) before writing `data-si.js`. The site's Eng | සිං switch then works.

Translate only when the English is final: every later English change means translating those blocks again.

## Set up the pipeline (once per site)

Copy the `i18n-work/` scripts from the reference site the new site was built from (`iit-se-study-hub/concurrent-programming-tool-iit-l6` or `formal-methods-tool-iit-l6`): `extract.js`, `chunk.js`, `collect.js`, `build-si.js`, `check.js`, `add-rework.js`, `prompt.txt` and, for the casual Lessons style, `casual/extract-casual.js` and `casual/prompt.txt`. Don't copy their outputs (`chunks/`, `out/`, `*.json`, `data-si.before-*.js`).

Then adapt them:

- `extract.js` and `check.js`: the list of data files at the top must match the new site's data files exactly.
- `prompt.txt`: replace the module-specific lines. Rule 5 lists the words to keep in English: write the new subject's class, function, keyword and technical names there. Keep rules 1 to 4, 6 and 7 as they are: `build-si.js` depends on them.
- Add `i18n-work/` to `.vercelignore` if it isn't there.

## Gemini in Chrome with the university account

Use the user's university Google account for Gemini, not a personal one, as the user asked. A browser signed in to two Google accounts numbers them: `gemini.google.com/u/0/app` is the first, `/u/1/app` the second. Find which number is the university account by opening Gemini and checking the account picture and email in the top-right corner, and note it in the site's `CLAUDE.md`.

The reference sites used Gemini 3.8 Flash with medium thinking; use the model the user picks in Gemini's model menu.

## Steps

1. `node i18n-work/extract.js` then `node i18n-work/chunk.js`. This makes `i18n-work/chunks/c01.txt`, `c02.txt` ... (about 6,500 characters each) and `ui1.txt` for interface labels.
2. For each chunk, with Claude in Chrome (ask the user before driving their browser) or by the user's hand:
   1. Open a **new chat** in Gemini with the university account.
   2. Paste the whole of `prompt.txt`, a blank line, then the whole chunk file. Send it.
   3. Wait until the reply is complete. The reply must be one code block that starts with the chunk's first `<<n>>` marker.
   4. Save the code block's contents as `i18n-work/out/<chunk name>.txt` (for example `out/c01.txt`). With Claude in Chrome, read the reply text and write the file directly; by hand, use the code block's download or copy button, then run `node i18n-work/collect.js`, which moves recent downloads into `out/` by matching their first marker.
   5. If Gemini stops early or skips blocks, ask it in the same chat to continue from the last marker, and join the parts.
3. `node i18n-work/build-si.js`. It lists every block whose code, links, bold or script came back wrong. Put those blocks in a `chunks/fix1.txt` batch, translate it the same way, and run `build-si.js` again until it reports nothing.
4. `node i18n-work/check.js`, then open the site, switch to සිං and read a few lessons. Fix wording in `i18n-work/overrides.json` (path → Sinhala), never in `data-si.js`.

## After the English changes later

- Run `node i18n-work/add-rework.js` instead of step 1. It compares the English with the English the Sinhala was made from and writes `chunks/rNN.txt` with every new or rewritten block and new interface label. Translate those, then `collect.js`, then `build-si.js`.
- Don't run `build-si.js` before the new batches are translated: it drops older Sinhala whose code no longer matches the English.

## Casual Lessons style (optional)

The reference sites redid the Lessons tab in a casual "like a friend explaining it" Sinhala. The work folder is `i18n-work/casual/` with its own `prompt.txt`; the steps are the same, and `build-si.js` applies `casual/si.json` over the formal Lessons text. Do the formal pass first.

## Safety

Gemini runs in the user's own signed-in browser. Use only gemini.google.com in that tab. If a page asks to sign in, accept terms or verify the account, stop and let the user do it. Paste only the site's own English content, never anything private.
