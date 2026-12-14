# Study Site Kit

Claude skills and guides for building a study site for any university module from its lecture PDFs, the same kind of site as:

- **CP Rehearsal** for Concurrent Programming: [iit-se-study-hub/concurrent-programming-tool-iit-l6](https://github.com/iit-se-study-hub/concurrent-programming-tool-iit-l6)
- **FM Rehearsal** for Formal Methods: [iit-se-study-hub/formal-methods-tool-iit-l6](https://github.com/iit-se-study-hub/formal-methods-tool-iit-l6)

You give Claude the lecture slides, tutorials, revision sheets and past papers. Claude turns every PDF page into a picture the site can show, writes lessons, a recall mode, a practice drill with multiple-choice options, long questions with marking points and a glossary, each point linked to the slide page it comes from, then helps make lesson pictures, a Sinhala mode, checks and deploys the site.

## How it works

```
lecture PDFs
  │  extract-lecture-pdfs     slides/*.webp, text/*.txt, DECKS
  ▼
  │  write-study-content      data-lessons.js, data-drill.js, data-mcq.js, data-words.js, data-exam.js
  ▼
  │  make-lesson-pictures     img/*.webp with Google Flow (via Claude in Chrome, or by hand)
  ▼
  │  translate-with-gemini    data-si.js with Gemini on your IIT Google account (optional)
  ▼
  │  check-study-site         scripts load, every page reference exists, every tab opens
  ▼
  │  deploy-study-site        GitHub + Vercel
  ▼
live study site
```

The site engine (the app itself: lessons view, drill, slide viewer, offline mode, themes) is not copied into this kit. The `new-study-site` skill starts from the newest CP or FM Rehearsal code, keeps the shared engine, removes what was made for one module only, and fills it with the new module's content. `plugins/study-site-kit/skills/new-study-site/reference/engine-map.md` says what every file does and what to keep, change or drop.

## Quick start

1. Set up your computer: follow [docs/setup.md](docs/setup.md) (Chrome, Claude, Claude Code, Claude in Chrome, Gemini with your IIT account, Google Flow, GitHub, Vercel, Python, Node.js).
2. Install the skills in Claude Code:
   ```bash
   claude plugin marketplace add iit-se-study-hub/study-site-kit
   claude plugin install study-site-kit@study-site-kit
   ```
3. Put the module's PDFs in a folder, open Claude Code in an empty folder next to it, and ask:
   > Make a study site for 5COSC021C Operating Systems from the PDFs in ../os-pdfs, weeks 1 to 6, using CP Rehearsal as the base.

   Or run the main skill directly: `/study-site-kit:new-study-site`.

Claude works week by week and asks you to look at the site after each stage. Nothing is published until you say so.

## What's inside

| Path | What it is |
|---|---|
| `plugins/study-site-kit/skills/new-study-site/` | the main skill, plus `reference/engine-map.md` |
| `plugins/study-site-kit/skills/extract-lecture-pdfs/` | `scripts/extract_pdfs.py`: PDFs to slide pictures, page text and the `DECKS` list |
| `plugins/study-site-kit/skills/write-study-content/` | how to write each part, with `reference/content-format.md` (every field of every data file) and `reference/style.md` |
| `plugins/study-site-kit/skills/make-lesson-pictures/` | Google Flow steps and `scripts/to_webp.py` |
| `plugins/study-site-kit/skills/translate-with-gemini/` | Sinhala mode with Gemini and the site's `i18n-work` pipeline |
| `plugins/study-site-kit/skills/check-study-site/` | `scripts/check_site.py`: static checks and a browser check of every tab |
| `plugins/study-site-kit/skills/deploy-study-site/` | GitHub and Vercel steps |
| `templates/starter-data/` | the seven data files with one sample lesson, so a new site opens before any content exists |
| `templates/site-CLAUDE.md` | a `CLAUDE.md` for the new site, so later Claude sessions follow its rules |
| `docs/setup.md` | setup guide |
| `scripts/package-for-claude-ai.sh` | makes a ZIP per skill for uploading on claude.ai |
| `.claude-plugin/marketplace.json` | lets Claude Code install the kit with one command |

## Using it without Claude Code

- **claude.ai**: upload the skill ZIPs (see [docs/setup.md](docs/setup.md#4c-upload-to-claudeai-chat-only)) and use them to write content in a chat. The scripts need your files, so the full flow needs Claude Code.
- **Copy the folders by hand** into `~/.claude/skills/` (see [docs/setup.md](docs/setup.md#4b-copy-the-skills-into-claude-code-by-hand)).

## Before you publish a site

- Lecture slides belong to the module's lecturers. Ask before putting them on a public site, or keep the repository private (Vercel can still serve the site).
- Every site needs its own analytics id, report form key and storage prefix. The skills replace the reference site's values; never reuse them.
- Check every page reference: students trust the "see slide" links.

## Credits

Built from CP Rehearsal and FM Rehearsal in the iit-se-study-hub organisation. The kit's skills follow the same rules those sites use: every point names its source page, plain wording, append-only data so translations and progress keep working.

## License

MIT, see [LICENSE](LICENSE). The license covers the kit only, not lecture material you build sites from.
