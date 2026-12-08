import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_var(pattern=''):
    if not os.path.isdir('/var'): return
    for p in walk_entries('/var'):
        if type_ok(p): yield from filter_results([p],pattern)
