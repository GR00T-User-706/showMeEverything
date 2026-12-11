# __init__.py marks this directory as an importable Python package.
# Convention: keep it light — expose the public API only.

from learn_github.core import greet, slugify

__all__ = ["greet", "slugify"]
__version__ = "0.1.0"
