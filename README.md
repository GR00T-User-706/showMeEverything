#  <center> **showMeEverything**

## <center> A full systemwide probe for Linux distros. A little more useful than tree /.

***


*"Once I wanted to type search \<STRING> and have the system show me everything."*
> 
> **This** is that tool.

---
## Repository Layout
```
showMeEverything
.
├── AGENTS.md
├── CHANGELOG.md
├── LICENSE
├── README.md
├── VERSION
├── agent.py
├── archive
│   ├── cli
│   │   └── smecli.py
│   ├── install-linux-modular
│   ├── install-termux
│   ├── install-termux-modular
│   ├── modular.system
│   │   ├── install-linux-modular
│   │   └── install-termux-modular
│   ├── original_scripts
│   │   ├── install-origins
│   │   ├── install-termux
│   │   └── showMeEverything
│   ├── packages
│   │   ├── showmeeverything-cli_3.1.0_all.deb
│   │   ├── showmeeverything-cli_3.2.1_all.deb
│   │   ├── showmeeverything-cli_3.4.0_all.deb
│   │   ├── showmeeverything-cli_3.4.1_all.deb
│   │   ├── showmeeverything-cli_3.4.2_all.deb
│   │   ├── showmeeverything-cli_3.4.3_all.deb
│   │   ├── showmeeverything-cli_3.5.0_all.deb
│   │   └── showmeeverything-cli_3.5.1_all.deb
│   ├── shell_searches.zsh.tmp
│   ├── showMeEverything.zsh.tmp
│   └── zip.archives
│       └── showMeEverything-modular.zip
├── cli
│   ├── __init__.py
│   ├── config.py
│   ├── environment_searches
│   │   ├── __init__.py
│   │   ├── environment.py
│   │   └── shell_variables.py
│   ├── filesystem_searches
│   │   ├── __init__.py
│   │   ├── bin.py
│   │   ├── boot.py
│   │   ├── common.py
│   │   ├── etc.py
│   │   ├── home.py
│   │   ├── lib.py
│   │   ├── opt.py
│   │   ├── sbin.py
│   │   ├── sys.py
│   │   ├── system.py
│   │   ├── usr.py
│   │   └── var.py
│   ├── help
│   │   ├── __init__.py
│   │   └── help.py
│   ├── output
│   │   ├── __init__.py
│   │   ├── filtering.py
│   │   ├── footer.py
│   │   ├── header.py
│   │   └── sorting.py
│   ├── package_manager_searches
│   │   ├── __init__.py
│   │   ├── apk
│   │   │   ├── __init__.py
│   │   │   ├── files.py
│   │   │   ├── installed.py
│   │   │   ├── not_installed.py
│   │   │   └── repository.py
│   │   ├── apt
│   │   │   ├── __init__.py
│   │   │   ├── files.py
│   │   │   ├── installed.py
│   │   │   ├── not_installed.py
│   │   │   └── repository.py
│   │   ├── backend.py
│   │   ├── detection.py
│   │   ├── dnf
│   │   │   ├── __init__.py
│   │   │   ├── files.py
│   │   │   ├── installed.py
│   │   │   ├── not_installed.py
│   │   │   └── repository.py
│   │   ├── files.py
│   │   ├── installed.py
│   │   ├── not_installed.py
│   │   ├── pacman
│   │   │   ├── __init__.py
│   │   │   ├── files.py
│   │   │   ├── installed.py
│   │   │   ├── not_installed.py
│   │   │   └── repository.py
│   │   ├── repository.py
│   │   └── zypper
│   │       ├── __init__.py
│   │       ├── files.py
│   │       ├── installed.py
│   │       ├── not_installed.py
│   │       └── repository.py
│   ├── search
│   │   ├── __init__.py
│   │   ├── actions.py
│   │   ├── arguments.py
│   │   └── search.py
│   ├── shell_searches
│   │   ├── __init__.py
│   │   ├── aliases.py
│   │   ├── builtins.py
│   │   ├── commands.py
│   │   ├── functions.py
│   │   ├── kernel_modules.py
│   │   ├── manpages.py
│   │   ├── path.py
│   │   ├── processes.py
│   │   └── systemd.py
│   └── smecli.py
├── docs
│   └── PROJECT_STANDARDS.md
├── install
├── man
│   └── smecli.1
├── packaging
│   ├── arch
│   │   ├── cli
│   │   │   └── PKGBUILD
│   │   └── gui
│   │       └── PKGBUILD
│   └── smecli2
├── showmeeverything-termux.yaml
├── showmeeverything_gui
│   ├── README
│   ├── assets
│   │   ├── com.github.gr00t-user-706.showmeeverything-gui-python.desktop
│   │   ├── com.github.gr00t-user-706.showmeeverything-gui-qml.desktop
│   │   ├── new_smegpy_icon.png
│   │   ├── new_smegui_icon.png
│   │   ├── showMeEverything.png
│   │   └── smecli_manpage.md
│   ├── resources.qrc
│   ├── showmeeverything_gui.pro
│   ├── showmeeverything_tk.py
│   └── src
│       ├── main.cpp
│       ├── qml
│       │   └── main.qml
│       ├── searchbackend.cpp
│       └── searchbackend.h
├── src
│   ├── config.zsh
│   ├── filesystem_searches.zsh
│   ├── help.zsh
│   ├── package_manager_searches.zsh
│   ├── shell_searches.zsh
│   ├── showMeEverything.launcher
│   ├── showMeEverything.zsh
│   └── termux_searches.zsh
├── technical_documentation_for_showMeEverything
│   └── showMeEverything.texi
├── termux-update.sh
├── uninstall.sh
├── uninstall.sh.save
└── update.zsh

32 directories, 132 files
```
# <CENTER> For Detailed Documentation go to <br/>[smecli wiki](https://github.com/GR00T-User-706/showMeEverything.wiki.git)

