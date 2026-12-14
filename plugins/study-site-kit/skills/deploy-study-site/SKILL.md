---
name: deploy-study-site
description: Put a finished study site on GitHub and Vercel so students can open it, and ship later updates. Use when the user asks to deploy, publish, go live, update the live site or set up Vercel for a study site made with this kit.
---

# Deploy a study site

The site is plain files, so Vercel serves it as it is: no build step, no framework. Two ways to go live:

- **A. Import the GitHub repository in Vercel** (simplest, every push to `main` goes live).
- **B. Deploy from the terminal** with the Vercel CLI (no GitHub link needed).

Ask the user which one they want if they haven't said. Recommend A.

## Before anything goes public

Going live makes the site public. The slides in `slides/` are the lecturer's material, so check with the user that the module's lecturer is fine with the slides being on a public site, or keep the GitHub repository private (Vercel still serves the site).

Never create a public repository, change a repository to public, add environment variables or press a deploy button without the user's yes in their own words. Never paste a token or key into a file that gets committed.

## 1. Last checks

1. Run the site check: `python ${CLAUDE_SKILL_DIR}/../check-study-site/scripts/check_site.py <site-folder>`. Fix every error.
2. `sw.js`: bump `VERSION` (for example `os-v1` to `os-v2`). Students only see the "new version" banner when it changes. Make sure `SHELL` lists only files that exist.
3. `.vercelignore` keeps working files off the live site. It should hold at least:
   ```
   i18n-work/
   text/
   tools/
   .env*
   ```
4. No owner values from the reference site are left: `grep -rn "ed14ecc6\|046fd50d\|cpr:\|fmr:" --include=*.js --include=*.html .` should print nothing.

## 2. GitHub

If the folder is not a git repository yet:

```bash
git init -b main
git add -A
git commit -m "First version of <Module> Rehearsal"
```

Then make an **empty** repository on GitHub (github.com > New repository, no README), private or public as the user chose, and push:

```bash
git remote add origin https://github.com/<owner>/<repo>.git
git push -u origin main
```

With the GitHub CLI installed and signed in, `gh repo create <owner>/<repo> --private --source . --push` does both in one step. Only use `--public` when the user said so.

To put it in an organisation such as `iit-se-study-hub`, the user must be a member who can create repositories there.

## 3A. Vercel from GitHub (recommended)

1. Sign in at vercel.com with GitHub (the free Hobby plan is enough for a study site).
2. Add New > Project, pick the repository, then Import. If it isn't listed, choose **Adjust GitHub App Permissions** and give Vercel that repository. For a repository in an organisation, the Vercel GitHub App must be installed on the organisation; if the user isn't an owner there, GitHub sends the request to the owners.
3. Framework preset: **Other**. Leave build and output settings empty. Deploy.
4. Project > Settings > Domains: change the address to something students can remember, such as `<module>-rehearsal.vercel.app`, if it's free.

After this, every push to `main` goes live, and other branches get preview addresses.

Source: [Deploying GitHub projects with Vercel](https://vercel.com/docs/git/vercel-for-github).

## 3B. Vercel from the terminal

```bash
npx vercel@latest login
npx vercel@latest --prod --yes
```

The first run asks which account and project name to use and links the folder (it writes `.vercel/`, which is git-ignored). Later updates are the same `--prod --yes` command.

The CP reference repo also has `.github/workflows/deploy.yml`, which deploys on every push with a token stored in GitHub secrets (`VERCEL_TOKEN`, `VERCEL_ORG_ID`, `VERCEL_PROJECT_ID`). Use it only if the user wants it; option A does the same with less setup.

## 4. Optional server features

Only if the site kept the AI explainer, usage counts or device hand-off (see `new-study-site/reference/engine-map.md`). In Vercel > Project > Settings > Environment Variables, the user adds:

| Variable | For |
|---|---|
| `GEMINI_API_KEY` | AI explainer (free key from Google AI Studio) |
| `KV_REST_API_URL` and `KV_REST_API_TOKEN` (or `UPSTASH_REDIS_REST_URL` and `UPSTASH_REDIS_REST_TOKEN`) | usage counts, hand-off and sync, from an Upstash Redis store added through Vercel's Marketplace |
| `STATS_KEY` | password for the private usage page |
| `DAILY_CAP`, `OWNER_IDS` | daily question limit per student, and devices that skip it |

The user types the values in themselves. After adding variables, redeploy (Deployments > the latest > Redeploy) so they take effect.

Also add the live address to the `ALLOWED` list in `api/ask.js` (and `api/handoff.js`, `api/sync.js` if kept), or those features refuse the page.

## 5. After it's live

Open the live address on a laptop and a phone and click through every tab. Check that slides open, pictures load, and the Sinhala switch works. Then tell the user the address.

## Updating later

Edit, run the check, bump `VERSION` in `sw.js`, commit and push (A), or run `npx vercel@latest --prod --yes` (B).
