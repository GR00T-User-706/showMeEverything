# Tests. pytest auto-discovers files named test_*.py and functions named
# test_*. Plain `assert` statements: when one fails, pytest shows the actual
# vs expected values — that's why pytest beat unittest for most projects.

import learn_github
from learn_github.core import greet, slugify


def test_version_is_exposed():
    assert learn_github.__version__ == "0.1.0"


def test_greet_default():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_blank_name_falls_back():
    assert greet("   ") == "Hello, world!"


def test_greet_custom_punctuation():
    assert greet("Ada", punctuation="?") == "Hello, Ada?"


def test_slugify_basic():
    assert slugify("Learn GitHub & Python!") == "learn-github-python"


def test_slugify_collapses_dashes():
    assert slugify("  many   spaces _here_  ") == "many-spaces-here"


def test_slugify_empty_is_empty():
    assert slugify("!!!") == ""