---
## What it does
---
### showMeEverything searches everything:

>- Your $PATH (every file, every directory)
>- Loaded shell commands, aliases, functions, and built-ins
>- manpage descriptions
>- systemd unit files
>- Running processes
>- Loaded kernel modules
>- System directories (/usr, /etc, /sys, /var, ...)
>- Your home directory
>- Package databases on supported Linux distributions
>- Multiple search flags can be combined. `--ALL`, `--all`, and `--system` are mutually exclusive broad-scan modes.

---
## Current Support

>- Package managers: pacman, APT/dpkg, dnf, zypper, and apk
>- Filesystem searches (--path, --system, --home): Any Linux distribution
>- Shell execution: Zsh first, with Bash compatibility
>- Shell sourcing: Supported in Bash and Zsh, Zsh-native probes first
### GUIs
>- QML/C++ GUI (showmeeverything_gui) – requires CLI in $PATH, callable as 
>- Python Tkinter fallback (showmeeverything_tk.py) – optional, requires CLI callable as 
>- Desktop files in `assets/` assume executables are in `/usr/local/bin/` or symlinked
>- The Install Script should take care of everything
## GUI Support Notes
>- QML GUI requires a modern system with full Qt6 QML runtime support.
>- On older systems (especially pre-2015 hardware), QML may fail due to missing modules or performance constraints.
>- In those cases, use:
```
    smegpy #(Python Tkinter GUI)
```
>- The CLI (smecli) is the primary interface and works on all supported systems. 
---
---
## Arch Linux / Manjaro Packages

The CLI and GUI are packaged separately.

Build and install both CLI implementations (Zsh `smecli` and Python `smecli2`):

```sh
cd packaging/arch/cli
makepkg --check -si
```

Build and install the desktop interfaces separately:

```sh
cd packaging/arch/gui
makepkg --check -si
```

Verify both CLI entry points after installation:

```sh
smecli --version
smecli2 --version
smecli2 --help
```

