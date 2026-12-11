# Learn GitHub Playground

A tiny, working Python project whose real purpose is to teach you how real
GitHub projects are structured. Every file here exists in almost every serious
Python repo — and each one is annotated so you can read it like a tour guide.

**Read the files top-to-bottom in this order:**

1. [`pyproject.toml`](pyproject.toml) — the modern, official "project definition" file
2. [`requirements.txt`](requirements.txt) — the older app-level dependency list, and why it still exists
3. [`src/learn_github/`](src/learn_github/) — the actual code (deliberately tiny)
4. [`tests/test_core.py`](tests/test_core.py) — automated tests with pytest
5. [`.github/workflows/ci.yml`](../.github/workflows/learn-ci.yml) — GitHub Actions: robots that test every change you push
6. [`docs/`](docs/) — deeper lessons:
   - [`docs/github-flow.md`](docs/github-flow.md) — branch → commit → pull request → review → merge
   - [`docs/github-glossary.md`](docs/github-glossary.md) — clone, fork, rebase, origin, upstream, HEAD…
   - [`docs/packaging.md`](docs/packaging.md) — `requirements.txt` vs `pyproject.toml` vs lock files, virtualenvs, publishing to PyPI
   - [`docs/documentation.md`](docs/documentation.md) — README vs docs folder vs docstrings, and the docs sites real projects use

## Try it locally

```bash
cd learn-github

# 1. Make an isolated environment (never install into your system Python)
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install THIS project in "editable" mode, dev tools included.
#    Editable = changes to src/ take effect immediately, no reinstall.
pip install -e ".[dev]"

# 3. Use it
learn-github greet "world"       # installed console command from [project.scripts]
python -m learn_github           # same thing via __main__.py

# 4. Verify it
pytest                           # run the test suite
ruff check .                     # lint (style + bug-ish checks)
ruff format --check .            # confirm formatting is clean
```

## Suggested exercises (in order)

1. **Branch & PR:** create a branch `feat/spanish-greeting`, add a Spanish
   greeting to `src/learn_github/core.py`, add a test, push, and open a pull
   request against `main`. Watch the CI workflow run on your PR.
2. **Break CI on purpose:** push a change that fails `ruff check` or a test and
   read the Actions log to see *how* GitHub reports the failure.
3. **Versioning:** bump `version` in `pyproject.toml`, and notice that the
   version lives in exactly one file, not scattered through the code.
4. **Docs:** edit a page in `docs/` in a PR and see that the docs path also
   triggers CI.

When you outgrow this playground, delete the folder — it is fully
self-contained and touches nothing else in this repository.
