from .. import config

SHORT_HELP = '''smecli2 — Show Me Everything CLI
Author:  Zenrich Shadowstep / GR00T-User-706
Version: @SME_VERSION@

USAGE:
  smecli2 [OPTIONS] [SEARCH_TERM ...]
  smecli2 [SEARCH_FLAGS...] [OPTIONS] [SEARCH_TERM ...]

HELP:
  -h, --help              Show this quick help.
      --full-help        Show detailed help.

OUTPUT OPTIONS:
  --less                 Stream output through less -R when available.
  --sort                 Sort results alphabetically, case-insensitive.
  --pipe                 True machine-parseable output: stdout carries result
                         lines only. Disables color, headers, footer; ignores
                         --less; warnings/diagnostics go to stderr. Backend
                         errors are logged silently.
  --glob                 Literal/glob-style matching.
  --include PATTERN      Require an additional matching pattern (AND); repeatable.
  --exclude PATTERN      Reject a matching pattern (AND NOT); repeatable.
  --type LETTERS         find -type letters to search: b c d p f l s D,
                         comma-separated (e.g. --type d, --type f,d).
                         Default: f.
  --excludeDotFiles,
  --nodot                Exclude dotfiles from HOME searches.
      --includeMounts     Include mounted filesystems beneath HOME.
  -v, --version          Print SME version/signature.

PATTERN FILTERS:
  --include PATTERN
      Require every supplied include pattern to match (AND). Repeatable.
  --exclude PATTERN
      Reject results matching any supplied exclude pattern (AND NOT). Repeatable.
  Regex mode uses extended regular expressions. Use | for OR:
      smecli2 --home 'foo|bar'
      smecli2 --home --include 'config|settings' --exclude 'backup|cache'
  An empty search term means an unrestricted full dump for that action.

SEARCH FLAGS:
  --ALL, -A              Aggressive full scan.
  --all                  Broad scan without system-directory sweep.
  --environment, --env, -e
                         Search environment, shell variables, process
                         environments, environment configuration, and
                         application-defined environment variables.
  --aliases, -a          Search aliases.
  --builtins, -b         Search shell builtins.
  --command, -c          Search loaded commands.
  --functions, -f        Search shell functions.
  --path, -P             Search PATH.
  --prefix, -t           Search Termux $PREFIX.
  --custom-path DIRECTORY Search an explicitly selected directory.
  --manpages, --man, -M  Search manpage descriptions.
  --process, -x          Search running processes.
  --systemd, -s          Search systemd units.
  --modules, -m          Search loaded kernel modules.
  --packages, -p, --pkg  Search package repositories.
  --apt, --pacman, --dnf, --zypper, --apk
                         Select manager(s); a selector alone searches that
                         manager's repository. Selectors restrict global
                         package operation flags.
  --installed, -i        Search installed packages.
  --not-installed, -n    Search packages not installed.
  --files, -F            Search package file databases.
  --apt-installed, --apt-not-installed, --apt-files
                         Run the named APT operation directly.
  --pacman-installed, --pacman-not-installed, --pacman-files
                         Run the named Pacman operation directly.
  --dnf-installed, --dnf-not-installed, --dnf-files
                         Run the named DNF operation directly.
  --zypper-installed, --zypper-not-installed, --zypper-files
                         Run the named Zypper operation directly.
  --apk-installed, --apk-not-installed, --apk-files
                         Run the named APK operation directly.
  --pkg-full             Run repository, installed, not-installed, and file
                         database searches; manager selectors still apply.
  --home, -H             Search HOME.
  --system, -R           Search major system directories.
  --usr, -U              Search /usr.
  --etc, -E              Search /etc.
  --var, -V              Search /var.
  --opt, -O              Search /opt.
  --boot, -B             Search /boot.
  --lib, -L              Search /lib.
  --bin                  Search /bin.
  --sbin                 Search /sbin.

Use --full-help for detailed descriptions, examples, conflict rules, and
large-output guidance.
'''

