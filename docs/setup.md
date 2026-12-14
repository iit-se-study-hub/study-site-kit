# Setup guide

Everything you need on your computer before building a study site with this kit. Do the parts in order. Each part says what it's for, so you can skip what you won't use.

Checked against the official help pages in December 2026. These products change often: if a screen looks different, look for the closest button, and check the linked page.

| Part | Needed for |
|---|---|
| 1. Google Chrome | Claude in Chrome, Gemini, Google Flow |
| 2. Claude account | everything |
| 3. Claude Code | running the kit's skills (main way) |
| 4. Install the kit's skills | everything |
| 5. Claude in Chrome | letting Claude use Gemini and Flow for you |
| 6. Gemini with your IIT account | Sinhala translation |
| 7. Google Flow | lesson pictures |
| 8. Git and GitHub | keeping the site's files and sharing them |
| 9. Vercel | putting the site online |
| 10. Python and Node.js | the kit's scripts |

---

## 1. Google Chrome

Install Chrome from https://www.google.com/chrome/ on a desktop or laptop. The Claude in Chrome help pages are written for Google Chrome, and Flow needs a desktop Chromium browser, so Chrome is the safe choice. None of this works on phones.

Sign in to Chrome with your personal Google account, then add your IIT Google account as a second account (profile picture at the top right of any Google page > **Add another account**). Section 6 explains why the order matters.

## 2. Claude account

Sign up at https://claude.ai. The kit needs a paid plan (Pro, Max, Ultra, Team or Enterprise):

- Claude Code needs a paid plan or a Console account. The free plan doesn't include it.
- Claude in Chrome is for paid plans.
- Skills on claude.ai work on every plan, but need **Code execution** turned on (section 4C).

