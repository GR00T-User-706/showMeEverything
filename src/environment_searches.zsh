readonly SME_SIG_ENVIRONMENT="gr00t-user--706"

search_environment() {
    local pattern="$1"
    local tmp line name value file
    tmp="$(mktemp "${TMPDIR:-/tmp}/sme-env.XXXXXX")" || return 1

    env | while IFS= read -r line; do
        print -r -- "$line [current environment]"
    done >> "$tmp"

    # Include variables visible in the invoking Zsh process, including
    # non-exported shell variables.
    typeset -pm 2>/dev/null | sed -E 's/^typeset[^ ]* //' | while IFS= read -r line; do
        [[ "$line" == *=* ]] && print -r -- "$line [shell variable]"
    done >> "$tmp"

    if command -v systemctl >/dev/null 2>&1; then
        systemctl show-environment 2>/dev/null | while IFS= read -r line; do
            print -r -- "$line [systemd system]"
        done >> "$tmp"
        systemctl --user show-environment 2>/dev/null | while IFS= read -r line; do
            print -r -- "$line [systemd user]"
        done >> "$tmp"
    fi

    if [[ -d /proc ]]; then
        for file in /proc/[0-9]*/environ(N); do
            [[ -r "$file" ]] || continue
            tr '\0' '\n' < "$file" 2>/dev/null | while IFS= read -r line; do
                [[ "$line" == *=* ]] && print -r -- "$line [${file:h}/environ]"
            done >> "$tmp"
        done
    fi

    local -a env_files=(
        "$HOME/.zshenv" "$HOME/.zprofile" "$HOME/.zshrc" "$HOME/.zlogin"
        "$HOME/.bash_profile" "$HOME/.bash_login" "$HOME/.bashrc" "$HOME/.profile"
        /etc/environment /etc/profile /etc/bash.bashrc /etc/zshenv
        /etc/zprofile /etc/zshrc /etc/profile.d/*(N)
        /etc/environment.d/*(N) /usr/lib/environment.d/*(N)
        /usr/local/lib/environment.d/*(N) /run/environment.d/*(N)
    )
    for file in "${env_files[@]}"; do
        [[ -f "$file" && -r "$file" ]] || continue
        while IFS= read -r line; do
            line="${line##[[:space:]]#}"
            [[ -z "$line" || "$line" == \#* || "$line" != *=* ]] && continue
            print -r -- "$line [$file]"
        done < "$file" >> "$tmp"
    done

    # Discover variable names documented in common application configuration
    # and documentation trees without executing the applications.
    local root
    for root in "$HOME/.config" /etc /usr/share/doc /usr/share/man; do
        [[ -d "$root" ]] || continue
        grep -RIlE "environment variable|env(ironment)?[[:space:]]+var|export[[:space:]]+" "$root" 2>/dev/null | while IFS= read -r file; do
            grep -Eoh "[A-Z][A-Z0-9_]{2,}" "$file" 2>/dev/null | sort -u | while IFS= read -r name; do
                print -r -- "$name=<defined/documented> [$file]"
            done
        done >> "$tmp"
    done

    awk '!seen[$0]++' "$tmp" | sme_filter "$pattern"
    rm -f -- "$tmp"
}
