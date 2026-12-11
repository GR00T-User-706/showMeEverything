# Python packaging: requirements.txt vs pyproject.toml (and friends)

## The two files, and when each matters

| File | Audience | Typical content |
|---|---|---|
| `pyproject.toml` | pip, PyPI, other *humans installing your package* | name, version, dependencies, tool config |
| `requirements.txt` | a *specific deployment*: your CI, Dockerfile, server | exact pins that are known to work together |

Rule of thumb: **libraries** publish `pyproject.toml` (with loose bounds like
`requests>=2.28`) because they must coexist with whatever the user already
has. **Applications** also keep a `requirements.txt` with exact pins
(`requests==2.32.3`) because the operator wants today's install to equal
last month's install.

This repo's copy of each file has a fully commented example — read them.

## The dependency specifiers you'll actually use

```
requests            any version (avoid in pins; fine as a library floor)
requests>=2.31      at least 2.31
requests>=2.31,<3   at least 2.31, below 3 (guards against breaking majors)
requests~=2.31.0    >=2.31.0, <2.32  ("compatible release", patch-level)
requests==2.32.3    exactly this
```

## Virtual environments — why and how

Never install project dependencies into your system Python. A venv is a
private, deletable copy:

```bash
python3 -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -e ".[dev]"       # -e editable + the [dev] extra from pyproject
deactivate                    # leave the venv
```

`.venv/` is always gitignored — it's regenerable, machine-specific, and huge.

## Editable installs (`pip install -e .`)

Normal install copies the code into site-packages; edits do nothing. Editable
install leaves a *link* to your `src/` folder, so `pip install -e .` + edit +
rerun tests is the standard development loop.

## Lock files (the next step up)

`requirements.txt` pins your *direct* dependencies, but those dependencies
have their own dependencies (transitive). Lock files freeze the entire tree:

- `pip freeze > requirements-lock.txt` — quick, everything installed
- `uv lock` / `uv sync` — the modern fast tool (`uv`), one lockfile
- `pip-tools` (`pip-compile`) — the classic

Applications in teams converge on: `pyproject.toml` for declarations + a
lock file for reproducibility + CI installing from the lock file.

## Building and publishing to PyPI (how packages get to `pip install`)

```bash
pip install build twine
python -m build            # makes dist/*.whl and dist/*.tar.gz
twine upload dist/*        # pushes to pypi.org (needs an account + API token)
```

- **wheel (`.whl`)** — pre-built, fast install, the thing users want.
- **sdist (`.tar.gz`)** — source distribution, built from it as fallback.

Test first on **TestPyPI** (`twine upload --repository testpypi dist/*`) and
use GitHub Actions' trusted publishing when you get there — no long-lived
tokens involved.

## `src/` layout (used in this playground)

```
learn-github/
├── pyproject.toml
├── src/
│   └── learn_github/     ← importable package lives HERE
└── tests/
```

Because the package is inside `src/`, your tests cannot accidentally import
the repo-root copy instead of the installed one — a classic flat-layout bug
("works on my machine, broken for users").
