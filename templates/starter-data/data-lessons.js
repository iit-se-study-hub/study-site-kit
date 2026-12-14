/* Lesson content. Markup inside strings: «code», [[word]] or [[label|word-key]] for dotted words, **bold**.
   src = page references ("L1-04" = deck L1, page 4). k = layer: idea, pic, code, chk, trap, flag (rename the layer labels in app.js LAYER).
   lv = levels the point shows at: s = Simple, l = Lecture, x = Exam (default: all three).
   setup = optional "The situation" box above a block. why = optional "Why it matters" line under a block.
   img = picture slot (img/<img>.webp). Until the file exists the page shows an empty frame with its name and prompt.
   STARTER FILE: replace every entry below with the new module's content. Keep the shape. */
const R = String.raw;

const WEEKS = {
  W1: "Week 1 · Introduction"
};

/* s = short label used on page buttons. n = page count (the slides/ folder has one image per page).
   Paste the block that extract_pdfs.py writes to decks.js here. */
const DECKS = {
  L1: { name: "Week 1 · Lecture 1: Introduction", s: "L01", n: 3 },
  T1: { name: "Week 1 · Tutorial 1", s: "W1 Tutorial", n: 2 }
};

/* Pages with a mistake. The note shows above the page in the viewer and the thumbnail gets a "!" badge. */
const FLAGS = {};

const LESSONS = [
/* ───────────── Week 1 ───────────── */
{ id: "intro", wk: "W1", title: "What the module is about",
  img: "w1-intro", cap: R`One sentence that links the picture to the idea.`,
  prompt: "Flat vector illustration of ... Clean white background, navy and teal accents, no text.",
  key: R`The one line a student should remember from this topic.`,
  anchors: ["short memory hook", "another hook"],
  slides: "L1-01 L1-02",
  pts: [
    { k: "idea", src: "L1-01", t: R`An everyday picture of the idea, in plain words. A [[keyword]] gets a dotted underline.` },
    { k: "pic", src: "L1-02", t: R`What the slide says, explained so it reads without the slide.` },
    { k: "trap", lv: "lx", src: "L1-02", t: R`A common mistake, and the right answer.` },
    { k: "chk", src: "T1-01", q: R`Tutorial 1 Q1: a question the student can answer from this topic.`, a: R`**The answer**, with one line on why.` }
  ] }
];
