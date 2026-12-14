# Content format

Every data file is plain JavaScript that defines one global constant. Strings are written as raw template strings, `R\`...\`` (with `const R = String.raw;` at the top of `data-lessons.js`), so backslashes and quotes need no escaping. A backtick inside a string must be avoided or written `${"`"}`.

## Markup inside strings

| Write | Shows as |
|---|---|
| `«Thread.sleep(500)»` | inline code. Everything inside « » is code and is never translated. |
| `**two threads**` | bold |
| `[[semaphore]]` | a dotted word: tap it to see its `WORDS` entry. Glossary words are also dotted automatically on first use in a block, so `[[...]]` is only needed for a different label: `[[permits|semaphore]]` shows "permits" and opens `semaphore`. |
| ` · ` | a separator inside one line (lists inside a point are written `· item · item`) |

## Page references

A page reference is `<DECK>-<NN>`: deck code, dash, two-digit page number. `L3-07` = deck L3, page 7. Deck codes come from `decks.csv` (the `extract-lecture-pdfs` skill). Fields that hold references (`src`, `see`, `slides`) may hold several, separated by spaces: `"L3-07 T3-02"`. Every reference must exist in `slides/`: the check script reports the ones that don't.

## data-lessons.js

```js
const R = String.raw;
const WEEKS = { W1: "Week 1 · Threads", W2: "Week 2 · Synchronization" };   // groups shown in the topic strip
const DECKS = { L1: { name: "Week 1 · Lecture 1: Introduction", s: "L01", n: 14 } };  // from decks.js
const FLAGS = { "L1-07": R`What is wrong on this page, and the right version.` };      // pages with a mistake
const LESSONS = [ /* lessons in teaching order */ ];
```

One lesson:

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | short unique id, lowercase (`"race"`). Never change it once Sinhala, bookmarks or the drill refer to it. |
| `wk` | yes | a key of `WEEKS` |
| `title` | yes | topic title as a student would say it |
| `img` | yes | picture slot name: the file will be `img/<img>.webp`. Name it `w<week>-<thing>`, such as `w2-bathroom-key`. |
| `cap` | yes | one sentence linking the picture to the idea |
| `prompt` | yes | the picture prompt (see the `make-lesson-pictures` skill). Shown in the empty frame until the picture exists. |
| `key` | yes | the one or two lines to remember |
| `anchors` | yes | 3 to 5 short memory hooks |
| `slides` | yes | the pages this lesson is built from, in order |
| `play` | no | id of a Playground simulator, if the site has one |
| `pts` | yes | the lesson, point by point (below) |

One point in `pts`:

| Field | Meaning |
|---|---|
| `k` | layer: `idea` (everyday picture), `pic` (visualise it), a subject layer such as `java`/`sym` (how it is written in the subject's language; the label is set in `app.js` `LAYER`), `code` (in the week's code), `chk` (check yourself: uses `q` and `a`), `trap` (common mistake / exam trap), `flag` (the slide is wrong) |
| `src` | the page this point comes from (one reference) |
| `t` | the text (not for `chk`) |
| `q`, `a` | question and answer (for `chk`) |
| `lv` | which levels show it: any of `s` (Simple), `l` (Lecture), `x` (Exam). Default all three. `"lx"` hides it in Simple. |
| `extra` | `true` = goes beyond the slides (still correct, still useful) |
| `setup` | optional "The situation" box above the point: the scenario a tutorial question depends on, so it reads without the PDF |
| `why` | optional "Why it matters" line under the point |
| `dup` | `true` hides a point that repeats another. Never delete points: Sinhala text, bookmarks and the drill refer to points by their position. |

## data-drill.js

```js
const DRILL = [
  { topic: "race", src: "T2-03", see: "S2-05", own: true, q: R`Question text`, a: R`Worked answer` }
];
```

`topic` = lesson id. `src` = where the question comes from (tutorial, revision sheet, past paper). `see` = the page that backs the answer. `own: true` = the answer was worked out here because the sheet gives none. In `q`, write one line per line of the original question; a line starting with spaces is shown indented.

## data-mcq.js

```js
const MCQ = [
  /* 0 race: count == 1 */ [R`right answer`, R`wrong 1`, R`wrong 2`, R`wrong 3`]
];
```

One row per `DRILL` question, in the same order. The first option is the right one; the app shuffles them. Make the wrong options the same length and detail as the right one, believable, and wrong for a reason a student could learn from. The right answer should be the longest in only about a quarter of the rows.

## data-words.js

```js
const WORDS = {
  "semaphore": { d: R`A counter of permits ...`, sym: "java.util.concurrent.Semaphore", src: "S4-02" }
};
```

Keys are lowercase. `d` = meaning in one or two plain sentences. `sym` = how it is written in the subject (optional). `src` = the page that teaches it.

## data-exam.js

```js
const EXAM = [
  { id: "x-states", topic: "states", marks: 8, src: "Q2-01", q: R`Long question`, pts: [R`marking point`, R`marking point`] }
];
```

Each marking point is worth `marks / pts.length`. Take the points from the module's own marking schemes where they exist.

## data-code.js

```js
const CODE = [
{ id: "daemon", name: "CreateConcurrency", wk: "W1", file: "W1 Code/src/.../CreateConcurrency.java", src: "P2-06",
  img: "c-daemon", cap: R`...`, prompt: "...",
  intro: R`What the program does, in one or two sentences.`,
  chunks: [
    { c: R`code copied from the file`, n: R`what this piece does`, src: "I1-07" },
    { c: R`...`, n: R`the real problem in this piece`, bug: true },
    { c: R`...`, n: R`a suggested fix`, own: true }
  ] }
];
```

Copy the code exactly from the module's files. `bug: true` marks a real problem in the file; `own: true` marks a fix that isn't in the file. Use `const CODE = [];` for a module with no code.

## data-si.js

```js
const SI = {};     // data path → Sinhala, such as "LESSONS.3.pts.2.t"
const SI_UI = {};  // English interface string → Sinhala
```

Generated by the translation pipeline. Don't write it by hand.

## Rules that keep a site working as it grows

- Append, never insert or delete. New lessons, drill questions and points go at the end of their array (or the end of their week, before any Sinhala exists). Sinhala text and saved progress refer to items by position.
- Keep `MCQ` rows in the same order as `DRILL`.
- Every `topic` must be a lesson `id`; every page reference must exist.
- After any change, run the `check-study-site` skill.
