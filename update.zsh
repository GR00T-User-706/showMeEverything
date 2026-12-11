#!/data/data/com.termux/files/usr/bin/zsh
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
		set_ver
		build_pkg
		update_repo
		install_sme
	} 2>&1 | tee -a "$LOG_LOCAL_DIR/$log_name" >> "$LOG_SYSTEM_DIR/$log_name"
}

set_ver() {
	svf sync --yes || return
	svf next --yes || return
}
build_pkg() {
	if command -v termux-create-package; then
		termux-create-package ./showmeeverything-termux.yaml || TCP_BUILD="failed"
		TCP_BUILD="success"
	fi
	if command -v makepkg; then
		makepkg ./packaging/arch/{cli,gui}/PKGBUILD || ARCH_BUILD="failed"
		ARCH_BUILD="success"
	fi
	if [[ "$ARCH_BUILD" == "failed" ]] && [[ "$TCP_BUILD" == "failed" ]]; then
		echo "both builds failed exit code 1" && exit 1
	fi
}

update_repo() {
	
	git pull || return
	git add . || return
	git commit -m "build: generated new packages" || return
	git push || return
}

install_sme() {
	ver="$(cat ./VERSION)"
	apt install -y "./showmeeverything-cli_${ver}_all.deb" || return
}

log_it
