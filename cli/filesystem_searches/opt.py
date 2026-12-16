import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_opt(pattern=''):
    if not os.path.isdir('/opt'): return
    for p in walk_entries('/opt'):
        if type_ok(p): yield from filter_results([p],pattern)
