import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_bin(pattern=''):
    if not os.path.isdir('/bin'): return
    for p in walk_entries('/bin'):
        if type_ok(p): yield from filter_results([p],pattern)
