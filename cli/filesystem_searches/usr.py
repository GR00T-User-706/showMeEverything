import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_usr(pattern=''):
    if not os.path.isdir('/usr'): return
    for p in walk_entries('/usr'):
        if type_ok(p): yield from filter_results([p],pattern)
