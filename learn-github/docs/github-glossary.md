# GitHub glossary — the words that actually matter

**Repository ("repo")** — a project folder with its full history, hosted on
GitHub. Everything else below happens inside one.

**Clone / Fork** — `clone` = download a repo to your machine. `fork` = make
your own copy of someone else's repo *on GitHub* (you can't push to their
repo; you push to your fork and send them a PR from it).

**origin / upstream** — remote nicknames. `origin` = where you cloned from
(usually yours). `upstream` = the original project (used in fork workflows).

**Working tree / staging area (index) / commit** — three layers: your files
as they are → `git add` puts selected changes in the staging area → `git
commit` snapshots the staging area into history permanently.

**HEAD** — a pointer to "where you are": the current branch, and through it,
the latest commit. Detached HEAD means you're on a commit, not a branch.

**Branch** — just a movable label pointing at a commit. Cheap, unlimited.
`main` is the conventional default branch.

**Pull request (PR)** — a proposal to merge one branch into another, plus
discussion, line comments, and CI results. Opening early (even as a draft)
beats opening perfect and late.

**Draft PR / Ready for review** — draft = visible but marked not-finished;
flip to ready when you want formal review.

**Review** — Approve / Request changes / Comment. Code review is about the
code, not the coder; assume good faith on both sides.

**CI / Workflow / Job / Step** — a workflow (a YAML file in
`.github/workflows/`) runs jobs (VMs) made of steps, triggered by events
(`push`, `pull_request`, `schedule`…). See this repo's `learn-ci.yml` for a
real, annotated example.

**Status checks** — CI results attached to a PR. Branch protection rules can
make specific checks required before merging is allowed.

**Merge conflict** — two branches changed the same lines. Git asks a human
(whoever is rebasing/merging) to pick the final text. Conflicts are normal,
not errors.

**Rebase / Merge / Squash** — three ways to combine histories; details in
`github-flow.md`.

**Tag / Release** — a tag names a commit (`v1.2.3`); a release wraps a tag
with notes and downloadable artifacts.

**Issue** — a tracked discussion: bug report, feature idea, question. Issues
become PRs become closed issues — link them by writing `Closes #123` in the
PR description.

**.gitignore** — patterns of files git must not track (build output, venvs,
secrets). It is committed, so it applies to everyone.

**SSH key / Personal access token** — credentials for pushing. A token that
ends up somewhere public is an emergency: revoke it immediately.
