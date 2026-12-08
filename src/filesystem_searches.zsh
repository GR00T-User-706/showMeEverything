readonly SME_SIG_FILESYSTEM="gr00t-user--706"
# SME MODULE: FILESYSTEM SEARCHES
# The functions below are preserved from the original showMeEverything source.
search_home_directory() {
    local info="Searching the home directory $HOME for $1 (excluding .cache)..."
    local exclude_dirs="$HOME/.cache"
    local dotfiles="$HOME/.*"

    header0 "$info"

    if [ "$exclude_dotfiles" = true ]; then
        if [ "$REGEX" -eq 1 ]; then
            find "$HOME" -not -path "$exclude_dirs/*" -not -path "$HOME/.*" -type f 2>/dev/null | sme_filter "$1" | sme_sort
        else
            find "$HOME" -not -path "$exclude_dirs/*" -not -path "$HOME/.*" -iname "*$1*" 2>/dev/null | sme_sort
        fi
    else
        if [ "$REGEX" -eq 1 ]; then
            find "$HOME" -not -path "$exclude_dirs/*" -type f 2>/dev/null | sme_filter "$1" | sme_sort
        else
            find "$HOME" -not -path "$exclude_dirs/*" -iname "*$1*" 2>/dev/null | sme_sort
        fi
    fi
}
search_system_dirs() {
    local info="Searching system directories (/bin, /boot, /dev, /etc, /home, /lib, /lib64, /mnt, /opt, /proc, /run, /sbin, /srv, /sys, /tmp, /usr, /var) for $1..."
    local dirs=(/bin /boot /dev /etc /home /lib /lib64 /mnt /opt /proc /run /sbin /srv /sys /tmp /usr /var)
    local d

    header0 "$info"

    for d in "${dirs[@]}"; do
        [ -d "$d" ] || continue

        if [ "$REGEX" -eq 1 ]; then
            find "$d" -type f 2>/dev/null | sme_filter "$1" | sme_sort
        else
            find "$d" -iname "*$1*" 2>/dev/null | sme_sort
        fi
    done
}
search_usr() {
    local info="Searching /usr for $1..."
    header0 "$info"

    [ -d /usr ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /usr "${EXCLUDES[@]}" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /usr "${EXCLUDES[@]}" -iname "*$1*" 2>/dev/null | sme_sort
    fi
}

search_etc() {
    local info="Searching /etc for $1..."
    header0 "$info"

    [ -d /etc ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /etc "${EXCLUDES[@]}" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /etc "${EXCLUDES[@]}" -iname "*$1*" 2>/dev/null | sme_sort
    fi
}

search_sys() {
    local info="Searching /sys for $1..."
    header0 "$info"

    [ -d /sys ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /sys "${EXCLUDES[@]}" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /sys "${EXCLUDES[@]}" -iname "*$1*" 2>/dev/null | sme_sort
    fi
}

search_var() {
    local info="Searching /var for $1..."
    header0 "$info"

    [ -d /var ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /var "${EXCLUDES[@]}" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /var "${EXCLUDES[@]}" -iname "*$1*" 2>/dev/null | sme_sort
    fi
}

search_opt() {
    local info="Searching /opt for $1..."
    header0 "$info"

    [ -d /opt ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /opt "${EXCLUDES[@]}" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /opt "${EXCLUDES[@]}" -iname "*$1*" 2>/dev/null | sme_sort
    fi
}

search_boot() {
    local info="Searching /boot for $1..."
    header0 "$info"
    [ -d /boot ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /boot "${EXCLUDES[@]}" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /boot "${EXCLUDES[@]}" -iname "*$1*" 2>/dev/null | sme_sort
    fi
}

search_lib() {
    local info="Searching /lib for $1..."
    header0 "$info"
    [ -d /lib ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /lib "${EXCLUDES[@]}" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /lib "${EXCLUDES[@]}" -iname "*$1*" 2>/dev/null | sme_sort
    fi
}

search_bin() {
    local info="Searching /bin for $1..."
    header0 "$info"
    [ -d /bin ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /bin "${EXCLUDES[@]}" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /bin "${EXCLUDES[@]}" -iname "*$1*" 2>/dev/null | sme_sort
    fi
}

search_sbin() {
    local info="Searching /sbin for $1..."
    header0 "$info"
    [ -d /sbin ] || return
    if [ "$REGEX" -eq 1 ]; then
        find /sbin "${EXCLUDES[@]}" 2>/dev/null | sme_filter "$1" | sme_sort
    else
        find /sbin "${EXCLUDES[@]}" -iname "*$1*" 2>/dev/null | sme_sort
    fi
}
