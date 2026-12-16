readonly SME_SIG_FILESYSTEM="gr00t-user--706"
# SME MODULE: FILESYSTEM SEARCHES

# HOME scans stay on HOME's filesystem unless --includeMounts is supplied.
# This prevents accidental traversal into FUSE/ADBFS and other mounted trees.
search_home_directory() {
    local info="Searching the home directory $HOME for $1 (excluding .cache; mounted filesystems excluded by default)..."
    local -a find_args
    find_args=("$HOME" -type d -name .cache -prune -o)

    if [ "$EXCLUDE_DOTFILES" = true ]; then
        find_args+=(-type d -name '.*' -prune -o)
    fi
    if [ "$INCLUDE_MOUNTS" != true ]; then
        find_args+=(-xdev)
    fi

    if [ "$REGEX" -eq 1 ]; then
        find_args+=(-type f -print)
    else
        find_args+=(-type f -iname "*$1*" -print)
    fi

    header0 "$info"
    if [ "$REGEX" -eq 1 ]; then
        find "${find_args[@]}" 2>/dev/null | sme_grep "$1" | sme_sort
    else
        find "${find_args[@]}" 2>/dev/null | sme_sort
    if [ "$exclude_dotfiles" = true ]; then
        if [ "$REGEX" -eq 1 ]; then
            find "$HOME" -not -path "$exclude_dirs/*" -not -path "$HOME/.*" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
        else
            find "$HOME" -not -path "$exclude_dirs/*" -not -path "$HOME/.*" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
        fi
    else
        if [ "$REGEX" -eq 1 ]; then
            find "$HOME" -not -path "$exclude_dirs/*" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
        else
            find "$HOME" -not -path "$exclude_dirs/*" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
        fi
    fi
}

search_system_dirs() {
    local info="Searching system directories (/usr, /etc, /sys, /dev, /var, /opt, /boot, /lib, /bin, /sbin) for $1..."
    local dirs=(/usr /etc /sys /dev /var /opt /boot /lib /bin /sbin)
    local info="Searching system directories (/bin, /boot, /dev, /etc, /home, /lib, /lib64, /mnt, /opt, /proc, /run, /sbin, /srv, /sys, /tmp, /usr, /var) for $1..."
    local dirs=(/bin /boot /dev /etc /home /lib /lib64 /mnt /opt /proc /run /sbin /srv /sys /tmp /usr /var)
    local d
    header0 "$info"
    for d in "${dirs[@]}"; do
        [ -d "$d" ] || continue
        if [ "$REGEX" -eq 1 ]; then
            find "$d" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
        else
            find "$d" -type f -iname "*$1*" 2>/dev/null | sme_sort
        fi
    done
}
            find "$d" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
        fi
    done
}
search_usr() {
    local info="Searching /usr for $1..."
    header0 "$info"

    [ -d /usr ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /usr "${EXCLUDES[@]}" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /usr "${EXCLUDES[@]}" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
    fi
}

search_etc() {
    local info="Searching /etc for $1..."
    header0 "$info"

    [ -d /etc ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /etc "${EXCLUDES[@]}" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /etc "${EXCLUDES[@]}" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
    fi
}

search_sys() {
    local info="Searching /sys for $1..."
    header0 "$info"

    [ -d /sys ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /sys "${EXCLUDES[@]}" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /sys "${EXCLUDES[@]}" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
    fi
}

search_var() {
    local info="Searching /var for $1..."
    header0 "$info"

    [ -d /var ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /var "${EXCLUDES[@]}" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /var "${EXCLUDES[@]}" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
    fi
}

search_opt() {
    local info="Searching /opt for $1..."
    header0 "$info"

    [ -d /opt ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /opt "${EXCLUDES[@]}" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /opt "${EXCLUDES[@]}" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
    fi
}

search_boot() {
    local info="Searching /boot for $1..."
    header0 "$info"
    [ -d /boot ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /boot "${EXCLUDES[@]}" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /boot "${EXCLUDES[@]}" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
    fi
}

search_lib() {
    local info="Searching /lib for $1..."
    header0 "$info"
    [ -d /lib ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /lib "${EXCLUDES[@]}" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /lib "${EXCLUDES[@]}" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
    fi
}

search_bin() {
    local info="Searching /bin for $1..."
    header0 "$info"
    [ -d /bin ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /bin "${EXCLUDES[@]}" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /bin "${EXCLUDES[@]}" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
    fi
}

search_sbin() {
    local info="Searching /sbin for $1..."
    header0 "$info"
    [ -d /sbin ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /sbin "${EXCLUDES[@]}" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /sbin "${EXCLUDES[@]}" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
    fi
}

# Search one explicitly selected filesystem pat⁹h. This search is opt-in and is
# deliberately excluded from the --all and --ALL action groups.
search_custom_path() {
    local search_root="${CUSTOM_SEARCH_PATH:-}"
    local info="Searching custom path $search_root for $1..."

    if [ -z "$search_root" ] || [ ! -d "$search_root" ]; then
        print -u2 -- "ERROR: custom search path is missing or is not a directory: $search_root"
        return 1
    fi

    header0 "$info"

    if [ "$exclude_dotfiles" = true ]; then
        if [ "$REGEX" -eq 1 ]; then
            find "$search_root" -type "$SME_TYPES" ! -path '*/.*' 2>/dev/null | sme_filter "$1" | sme_sort
        else
            find "$search_root" -type "$SME_TYPES" ! -path '*/.*' -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
        fi
    else
        if [ "$REGEX" -eq 1 ]; then
            find "$search_root" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
        else
            find "$search_root" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
        fi
    fi
}

