# cli.py — command-line entry point. Named in pyproject.toml under
# [project.scripts]: installing this package puts a `learn-github` command on
# your PATH that runs main() below. This is exactly how pip, ruff and pytest
# expose their own CLIs.

import argparse
import sys

from learn_github.core import greet, slugify


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="learn-github",
        description="Tiny demo CLI for the Learn GitHub playground.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    greet_parser = sub.add_parser("greet", help="Print a greeting.")
    greet_parser.add_argument("name", nargs="?", default="world")

    slug_parser = sub.add_parser("slugify", help="Slugify text from args or stdin.")
    slug_parser.add_argument("text", nargs="*")

    args = parser.parse_args(argv)

    if args.command == "greet":
        print(greet(args.name))
        return 0

    if args.command == "slugify":
        text = " ".join(args.text) if args.text else sys.stdin.read()
        print(slugify(text))
        return 0

    parser.error(f"unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
