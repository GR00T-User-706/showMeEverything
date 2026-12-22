# Changelog

## [3.8.0]

### Features

- allow new CLI search and package flags (4950001f)
- allow new CLI search and package flags (a54270f3)
- allow new CLI search and package flags (ba9adbc9)
- allow new CLI search and package flags (c7275bfc)
- replace phrase combinators with include/exclude filters (f7c870b1)
- add explicit package operations and pattern filters (40af9738)
- add include/exclude filters and package manager operations (26071beb)

### Fixes

- preserve glob behavior for package file queries (c8e6de23)
- preserve primary matching while applying shared filters (afef5ef8)
- apply include and exclude filters in glob mode (86f41e91)
- apply include and exclude filters in glob mode (1fc46b73)
- apply include and exclude filters in glob mode (29ad4a5e)
- keep direct manager operations out of broad scan modes (d5367db0)
- keep direct manager operations out of broad scan modes (63471e81)
- map include and exclude filter aliases (11b6d90e)
- map include and exclude filter aliases (b6dd813f)
- enumerate pacman file database for full dumps (83f08640)
- enumerate pacman file database for full dumps (509a87f9)
- honor filters across package manager selections (8edc77e2)
- apply regex filters to package file inventories (ee0f6e8a)

### Documentation

- clarify non-regex glob matching semantics (6d4f751e)
- clarify non-regex glob matching semantics (4e788ec3)
- clarify non-regex glob matching semantics (42241b2b)
- clarify non-regex glob matching semantics (b3857f9c)
- clarify non-regex glob matching semantics (6f4cc462)
- clarify non-regex glob matching semantics (b2763c14)
- clarify non-regex glob matching semantics (7812cd38)
- preserve CLI search contract in guide generator (43011955)
- remove legacy pattern syntax from man/smecli.1 (0682dbdb)
- remove legacy pattern syntax from src/help.zsh (9f5f5c5a)
- align technical_documentation_for_showMeEverything/showMeEverything.texi with current search semantics (db71b4b5)
- align showmeeverything_gui/assets/smecli_manpage.md with current search semantics (d0265a98)
- record authoritative CLI search contract (ebc0218d)
- record authoritative CLI search contract (2082277e)
- update CHANGELOG.md for search filter contract (49930b5e)
- update README.md for search filter contract (db6269e1)
- update man/smecli.1 for search filter contract (a8c7ae59)
- update src/help.zsh for search filter contract (1864fca0)
- update cli/help/help.py for search filter contract (050363d8)
- clarify filesystem exclusions and Python type behavior (6b9631bd)
- clarify broad-scan flag combinations (19f006ce)
- correct README search and argument examples (63c741c6)
- clarify Zsh help matching and pipe output (7819f8d2)
- correct Zsh manual and help details (7b2fa48a)
- align smecli manual and help with current behavior (8937bfbe)

### Maintenance

- cover search filter and package manager contract (73a5ad79)


## [Unreleased]

### Features

- replace phrase-based AND / AND NOT / OR parsing with explicit repeatable --include and --exclude regex filters
- add direct manager-specific installed, not-installed, and file-database search flags for APT, Pacman, DNF, Zypper, and APK
- add --pkg-full to run all four package search operations
- make a package-manager selector alone perform that manager's repository search

### Behavior

- define an empty search term as an unrestricted full dump for every selected search action
- use extended regular expression alternation (|) for OR

### Documentation

- document the search-filter and package-manager operation contract for users and AI agents

## [3.7.1]

### Fixes

- added 5he missing entry to the termux build file. (0022963f)


## [3.7.0]

### Features

- map custom path flag in QML GUI (38c8d3dc)
- allow custom path search in QML backend (d114c51b)
- allow custom path search in Tk GUI (243f0c8b)
- add custom path option and route diagnostics through footer (6b26835b)
- add explicit custom filesystem path search (2340206e)

### Fixes

- build Termux and Arch packages independently (1d0aa76e)

### Documentation

- document custom path search option (25825b01)

### Maintenance

- generated new packages (8177f0c0)


## [3.6.2]

### Fixes

- handle Ctrl-C cleanly and warn on unknown dash-options (d3d0d14c)
- add backend subprocess timeout and stdin=DEVNULL to prevent hangs (7ffcc5e5)

### Maintenance

- built v3.6.1 package and usyncronized verwion files (ae8ee3c1)


## [3.6.1]

### Performance

- made the help pipe output into less for ease of use and access (0f53adfa)


## [3.6.0]

### Features

