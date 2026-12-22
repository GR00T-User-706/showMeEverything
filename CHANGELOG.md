# Changelog

## [3.8.2]

### Maintenance

- new package version built minor bug fixed, package searches failing with search filter or PATTERN (b4c09602)


## [3.8.1]

### Fixes

- this commit message is actually for the most recent commit that fixed a variable name collision with a zsh readonly variable, and fixing the incorrect previous commit message , its also fixing a silent issue that was unknown till now regarding the use of svf(semver-forge) and its changelog functiom (ca322f45)

### Maintenance

- Termux success, Arch CLI failed, Arch GUI skipped (8eb2fdfc)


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

### Features

- search all detected package managers and log backend errors (1bd3a68a)
- added a termux prefix directory search function (67e9311b)

### Fixes

- corrected missing data source in the package manifest preventing smecli2 from running (422c1c00)
- corrected a readonly error (2876c2cb)
- corrected a problem preventing ALL from functionihg (df92df37)
- complete package backend diagnostics and dispatch (bb3e8e88)
- correctd the help.zsh to include thr new termux functions (2ff40bab)
- fixed the merge conflict (e0cfea77)
- updated the uninstall.sh to correctly cleanup files installed via the repositories install script (567e90df)
- select Qt 5 qmake explicitly for GUI build (60b996ea)
- align PKGBUILD version and Arch license metadata (ef429b57)
- complete Manjaro PKGBUILD for CLI and desktop GUIs (4841a9b3)
- fixed the semver configuration file correctib a few typos (8cc57190)

### Documentation

- explain version specifiers, how to find dependency versions, and scripts entry-point anatomy (6c142337)
- reference project-specific standards in agent rules (76620334)
- link project standards from README (eedea51f)
- record project standards documentation (1d01fb06)
- add project-specific documentation standards (df3586e0)
- add cross-platform packaging and user documentation rules (d195a13a)
- updated .gitignore (368bd7a2)
- updated .gitignore (e9ac3b45)
- corrected the semver config docs (3a6c017f)
- updated to termux buiod file (4a99cca8)
- updsted project semver-forge config (0ee3ab44)

### Maintenance

- house keeping, removed unneeded text file. (4b2fc10d)
- new package version 3.7.1 (4797a6bd)
- after the manifest fix bumped the versio to make the new package (4e3005bc)
- update log file (04b83aac)
- updating the built package to 3.4.3, smecli2 function8ng as expected. (84f66490)
- initialize SemVer Forge project configuration (4cd36049)
- corrected the termux .deb build file metadata dependency list, re-built the 3.2.1-.deb package (9095de8e)
- initialize SemVer Forge project configuration (7b6914fb)
- 3.2.0 (036308d5)

### Other Changes

