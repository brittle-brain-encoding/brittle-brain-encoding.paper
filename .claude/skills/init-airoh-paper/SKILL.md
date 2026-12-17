---
name: init-airoh-paper
description: Set up a study from the airoh-paper template — the hub that holds the article (a Jupyter Book 2 site published by GitHub Actions) and pins the study's handbook, analyses and private review repository. Asks for the study's details, checks the GitHub organization, proposes the companion repositories and creates none of them without an explicit yes. Use when starting a new paper project from this template.
---

# Init airoh paper

## Overview

A study made from the airoh family has up to four kinds of repository:

| Repository | Template | Visibility |
|---|---|---|
| `<study>.paper` — this hub | `airoh-paper` | public (its site is published to GitHub Pages) |
| `<study>.handbook` — design, decisions, log of runs | `airoh-handbook` | the author's choice |
| `<study>.<analysis>` — one per analysis | `airoh-project` | the author's choice |
| `<study>.paper.review` — co-authors, emails, feedback | `airoh-paper-review` | **always private** |

This skill turns the template into the hub of one study. It is a conversation first and
an automation second: **nothing is invented, and nothing is created remotely without an
explicit yes to a full list.**

## Rules that hold throughout

- **Never invent** a title, an author, an affiliation, an ORCID, an email, an abstract or a
  result. Ask. A placeholder stays a placeholder until the author fills it.
- **Never create a GitHub organization.** If the study needs one, the author creates it.
- **Never run `gh repo create`, `git push`, or change a repository's visibility** before
  Step 3's consent. "Local only" is always an acceptable answer, and then none of them run.
- **The review repository is private.** Never offer it as public; refuse if asked, and
  explain why (it holds addresses and reviewer quotes).
- Do not edit inside a companion from this hub; each is its own repository.

---

## Step 1 — The study

Ask for, and wait for answers to:

1. **Study name**, short and lowercase (`friends-reasons`). It prefixes every repository.
2. **Title** of the article.
3. **Overview**: one to three sentences, in the author's words.
4. **Authors**: name, affiliation, ORCID if they have one; who is corresponding, and their
   email. Never fill these from memory or from other repositories.

## Step 2 — The organization

Read where this repository lives:

```bash
git remote get-url origin        # may be absent for a fresh copy
gh repo view --json owner,name,visibility -q '.owner.login + "/" + .name + " " + .visibility'
```

Tell the author what you found, and ask: **does the study have a dedicated GitHub
organization, or is the current owner fine?** If they name an organization, check it
exists (`gh api orgs/<org> -q .login`); if it does not, say so and stop this step — they
create it, not you. If `gh` is missing or not logged in, say so and continue with "local
only" in mind.

## Step 3 — The companion plan, and consent

Propose the companions:

- `<study>.handbook` — always (a paper project always has a handbook).
- `<study>.paper.review` — recommended, private.
- The analyses. For each, ask whether it is **new** (created from `airoh-project`) or
  **reused** (an existing repository, possibly from another project: get its https URL and
  the commit to pin; nothing is created for it).

Then show **one table of every repository that would be created**, with owner, name,
template and visibility, for example:

| Repository | From template | Visibility |
|---|---|---|
| `org/my-study.paper` | (this repository) | public |
| `org/my-study.handbook` | `airoh-pipeline/airoh-handbook` | private |
| `org/my-study.paper.review` | `airoh-pipeline/airoh-paper-review` | **private** |
| `org/my-study.decoding` | `airoh-pipeline/airoh-project` | public |

Reused analyses are listed separately, as "pinned, not created".

Ask: **"Create these repositories on GitHub now, or keep everything local and create the
remotes yourself later?"** Offer exactly these choices:

1. Create them on GitHub, as listed.
2. Local only: I will create the remotes myself.
3. Change the list.

Proceed with remote creation only on an explicit choice 1. Anything else — silence, "maybe",
a question — is not consent.

## Step 4 — Create the companions

**With consent (choice 1)**, for each repository in the table:

```bash
gh repo create <org>/<name> --template <template> --private|--public --clone
```

then set this hub's `origin` if it has none. **Local only (choice 2)**: create each
companion as a sibling folder from its template's files (`git clone` of the template, then
`git remote remove origin`, or a copy), `git init` if needed, one initial commit, and no
remote. Never push.

Then fill in the hub:

- `myst.yml`: `title`, `authors` (with `corresponding: true` and `email` for the
  corresponding author), `affiliations`, `description`, `github`, and `site.title`.
- `invoke.yaml`: `handbook.url` (`../<study>.handbook.git`), `handbook.commit` (the
  handbook's HEAD after Step 5), `review.url` (`../<study>.paper.review.git`), and one
  `components:` entry per analysis — a `url` the hub's CI can clone (https for a public
  component) and the full `commit`.
- `pyproject.toml`: `name` = `<study>-paper`.
- If the corresponding author's email goes in `myst.yml`, add it to
  `verify: privacy_allow:` (it will also be in the review's tracking sheets).
- README.md and CLAUDE.md: replace the template's description with the study's; keep the
  task table and the rules.

## Step 5 — Each companion sets itself up

Each companion template ships its own init skill, which owns its placeholders. In each
companion's clone, follow that skill, passing what Step 1 and Step 3 gave so the author is
not asked twice:

- **Handbook**: `.claude/skills/init-airoh-handbook/SKILL.md`, with the study name, the
  overview, the handbook's GitHub URL, and the components (the hub, the review repository,
  each analysis new or reused, with its pinned commit).
- **Review**: `.claude/skills/init-airoh-paper-review/SKILL.md`, with the study name and
  the authors (emails go there, never here). It stops if the repository is not private.
- **New analyses**: their own `/init-airoh-project` is the author's to run later, one per
  analysis; it asks about the analysis itself.

If a companion has no init skill (made from an older template), say so and leave its
placeholders to the author rather than filling them from here. Commit in each companion;
push only with Step 3's consent. Then pin the handbook's new HEAD in the hub
(`invoke bump --components handbook` once it is pushed, or edit `handbook.commit` by hand
when local only).

## Step 6 — Remove the demo and check

1. Remove the `demo` component from `invoke.yaml`, its figure page
   (`paper/figure_demo.md`, and its entry in the `toc` of `myst.yml`), the `Results`
   quantities that read it in `paper/_results.py`, and the demo sentences of
   `paper/index.md`. Keep `paper/provenance.md`.
2. `uv run invoke fetch` — clones the handbook and each component at its pin.
3. `uv run invoke verify` — report every FAIL and WARN. A WARN that a component is named in
   no record means the handbook's init skipped it.
4. `uv run invoke run-smoke` — fetches, runs every component, builds the article.

Report what was created (and where), what was left as a placeholder for the author, and
any check that did not pass. Do not commit in the hub unless the author asks.