- complete flag groups in Tkinter GUI (14531e9e)
- pair Tkinter GUI with smecli2, overridable via SME_GUI_CLI (c0d4fb62)
- flag aliases for new flags in QML UI (1f10d745)
- bare-word aliases for new flags in QML backend (4283a45c)
- make QML GUI CLI backend configurable via SME_GUI_CLI (c95de5b3)
- honor --type in smecli2 PATH search (ff001a06)
- honor --type in smecli2 system-dirs search (3105fedb)
- typed dotfile-aware home walk in smecli2 (fa9b250e)
- honor --type in smecli2 sbin search (e189bca0)
- honor --type in smecli2 bin search (963bf3f7)
- honor --type in smecli2 lib search (1a01191e)
- honor --type in smecli2 boot search (ef670cf6)
- honor --type in smecli2 opt search (af4fe1a4)
- honor --type in smecli2 var search (be26cfeb)
- honor --type in smecli2 sys search (b9a864ed)
- honor --type in smecli2 etc search (3c8c5fb6)
- honor --type in smecli2 usr search (7f05135b)
- typed filesystem walk helper for smecli2 (a81ab2ea)
- validate --type in smecli2 (584158f8)
- parse --type value in smecli2 arguments (56ae5d3e)
- AND/AND NOT/OR combinators in smecli2 matcher (5570e2dc)
- default SME_TYPES to f in smecli2 config (f2583086)
- apply SME_TYPES to zsh filesystem searches (d005079a)
- apply SME_TYPES to zsh PATH search (eab68ec2)
- add --type parsing and validation to zsh CLI (552b498c)
- route remaining zsh package searches through sme_filter (13f2e8bc)
- route zsh shell searches through sme_filter (4974bacf)
- add sme_clause/sme_filter AND/AND NOT/OR stage to zsh CLI (28192f66)
- default SME_TYPES to f in zsh config (0ec831e7)

### Fixes

- enforce flag allowlist in Tkinter GUI (3bd41354)
- Qt6-compatible dialogs in QML UI (1423a9cb)
- stream CLI stderr into QML output view (b2d6e45c)
- enforce flag allowlist in QML backend (366cf8e0)
- declare stderr read handler in QML backend (ab8b7b18)
- true pipe mode in smecli2 (warnings to stderr, pager off) (392cdf0a)
- propagate exit status from smecli2 main() (a902d4e3)
- true pipe mode in zsh CLI (stdout results only, pager off) (54a59aec)
- guard termux prefix search and fix find -type (df353594)
- honor regex mode in zsh single-dir searches (305d1935)
- keep comm inputs plain in zsh not-installed package searches (113c84b1)

### Documentation

