"""Thin reader of the tables the components committed. Computes nothing.

Every number and figure of the article comes from here, read from data/<name>/,
where `invoke fetch` put each component. Add a
quantity by extending the component that produces the table, never by
computing it in the article.
"""

from pathlib import Path

import pandas as pd
import yaml


def hub_root():
    """The hub's root, found from wherever the page is executed."""
    here = Path.cwd().resolve()
    for folder in (here, *here.parents):
        if (folder / "myst.yml").is_file() and (folder / "invoke.yaml").is_file():
            return folder
    raise FileNotFoundError("cannot find the hub root (myst.yml + invoke.yaml)")


ROOT = hub_root()
DATA = ROOT / "data"


def read_table(component, relative):
    """A committed table of a component, with a useful error when it is absent."""
    path = DATA / component / relative
    if not path.is_file():
        raise FileNotFoundError(
            f"{path.relative_to(ROOT)} is missing. Run `invoke fetch`; if the "
            f"component computes it rather than committing it, also "
            f"`invoke run --components {component}`.")
    return pd.read_csv(path)


class Results:
    """The quantities the article quotes, as attributes and small methods."""

    def __init__(self):
        self.simulation = read_table("demo", "output_data/simulation_output.csv")

    @property
    def n_values(self):
        return len(self.simulation)

    @property
    def mean_value(self):
        return f"{self.simulation['value'].mean():.3f}"


def components():
    """Pinned and checked-out commit of each component, as a DataFrame."""
    import subprocess

    registry = yaml.safe_load((ROOT / "invoke.yaml").read_text())["components"]
    rows = []
    for name, entry in registry.items():
        present = subprocess.run(["git", "rev-parse", "HEAD"], cwd=DATA / name,
                                 capture_output=True, text=True).stdout.strip()
        rows.append({"Component": name, "Repository": entry["url"],
                     "Pinned commit": str(entry["commit"])[:7],
                     "Commit present": present[:7] or "not installed",
                     "At pin": "yes" if present.startswith(str(entry["commit"])) else "NO"})
    return pd.DataFrame(rows)


RESULTS = Results()
