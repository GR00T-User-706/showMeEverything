import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_sys(pattern=''):
    if not os.path.isdir('/sys'): return
    for p in walk_entries('/sys'):
        if type_ok(p): yield from filter_results([p],pattern)
