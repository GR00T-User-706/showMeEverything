# SMECLI Search Reference

## Synopsis

```bash
smecli [SEARCH_FLAGS...] [OPTIONS] [SEARCH_TERM ...]
```

## Pattern matching

Extended regular expressions are enabled by default. Use `|` for alternation:

```bash
smecli --home 'foo|bar'
smecli --path '^(foo|bar)'
```

Quote patterns so the shell passes them unchanged. `--glob` switches to case-insensitive
literal/fixed-string matching.

- `--include PATTERN`: every supplied include pattern must match (AND). Repeatable.
- `--exclude PATTERN`: results matching any supplied exclude pattern are removed (AND NOT). Repeatable.
- `--custom-path DIRECTORY`: search the explicitly supplied directory; DIRECTORY is required.

The primary search term and all include patterns are ANDed together. There is no
phrase syntax for `AND`, `AND NOT`, or `OR`. Use regex alternation for OR.

An empty search term means an unrestricted full dump for every selected search action.
This includes package-manager searches. Empty does not mean "use a default filter".

## Package-manager searches

Global operation flags:

- `--pkg`: repository search.
- `--installed`: installed packages.
- `--not-installed`: available packages not installed.
- `--files`: package file database / file ownership.

Manager selectors:

- `--apt`
- `--pacman`
- `--dnf`
- `--zypper`
- `--apk`

A manager selector by itself runs that manager's repository query. When combined
with a global package operation, it restricts that operation to the selected
manager(s). Without a selector, global package operations query all detected
supported managers.

Direct manager-specific operations:

- `--<manager>-installed`
- `--<manager>-not-installed`
- `--<manager>-files`

Replace `<manager>` with `apt`, `pacman`, `dnf`, `zypper`, or `apk`.
Each direct flag invokes only the named manager and operation.

`--pkg-full` runs repository, installed, not-installed, and file-database
searches. It can be combined with manager selectors, for example:

```bash
smecli --apt
smecli --apt-installed python
smecli --pacman-files 'libssl|libcrypto'
smecli --pkg-full --apt
smecli --home --include 'config|settings' --exclude 'backup|cache'
```
