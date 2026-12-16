readonly SME_SIG_HELP="gr00t-user--706"
# SME MODULE: HELP
# The help function and text below are preserved from the original source.
show_help() {
    cat <<'EOF' | sed "s/@SME_VERSION@/${SME_VERSION}/g"
smecli — Show Me Everything CLI
Author:  Zenrich Shadowstep / GR00T-User-706
Contact: crypto_code_weaver_syndicate@proton.me
Version: @SME_VERSION@

USAGE:
  smecli [OPTIONS] [SEARCH_TERM ...]
  smecli [SEARCH_FLAGS...] [OPTIONS] [SEARCH_TERM ...]

BASIC EXAMPLES:
  smecli --path python
  smecli --installed firefox
  smecli --home notes
  smecli --custom-path /path/to/search notes
  smecli --all network
  smecli --ALL usb --less
  smecli --systemd ssh
  smecli --packages nmap
  smecli --not-installed python
  smecli --apt
  smecli --apt-installed python
  smecli --pkg-full --pacman
  smecli --home --include 'config|settings' --exclude backup
  smecli -c python ssh git

IMPORTANT:
  At least one search flag is required.
  Multiple SEARCH_TERM arguments are searched independently. SEARCH_TERM is optional.
  An empty search term means an unrestricted full dump for every selected action.
  Use --less or redirect output when running broad scans.

OUTPUT OPTIONS:
  --less
      Page output through less -R.

  --sort
      Sort search results alphabetically, case-insensitive.

  --pipe
      Emit result lines only on stdout. ANSI color, headers, and footer
      are disabled; --less is ignored. Package-manager stderr and failures
      are written to the diagnostic log. A log-path notice is still emitted
      on stderr when backend diagnostics occur. Other diagnostics may also
      use stderr. Output is line-oriented, not NUL-delimited or escaped.

  --glob
      Disable regex matching. Stream searches use case-insensitive fixed-string matching; filesystem searches use find name matching with the supplied pattern wrapped in *...*.

  --include PATTERN
      Require an additional matching pattern (AND). Repeatable.

  --exclude PATTERN
      Reject results matching the pattern (AND NOT). Repeatable.

  Regex mode uses extended regular expressions by default. Use | for OR:
      smecli --home 'foo|bar'
      smecli --home --include 'config|settings' --exclude 'backup|cache'

  The primary search term and every --include pattern are ANDed together.
  A result matching any --exclude pattern is removed.
  An empty search term means an unrestricted full dump for that action.

  --excludeDotFiles, --nodot
      Exclude dotfiles from HOME and custom-path searches.

  --type LETTERS
      find -type letters to search for: b c d p f l s D,
      comma-separated (e.g. --type d or --type f,d). Default: f.

  --includeMounts
      Include mounted filesystems beneath HOME, including FUSE/ADBFS.
      By default HOME searches stay on HOME's filesystem.

  -v, --version
      Print SME version/signature.

  -h, --help
      Show this help.

SEARCH GROUPS:
  --ALL, -A
      Aggressive full scan:
      environment, PATH, commands, builtins, aliases, functions,
      systemd units, running processes, kernel modules,
      package repository, installed packages, package file DB,
      not-installed packages, HOME, system directories, and the termux $PREFIX.

      WARNING:
      Very large output, especially without SEARCH_TERM.
  --all
      Broad user/system scan without the full system directory sweep:
      environment, PATH, commands, builtins, aliases, functions,
      systemd units, running processes, package searches, and HOME.

      Safer than --ALL, but still potentially large.

ENVIRONMENT SEARCH FLAGS:
  --environment, --env, -e
      Search exported variables, shell startup assignments, systemd and
      readable process environments, system environment files, and
      documented application variables.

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

DOCUMENTATION / PROCESS FLAGS:
  --manpages, --man, -M
      Search manpage descriptions with apropos.

  --process, -x
      Search running processes.

  --systemd, -s
      Search systemd unit files.

  --modules, -m
      Search loaded kernel modules.
TERMUX SEARCH FLAGS:
  --prefix, -t
      search the termux specific \$PREFIX $PREFIX
PACKAGE SEARCH FLAGS:
  --packages, -p, --pkg
      Search package repositories across all detected managers, or only
      managers selected with --apt, --pacman, --dnf, --zypper, or --apk.

  --installed, -i
      Search installed packages across selected/detected managers.

  --not-installed, -n
      Search packages available in repositories but not installed.

  --files, -F
      Search package-managed file databases / file ownership.

  --apt, --pacman, --dnf, --zypper, --apk
      Select package manager(s). A selector used alone performs that
      manager's repository search. Selectors also restrict global package
      operation flags. Multiple selectors may be combined.

  Manager-specific operations:
      --apt-installed, --apt-not-installed, --apt-files
      --pacman-installed, --pacman-not-installed, --pacman-files
      --dnf-installed, --dnf-not-installed, --dnf-files
      --zypper-installed, --zypper-not-installed, --zypper-files
      --apk-installed, --apk-not-installed, --apk-files
      Each flag directly runs the named operation for that manager.

  --pkg-full
      Run repository, installed, not-installed, and file database searches.
      Manager selectors still restrict which managers are queried.

FILESYSTEM SEARCH FLAGS:
  --custom-path DIRECTORY
      Search the explicitly supplied directory. DIRECTORY is required.
      This opt-in search is not included in --all or --ALL.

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
    smecli --command ssh

  Find aliases:
    smecli --aliases git

  Find installed packages:
    smecli --installed python

  Find package files:
    smecli --files libssl

  Search home directory:
    smecli --home project

  Search system directories:
    smecli --system firmware

  Big search with pager:
    smecli --all docker --less

  Full aggressive scan:
    smecli --ALL firmware --less

  Sort search results:
    smecli --path python --sort

  Use glob-style matching:
    smecli --home '*.conf' --glob

  Pipe machine-friendly output:
    smecli --installed python --pipe

  Exclude dotfiles from HOME searches:
    smecli --home config --excludeDotFiles

PATTERN FILTERS:
  --include PATTERN
      Require every supplied include pattern to match (AND). Repeatable.

  --exclude PATTERN
      Reject results matching any supplied exclude pattern (AND NOT). Repeatable.

  Regex mode uses extended regular expressions by default. Use | for OR:
      smecli --home 'foo|bar'
      smecli --home --include 'config|settings' --exclude 'backup|cache'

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
EOF
}
