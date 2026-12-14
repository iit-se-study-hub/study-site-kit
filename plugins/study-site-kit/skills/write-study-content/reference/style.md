# Writing style for study content

The reader is a university student revising, often on a phone, often the night before a test. They have the lecture PDFs but don't want to open them. Every block must make sense on its own.

## Plain and exact

- Use everyday words and short sentences. Explain a technical word the first time it appears, or give it a `WORDS` entry so it gets a popup.
- Be exact. Plain is not vague: keep the method names, numbers, conditions and edge cases the slides give.
- Prefer "a thread waits" to "waiting is performed by the thread". Keep people and things doing the action.
- No filler openers ("So,", "This", "Basically", "It is important to note"). Start with the point.
- No `→` arrow chains or note-style fragments in explanations. Write full sentences. Arrows are fine inside a state diagram label or code.
- Introduce a list with a sentence that says what the list is.

## Grounded in the pages

- Every point has a `src` page, and every claim in it is something that page says or that follows directly from it.
- Anything beyond the slides is marked `extra: true`, and must still be correct for the module's version of the subject.
- When a slide is wrong, don't copy the mistake. Write the right version and add a `FLAGS` entry for that page that says what is wrong and what is right. Be sure before you flag: check the other decks and the code first.
- Quote tutorial and exam questions closely enough that a student recognises them ("Tutorial 3 Q2: ..."), then answer them fully.
- When an answer is worked out here because the sheet gives none, mark it `own: true`.

## Built to be learned

- Order points like a good tutor would: an everyday picture first (`idea`), then what it looks like (`pic`), then the subject's own form (code, notation), then the week's examples, then checks and traps.
- One idea per point. Two or three sentences is normal; five is the most.
- Use `trap` points for the mistakes students really make and the things exams test.
- Give every lesson a picture idea that makes the concept memorable (a kitchen, a queue, a toll booth), and a caption that ties the picture to the idea in one sentence.
- Use the three levels: Simple (`s`) for the core idea in everyday words, Lecture (`l`) for everything the lecture covers, Exam (`x`) for what tends to be tested. A point that only matters for exams gets `lv: "lx"` or `lv: "x"`.
- Drill questions come from the module's tutorials, revision sheets and past papers first. Add new ones only to cover topics the sheets miss.

## Sri Lankan English, kept simple

Write in clear international English. Many readers switch to Sinhala mode, so avoid idioms and wordplay that don't translate. Keep code, method names and standard technical words in English; the translation keeps them as they are.

## Checks before you finish a lesson

- Read each point alone. Does it make sense without the PDF and without the point before it?
- Does every `src` page actually say what the point says?
- Is every hard word either explained or in `WORDS`?
- Could the student answer the `chk` questions from the points above them?
