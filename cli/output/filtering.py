import re
from .. import config


def _match_clause(value, pattern):
    if not pattern:
        return True
    if config.REGEX:
        return re.search(pattern, value, re.IGNORECASE) is not None
    return pattern.casefold() in value.casefold()


def matches(value, pattern):
    """Match one regex (default) or literal substring (--glob) pattern."""
    return _match_clause(value, pattern)


def filter_results(items, pattern='', include_patterns=(), exclude_patterns=()):
    """Apply the search pattern, every include (AND), and every exclude (AND NOT)."""
    includes = tuple(p for p in include_patterns if p)
    excludes = tuple(p for p in exclude_patterns if p)
    for item in items:
        if pattern and not _match_clause(item, pattern):
            continue
        if any(not _match_clause(item, include) for include in includes):
            continue
        if any(_match_clause(item, exclude) for exclude in excludes):
            continue
        yield item
