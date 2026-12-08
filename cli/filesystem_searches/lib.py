import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_lib(pattern=''):
    if not os.path.isdir('/lib'): return
    for p in walk_entries('/lib'):
        if type_ok(p): yield from filter_results([p],pattern)
