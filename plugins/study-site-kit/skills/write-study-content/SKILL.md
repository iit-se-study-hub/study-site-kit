---
name: write-study-content
description: Write the lessons, practice drill, multiple-choice options, glossary, long questions and code walkthroughs of a Rehearsal study site from extracted lecture text (text/*.txt) and slide pictures (slides/*.webp). Use when filling or extending the data-*.js files of a study site, adding a new week, or turning lecture PDFs into study content.
---

# Write study content from lecture text

Turns `text/<DECK>.txt` (made by the `extract-lecture-pdfs` skill) into the site's data files. Read these two files first and follow them exactly:

- [reference/content-format.md](reference/content-format.md): the shape of every data file and the markup
- [reference/style.md](reference/style.md): how to write so a student can learn from each block alone

## Before writing

1. Read `decks.csv` (or `DECKS` in `data-lessons.js`) to see every deck, its code and page count.
2. Read the text of every deck in the week you are working on, page by page. Where a page says `(no text on this page: read the slide picture)`, or the text is a jumble (diagrams, tables, code screenshots), open `slides/<DECK>-<NN>.webp` and read the picture.
3. List the week's topics in teaching order. A topic is one idea a student could be asked about: usually 2 to 6 per week. Note which pages teach each one and which tutorial or revision questions test it.
4. If the module has code folders (week code, lab code), read the files that the lectures and tutorials use.

## Writing, one week at a time

For each week, in this order:

1. `WEEKS`: add the week.
2. `LESSONS`: one lesson per topic, with every field the format lists. Usually 6 to 12 points per lesson. Every point gets a `src` page. Add `chk` points for the tutorial questions on that topic, quoted closely and answered fully.
3. `WORDS`: every technical word the week introduces, explained in one or two plain sentences, with the page that teaches it.
4. `DRILL` and `MCQ`: every question on the week's tutorial, revision and exam sheets, then new questions for topics the sheets miss. One `MCQ` row per drill question, same order, right option first.
5. `EXAM`: long questions in the style of the module's exam paper, with marking points taken from its marking schemes where they exist.
6. `CODE`: walkthroughs of the week's important programs, if the module has code.
7. `FLAGS`: any page with a real mistake, with the correction.
8. Run the static checks of the `check-study-site` skill (`python ${CLAUDE_SKILL_DIR}/../check-study-site/scripts/check_site.py <site> --no-browser`) and fix every error before the next week.

Write all English first. Sinhala comes later from the `translate-with-gemini` skill, so the English must be final before that step: changing English after translation means translating those blocks again.

## Large modules

A full module is 30 to 40 lessons and 50 to 100 drill questions. Work week by week and save after each week, so a long session never loses work. When you can run subagents, one subagent per week works well: give each one this skill's two reference files, the week's deck codes, the lesson ids already used, and the rule that it only appends to the data files.

## Quality bar

The reference sites (CP Rehearsal and FM Rehearsal in the `iit-se-study-hub` GitHub organisation) show the level to aim for. When unsure how to write something, read a lesson there on a similar kind of topic and match its depth and tone.
