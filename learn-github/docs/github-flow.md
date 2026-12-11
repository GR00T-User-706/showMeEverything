# The GitHub flow, step by step

The default workflow almost every open-source project uses:

```
main (protected, always working)
 └── feature branch (your copy where changes happen)
      └── commits (small, focused snapshots)
           └── pull request (a proposal: "merge my branch into main")
                └── review + CI checks
                     └── merge (main moves forward)
```

## 1. Clone (once per machine)

`git clone <url>` downloads the repo and remembers the URL as `origin`
(your copy on GitHub). `git remote -v` shows it.

## 2. Branch (once per change)

```bash
git switch -c fix/greeting-typo
```

Never commit directly to `main` in real projects — branches keep `main`
always working and let several changes evolve in parallel. Branch names are
freeform but conventions help: `feat/...`, `fix/...`, `docs/...`.

## 3. Edit, stage, commit (repeat, keep commits small)

```bash
git status                 # what changed?
git diff                   # what exactly changed, line by line?
git add <file>             # stage specific changes (not blindly `add .`)
git commit -m "fix: correct fallback name in greet()"
```

A commit is an immutable snapshot. Write the message for the future reader:
imperative mood ("add", "fix"), explain *why* in the body when it's not
obvious. This repo uses Conventional Commits (`feat:`, `fix:`, `docs:`…)
because tools can then auto-generate changelogs and version bumps.

## 4. Push and open a Pull Request

```bash
git push -u origin fix/greeting-typo
```

GitHub then offers a one-click "Open pull request". A PR is not just "the
code" — the description is where you explain motivation, screenshots, how to
test. Reviewers comment line-by-line; you push more commits to the same
branch and the PR updates automatically (that's why the branch stays open).

## 5. CI runs

Every push to the PR triggers workflows (see `.github/workflows/learn-ci.yml`
in this repo). A PR that fails CI will not be merged — that's the point.

## 6. Review → change → approve → merge

Address comments with new commits (never rewrite pushed history while a PR is
open unless asked). Once approved and green, merge. Three merge styles:

| Style | History effect | Use when |
|---|---|---|
| Merge commit | preserves branch shape | default, keeps all context |
| Squash | all PR commits become ONE | commits were noisy/intermediate |
| Rebase | linear history | teams wanting a clean line |

After merging: `git switch main && git pull`, delete the branch (GitHub
offers the button), and start the next change.

## Keeping a branch up to date

If `main` moved while you were working:

```bash
git fetch origin
git rebase origin/main        # replay your commits on top of the new main
git push --force-with-lease   # needed only because history was rewritten
```

`--force-with-lease`, never bare `--force`: it refuses to clobber work you
haven't seen.
