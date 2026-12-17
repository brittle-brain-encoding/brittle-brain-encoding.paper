---
kernelspec:
  name: python3
  display_name: 'Python 3'
---

# Figure: the simulated values

This page redraws a figure from a tidy table the demo component committed. Nothing is
computed here beyond the drawing itself.

```{code-cell} python3
:tags: [remove-input]
import sys
from pathlib import Path

root = next(p for p in (Path.cwd(), *Path.cwd().parents) if (p / "myst.yml").is_file())
sys.path.insert(0, str(root / "paper"))
from _results import RESULTS
import matplotlib.pyplot as plt
```

```{code-cell} python3
:label: fig-demo-cell
:tags: [remove-input]
table = RESULTS.simulation
fig, ax = plt.subplots(figsize=(5, 3), layout="constrained")
ax.bar(table["id"], table["value"], color="#4c72b0")
ax.set_xlabel("id")
ax.set_ylabel("value")
plt.show()
```
