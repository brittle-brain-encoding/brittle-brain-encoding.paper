---
name: verify
description: Check that this paper hub's article and docs still say what its components and code actually support. Runs the mechanical `invoke verify` checks (pins, the article's data, handbook log, privacy, docs), then reads the article and the docs for claims no check can evaluate — numbers typed by hand, prose against the tables it cites, captions against what a figure is, statements that contradict a handbook decision. Use before committing, before a submission, or after a pin moves.
---

# Verify (paper hub)

## Overview

An article drifts from its evidence quietly. A number is typed in once "for now" and
never replaced by an `{eval}`; a pin moves and a sentence still describes the old result;
a caption describes the figure that was there two versions ago; the article states as
settled something the handbook records as open. Nothing fails, the site builds, and a
reviewer is misled.

Two layers:

1. **`invoke verify`** — mechanical checks. Fast, and it cannot forget.
2. **The judgment pass** — reading the article and the docs against the tables, figures,
   code and handbook they rest on.

Report findings. **Do not fix anything unless the user asks.** A drifted claim has two
valid repairs — change the text, or change the analysis — and only the author knows which.

---

## Step 1 — Mechanical checks

```bash
uv run invoke status
uv run invoke verify
```

Report each `FAIL` and `WARN` without re-verifying it by hand. Expected in a fresh clone:
components not fetched (run `uv run invoke fetch`), and `privacy` skipped when `review/`
is not cloned. Say which of these apply.

If a component is not fetched, fetch it before Step 2 (`uv run invoke fetch`): the judgment
pass reads its tables.

---

## Step 2 — The judgment pass

Read in full: every page in the `toc` of `myst.yml`, `paper/_results.py`, README.md,
CLAUDE.md, `tasks.py`, the comments of `invoke.yaml` and `myst.yml`. For each component,
read its `output_data/CONTENT.md` (under `data/<name>/`). Read the handbook's
`decisions/index.md`, the records it marks Accepted or Proposed, and `open-questions.md`.

Check, in this order:

### Numbers typed by hand

Every number in the article that is a **result** (a count, a mean, a p-value, an
accuracy, a percentage, a duration of data) must be an `{eval}` on `RESULTS` or come from
a figure or table drawn by a page. Flag each literal result number with `file:line`, and
say which table it should come from if you can find it. Numbers that are not results
(a year, a section number, a parameter the method sets by design and the handbook records)
are fine; say why you left them.

### Prose against the tables it cites

For each sentence that describes a result — "higher", "most", "all subjects", "no
difference" — open the table behind it (through `_results.py`) and check the claim holds
on the data at the current pins. Absolutes ("all", "never", "every") first.

### Captions against figures

For each figure, compare its caption with what the component's `output_data/CONTENT.md`
says that file is (for a static image) or with what the drawing code in the page plots
(for a redrawn figure): axes, units, the subset shown, the number of panels.

### The article against the handbook

Flag any statement in the article that contradicts an Accepted decision record, or that
presents as settled something still in `open-questions.md` or in a Proposed record. The
handbook decides; the article reports.

### The docs against the code

README.md and CLAUDE.md claims about tasks (what `fetch`, `run`, `clean`, `bump` do, what is
skipped, what refuses) against `tasks.py` and `airoh.paper`. Claims in `paper/_results.py`'s
docstring ("computes nothing") against its code: a groupby or a model fit there is
computation that belongs in a component.

### For each finding, report

- The claim, quoted, with `file:line`.
- The evidence that contradicts it (table, file, code, record), with its path.
- Which one you believe is wrong, and why.

---

## Step 3 — Report

Lead with the counts: mechanical failures, hand-typed numbers, drifted claims, and any
contradiction with the handbook. List mechanical and judgment findings separately. Keep
each finding to a couple of lines.

If nothing has drifted, say so in one sentence. Then stop and let the author decide.
