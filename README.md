# brittle-brain-encoding.paper

The hub of the **brittle-brain-encoding** study, whose article is *Training neural networks from scratch in a videogame leads to brittle brain encoding*. Made from the [`airoh-paper`](https://github.com/airoh-pipeline/airoh-paper) template: one article, built as a [Jupyter Book 2](https://jupyterbook.org) site and published to GitHub Pages by GitHub Actions, and every repository it depends on pinned to a commit. Part of the airoh family of templates:

| Template | A project made from it | Visibility | Role |
|---|---|---|---|
| [`airoh-project`](https://github.com/airoh-pipeline/airoh-project) | `<study>.<analysis>` | project's choice | One analysis: heavy, hardened with containers and datalad |
| `airoh-paper` (this repository) | `<study>.paper` | public | The article: light, built by GitHub Actions from what the analyses committed |
| `airoh-handbook` | `<study>.handbook` | project's choice | Design, decisions, roadmap, log of runs |
| `airoh-paper-review` | `<study>.paper.review` | **always private** | Co-authors, emails, reviewer feedback |

The study's repositories, all in the [`brittle-brain-encoding`](https://github.com/brittle-brain-encoding) organization:

| Repository | Visibility | Role |
|---|---|---|
| `brittle-brain-encoding.paper` (this one) | public | The article and the pins |
| `brittle-brain-encoding.handbook` | private | Design, decisions, roadmap, log of runs |
| `brittle-brain-encoding.paper.review` | private | Co-authors, emails, reviewer feedback |
| `brittle-brain-encoding.encoding` | public | The analysis, pinned as the `encoding` component |

## Quick start

Requirements: [uv](https://docs.astral.sh/uv/), and Node.js 22 or later (`.nvmrc` pins 24: run `nvm use` first).

```bash
uv sync
uv run invoke fetch    # clone the handbook, the review repository and each component at its pin
uv run invoke run      # build the article in _build/html (no analysis runs)
uv run invoke verify   # check pins, the article's data, handbook log, privacy, docs
uv run jupyter book start   # live preview at http://localhost:3000
```

## Tasks

| Task | Bare | With `--components a,b` or `all` |
|---|---|---|
| `invoke fetch` | Clone the handbook, the review repository and every component at its pin. A clone already present is left alone. A repository you cannot access is skipped with a warning. `--source name=/path` symlinks an existing clone instead. | Also run `invoke fetch` inside each selected component. |
| `invoke run` | Build the article (`run-paper`). | First run `invoke run` in each selected component, in declared order. `--force` is passed down, and the article's build is cleaned first. |
| `invoke clean` | Remove the article's build (`clean-paper`). | Also run `invoke clean` inside each selected component. |
| `invoke clean-data` | Remove the clones. Refuses a clone holding uncommitted or unpushed work; a symlink is only unlinked. | Only the named clones. |
| `invoke run-paper` | Build the article, executing its pages. | — |
| `invoke clean-paper` | Remove `_build/`. | — |
| `invoke status` | Per repository: its pin, the commit checked out, unsaved work, whether HEAD is pushed. | — |
| `invoke bump` | — | Move each named pin to its clone's HEAD (pushed and clean only). `handbook` is accepted as a name. |
| `invoke run-smoke` | Fetch everything, run every component, build the article. | — |
| `invoke verify` | Check the hub against its own rules (see below). | — |

## How the pieces fit

```
myst.yml                       the site: metadata, numbering, table of contents
paper/index.md                 the title page: title, authors, affiliations
paper/                         one page per section; paper/_results.py reads committed tables
references.mjs  site.css       one References page for the whole article
paper/references.bib           bibliography
invoke.yaml                    the registry: each component's url and pinned commit
.github/workflows/deploy.yml   fetch at the pins, build, publish to GitHub Pages
data/<name>/  handbook/  review/   clones made by `invoke fetch`, gitignored
```

- **The article computes nothing.** Every number is an `{eval}` expression and every figure is drawn from a table that a component committed. `paper/_results.py` is the only reader.
- **Components are pinned in `invoke.yaml`**, not as git submodules. `invoke bump --components encoding` moves a pin once the component's work is pushed.
- **The heavy work, and its hardening, live in the components.** Containers and datalad make an analysis reproducible; the hub only clones each one at its pin and reads what it committed. The hub can be hardened the same way, with a container for its build.
- **A component must commit the tables the article reads.** The published build fetches components and never runs them. `invoke verify` warns about an article that reads a file a component computed but did not commit.

## Verification

`invoke verify` runs the generic airoh checks (task list, doc paths, config keys, tracked sizes, lint) and four of its own:

| Check | Fails when |
|---|---|
| `components` | a component has no pin, is checked out at another commit, or (with tasks) lacks `fetch`, `run` or `clean`. Not fetched, or uncommitted changes: a warning. |
| `article` | `myst.yml` or the article's pages (`paper/`) are missing, or the article quotes a `data/…` path missing from a fetched component. A path that exists but is not committed in its component: a warning. |
| `handbook_link` | there is no `handbook:` entry, or a run entry of the handbook names a commit found in no repository here. |
| `privacy` | an address or a reviewer quote from `review/` appears in a tracked file (runs only where `review/` is cloned). |

## Licence

Code: MIT (see `LICENSE`). Article text: CC-BY-4.0, as declared in `myst.yml`.
