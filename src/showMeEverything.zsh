#!/usr/bin/env zsh
readonly SME_SIGNATURE="gr00t-user--706"
# SME_SIGNATURE=gr00t-user--706
# SME MODULAR MAIN / SEARCH ENGINE

if [ -n "${ZSH_VERSION:-}" ]; then
    SME_MODULE_DIR="${0:A:h}"
elif [ -n "${BASH_VERSION:-}" ]; then
    SME_MODULE_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
else
    echo "FATAL: Unsupported shell. BASH or ZSH are required." >&2
    exit 1
fi

source "$SME_MODULE_DIR/config.zsh"
source "$SME_MODULE_DIR/shell_searches.zsh"
source "$SME_MODULE_DIR/package_manager_searches.zsh"
source "$SME_MODULE_DIR/filesystem_searches.zsh"
source "$SME_MODULE_DIR/help.zsh"
source "$SME_MODULE_DIR/termux_searches.zsh"
source "$SME_MODULE_DIR/environment_searches.zsh"

sme_sort() {
    if [ "$SORT_MODE" = 1 ]; then
        sort -f
    else
        cat
    fi
}

# Filtering uses extended regular expressions by default (-E).
# --glob switches to fixed-string matching (-F). Empty patterns match all.
typeset -ga SME_INCLUDE_PATTERNS=()
typeset -ga SME_EXCLUDE_PATTERNS=()

sme_clause() {
    local neg="$1"
    local pattern="${2:-}"
    local no_color="${3:-0}"
    local gropts=(-i)
    [ -z "$pattern" ] && { cat; return 0; }
    if [ "$REGEX" = 1 ]; then
        gropts+=(-E)
    else
        gropts+=(-F)
    fi
    if [ "$no_color" = 1 ] || [ "$PIPE_MODE" = 1 ] || [ "$COLOR_MODE" = 0 ]; then
        gropts+=(--color=never)
    else
        gropts+=(--color=always)
    fi
    if [ "$neg" = 1 ]; then
        grep "${gropts[@]}" -v -- "$pattern"
    else
        grep "${gropts[@]}" -- "$pattern"
    fi
}

