import os
from .. import config
from ..output.filtering import filter_results
from .common import type_ok

def search_termux_prefix(pattern=''):
    prefix = os.environ.get('PREFIX', '')
    if not prefix or not os.path.isdir(prefix) or not os.path.isdir('/data/data/com.termux'):
        return
    for directory, dirs, files in os.walk(prefix):
        entries = list(files)
        if 'd' in (config.SME_TYPES or 'f').split(','):
            entries.extend(dirs)
        for name in entries:
            path = os.path.join(directory, name)
            if type_ok(path):
                yield from filter_results([path], pattern)
