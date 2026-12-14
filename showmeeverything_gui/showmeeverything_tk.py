#!/usr/bin/env python3
# SME_SIGNATURE=gr00t-user-706
import tkinter as tk
from tkinter import scrolledtext
import subprocess
import threading
import shutil
import os
import shlex


# The CLI backend is configurable via SME_GUI_CLI. This is the Python GUI,
# so it pairs with the Python CLI (smecli2) by default.
SEARCH_SCRIPT = os.environ.get("SME_GUI_CLI")
if not SEARCH_SCRIPT:
    SEARCH_SCRIPT = shutil.which("smecli2") or shutil.which("showMeEverything")
if not SEARCH_SCRIPT:
    SEARCH_SCRIPT = "/usr/local/bin/smecli2"  # fallback

FLAG_GROUPS = {
    "ALL": ["--ALL", "-A"],
    "all": ["--all"],
    "aliases": ["--aliases", "-a"],
    "builtins": ["--builtins", "-b"],
    "command": ["--command", "-c"],
    "files": ["--files", "-F"],
    "functions": ["--functions", "-f"],
    "help": ["--help", "-h"],
    "home": ["--home", "-H"],
    "installed": ["--installed", "-i"],
    "manpages": ["--manpages", "--man", "-M"],
    "modules": ["--modules", "-m"],
    "not-installed": ["--not-installed", "-n"],
    "process": ["--process", "-x"],
    "packages": ["--packages", "-p", "--pkg"],
    "apt": ["--apt"],
    "pacman": ["--pacman"],
    "dnf": ["--dnf"],
    "zypper": ["--zypper"],
    "apk": ["--apk"],
    "apt-installed": ["--apt-installed"],
    "apt-not-installed": ["--apt-not-installed"],
    "apt-files": ["--apt-files"],
    "pacman-installed": ["--pacman-installed"],
    "pacman-not-installed": ["--pacman-not-installed"],
    "pacman-files": ["--pacman-files"],
    "dnf-installed": ["--dnf-installed"],
    "dnf-not-installed": ["--dnf-not-installed"],
    "dnf-files": ["--dnf-files"],
    "zypper-installed": ["--zypper-installed"],
    "zypper-not-installed": ["--zypper-not-installed"],
    "zypper-files": ["--zypper-files"],
    "apk-installed": ["--apk-installed"],
    "apk-not-installed": ["--apk-not-installed"],
    "apk-files": ["--apk-files"],
    "pkg-full": ["--pkg-full"],
    "include": ["--include"],
    "exclude": ["--exclude"],
    "path": ["--path", "-P"],
    "custom-path": ["--custom-path"],
    "systemd": ["--systemd", "-s"],
    "system": ["--system", "-R"],
    "excludeDotFiles": ["--excludeDotFiles", "--nodot"],
    "usr": ["--usr", "-U"],
    "etc": ["--etc", "-E"],
    "var": ["--var", "-V"],
    "opt": ["--opt", "-O"],
    "boot": ["--boot", "-B"],
    "lib": ["--lib", "-L"],
    "bin": ["--bin"],
    "sbin": ["--sbin"],
    "not-installed": ["--not-installed", "-n"],
    "environment": ["--environment", "--env", "-e"],
    "prefix": ["--prefix", "-t"],
    "less": ["--less"],
    "sort": ["--sort"],
    "pipe": ["--pipe"],
    "glob": ["--glob"],
    "type": ["--type"],
    "full-help": ["--full-help"],
    "version": ["-v", "--version"],
}
ALLOWED_ARGS = [arg for group in FLAG_GROUPS.values() for arg in group]
ARG_MAP = {arg: group[0] for group in FLAG_GROUPS.values() for arg in group}


def append_text(line):
    output_text.configure(state="normal")
    output_text.insert(tk.END, line)
    output_text.see(tk.END)
    output_text.update_idletasks()
    output_text.configure(state="disabled")


def run_search_thread(arg):
    try:
        parts = shlex.split(arg)
    except ValueError as e:
        append_text(f"Input parsing error: {e}\n")
        return
    if not parts:
        append_text("Please enter a search flag and optional search terms.\n")
        return

    # Friendly names are accepted for the first flag; all remaining flags and
    # terms are passed individually to the CLI, which performs each term search.
    first = parts[0]
    if first in ARG_MAP:
        parts[0] = ARG_MAP[first]
    # Enforce the allowlist on every flag token; tokens after "--" are search terms.
    for i, token in enumerate(parts):
        if token == "--":
            break
        if token.startswith("-") and token not in ALLOWED_ARGS:
            append_text(f"Error: flag not allowed by this GUI: {token}\nUse Help for available flags\n")
            return
    cmd = [SEARCH_SCRIPT, *parts]
    try:
        env = os.environ.copy()
        env["SMECLI_GUI_MODE"] = "1"

        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env
        )
        for line in process.stdout:
            append_text(line)
        for line in process.stderr:
            append_text(f" --- ERRORS ---\n{line}")
        process.wait()
    except Exception as e:
        append_text(f"Exception: {e}\n")


def run_search(event=None):
    arg = entry.get().strip()
    if not arg:
        output_text.configure(state="normal")
        output_text.delete(1.0, tk.END)
        output_text.insert(
            tk.END, "Please enter a Valid argument press the help button for more options\n"
        )
        output_text.configure(state="disabled")
        return
    output_text.configure(state="normal")
    output_text.delete(1.0, tk.END)
    output_text.configure(state="disabled")
    threading.Thread(target=run_search_thread, args=(arg,), daemon=True).start()


def run_help():
    threading.Thread(target=run_search_thread, args=("--help",), daemon=True).start()


# GUI setup
root = tk.Tk()
root.title("Show Me Everything")

tk.Label(root, text="Argument:").pack(padx=5, pady=5)
entry = tk.Entry(root, width=50)
entry.pack(padx=5, pady=5)
entry.bind("<Return>", run_search)
help_text = tk.Label(root, text="For a list of builtin flags press [Help].", fg="blue")
help_text.pack(padx=5, pady=5)

run_button = tk.Button(root, text="Search", command=run_search)
run_button.pack(padx=5, pady=5)
help_button = tk.Button(root, text="Help", command=run_help)
help_button.pack(padx=5, pady=5)

output_text = scrolledtext.ScrolledText(root, width=100, height=30)
output_text.pack(padx=5, pady=5, fill=tk.BOTH, expand=True)
output_text.configure(state="disabled")

root.mainloop()
