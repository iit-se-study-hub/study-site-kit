---
name: make-lesson-pictures
description: Make the lesson pictures of a Rehearsal study site with Google Flow (labs.google), driven through Claude in Chrome or by hand, from the picture prompts in the data files, and save them as img/<slot>.webp. Use when a study site has empty picture slots, or a picture needs replacing.
---

# Make lesson pictures with Google Flow

Every lesson (and code walkthrough) has a picture slot: `img: "w2-bathroom-key"` and a `prompt`. Until `img/w2-bathroom-key.webp` exists, the site shows an empty frame with the slot name and prompt. This skill fills the slots.

## 1. Write the prompts list

Collect every slot with its prompt from the data files (`img:` and `prompt:` fields in `data-lessons.js`, `data-code.js` and any other data file), and write `img/PROMPTS.md` as a table: lesson title, file, prompt. Mark slots that already have a picture as done.

Good prompts for study pictures:

- One everyday scene that carries the idea (a kitchen for concurrency, one bathroom key for a lock). The caption (`cap`) explains the link, so the picture itself needs no words.
- Same style line at the end of every prompt, so the site looks consistent. The reference sites use: `Flat vector illustration ... Clean white background, navy and teal accents, no text.`
- Always end with **no text**: image models misspell words.
- Square pictures (1:1).
- Things that must be exactly right (five philosophers and five forks, a state diagram) are better drawn in code than generated. Say so in `PROMPTS.md` and draw them as SVG or with Python instead.

## 2. Generate in Google Flow

Flow is at https://labs.google/fx/tools/flow. It needs a Google account aged 18 or over in a supported country, on desktop Chrome. Image generation costs no Flow credits (Google's help page, December 2026), but each plan has a daily limit per image model. See the kit's `docs/setup.md` for access.

**With Claude in Chrome** (the user must have it installed and connected; ask them first, because it acts in their signed-in browser):

1. Open Flow in a new tab. If it shows a sign-in page or an age check, stop and ask the user to do that step themselves.
2. Open or create a project named after the module.
3. In the prompt box, choose **Image** as the output and pick an image model (or turn on **Agent**, which picks one). Choose a square aspect ratio if the settings offer one.
4. For each empty slot, in `PROMPTS.md` order: paste the prompt, select Generate, wait for the results, pick the best of the results (correct scene, no text, nothing odd), and download it: hover the picture, **More**, **Download**, smallest resolution offered is enough. Save it as `<slot>.png` in a `downloads/` folder next to the site (rename after download if Chrome saves it under another name).
5. Tick the slot in `PROMPTS.md`. If a picture comes out wrong twice, write a better prompt instead of retrying the same one.
6. When Flow says the daily limit is reached, stop and tell the user how many slots are left. Continue another day.

**By hand:** give the user `PROMPTS.md`; they generate and download each picture in Flow and name the files after their slots.

Flow's screens change often. When a button isn't where these steps say, look at the page and find the equivalent, and tell the user what changed.

## 3. Convert and place

```bash
python ${CLAUDE_SKILL_DIR}/scripts/to_webp.py downloads site/img
```

This crops each picture to a centred square, resizes it to 800 × 800 and saves `img/<slot>.webp`. Then open the site locally and look at each lesson: the frame should now show the picture. Delete `downloads/` when done (don't commit it).

## Gemini as a fallback

If Flow isn't available to the user, Gemini (gemini.google.com) can also make pictures from the same prompts. Use the same steps: one prompt, check the result, download, name it after its slot.