The GUI package depends on the CLI package because both desktop interfaces invoke the CLI as their search backend. The GUI and CLI remain separate package artifacts; pacman installs the CLI dependency automatically when the GUI is selected.

## Installation
>- make the install script executable and then us it like 
```
cd /path/to/showMeEverything # whereever you downloaded it to
sudo bash install
or
sudo ./install 
```
>- that install script will take care of everything 
>- it first detects if there is already a file at the installation path and asks for user aproval if yes 
>- if there are files at the install paths it also checks for a signature to know if the app should proceed
>- it also detects if the cloned repo is missing any parts incase someone only grabbed the cli and installer 
>- if all those go fine the full install will build the qml gui and if that fails continues on to the next stages while  informing of the failure 
>-  then installs the included files in there locations sets permissions and ownership pack to the user installes and registers the desktop entry files 
>- then it will install the desktop entry files in /usr/local/share/applications/ creates dir if needed 
>- the repo is not removed after install in the event you wish to edit the files and all that 
>- each file gets a symlink if installed. smecli, smegpy, smegui
>- you can re-run the install script anytime you grap an update off this repo, or anytime you modify the files 
>- leave the signature at the top of the file its so the install script "
## Usage

- Multiple search flags can be combined; each selected search runs for each supplied search term.
- `--ALL`, `--all`, and `--system` are mutually exclusive broad-scan modes.
- `--custom-path` is an opt-in search and is not included in `--all` or `--ALL`.
- Search terms are case-insensitive extended regular expressions by default. The `AND`, `AND NOT`, and `OR` combinators can combine clauses.
- `--glob` changes matching behavior. In the Zsh CLI, stream searches use fixed-string matching while filesystem searches use case-insensitive name matching. The Python `smecli2` implementation uses literal substring matching instead.
- `--pipe` removes presentation output but does not quote or escape results. Its output is line-oriented, not NUL-delimited.
- `smecli` (Zsh) and `smecli2` (Python) are separate implementations. Consult each command's help because their option sets and matching behavior are not identical. 
# <CENTER> **WARNING:** <br/> **UNLESS YOU KNOW EXACTLY WHAT UR DOING <BR/>AND ARE WILLIING TO ACCEPT THE CONSEQUENCES<BR/> NEVER PIPE THIS TOOL INTO CHOWN, CHMOD, OR RM -RF <BR/>THE OUTCOME COULD BE FATAL TO YOUR ENTIRE SYSTEM <BR/>THIS IS YOUR ONLY WARNING** 


