---
name: extract-lecture-pdfs
description: Turn a folder of lecture PDFs (slides, notes, tutorials, revision sheets, past papers, coursework briefs) into the slides/ pictures, text/ page extracts and DECKS list that a Rehearsal study site needs. Use at the start of a new study site, or when new lecture PDFs arrive for an existing one.
---

# Extract lecture PDFs

Every PDF becomes a **deck** with a short code. Each page becomes `slides/<CODE>-<NN>.webp` (shown in the site's slide viewer) and a section of `text/<CODE>.txt` (used to write the content). Lessons cite pages as `<CODE>-<NN>`, so the codes matter: they appear on every page button.

## Needs

- Python 3.9 or newer with Pillow: `python -m pip install pillow`
- One of: PyMuPDF (`python -m pip install pymupdf`, the easiest on Windows) or poppler's `pdftoppm` and `pdftotext` (macOS: `brew install poppler`; Linux: `sudo apt install poppler-utils`). The script uses poppler when it finds it, otherwise PyMuPDF.

Ask the user before installing anything on their computer.

## Steps

1. Put the PDFs in one folder (subfolders are fine), for example `sources/` next to the site folder. Keep the original file names.
2. Guess the codes:
   ```bash
   python ${CLAUDE_SKILL_DIR}/scripts/extract_pdfs.py init sources site
   ```
   This writes `site/decks.csv` with a guessed code, name and short label for each PDF.
3. Fix `decks.csv` by reading the file names and, where unclear, the first page of each PDF:
   - **code**: 1 to 6 letters and digits, unique. Use a letter for the kind and the week or lecture number: `L3` lecture 3, `T3` tutorial 3, `Q3` revision or exam questions for week 3, `N3` notes, `CW` coursework brief, `X2` an exercise. Two decks of the same kind in one week get different letters (`L3`, `C3`), not suffixes, when possible.
   - **name**: what a student would call it, with the week first: `Week 3 · Lecture 03: Life-Cycle, Monitors & Patterns`.
   - **short**: up to about 12 characters for the page buttons: `L03`, `W3 Tutorial`.
   - Leave out PDFs that are not course material (timetables, attendance sheets). Ask the user if unsure.
4. Build:
   ```bash
   python ${CLAUDE_SKILL_DIR}/scripts/extract_pdfs.py build sources site
   ```
   It writes `slides/`, `text/` and `decks.js`, and lists any pages with no text (scanned or picture-only pages: read their slide pictures when writing content).
5. Paste the `DECKS` block from `decks.js` into `data-lessons.js`. Keep `decks.csv` in the repository so the build can be repeated, and delete `decks.js` once pasted.

## New PDFs later

Add a row to `decks.csv` with a new code and run `build` again. Never reuse or rename an existing code: lessons already point to its pages. If a lecturer re-uploads a corrected PDF with different page numbers, give it a new code (`L3b`) and move references over on purpose.

## Copyright

Slide pictures and text belong to the lecturers and the university. `text/` stays off the live site (`.vercelignore`), but `slides/` is shown on it, and a public repository shows both. Remind the user of this once, before anything is published, so they can decide whether the repository or the site should be public.
