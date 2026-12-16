import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_boot(pattern=''):
    if not os.path.isdir('/boot'): return
    for p in walk_entries('/boot'):
        if type_ok(p): yield from filter_results([p],pattern)
