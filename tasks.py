from pathlib import Path

from invoke import task

COMPONENTS_HELP = ("Comma-separated component names, or 'all'. Without it, only the "
                   "article is touched.")


def registry(c):
    """The components declared in invoke.yaml, and the two companions."""
    from airoh.paper import load_companion, load_components
    return (load_components(c.config), load_companion(c.config, "handbook"),
            load_companion(c.config, "review"))


def runner(c):
    return c.config.get("component_runner", "uv run invoke")


# --------------------------------------------------------------------------- #
# Fetch
# --------------------------------------------------------------------------- #
@task(iterable=["source"], help={
    "components": "Also run `invoke fetch` inside these components. " + COMPONENTS_HELP,
    "source": "name=/path: symlink an existing clone instead of cloning "
              "(repeatable, e.g. --source demo=~/git/demo).",
})
def fetch(c, components=None, source=None):
    """
    Clone the handbook, the review repository and every component at its pin.

    A clone already present is left alone (second call: no-op). The handbook
    and the review repository are tolerated missing: a collaborator without
    access gets a warning, not a failure. With --components, each selected
    component then fetches its own inputs (`invoke fetch` inside it).
    """
    from airoh.paper import fetch_component, invoke_component, select_components

    sources = dict(item.split("=", 1) for item in (source or []))
    root = Path.cwd()
    all_components, handbook, review = registry(c)
    for companion in (handbook, review):
        if companion:
            fetch_component(root, companion, sources.get(companion.name), strict=False)
    for component in all_components:
        fetch_component(root, component, sources.get(component.name))
    for component in select_components(all_components, components):
        invoke_component(root, component, ["fetch"], runner(c))


# --------------------------------------------------------------------------- #
# Run
# --------------------------------------------------------------------------- #
@task
def run_paper(c):
    """
    Build the article to _build/html, executing its pages.

    Reads the tables the components committed under data/; computes nothing.
    """
    from airoh.paper import build_paper
    build_paper(c)


@task(help={
    "components": "First run `invoke run` inside these components. " + COMPONENTS_HELP,
    "force": "Clean first: the article's build, and --force passed to each component.",
})
def run(c, components=None, force=False):
    """
    Build the article; with --components, first run those analyses.

    Bare `invoke run` never runs an analysis: the article reads what the
    components committed. Name components (or 'all') to recompute them first,
    in the order invoke.yaml declares them.
    """
    from airoh.paper import clean_paper, run_components, select_components

    selected = select_components(registry(c)[0], components)
    run_components(Path.cwd(), selected, runner(c), force=force)
    if force:
        clean_paper()
    run_paper(c)


@task
def run_smoke(c):
    """
    Smoke test: fetch everything, run every component, build the article.

    Exercises the whole chain — clone at pin, the component's own fetch and
    run, page execution — and checks that the built site exists.
    """
    fetch(c, components="all")
    run(c, components="all")
    index = Path("_build/html/index.html")
    if not index.is_file():
        from invoke import Exit
        raise Exit(f"❌ {index} was not built", code=1)
    print("✅ Smoke test complete.")


# --------------------------------------------------------------------------- #
# Pins
# --------------------------------------------------------------------------- #
@task
def status(c):
    """
    Show, per repository, its pin, the commit checked out, and unsaved work.
    """
    from airoh.paper import component_status, format_status

    all_components, handbook, review = registry(c)
    for item in [handbook, review, *all_components]:
        if item:
            print(format_status(component_status(Path.cwd(), item)))


@task(help={"components": "Components to re-pin (or 'all'; 'handbook' is accepted too)."})
def bump(c, components):
    """
    Move each named pin to its clone's HEAD.

    Refuses a clone with uncommitted changes, or a HEAD no remote has: a pin
    must name a commit others (and the hub's CI) can fetch.
    """
    from airoh.paper import bump_component, select_components

    all_components, handbook, _ = registry(c)
    candidates = all_components + ([handbook] if handbook else [])
    for component in select_components(candidates, components):
        bump_component(Path.cwd(), "invoke.yaml", component)


# --------------------------------------------------------------------------- #
# Verify
# --------------------------------------------------------------------------- #
@task(help={
    "skip": "Comma-separated check names to skip.",
    "strict": "Treat warnings as failures.",
})
def verify(c, skip=None, strict=False):
    """
    Check the hub: pins, the article's data, the handbook log, privacy, docs.

    Not part of `run`. See CLAUDE.md, "Verification", for each check.
    """
    from airoh.paper_checks import HUB_CHECKS
    from airoh.verify import verify_with
    verify_with(c, HUB_CHECKS, skip=skip, strict=strict)


# --------------------------------------------------------------------------- #
# Clean
# --------------------------------------------------------------------------- #
@task
def clean_paper(c):
    """
    Remove the article's build (_build/).
    """
    from airoh.paper import clean_paper as airoh_clean_paper
    airoh_clean_paper()


@task(help={"components": "Also run `invoke clean` inside these components. "
                          + COMPONENTS_HELP})
def clean(c, components=None):
    """
    Remove the article's build; with --components, also clean those analyses.

    Never removes a clone: that is `clean-data`.
    """
    from airoh.paper import invoke_component, select_components

    clean_paper(c)
    for component in select_components(registry(c)[0], components):
        invoke_component(Path.cwd(), component, ["clean"], runner(c))


@task(help={"components": "Clones to remove (default: all, handbook and review included)."})
def clean_data(c, components="all"):
    """
    Remove clones under data/, handbook/ and review/.

    Refuses a clone holding uncommitted or unpushed work; a symlink is only
    unlinked. Not called by `clean` or `run --force`.
    """
    from airoh.paper import remove_clone, select_components

    all_components, handbook, review = registry(c)
    candidates = all_components + [item for item in (handbook, review) if item]
    for component in select_components(candidates, components):
        remove_clone(Path.cwd(), component)
