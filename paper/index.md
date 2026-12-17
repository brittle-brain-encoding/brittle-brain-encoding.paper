---
kernelspec:
  name: python3
  display_name: 'Python 3'
---

+++ {"part": "abstract"}

*(The abstract, written by the author.)*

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

*(To be written by the author.)*

## Results

*(To be written by the author, from the tables the `encoding` component commits.)*

The commit of each component the article was built from is listed in
[](provenance.md).