FULL_HELP = '''smecli2 — Show Me Everything CLI
Author:  Zenrich Shadowstep / GR00T-User-706
Contact: crypto_code_weaver_syndicate@proton.me
Version: @SME_VERSION@

USAGE:
  smecli2 [OPTIONS] [SEARCH_TERM]
  smecli2 [SEARCH_FLAGS...] [OPTIONS] [SEARCH_TERM]

BASIC EXAMPLES:
  smecli2 --path python
  smecli2 --installed firefox
  smecli2 --home notes
  smecli2 --all network
  smecli2 --ALL usb --less
  smecli2 --systemd ssh
  smecli2 --packages nmap
  smecli2 --not-installed python
  smecli2 --apt
  smecli2 --apt-installed python
  smecli2 --pkg-full --pacman
  smecli2 --home --include 'config|settings' --exclude backup
  smecli2 -c python ssh git

IMPORTANT:
  At least one search flag is required.
  Multiple SEARCH_TERM arguments are searched independently. SEARCH_TERM is optional for most flags.
  An empty search term is an unrestricted full dump for every selected search action and can produce huge output.
  Use --less or redirect output when running broad scans.

HELP:
  -h, --help
      Show the quick help.

  --full-help
      Show this detailed help.

OUTPUT OPTIONS:
  --less
      Stream output through less -R when available; use the internal pager as fallback.

  --sort
      Sort search results alphabetically, case-insensitive.

  --pipe
      True machine-parseable output: stdout carries result lines only.
      Disables ANSI color, headers, and footer, ignores --less, and sends
      all warnings/diagnostics to stderr. Package-manager stderr and failures
      are written to the persistent error log without printing diagnostics.

  --glob
      Use literal substring matching instead of regex mode.

  --excludeDotFiles, --nodot
      Exclude dotfiles from HOME-based searches.

  --includeMounts
      Include mounted filesystems beneath HOME, including FUSE/ADBFS.
      By default HOME searches stay on HOME's filesystem.
  --type LETTERS
      Filesystem entry types: b c d p f l s, comma-separated.
      Default: f. D passes validation but currently matches no entries
      in the Python filesystem search implementation.

  -v, --version
      Print SME version/signature.

SEARCH GROUPS:
  --ALL, -A
      Aggressive full scan:
      environment, shell variables, PATH, commands, builtins, aliases,
      functions, manpages, systemd units, running processes, kernel modules,
      package repository, installed packages, package file DB,
      not-installed packages, HOME, system directories, and the Termux prefix.

      WARNING:
      Very large output, especially without SEARCH_TERM.

  --all
      Broad user/system scan without the full system directory sweep:
      environment, shell variables, PATH, commands, builtins, aliases,
      functions, manpages, running processes, package searches, and HOME.

      Safer than --ALL, but still potentially large.

ENVIRONMENT SEARCH FLAGS:
  --environment, --env, -e
      Search exported environment variables, shell variables discoverable
      from startup files, system environment configuration, systemd
      environments, readable process environments, and documented or
      configured application environment-variable names.

      Results include the source where the variable was discovered.
      Application variables may be reported even when they are not
      currently exported by the shell.

SHELL SEARCH FLAGS:
  --aliases, -a
      Search loaded shell aliases.

  --builtins, -b
      Search shell builtins.

  --command, -c
      Search loaded shell command list.

  --functions, -f
      Search loaded shell functions.

  --path, -P
      Search entries in directories listed in $PATH. The default search type is regular files; executable permission bits are not checked.

  --prefix, -t
      Search the Termux $PREFIX when running inside Termux.

  --custom-path DIRECTORY
      Search the explicitly supplied directory. DIRECTORY is required and
      this opt-in search is excluded from --all and --ALL.

DOCUMENTATION / PROCESS FLAGS:
  --manpages, --man, -M
      Search manpage descriptions with apropos.

  --process, -x
      Search running processes.

  --systemd, -s
      Search systemd unit files.

  --modules, -m
      Search loaded kernel modules.

PACKAGE SEARCH FLAGS:
  --packages, -p, --pkg
      Search every detected package manager repository/database.

  --apt, --pacman, --dnf, --zypper, --apk
      Restrict package searches to the selected manager(s). Multiple
      selectors combine, and their order does not affect selection.
      These selectors require a package search flag.

  --installed, -i
      Search installed packages.

  --not-installed, -n
      Search packages available in repositories but not installed.

  --files, -F
      Search package-managed file database / file ownership.

FILESYSTEM SEARCH FLAGS:
  --home, -H
      Search $HOME, excluding $HOME/.cache.

  --system, -R
      Search major system directories:
      /bin, /boot, /dev, /etc, /home, /lib, /lib64, /mnt, /opt,
      /proc, /run, /sbin, /srv, /sys, /tmp, /usr, /var

  --usr, -U
      Search /usr.

  --etc, -E
      Search /etc.

  --var, -V
      Search /var.

  --opt, -O
      Search /opt.

  --boot, -B
      Search /boot.

  --lib, -L
      Search /lib.

  --bin
      Search /bin.

  --sbin
      Search /sbin.

MUTUALLY EXCLUSIVE MODES:
  Do not combine:
    --ALL
    --all
    --system

  Pick one broad scan mode at a time. The script will reject conflicting
  combinations because even search tools need boundaries.

COMMON USE:
  Find commands:
    smecli2 --command ssh

  Find environment and application variables:
    smecli2 --environment ollama

  Search Ollama-related environment variables:
    smecli2 --environment OLLAMA_

  Find aliases:
    smecli2 --aliases git

  Find installed packages:
    smecli2 --installed python

  Find package files:
    smecli2 --files libssl

  Search home directory:
    smecli2 --home project

  Search system directories:
    smecli2 --system firmware

  Big search with pager:
    smecli2 --all docker --less

  Full aggressive scan:
    smecli2 --ALL firmware --less

  Sort search results:
    smecli2 --path python --sort

  Use glob-style matching:
    smecli2 --home '*.conf' --glob

  Pipe machine-friendly output:
    smecli2 --installed python --pipe

  Exclude dotfiles from HOME searches:
    smecli2 --home config --excludeDotFiles

PATTERN FILTERS:
  --include PATTERN
      Require every supplied include pattern to match (AND). Repeatable.
  --exclude PATTERN
      Reject results matching any supplied exclude pattern (AND NOT). Repeatable.

  Regex mode uses extended regular expressions by default. Use | for OR:
      smecli2 --home 'foo|bar'
      smecli2 --home --include 'config|settings' --exclude 'backup|cache'

  The primary search term and every --include pattern are ANDed together.
  A result matching any --exclude pattern is removed.
  An empty search term means an unrestricted full dump for that action.

NOTES:
  - Regex mode is enabled by default.
  - Use --glob for literal/glob-style matching.
  - Use --sort for case-insensitive alphabetical output.
  - Use --pipe when feeding output into another script.
  - Use --less for interactive pagination.
  - Broad scans can produce a truly unreasonable amount of text.
'''

def show_help():
    print(SHORT_HELP.replace('@SME_VERSION@', config.SME_VERSION))

def show_full_help():
    print(FULL_HELP.replace('@SME_VERSION@', config.SME_VERSION))
