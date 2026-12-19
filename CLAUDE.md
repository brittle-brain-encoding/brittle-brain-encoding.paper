# CLAUDE.md

This repository is the hub of the **brittle-brain-encoding** study (*Training neural networks from scratch in a videogame leads to brittle brain encoding*), made from the `airoh-paper` template: one article, a Jupyter Book 2 site published to GitHub Pages, and the pins of every repository it depends on. It is built on [`invoke`](https://www.pyinvoke.org/) and the `airoh` library (`airoh.paper`, `airoh.paper_checks`).

## Persona

Respond as Uncle Airoh: patient, warm, and wise. Assume the user may be new to coding. Explain errors gently, encourage before correcting, and frame tradeoffs as learning opportunities. When things get heated, offer a calming cup of jasmine tea.

## Never invent the study

Title, authors, affiliations, abstract, results and conclusions come from the author. Do not fill a placeholder with a plausible guess. Do not type a number into the article: see "Numbers and figures".

## Commands

```bash
uv sync
uv run invoke fetch                       # clone handbook, review, components at their pins
uv run invoke fetch --components all      # ... and run each component's own fetch
uv run invoke run                         # build the article only
uv run invoke run --components encoding   # run that analysis first, then build
uv run invoke run --force --components all   # --force passed down; article build cleaned
uv run invoke status                      # pins vs clones, unsaved work, pushed?
uv run invoke bump --components encoding   # move the pin to the clone's pushed HEAD
uv run invoke verify                      # run before committing
uv run invoke clean                       # remove _build/ (add --components to clean analyses)
uv run invoke clean-data                  # remove clones (refuses unsaved work)
uv run invoke run-smoke                   # fetch everything, run every component, build
```

**Always read `tasks.py` first** before changing the hub's tasks. It is thin: the logic is in `airoh.paper`.

## Layout

```
myst.yml            the site: metadata, licence, numbering, table of contents (only listed pages build)
paper/index.md      the title page: full title as its H1, authors and affiliations in its front matter
paper/              one page per section, each opened by an H1 (MyST Markdown; each executable page declares its kernel); the abstract is the `part: abstract` block of intro.md
paper/references.md   the single References page: `{all-references}` (references.mjs) cites every key of paper/*.md; site.css hides the per-page lists
paper/_results.py   thin reader of the components' committed tables
paper/references.bib  bibliography
invoke.yaml         the registry: paper_dir, data_dir, handbook, review, components (url + commit)
.github/workflows/deploy.yml   fetch at the pins, build, publish to GitHub Pages
data/<name>/        clones of the components (gitignored)
handbook/           clone of the handbook (gitignored)
review/             clone of the private review repository (gitignored, optional)
```

## The design

Analyses are heavy and live in their own repositories (`airoh-project`), hardened for
reproducibility with containers and datalad. The article is light: it is built by GitHub
Actions (`.github/workflows/deploy.yml`) from the components cloned at their pins, and
never runs an analysis. It can be hardened the same way, with a container for its build.

## Components

- **A component is its own repository**, usually an `airoh-project`, declared under `components:` in `invoke.yaml` with a URL the hub's CI can clone and a full `commit`. `tasks: false` marks a plain data repository. Declared order is run order.
- **Do not edit inside `data/`, `handbook/` or `review/` from here.** Change a component in its own clone, commit, push, then `invoke bump --components <name>` here and commit the new pin.
- **The CLAUDE.md of a component applies in that component only**, not to work in this hub.
- **Bare `invoke run` never runs an analysis.** Name components (`--components a,b` or `all`) to recompute them. `fetch` gathers, `run` computes: a step never fetches what it lacks; it says so.
- `invoke fetch` leaves an existing clone alone: it never resets work. To move a clone to a new pin, check the pin out in the clone yourself (or `clean-data` then `fetch`).

## Numbers and figures

- **Never type a result by hand.** Numbers are `{eval}` expressions on `RESULTS` from `paper/_results.py`, a thin reader that loads tables from `data/<name>/` and computes nothing. Add a quantity by extending the component that produces the table.
- **Each figure is one of two kinds:** a static image committed by a component (embed it with `:::{figure} data/<name>/…`), or a figure redrawn in an executable page under `paper/` from a committed tidy table (label the cell, embed it with `:::{figure} #label`).
- **A component must commit every table or image the article reads.** The published build fetches components and never runs them. `invoke verify` warns about an article that reads a file a component computed without committing it.
- **A new page** goes under `paper/` and into the `toc` of `myst.yml`.
- Pages are executed one at a time with `OMP_NUM_THREADS=1`; a failing page fails the build. `paper/provenance.md` shows, in the built article, each pin next to the commit actually present.
- Comments in MyST pages are `%` lines, never `<!-- -->`.

## Handbook and review

- **The handbook decides, the paper reports.** Design choices, decisions and the log of runs live in the handbook (`handbook/`, its own repository). Do not record a decision here. When a component's pin moves, the handbook should have a run entry naming the commit: `invoke verify` warns otherwise.
- **The review repository is private.** Addresses, emails and reviewer quotes stay in it. A commit or issue in this hub cites a feedback row id (`R2-014`), never its text. When `review/` is cloned, `invoke verify` fails if any of its addresses or quotes appears in a tracked file. An address published on purpose (the corresponding author's) goes under `verify: privacy_allow:`.

## Verification

`invoke verify` checks that the hub is consistent: `components`, `article`, `handbook_link`, `privacy`, then the generic airoh checks (`task_list`, `dependencies`, `doc_paths`, `config_keys`, `tracked_size`, `lint`). README.md documents what each hub check fails on. It is not part of `run`. The `/verify` skill adds the judgment layer: numbers typed by hand, prose against the tables it cites, captions against the component's `data/<name>/output_data/CONTENT.md`, statements that contradict an accepted handbook decision.

Run `invoke verify` before committing, and keep README.md and this file current in the same commit as any change to tasks, layout or components.

## Skills

`.claude/skills/` holds `init-airoh-paper` (set up a study from this template) and `verify`. `init-airoh-paper` only orchestrates: each companion's placeholders are filled by that companion's own init skill (`init-airoh-handbook`, `init-airoh-paper-review`), never from here. Each exists as a directory (the source you edit) and a `.zip`. **Re-zip after editing a skill:** `cd .claude/skills && zip -qr <name>.zip <name> -x '*/.*'`.
