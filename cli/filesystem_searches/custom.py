import os
from .. import config
from ..output.filtering import filter_results
from .common import type_ok

def search_custom_path(pattern=''):
    root = config.CUSTOM_SEARCH_PATH
    if not root or not os.path.isdir(root):
        raise ValueError(f"custom search path is missing or is not a directory: {root or ''}")
    for directory, dirs, files in os.walk(root):
        if config.EXCLUDE_DOTFILES:
            dirs[:] = [name for name in dirs if not name.startswith('.')]
            files = [name for name in files if not name.startswith('.')]
        entries = list(files)
        if 'd' in (config.SME_TYPES or 'f').split(','):
            entries.extend(dirs)
        for name in entries:
            path = os.path.join(directory, name)
            if type_ok(path):
                yield from filter_results([path], pattern)
