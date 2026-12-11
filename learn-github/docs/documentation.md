# Documentation: what goes where

Real projects have four distinct layers of documentation. Mixing them up is
the most common beginner mistake; knowing the layers is 90% of the skill.

| Layer | Lives in | Audience | Question it answers |
|---|---|---|---|
| **README** | repo root | first-time visitors | What is this? Does it solve my problem? How do I install/run it in 30 seconds? |
| **Docstrings** | inside the code | developers *using* your functions | What does `greet()` do? What are its arguments? |
| **docs/ pages** | `docs/` folder | regular users & contributors | How do I configure X? What's the workflow for Y? |
| **CONTRIBUTING / code of conduct** | repo root | people changing the code | How do I set up, test, and submit a PR here? |

## The README, concretely

Keep it short and front-load the good part:

1. One-sentence description + a tiny code/CLI example
2. Install instructions (copy-pasteable, tested)
3. Minimal usage example
4. Links: full docs, issue tracker, license

If your README needs a table of contents, the docs/ folder is waiting.

## Docstrings

Docstrings document *the API*. This repo's `core.py` uses the Google style:

```python
def greet(name: str) -> str:
    """Return a friendly greeting.

    Args:
        name: Who to greet.

    Returns:
        The greeting string.
    """
```

Other common styles: NumPy, reST/Sphinx. Pick one per project; consistency
beats style. Pair docstrings with type hints and you get editor
autocompletion for free. Doctest examples (the `>>>` lines in `core.py`'s
`slugify`) can even be run as tests with `pytest --doctest-modules`.

## A docs site (MkDocs)

The `docs/` folder here is plain Markdown. When it grows, one command turns
it into a hosted, searchable site:

```bash
pip install mkdocs mkdocs-material
mkdocs serve      # local preview at http://localhost:8000
mkdocs gh-deploy  # publishes to <user>.github.io/<repo> via GitHub Pages
```

`mkdocs gh-deploy` is a perfect example of GitHub doing the hosting for you:
it builds the site and pushes it to the special `gh-pages` branch.

Also worth knowing by name (you'll meet them in real projects):
**Read the Docs** (hosts docs builds for free, triggered on every push),
**Sphinx** (Python's classic generator, powerful, steeper curve),
**Docusaurus** (JS-based, common for big projects).

## CHANGELOG and versioning

Two conventions dominate:

- **Keep a Changelog** — a hand-written `CHANGELOG.md` grouped by
  Added/Changed/Fixed/Removed per release. (This repo has one.)
- **Semantic versioning** — `MAJOR.MINOR.PATCH`: breaking / feature / fix.
  Tools like `commitizen` — or this repo's own SemVer Forge — derive versions
  from conventional commit messages automatically.

## Docs in CI

Documentation rots fastest, so real projects build docs in CI: if a page or a
docstring breaks the build, the PR goes red before it can merge. Once this
playground grows a `mkdocs.yml`, the workflow in `.github/workflows/` is the
natural place to add that job.
