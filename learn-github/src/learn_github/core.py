# core.py — the "business logic". Deliberately tiny so the focus stays on
# the project files around it, not the code inside it.
#
# Docstrings (the triple-quoted strings below) are documentation that lives
# WITH the code: `help(greet)` in a REPL, or the `?` tooltip in an editor,
# reads exactly this text. See docs/documentation.md for where docstrings fit
# next to README and docs/ pages.

_WHITESPACE_TO_DASH = str.maketrans({c: "-" for c in " \t_"})


def greet(name: str, punctuation: str = "!") -> str:
    """Return a friendly greeting.

    Args:
        name: Who to greet. Blank/whitespace names get a generic fallback.
        punctuation: Trailing mark, defaults to an exclamation point.

    Returns:
        The greeting, e.g. ``"Hello, Ada!"``.
    """
    cleaned = name.strip() or "world"
    return f"Hello, {cleaned}{punctuation}"


def slugify(text: str) -> str:
    """Turn arbitrary text into a URL/branch-safe slug.

    >>> slugify("Learn GitHub & Python!")
    'learn-github-python'
    """
    lowered = text.lower()
    dashed = lowered.translate(_WHITESPACE_TO_DASH)
    kept = "".join(c for c in dashed if c.isalnum() or c == "-")
    # Collapse runs of dashes, then trim them from both ends.
    parts = [p for p in kept.split("-") if p]
    return "-".join(parts)
