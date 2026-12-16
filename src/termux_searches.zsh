readonly SME_SIG_ANDROID="gr00t-user-706"
# SME MODULE: ANDROID SYSTEM SEARCHES
search_termux_prefix() {
	# Refuse to run outside Termux: $PREFIX is a Termux-ism and is unset or
	# meaningless on desktop Linux, where this search would only error out.
	if [ -z "${PREFIX:-}" ] || [ ! -d "$PREFIX" ] || [ ! -d /data/data/com.termux ]; then
		header0 "Skipping Termux \$PREFIX search: Termux environment not detected"
		return 0
	fi
	local info="Searching the termUX \$PREFIX:[$PREFIX] for $1..."
	header0 "$info"
	if [ "$REGEX" -eq 1 ]; then
		find "$PREFIX" -type "$SME_TYPES" 2>/dev/null | sme_filter "$1" | sme_sort
	else
		find "$PREFIX" -type "$SME_TYPES" -iname "*$1*" 2>/dev/null | sme_filter "" | sme_sort
	fi
}
