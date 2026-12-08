import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_etc(pattern=''):
    if not os.path.isdir('/etc'): return
    for p in walk_entries('/etc'):
        if type_ok(p): yield from filter_results([p],pattern)
