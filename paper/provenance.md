---
kernelspec:
  name: python3
  display_name: 'Python 3'
---

# Provenance

Each component of the study is its own repository, pinned at a commit in the hub's
`invoke.yaml`. This table is computed when the article is built: it compares each pin
with the commit actually present under `data/`. A "NO" means the article was built from
something other than what it claims.

```{code-cell} python3
:tags: [remove-input]
import sys
from pathlib import Path

root = next(p for p in (Path.cwd(), *Path.cwd().parents) if (p / "myst.yml").is_file())
sys.path.insert(0, str(root / "paper"))
from _results import components
components()
```
