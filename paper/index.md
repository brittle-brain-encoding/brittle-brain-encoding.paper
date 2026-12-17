---
kernelspec:
  name: python3
  display_name: 'Python 3'
---

+++ {"part": "abstract"}

*(The abstract, written by the author.)* This template is an article from code: every
number and figure below is read from a table committed by one of the study's
components, pinned at a commit in `invoke.yaml`.

+++

```{code-cell} python3
:tags: [remove-cell]
import sys
from pathlib import Path

root = next(p for p in (Path.cwd(), *Path.cwd().parents) if (p / "myst.yml").is_file())
sys.path.insert(0, str(root / "paper"))
from _results import RESULTS
```

## Introduction

A Jupyter Book 2 article. It computes nothing: each analysis lives in its own
repository, and the article reads what it committed.

## Results

The demo component simulated {eval}`RESULTS.n_values` values, with a mean of
{eval}`RESULTS.mean_value`. Both numbers are typed nowhere: they are read from
`data/demo/output_data/simulation_output.csv` when the article is built.

:::{figure} #fig-demo-cell
:label: fig-demo

The simulated values, redrawn from the demo component's table
(`data/demo/output_data/simulation_output.csv`). The page that draws it is
[](figure_demo.md).
:::

The commit of each component the article was built from is listed in
[](provenance.md).