sme_filter() {
    local pattern="${1:-}"
    local tmp next status include_pattern exclude_pattern
    local has_filters=0
    [[ -n "$pattern" ]] && has_filters=1
    (( ${#SME_INCLUDE_PATTERNS[@]} > 0 )) && has_filters=1
    (( ${#SME_EXCLUDE_PATTERNS[@]} > 0 )) && has_filters=1
    if [ "$has_filters" = 0 ]; then
        cat
        return 0
    fi

    tmp="$(mktemp "${TMPDIR:-/tmp}/sme-filter.XXXXXX")" || return 1
    next="$tmp.next"
    cat > "$tmp"

    if [ -n "$pattern" ]; then
        sme_clause 0 "$pattern" 1 < "$tmp" > "$next"
        status=$?
        if (( status > 1 )); then rm -f -- "$tmp" "$next"; return "$status"; fi
        mv -- "$next" "$tmp"
    fi
    for include_pattern in "${SME_INCLUDE_PATTERNS[@]}"; do
        [ -z "$include_pattern" ] && continue
        sme_clause 0 "$include_pattern" 1 < "$tmp" > "$next"
        status=$?
        if (( status > 1 )); then rm -f -- "$tmp" "$next"; return "$status"; fi
        mv -- "$next" "$tmp"
    done
    for exclude_pattern in "${SME_EXCLUDE_PATTERNS[@]}"; do
        [ -z "$exclude_pattern" ] && continue
        sme_clause 1 "$exclude_pattern" 1 < "$tmp" > "$next"
        status=$?
        if (( status > 1 )); then rm -f -- "$tmp" "$next"; return "$status"; fi
        mv -- "$next" "$tmp"
    done

    if [ -n "$pattern" ]; then
        sme_clause 0 "$pattern" < "$tmp"
        status=$?
        (( status > 1 )) && { rm -f -- "$tmp" "$next"; return "$status"; }
    else
        cat "$tmp"
    fi
    rm -f -- "$tmp" "$next"
    return 0
}


#header and footer functions for global use
header0() {
    [ "$PIPE_MODE" -eq 1 ] && return
    echo "#=========================================================#"
    echo "$1"
    echo "$2"
    echo "#=========================================================#"
}
footer() {
    local diagnostic="${2:-}"
    local TODAY="$(date +%c)"
    local info="$(echo "${TODAY} ${SHELL} ${USER} ${HOST}")"

    if [ "$PIPE_MODE" -ne 1 ]; then
        header0 "$info" "${1:-}"
    fi

    [ -n "$diagnostic" ] && print -u2 -- "$diagnostic"
}

# --- Common exclude rules ---
smecli() {
    local pattern=""
    local term
    local -a actions=()
    local -a search_terms=()
    local original_args=("$@")
    local stop_parse=false
    local use_less=false
    local help_requested=false
    local exclude_dotfiles=false
    local has_ALL=false
    local has_all=false
    local has_system=false
    local -a package_manager_filters=()
    local -a direct_package_managers=()
    local -a include_patterns=()
    local -a exclude_patterns=()
    local custom_search_path=""
    if [ "${SMECLI_GUI_MODE:-0}" -eq 1 ]; then
        PIPE_MODE=1
    COLOR_MODE=0
    HEADER=0
    FOOTER=0
    fi

    #=========================================================#
    # PROCESS COMMAND OPTIONS
    #=========================================================#

    while [ $# -gt 0 ]; do
        if [ "$stop_parse" = true ]; then
            search_terms+=("$1")
            shift
            continue
        fi

        if [ "$1" = "--" ]; then
            stop_parse=true
            shift
            continue
        fi



        case "$1" in
           --excludeDotFiles|--nodot) exclude_dotfiles=true ;;
            --less) use_less=true ;;
            --sort) SORT_MODE=1 ;;
            --type)
                shift
                SME_TYPES="${1:-f}"
            ;;
            --type=*) SME_TYPES="${1#--type=}" ;;
            --pipe)
                PIPE_MODE=1
                COLOR_MODE=0
                HEADER=0
                FOOTER=0
            ;;
            --glob) REGEX=0 ;;
            --include)
                shift
                if [ $# -eq 0 ] || [[ "$1" == --* ]]; then
                    print -u2 -- "ERROR: --include requires a pattern argument"
                    return 2
                fi
                include_patterns+=("$1")
            ;;
            --exclude)
                shift
                if [ $# -eq 0 ] || [[ "$1" == --* ]]; then
                    print -u2 -- "ERROR: --exclude requires a pattern argument"
                    return 2
                fi
                exclude_patterns+=("$1")
            ;;
            --pkg-full)
                actions+=(search_package_repo search_installed_packages search_packages_not_installed search_package_files_db)
            ;;
            --apt) [[ " ${package_manager_filters[*]} " == *" apt "* ]] || package_manager_filters+=(apt) ;;
            --pacman) [[ " ${package_manager_filters[*]} " == *" pacman "* ]] || package_manager_filters+=(pacman) ;;
            --dnf) [[ " ${package_manager_filters[*]} " == *" dnf "* ]] || package_manager_filters+=(dnf) ;;
            --zypper) [[ " ${package_manager_filters[*]} " == *" zypper "* ]] || package_manager_filters+=(zypper) ;;
            --apk) [[ " ${package_manager_filters[*]} " == *" apk "* ]] || package_manager_filters+=(apk) ;;
            --apt-installed) actions+=(search_apt_installed_packages); direct_package_managers+=(apt) ;;
            --apt-not-installed) actions+=(search_apt_packages_not_installed); direct_package_managers+=(apt) ;;
            --apt-files) actions+=(search_apt_package_files_db); direct_package_managers+=(apt) ;;
            --pacman-installed) actions+=(search_pacman_installed_packages); direct_package_managers+=(pacman) ;;
            --pacman-not-installed) actions+=(search_pacman_packages_not_installed); direct_package_managers+=(pacman) ;;
            --pacman-files) actions+=(search_pacman_package_files_db); direct_package_managers+=(pacman) ;;
            --dnf-installed) actions+=(search_dnf_installed_packages); direct_package_managers+=(dnf) ;;
            --dnf-not-installed) actions+=(search_dnf_packages_not_installed); direct_package_managers+=(dnf) ;;
            --dnf-files) actions+=(search_dnf_package_files_db); direct_package_managers+=(dnf) ;;
            --zypper-installed) actions+=(search_zypper_installed_packages); direct_package_managers+=(zypper) ;;
            --zypper-not-installed) actions+=(search_zypper_packages_not_installed); direct_package_managers+=(zypper) ;;
            --zypper-files) actions+=(search_zypper_package_files_db); direct_package_managers+=(zypper) ;;
            --apk-installed) actions+=(search_apk_installed_packages); direct_package_managers+=(apk) ;;
            --apk-not-installed) actions+=(search_apk_packages_not_installed); direct_package_managers+=(apk) ;;
            --apk-files) actions+=(search_apk_package_files_db); direct_package_managers+=(apk) ;;
            -v|--version)
                echo "SME_VERSION: $SME_VERSION"
                echo "SME_SIGNATURE: $SME_SIGNATURE"
                return 0
            ;;

            --ALL | -A )
                actions+=(
                    search_environment
                    search_path
                    search_loaded_commands
                    search_builtins
                    search_aliases
                    search_shell_functions
                    search_manpages
                    search_systemd_units
                    search_running_processes
                    loaded_kernel_modules
                    search_package_repo
                    search_installed_packages
                    search_package_files_db
                    search_packages_not_installed
                    search_home_directory
                    search_system_dirs
                    search_termux_prefix
                )
            ;;
            --all )
                actions+=(
                    search_environment
                    search_path
                    search_loaded_commands
                    search_builtins
                    search_aliases
                    search_shell_functions
                    search_manpages
                    search_systemd_units
                    search_running_processes
                    search_package_repo
                    search_installed_packages
                    search_package_files_db
                    search_packages_not_installed
                    search_home_directory
                )
            ;;

            --aliases  | -a ) actions+=(search_aliases) ;;
            --bin ) actions+=(search_bin) ;;
            --boot | -B ) actions+=(search_boot) ;;
            --builtins | -b ) actions+=(search_builtins) ;;
            --command |  -c) actions+=(search_loaded_commands) ;;
            --environment | --env | -e) actions+=(search_environment) ;;
            --etc  | -E ) actions+=(search_etc) ;;
            --files | -F  ) actions+=(search_package_files_db) ;;
            --functions | -f ) actions+=(search_shell_functions) ;;
            --home | -H ) actions+=(search_home_directory) ;;
            --installed | -i  ) actions+=(search_installed_packages) ;;
            --lib | -L ) actions+=(search_lib) ;;
            --manpages | --man | -M ) actions+=(search_manpages) ;;
            --modules | -m ) actions+=(loaded_kernel_modules) ;;
            --not-installed | -n ) actions+=(search_packages_not_installed) ;;
            --process | -x ) actions+=(search_running_processes) ;;
            --packages | -p | --pkg ) actions+=(search_package_repo) ;;
            --path | -P  ) actions+=(search_path) ;;
            --sbin  ) actions+=(search_sbin) ;;
            --systemd | -s ) actions+=(search_systemd_units) ;;
            --system | -R ) actions+=(search_system_dirs) ;;
            --usr | -U ) actions+=(search_usr) ;;
            --var | -V ) actions+=(search_var) ;;
            --opt |  -O ) actions+=(search_opt) ;;
            --prefix | -t ) actions+=(search_termux_prefix) ;;
            --custom-path)
                shift
                if [ $# -eq 0 ] || [ -z "$1" ] || [[ "$1" == -* ]]; then
                    print -u2 -- "ERROR: --custom-path requires a directory path argument"
                    return 2
                fi
                custom_search_path="$1"
                actions+=(search_custom_path)
            ;;
            --help | -h ) help_requested=true ;;
            *)
                search_terms+=("$1")
            ;;
        esac
        shift
    done

    # A package-manager selector without an operation means repository search.
    local has_package_action=false
    for fn in "${actions[@]}"; do
        case "$fn" in
            search_package_repo|search_installed_packages|search_packages_not_installed|search_package_files_db|search_*_installed_packages|search_*_packages_not_installed|search_*_package_files_db)
                has_package_action=true
                ;;
        esac
    done
    if (( ${#package_manager_filters[@]} > 0 )) && [ "$has_package_action" = false ]; then
        actions+=(search_package_repo)
    fi

    # Keep action execution unique, matching the Python dispatcher.
    local -a unique_actions=()
    local seen_action duplicate_action
    for fn in "${actions[@]}"; do
        duplicate_action=false
        for seen_action in "${unique_actions[@]}"; do
            if [ "$seen_action" = "$fn" ]; then
                duplicate_action=true
                break
            fi
        done
        [ "$duplicate_action" = false ] && unique_actions+=("$fn")
    done
    actions=("${unique_actions[@]}")

    if [[ ! "$SME_TYPES" =~ ^[bcdflpsD]+(,[bcdflpsD]+)*$ ]]; then
        echo "$0: invalid --type value '$SME_TYPES' (allowed letters: b c d p f l s D, comma-separated)" >&2
        return 1
    fi

    #=========================================================#
    # CHECK FOR CONFLICTING SEARCH OPTIONS
    #=========================================================#

    for arg in "${original_args[@]}"; do
        [ "$arg" = "--" ] && break
        case "$arg" in
            --ALL|-A) has_ALL=true ;;
            --all) has_all=true ;;
            --system|-R) has_system=true ;;
        esac
    done
    if { [ "$has_ALL" = true ] && [ "$has_all" = true ]; } || \
       { [ "$has_ALL" = true ] && [ "$has_system" = true ]; } || \
       { [  "$has_all" = true ] && [ "$has_system" = true ]; }; then
        echo "WARNING: conflicting flags detected: ALL|all|system are mutually exclusive." >&2
        echo "$0: For more info try [$0 --help]: returning. with exit code 1" >&2
        return 1
    fi
    if [ "$has_ALL" = true ] || [ "$has_all" = true ]; then
        for fn in "${actions[@]}"; do
            case "$fn" in
                search_environment|search_path|search_loaded_commands|search_builtins|search_aliases|search_shell_functions|search_manpages|search_systemd_units|search_running_processes|loaded_kernel_modules|search_package_repo|search_installed_packages|search_package_files_db|search_packages_not_installed|search_home_directory|search_system_dirs|search_termux_prefix|search_*_installed_packages|search_*_packages_not_installed|search_*_package_files_db)
                    # allowed (part of ALL/all)
                    ;;
                *)
                    echo "$0: when using ALL/all, only --less, --sort, --pipe, --glob, --excludeDotFiles, --type are allowed alongside" >&2
                    return 1
                    ;;
            esac
        done
    fi

    #=========================================================#
    # CHECK HELP / NO SEARCH
    #=========================================================#

    if [ "$help_requested" = true ]; then
        show_help | less -R
        return 0
    fi

    [ ${#actions[@]} -eq 0 ] && {
        echo "$0: No search flags given" >&2
        echo "$0: for more information try [$0 --help]" >&2
        return 1
    }

    # An empty term preserves the existing behavior: search without a filter.
    local -a terms_to_search=("${search_terms[@]}")
    [ ${#terms_to_search[@]} -eq 0 ] && terms_to_search=("")

    #=========================================================#
    # CUSTOM PATH SEARCH CONFIGURATION
    #=========================================================#
    CUSTOM_SEARCH_PATH="$custom_search_path"
    if [ -n "$custom_search_path" ] && [ ! -d "$custom_search_path" ]; then
        print -u2 -- "ERROR: custom search path is not a directory: $custom_search_path"
        return 2
    fi

    #=========================================================#
    # PACKAGE MANAGER SELECTION
    #=========================================================#
    SME_PACKAGE_MANAGER_FILTERS=("${package_manager_filters[@]}")
    SME_INCLUDE_PATTERNS=("${include_patterns[@]}")
    SME_EXCLUDE_PATTERNS=("${exclude_patterns[@]}")
    if [ ${#package_manager_filters[@]} -gt 0 ] || [ ${#direct_package_managers[@]} -gt 0 ]; then
        local -a requested_managers=("${package_manager_filters[@]}" "${direct_package_managers[@]}")
        local manager
        for manager in "${requested_managers[@]}"; do
            case "$manager" in
                apt) command -v apt-cache >/dev/null 2>&1 && command -v dpkg-query >/dev/null 2>&1 ;;
                pacman) command -v pacman >/dev/null 2>&1 ;;
                dnf) command -v dnf >/dev/null 2>&1 ;;
                zypper) command -v zypper >/dev/null 2>&1 && command -v rpm >/dev/null 2>&1 ;;
                apk) command -v apk >/dev/null 2>&1 ;;
            esac
            if [ $? -ne 0 ]; then
                print -u2 -- "ERROR: requested package manager is unavailable: $manager"
                return 2
            fi
        done
    fi

    #=========================================================#
    # RUN EACH SEARCH ACTION FOR EACH INDIVIDUAL SEARCH TERM
    rm -f -- "$SME_PACKAGE_ERROR_MARKER"
    #=========================================================#

    if [ "$use_less" = true ] && [ "$PIPE_MODE" -eq 0 ]; then
        {
            for term in "${terms_to_search[@]}"; do
                for fn in "${actions[@]}"; do
                    "$fn" "$term"
                done
            done
        } | less -R
    else
        for term in "${terms_to_search[@]}"; do
            for fn in "${actions[@]}"; do
                "$fn" "$term"
            done
        done
    fi

    if [[ -f "$SME_PACKAGE_ERROR_MARKER" ]]; then
        local error_log_path="${SME_ERROR_LOG:-${XDG_STATE_HOME:-$HOME/.local/state}/showmeeverything/errors.log}"
        rm -f -- "$SME_PACKAGE_ERROR_MARKER"
        footer "" "Package-manager errors were logged to: $error_log_path"
    else
        footer
    fi
}

smecli "$@"