### CLI:
>```
>smecli --all systemd        # everything related to systemd
>smecli --command git        # just commands named git
>smecli --system "conf"      # system files with "conf" in the name
>smecli --home "" > home.txt # entire home directory listing
>smecli --packages bash      # package manager aware package search
>smecli --help               # shows all options
>smecli --pipe --home ollama # --pipe = machine parseable formatting on the data stream to stdout
#### Using search results as command arguments

For package names from `--not-installed`, command substitution can pass the names as separate arguments because package names contain no shell whitespace:

```sh
sudo apt install -y -- $(smecli --not-installed --apt --pipe '^python3-')
```

For filesystem paths, do not wrap the complete output in one quoted command substitution. Split on result lines so paths containing spaces remain single arguments.

In Zsh:

```zsh
files=("${(@f)$(smecli --pipe --home 'showmeeverything|ollama')}")
(( ${#files} )) && nano -- "${files[@]}"
```

In Bash:

```bash
mapfile -t files < <(smecli --pipe --home 'showmeeverything|ollama')
(( ${#files[@]} )) && nano -- "${files[@]}"
```

The output format cannot represent filenames containing newline characters unambiguously.
>```

### GUI:
>```
>Run smegui (QML/C++ GUI) or smegpy (Python Tkinter)
>Enter any valid CLI argument in the input box
>Press Search or hit Enter
>Press Help to see available flags 
>```
***
### **Both GUIs require the CLI to be in $PATH and callable by the name used during**
>- as long as you use the install script and your system is same this should be true
>-  if not then imma need you to go, do something else, touch grass. smoke grass
>-  but if your $PATH doesn't include /usr/local/bin maybe stop, your gonna break something 
***

## Philosophy

>- Zero dependencies beyond shell + coreutils for the cli
>- The Python GUI needs tkinter and the QML one needs qt6
>- Raw output, full system interrogation 
>- --ALL dumps everything 
>- One function per probe, easy to reason about
>- Pull requests and constructive criticism welcome
>- Goal: spread knowledge and system awareness  
>- this is a very powerful tool, if you are not a system administrator 
>- you should probably just stop before u get yourself in trouble 


## Security/Privacy

>- No matter what unless you modify the code this tool will never traverse any other users home


## Multi-package-manager search

Package searches query every supported package manager detected on PATH, rather than
stopping at the first match. Supported backends are Pacman, APT/dpkg, DNF, Zypper/RPM,
and APK. Results from each detected backend are included; an unavailable or failing
backend does not prevent the remaining backends from running.

Backend stderr and non-zero exit statuses are recorded in a persistent diagnostic log.
The default location is `$XDG_STATE_HOME/showmeeverything/errors.log`, or
`$HOME/.local/state/showmeeverything/errors.log` when XDG_STATE_HOME is unset.
Set `SME_ERROR_LOG` to override the log file path.

In normal output mode, SME reports the log path on stderr when backend diagnostics
were recorded. In `--pipe` mode, diagnostics are still logged, but no diagnostic
message is written to stdout or stderr. The stdout result stream remains machine-safe.

## Project standards

See [PROJECT_STANDARDS.md](docs/PROJECT_STANDARDS.md) for the project-specific documentation, packaging, contribution, and validation standards.


## Search filters and package-manager operations

The CLI uses extended regular expressions by default. Use `|` for alternation (OR);
for example, `smecli --home 'foo|bar'` matches either alternative. Quote patterns
so the shell passes them unchanged. `--glob` switches to case-insensitive literal
substring matching.

- `--include PATTERN`: an additional required match (AND). Repeatable.
- `--exclude PATTERN`: remove results matching the pattern (AND NOT). Repeatable.
- `--custom-path DIRECTORY`: search the specified directory; the directory argument is required.

The primary search term and all `--include` patterns must match. A result matching
any `--exclude` pattern is removed. No textual `AND`, `AND NOT`, or `OR` operators
are parsed from search terms; use regular-expression syntax instead.

An empty search term is an unrestricted full dump for every selected search action.
This is intentional and applies to filesystem, shell, environment, and package-manager
searches. Use `--include` or `--exclude` when a full inventory needs additional
result filtering.

### Package-manager selection

The global operation flags remain:

- `--pkg`: repository search.
- `--installed`: installed packages.
- `--not-installed`: available packages not installed.
- `--files`: package file database / file ownership search.

The manager selectors `--apt`, `--pacman`, `--dnf`, `--zypper`, and `--apk`
restrict global package operations to the selected managers. A selector used by
itself performs that manager's repository search, so `smecli --apt` is sufficient
for an APT repository query.

Manager-specific operation flags run directly without requiring a selector:
`--apt-installed`, `--apt-not-installed`, `--apt-files`; equivalent
`--pacman-*`, `--dnf-*`, `--zypper-*`, and `--apk-*` flags are available for
the same three operations.

`--pkg-full` runs all four package operations (repository, installed,
not-installed, and files). It can be combined with manager selectors, for example
`smecli --pkg-full --apt` to run all four APT operations.

Examples:

```bash
smecli --apt
smecli --apt-installed python
smecli --pacman-files 'libssl|libcrypto'
smecli --pkg-full --apt
smecli --home --include 'config|settings' --exclude 'backup|cache'
```
