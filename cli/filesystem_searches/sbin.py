import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_sbin(pattern=''):
    if not os.path.isdir('/sbin'): return
    for p in walk_entries('/sbin'):
        if type_ok(p): yield from filter_results([p],pattern)