- add guided GitHub & Python packaging playground (#6) (5d9e2a90)
- document pipe-mode stdout guarantee in smecli2 help (9c3d5f54)
- document --type and pattern combinators in smecli2 help (d5e3f79c)
- document pipe-mode stdout guarantee in zsh help (454f56d2)
- document --type and pattern combinators in zsh help (d8622d48)


## [3.5.1]

### Fixes

- drop stray trailing quote in sme_filter token split (6051ffb8)

### Documentation

- add smecli(1) man page and ship it in termux/arch packages (30c850a1)

### Maintenance

- version bump (3963c07d)


## [3.5.0]

### Features

- complete flag groups in Tkinter GUI (58fb2ff9)
- pair Tkinter GUI with smecli2, overridable via SME_GUI_CLI (8ed92806)
- flag aliases for new flags in QML UI (ca880c7b)
- bare-word aliases for new flags in QML backend (06c96c75)
- make QML GUI CLI backend configurable via SME_GUI_CLI (f4b02021)
- honor --type in smecli2 PATH search (fff172d2)
- honor --type in smecli2 system-dirs search (ab629ace)
- typed dotfile-aware home walk in smecli2 (9fa2f4f9)
- honor --type in smecli2 sbin search (2daf2715)
- honor --type in smecli2 bin search (a6a5be1b)
- honor --type in smecli2 lib search (5b19c6ea)
- honor --type in smecli2 boot search (267ff640)
- honor --type in smecli2 opt search (626b482d)
- honor --type in smecli2 var search (a96d33e2)
- honor --type in smecli2 sys search (93603d0b)
- honor --type in smecli2 etc search (0a8f6a30)
- honor --type in smecli2 usr search (caab3bd6)
- typed filesystem walk helper for smecli2 (3c97623a)
- validate --type in smecli2 (89b6be24)
- parse --type value in smecli2 arguments (5d57955d)
- AND/AND NOT/OR combinators in smecli2 matcher (a030122c)
- default SME_TYPES to f in smecli2 config (1c8e24e1)
- apply SME_TYPES to zsh filesystem searches (32e791b6)
- apply SME_TYPES to zsh PATH search (7be82505)
- add --type parsing and validation to zsh CLI (27765c96)
- route remaining zsh package searches through sme_filter (75ddd6a7)
- route zsh shell searches through sme_filter (e69338fb)
- add sme_clause/sme_filter AND/AND NOT/OR stage to zsh CLI (998c2884)
- default SME_TYPES to f in zsh config (1eff4905)

### Fixes

- enforce flag allowlist in Tkinter GUI (8f555a8c)
- Qt6-compatible dialogs in QML UI (aaa1527a)
- stream CLI stderr into QML output view (4182ec96)
- enforce flag allowlist in QML backend (0a1c7004)
- declare stderr read handler in QML backend (93c95b59)
- true pipe mode in smecli2 (warnings to stderr, pager off) (f65fb515)
- propagate exit status from smecli2 main() (589c67ef)
- true pipe mode in zsh CLI (stdout results only, pager off) (4fdd6973)
- guard termux prefix search and fix find -type (aa1232f4)
- honor regex mode in zsh single-dir searches (99c857e0)
- keep comm inputs plain in zsh not-installed package searches (1d3bff62)

### Documentation

- document pipe-mode stdout guarantee in smecli2 help (fbc15f63)
- document --type and pattern combinators in smecli2 help (c3c2de1a)
- document pipe-mode stdout guarantee in zsh help (763a0513)
- document --type and pattern combinators in zsh help (1a54f54d)
- enforce atomic fine-grained commit discipline (ccab4a8e)

## SEMVER-FORGE OWNERSHIP INIT
- THIS MARKES THE MOMENT SEMVER-FORGE TOOK OWNERSHIP OF GENERATING THIS FILE AND ITS CONTENTS
All notable changes to **showMeEverything** are documented here.

The repository-root VERSION file is the single source of truth for package versions.
Release manifests and package metadata must stay synchronized with it.


### Added
- Added optional package-manager selection flags (`--apt`, `--pacman`, `--dnf`, `--zypper`, and `--apk`) so package searches can target one backend when their output is being consumed by a specific package manager.

### Fixed
- Fixed Zsh package-manager diagnostic logging to use the captured exit-status variable instead of the read-only `status` parameter.

### Documentation
- Corrected the smecli(1) reference against the current Zsh implementation.
- Added the man-page version as a SemVer Forge text-pattern synchronization target.
- Clarified the separate smecli and smecli2 help surfaces and their matching behavior.
- Corrected command-substitution guidance for package names versus filesystem results.
- Corrected README usage guidance and shell-specific path-array examples.
- Documented the HOME .cache exclusion and the current Python --type D limitation.
- Added project-specific standards documenting the original CLI as the core product, current limited installer scope, optional GUI boundaries, and gradual productization.

## [3.3.0] - 2026-11-02

### Added
- Multi-package-manager detection and search across every detected supported backend: Pacman, APT/dpkg, DNF, Zypper/RPM, and APK.
- Persistent package-manager diagnostics containing manager, operation, search term, command, exit status, and captured stderr.
- SME_ERROR_LOG override and XDG state-directory default for the diagnostic log.
- Normal-mode diagnostic log-path notification while keeping --pipe stdout and stderr free of backend diagnostics.

### Changed
- Replaced first-match package-manager selection with multi-manager dispatch in the Zsh and Python CLI implementations.
- Implemented the previously empty Python DNF, Zypper, and APK search adapters.
- Synchronized Termux and Arch package metadata with VERSION 3.3.0.

## [3.2.0]

### Features
- finalized the multisearch engine (f7e2851c)

### Documentation
- add changelog starting at version 3.1.0 (ab44f571)
- added the semver-forge init generated VERSION and .semver-forge.toml (9aa2482e)
- strengthen agent operating rules (d062269b)

### Maintenance
- housekeepih deleted old package version 3.0.3 (115aade5)

## [3.1.0] - 2026-10-24

### Added
- Independent multi-term searches across the CLI and GUI interfaces.
- Termux package build and update support.
- Termux launcher support for the Python CLI implementation.
- SemVer Forge initialization metadata, including the root VERSION file and .semver-forge.toml.

### Changed
- Updated Termux update-script executable permissions.
- Established the root VERSION file as the canonical package-version source.

### Notes
- This entry records the project state at the changelog's starting point. It is not intended to imply that every listed change was introduced on this date.
- Future entries should document changes introduced by their corresponding release or development increment.
