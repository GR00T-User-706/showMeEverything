# __main__.py makes `python -m learn_github` work. When Python sees a -m flag
# it looks for a module named __main__ inside the package and runs it.
# Console-script entry points (pyproject.toml [project.scripts]) and -m are
# two doors into the same main().

from learn_github.cli import main

raise SystemExit(main())