Source: [Claude Code setup](https://code.claude.com/docs/en/setup), [Claude in Chrome](https://support.claude.com/en/articles/12012173-getting-started-with-claude-in-chrome).

## 3. Claude Code

Claude Code is Claude working on the files in a folder on your computer. It is the main way to use this kit, because it can run the scripts, read the PDFs and check the site.

**Desktop app (no terminal):** download the Claude desktop app from https://claude.ai/download and use its **Code** tab.

**Terminal:**

| System | Command |
|---|---|
| Windows (PowerShell) | `irm https://claude.ai/install.ps1 \| iex` |
| Windows (CMD) | `curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd` |
| macOS, Linux, WSL | `curl -fsSL https://claude.ai/install.sh \| bash` |

Then open a new terminal and run `claude --version`. If it says `claude` isn't found, see [Fix your PATH](https://code.claude.com/docs/en/troubleshoot-install). Run `claude` once and follow the browser sign-in.

On Windows, also install [Git for Windows](https://git-scm.com/downloads/win) (section 8): Claude Code uses its Git Bash to run commands.

Source: [Advanced setup](https://code.claude.com/docs/en/setup).

## 4. Install the kit's skills

A skill is a folder with a `SKILL.md` file that teaches Claude one job. This kit has seven:

| Skill | Job |
|---|---|
| `new-study-site` | the main one: runs the others in order |
| `extract-lecture-pdfs` | PDFs to slide pictures and page text |
| `write-study-content` | lessons, drill, glossary, long questions |
| `make-lesson-pictures` | lesson pictures with Google Flow |
| `translate-with-gemini` | Sinhala mode with Gemini |
| `check-study-site` | checks before sharing |
| `deploy-study-site` | GitHub and Vercel |

Pick one of these ways.

### 4A. As a plugin in Claude Code (recommended)

```bash
claude plugin marketplace add iit-se-study-hub/study-site-kit
claude plugin install study-site-kit@study-site-kit
```

(Inside a Claude Code session you can type the same thing as `/plugin marketplace add …` and `/plugin install …`.) Then ask Claude for a study site, or call a skill directly, for example `/study-site-kit:new-study-site`.

### 4B. Copy the skills into Claude Code by hand

Download or clone this repository, then copy each folder from `plugins/study-site-kit/skills/` into:

- `~/.claude/skills/` to use them in every folder, or
- `<your-site-folder>/.claude/skills/` to use them in one site only.

Each skill must end up as `.../skills/<skill-name>/SKILL.md`. Restart Claude Code.

### 4C. Upload to claude.ai (chat only)

Use this when you want help writing content in a normal chat. The scripts can't reach your computer's files from there, so for a whole site use 4A or 4B.

1. Settings > Capabilities: turn on **Code execution and file creation** (called "Create and edit files" in the newer layout). On a Team or Enterprise plan, an owner turns it on for the organisation.
2. In the kit folder, run `bash scripts/package-for-claude-ai.sh`. It makes one ZIP per skill in `dist/`.
3. On claude.ai: select **Plugins** in the sidebar (or go to claude.ai/plugins) > **Add** > **Upload plugin**, and choose a ZIP. If your sidebar shows **Customize** instead: Customize > Skills > **+** > **Create skill** > **Upload a skill**. Repeat for each skill you want.

On claude.ai each skill runs on its own, so a skill that points to another skill's script (for example the site check) can't run it there.

Source: [Extend Claude with skills](https://code.claude.com/docs/en/skills), [Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces), [Use skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude).

## 5. Claude in Chrome

The Claude in Chrome extension lets Claude click and type in your own Chrome, where you're already signed in to Gemini and Flow. The kit uses it for translation (section 6) and pictures (section 7). You can also do both by hand and skip this part.

1. In Chrome, open the Chrome Web Store page for **Claude** (by Anthropic) and select **Add to Chrome**.
2. Sign in with your Claude account.
3. Pin it: the puzzle icon at the top right > the pin next to Claude.
4. Allow the permissions it asks for.

To use it from Claude Code, start Claude Code with `claude --chrome`, or type `/chrome` in a session. It needs extension version 1.0.36 or later and a claude.ai sign-in (not an API key).

Claude asks before acting on each site, and it stops at sign-in pages and age checks: those are yours to do.

Source: [Get started with Claude in Chrome](https://support.claude.com/en/articles/12012173-getting-started-with-claude-in-chrome), [Use Claude Code with Chrome](https://code.claude.com/docs/en/chrome).

## 6. Gemini with your IIT account

The Sinhala text is translated with Gemini, using your IIT Google account.

1. Open https://gemini.google.com in Chrome.
2. Select your profile picture at the top right and switch to your IIT account.
3. Look at the address bar: it now reads `gemini.google.com/u/1/...` (or `/u/2/`). That number is your IIT account's slot in Chrome. Tell Claude this address so it always opens Gemini as your IIT account.
4. Choose the model in the model menu. The reference sites used a Flash model with medium thinking. Use whatever your account offers; the translation prompt does the rest.

If Gemini says it isn't available for your account, the university's Google admin has turned it off or limited it. Use your personal account instead, or ask IIT's IT help desk.

Source: [Turn the Gemini app on or off (Google Workspace admin help)](https://knowledge.workspace.google.com/admin/generative-ai/gemini-app/turn-the-gemini-app-on-or-off).

## 7. Google Flow

Flow (https://labs.google/fx/tools/flow) makes the lesson pictures.

- You must be 18 or older and in a supported country. Sri Lanka is on the list.
- Use desktop Chrome.
- Without a Google AI subscription you get 50 credits a day. Making images costs no credits, but each image model has a daily limit, so a big module may take a few days.
- Some university Google accounts (Workspace for Education Standard or Plus, or with Google AI Pro for Education) include Flow at no extra charge. If Flow doesn't open with your IIT account, use your personal account.

Open Flow once, sign in, accept its terms yourself and make one test picture. After that, Claude in Chrome can do the rest, or you can follow the `make-lesson-pictures` skill by hand.

Source: [Where you can use Flow](https://support.google.com/flow/answer/16353544), [Flow help](https://support.google.com/flow), [Flow FAQ](https://labs.google/fx/en-gb/tools/flow/faq).

## 8. Git and GitHub

- Install Git from https://git-scm.com/downloads (on Windows this is Git for Windows).
- Make a free account at https://github.com.
- Optional: install the GitHub CLI from https://cli.github.com and run `gh auth login`. Then Claude can create the repository for you, after asking.
- To put sites in the `iit-se-study-hub` organisation, ask an owner of the organisation to add you as a member.

## 9. Vercel

Vercel puts the site online for free.

1. Sign up at https://vercel.com with **Continue with GitHub** (Hobby plan).
2. When you import your first repository, Vercel asks to install its GitHub App. Give it access to the site's repository. For a repository in an organisation, an owner of the organisation may have to approve it.

The `deploy-study-site` skill has the steps. Source: [Deploying GitHub projects with Vercel](https://vercel.com/docs/git/vercel-for-github).

## 10. Python and Node.js

The kit's scripts use Python; the site checks and the translation pipeline use Node.js.

- Python 3.10 or later: https://www.python.org/downloads/ (on Windows, tick **Add python.exe to PATH** in the installer).
- Then: `python -m pip install pillow pymupdf`
- Node.js LTS: https://nodejs.org
- Optional, for the browser check: `python -m pip install playwright` then `python -m playwright install chromium`

Check with `python --version` and `node --version`.

---

## What couldn't be confirmed

- **Which Google Workspace edition IIT uses.** That decides whether your IIT account gets Gemini and Flow, and how much. Try it: if a page says it's not available, use your personal Google account and tell the kit's maintainers.
- **The exact Gemini model names.** Google renames them often. Pick a fast model; quality comes from the prompt and the checks.
- **Flow's buttons.** Flow's screens change often. The skill tells Claude to look for the nearest equivalent and report what changed.
- **Uploading the whole kit as one plugin on claude.ai.** claude.ai also takes plugin uploads, but this kit was only tested as separate skill ZIPs there.