- Merge pull request #11 from GR00T-User-706/feature/search-filters-package-manager-actions (5dceda28)
- Merge branch 'main' into feature/search-filters-package-manager-actions (cd531899)
- Merge pull request #10 from GR00T-User-706/docs/manpage-semver-help-alignment (0dcd0701)
- chore:svf config maintenance (1a9ccf96)
- Remove arbitrary file-count cap from environment discovery (8a8460f7)
- Update Python pager documentation (2f9eeb1f)
- Validate custom search directories before running Python searches (565180b7)
- Validate custom search directories before running Zsh searches (fc89b748)
- Stream Python results directly into less (61820799)
- Match environment discovery case-insensitively and trim startup lines safely (d7344c32)
- Deduplicate repeated Zsh actions and package-manager selectors (fa1147cb)
- Clarify custom path argument in Python short help (c17f257a)
- Fix package selector help line formatting (aa9e5eee)
- Prevent broad mode flags from becoming nonexistent Python actions (77430b43)
- Document Zsh environment search aliases (3fb51037)
- Complete Python help for parity search options (20069c9e)
- Reject custom-path and non-group actions with broad Python searches (5955c17f)
- Align explicit actions combined with Python broad-search modes (8defd69c)
- Fix formatting of Python help additions (d3a88b79)
- Document Zsh environment search and combined package selectors (d49c1864)
- Document Python search parity options (060a43df)
- Avoid reporting environment-search implementation locals (489be496)
- Align Python broad-search action groups with Zsh (bb3b0984)
- Align environment discovery sources between Zsh and Python (cd695662)
- Include startup-file shell variables in Python environment search (1a613864)
- Add environment search flag and permit it in broad groups (aa63185d)
- Align Zsh broad searches and validate multi-manager selectors (8d5047e2)
- Repair package manager global array declaration (6f36a3f2)
- Align Zsh broad searches and validate multi-manager selectors (34ce2be8)
- Fix package manager filter declaration formatting (d6a0d791)
- Support multiple selected package managers in Zsh (4fde34cd)
- Wire environment search and multiple package-manager selectors into Zsh CLI (6dea0837)
- Add Zsh environment discovery search (06e7f2e4)
- Stream Python search output and wire new search options (0b4079eb)
- Correct directory type handling in prefix search (c4fa6042)
- Use explicit multi-manager selection in Python package detection (8b5ffeea)
- Register Python custom-path and Termux-prefix searches (3ed73120)
- Add Termux prefix search to Python CLI (d5f3e891)
- Add custom directory search to Python CLI (59e490a4)
- Apply package-manager selectors in Python backend (9ba60b00)
- Add Python search configuration for path and package manager filters (fb8e3528)
- Add missing SME search flags and multi-manager parsing (77bed611)
- Merge branch 'main' of github.com:GR00T-User-706/showMeEverything (1ba61a9b)
- Merge pull request #8 from GR00T-User-706/vibe/fix-cli-ctrl-c-and-hangs-69b0fc (75428413)
- build(showmeeverything-cli_3.6.0_all.deb):made the latest package version available (16e2b7b6)
- build(v3.6.0):built package and updated files to neeest version (b2dbd266)
- Merge pull request #7 from GR00T-User-706/vibe/sme-audit-fixes-7d7358 (7bec6001)
- Merge branch 'main' into vibe/sme-audit-fixes-7d7358 (a930287f)
- build(3.5.1):new festures added (a29427c4)
- chore:version bump (8eff9ff1)
- Mass repo commit for all local repos (03bbcbb0)
- Mass repo commit for all local repos (e12e21ad)
- updated the svf config to include all version sync locations (ea17b2df)
- unknown type: added output behavior reference files for agent reviews (04e1e002)
- chore:version maintenance, and repo housekeeping (6c3fba63)
- Document package manager selection and status fix (2839c3ad)
- Document optional package manager selection (6b94f4ca)
- Use explicit manager filtering safely (95f1e96a)
- Support optional package manager filtering (90060c45)
- Add optional package manager selection flags (8e36decf)
- Fix Zsh package-manager error status logging (fe1d41e1)
- chore:version config edits (bd715c01)
- Mass repo commit for all local repos (c957f7b3)
- Merge branch 'feature/android-system-search' (f01f495e)
- Preserve Android test implementation (631224ae)
- Format system directory list correctly (de9c6b18)
- Document system directory list with proper line breaks (1285805c)
- Document system directory list with proper line breaks (7831a7f6)
- Document complete system directory search scope (84c3fbe5)
- Document complete Python system directory search scope (5fd27f38)
- Document complete system directory search scope (7539d808)
- Expand Zsh system directory search coverage (2e97af3e)
- Expand Python system directory search coverage (01562021)
- Document GUI package CLI runtime dependency (4d07a93a)
- Require CLI backend for GUI package (b8efde32)
- Document package smoke-test commands and CLI verification (7422dcfa)
- Add Python CLI smoke tests and Zsh syntax checks (6bf69a63)
- Use smecli2 in Python CLI diagnostics (12147c2c)
- Label Python CLI help and examples as smecli2 (4829c534)
- Ignore isolated Arch package build outputs (edc807cf)
- Fix SemVer Forge package target configuration syntax (73d07a6e)
- Correct CLI package source root and isolate makepkg workspace (7a0190e7)
- Install VERSION alongside both CLI implementations (21b1ab40)
- Render Zsh CLI help version from VERSION (6564c872)
- Load Zsh CLI version from VERSION (344d8238)
- Sync VERSION to both independent Arch package definitions (5a874efd)
- Document isolated CLI package build directory (d7d13cfd)
- Remove root PKGBUILD that overlaps the project's src directory (b139d32f)
- Move CLI PKGBUILD into isolated packaging directory (092fb797)
- Declare the Python CLI as an explicit package (66a7c793)
- Correct root CLI package paths and VERSION validation (f8ecf870)
- Enforce VERSION during GUI package creation (ae942f80)
- Enforce VERSION during CLI package creation (e699c266)
- Resolve GUI sources from its isolated PKGBUILD directory (fa3d63e1)
- Resolve CLI package sources from the PKGBUILD directory (df437ef2)
- Document separate Arch CLI and GUI package builds (87d60f2e)
- Add independent Arch PKGBUILD for GUI package (0f5de5d8)
- Make root PKGBUILD install both CLI implementations only (9a0c0520)
- Use VERSION in Python CLI help output (38c492c4)
- Read Python CLI version from VERSION (105d4747)
- Set runtime dependencies per split package (7d52595b)
- Fix Arch packaging for separate CLI and GUI packages (895a3dd1)
- added the version 3.1.0 deb package and updated termux-update.sh permissions to executable (3d01cab0)
- Add Termux package build and update script (4f3f14f6)
- Add independent multi-term searches across CLI and GUIs (c59f885c)
- first deployable package almost ready for release (7187742f)
- Add Termux launcher for Python smecli2 (e2f5748a)
- Add Termux package manifest for bundled CLI implementations (3d870f5c)
- getting rhis thing ready for packaging and distrobution (1a90d850)
- Fix shell PATH iteration for zsh (7feb8f56)
- Fix shell dotfile flag state and signature output (03075bdb)
- Complete environment search help (06e0c474)
- Fix environment dispatcher formatting (a3bdc454)
- Document environment search (b58ad6f8)
- Combine environment and shell variable discovery (37634136)
- Wire environment search into CLI dispatcher (b5178d97)
- Include environment search in scan groups (e5d5309e)
- Add environment search CLI flags (760ef06e)
- Export environment search functions (70403214)
- Implement shell variable discovery (dc71963f)
- Implement environment discovery search (58c58e6b)
- Merge branch 'main' of github.com:GR00T-User-706/showMeEverything (363a2d29)
- Add concise and detailed CLI help (99d266f7)
- Route full help option to detailed help (75544942)
- Add full help CLI option (7877186c)
- bug fixed in shell cli version 2.3.5 final update for shell version (55d9c4da)
- Merge branch 'main' of github.com:GR00T-User-706/showMeEverything (3592670a)
- Fix Python CLI help to preserve authoritative interface (0d812da4)
- Merge branch 'main' of github.com:GR00T-User-706/showMeEverything (43892b09)
- Add Python v3 CLI entry point (d5c76da8)
- Match authoritative shell argument parsing (bce17499)
- Archive Python CLI prototype and complete v3 port (5c63b33b)
- Implement Python v3 CLI entry point (4589b5d9)
- Complete Python v3 CLI entry point and help (4e837f8e)
- Complete package placeholders and reserved modules (d9c85c34)
- Complete package placeholders and reserved modules (1a9f348e)
- Complete package placeholders and reserved modules (f47fcdf8)
- Complete package placeholders and reserved modules (54a9a77b)
- Complete package placeholders and reserved modules (840aa6fa)
- Complete package placeholders and reserved modules (06fff7a1)
- Complete package placeholders and reserved modules (30740ad9)
- Complete package placeholders and reserved modules (28ff5d23)
- Complete package placeholders and reserved modules (57661f22)
- Complete package placeholders and reserved modules (47551245)
- Add package manager placeholders (d3d5ef2a)
- Add package manager placeholders (3abf3a45)
- Add package manager placeholders (774e1b2b)
- Add package manager placeholders (a56896aa)
- Add package manager placeholders (0cf1ea54)
- Add package manager placeholders (9c492f64)
- Add package manager placeholders (7f210893)
- Add package manager placeholders (f89baf61)
- Add package manager placeholders (00e9a2ba)
- Add package manager placeholders (bac68a63)
- Implement filesystem and package manager core (e5177c62)
- Implement filesystem and package manager core (f35640d0)
- Implement filesystem and package manager core (7f746235)
- Implement filesystem and package manager core (0484d422)
- Implement filesystem and package manager core (b60ac795)
- Implement filesystem and package manager core (bdb6a1b0)
- Implement filesystem and package manager core (8883dcd0)
- Implement filesystem and package manager core (543116dc)
- Implement filesystem and package manager core (9b876900)
- Implement Python filesystem search modules (326a192f)
- Implement Python filesystem search modules (2c13bce4)
- Implement Python filesystem search modules (ae5a6659)
- Implement Python filesystem search modules (d6d856b3)
- Implement Python filesystem search modules (fbd3548b)
- Implement Python filesystem search modules (e21eb77c)
- Implement Python filesystem search modules (407ebba3)
- Implement Python filesystem search modules (042cc0a9)
- Implement Python filesystem search modules (615cb9b8)
- Implement Python filesystem search modules (56981079)
- Implement Python shell search modules (69796f6c)
- Implement Python shell search modules (c7449dd5)
- Implement Python shell search modules (6dcfa108)
- Implement Python shell search modules (a5022637)
- Implement Python shell search modules (0a179a26)
- Implement Python shell search modules (8aa52f60)
- Implement Python shell search modules (7fc74b1a)
- Implement Python shell search modules (a7b7f398)
- Implement Python shell search modules (d58c3367)
- Implement Python v3 CLI foundation (a4bc8c5a)
- Implement Python v3 CLI foundation (cd6b9e64)
- Implement Python v3 CLI foundation (4bc337a9)
- Implement Python v3 CLI foundation (727fb8e1)
- Implement Python v3 CLI foundation (79ffa08e)
- Implement Python v3 CLI foundation (71baafa2)
- Implement Python v3 CLI foundation (5f2aa8ab)
- Implement Python v3 CLI foundation (f03f2347)
- Implement Python v3 CLI foundation (5f9dba03)
- x (9003e4aa)
- idk why status keeps telling me that things already commited are not commited (1fe61e32)
- fixed the module installation verification and destination bug (5f441a97)
- fixing installerfile verification bug (abdf0dc5)
- re structured the repo to remove any ambiguiity among file paths and names (8cd60d99)
- Merge branch 'main' of github.com:GR00T-User-706/showMeEverything (700449fa)
- Fix unified installer platform handling (40c91308)
- Simplify launcher to fixed implementation entry point (a9497e96)
- Keep platform handling in unified installer (fdf2f8ec)
- reorganizing and updating the installer. fixing bugs in the installer (67c82a42)
- changed the structure of smecli to make it modular, updated the installer scripts for both linux and termux, moved the originals to archive as backups incase this doesnt work as intended (79046ba4)
- Keep local SME version and resolve show_help conflicts (1d488b09)
- started the pyh python conversion, updated the original cli (602b034a)
- merged updates (678c8c03)
- added header and footerplus implemented PIPE_MODE (9fb43e40)
- added more search functions to the new python cli version (55c640e7)
- bug fix (dee2428b)
- added termux/android cli only installer (ddf896c4)
- fixed a bug that broke the tk gui and enforced the guimode var for both (ee470313)
- working on fixing a few things (a65c3732)
- v1.1.7 (3273f999)
- added color to installer feedback (d157692b)
- version updated (b0124388)
- added technical docs` (cb28d461)
- Fixed a bug in py-gui normalizing output modes (593fd81d)
- unified the signature in each file and fixed a dew bugs (1bab516e)
- bug fixes (861fd277)
- working on fixing a bunch of issues i just created (46b21a5c)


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
