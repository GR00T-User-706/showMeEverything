#!/data/data/com.termux/files/usr/bin/zsh
setopt pipefail

log_it() {
	local SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
	local LOG_LOCAL_DIR="$SCRIPT_DIR/.logs/updates"
	local LOG_SYSTEM_DIR="$HOME/.logs/showmeeverything/updates"
	local log_name="$(date +%F)-Update.log"
	if [[ ! -d "$LOG_LOCAL_DIR" ]]; then
		mkdir -p "$LOG_LOCAL_DIR"
	fi
	
	if [[ ! -d "$LOG_SYSTEM_DIR" ]]; then
		mkdir -p "$LOG_SYSTEM_DIR"
	fi
	
	{
		set_ver || exit $?
		build_pkg || exit $?
		update_repo || exit $?
		install_sme || exit $?
	} 2>&1 | tee -a "$LOG_LOCAL_DIR/$log_name" >> "$LOG_SYSTEM_DIR/$log_name"
}

set_ver() {
	svf sync --yes || return
	svf next --yes || return
}
build_pkg() {
	local REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

	if command -v termux-create-package >/dev/null 2>&1; then
		echo "attempting to build Termux package showmeeverything"
		if (cd "$REPO_ROOT" && termux-create-package ./showmeeverything-termux.yaml); then
			TCP_BUILD="success"
		else
			TCP_BUILD="failed"
		fi
	else
		TCP_BUILD="unavailable"
	fi

	if command -v makepkg >/dev/null 2>&1; then
		echo "attempting to build Arch CLI package showMeEverything-cli"
		if (cd "$REPO_ROOT/packaging/arch/cli" && makepkg); then
			ARCH_CLI_BUILD="success"
		else
			ARCH_CLI_BUILD="failed"
		fi

		if [[ "$ARCH_CLI_BUILD" == "success" ]]; then
			echo "attempting to build Arch GUI package showMeEverything-gui"
			if (cd "$REPO_ROOT/packaging/arch/gui" && makepkg); then
				ARCH_GUI_BUILD="success"
			else
				ARCH_GUI_BUILD="failed"
			fi
		else
			ARCH_GUI_BUILD="skipped"
			echo "Arch CLI build failed; skipping GUI build"
		fi

		if [[ "$ARCH_CLI_BUILD" == "success" ]] && [[ "$ARCH_GUI_BUILD" == "success" ]]; then
			ARCH_BUILD="success"
		else
			ARCH_BUILD="failed"
		fi
	else
		ARCH_CLI_BUILD="unavailable"
		ARCH_GUI_BUILD="skipped"
		ARCH_BUILD="unavailable"
	fi

	if [[ "$TCP_BUILD" != "success" ]] && [[ "$ARCH_BUILD" != "success" ]]; then
		echo "No package build succeeded (Termux: $TCP_BUILD, Arch: $ARCH_BUILD); skipping repository update and installation"
		return 1
	fi
}

update_repo() {
	local repo_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
	local commit_message="build: Termux ${TCP_BUILD}, Arch CLI ${ARCH_CLI_BUILD}, Arch GUI ${ARCH_GUI_BUILD}"
	local deb_name="showmeeverything-cli_$(<"$repo_root/VERSION")_all.deb"

	git pull || return
	git add -A -- . ':(exclude)showmeeverything-cli_*.deb' || return
	if [[ "$TCP_BUILD" == "success" ]]; then
		git add -- "$deb_name" || return
	fi
	git commit -m "$commit_message" || return
	git push || return
}

install_sme() {
	ver="$(cat ./VERSION)"
	apt install -y "./showmeeverything-cli_${ver}_all.deb" || return
}

log_it
