import os
from ..output.filtering import filter_results
from ..filesystem_searches.common import walk_entries,type_ok
def search_path(pattern=''):
    for d in os.environ.get('PATH','').split(os.pathsep):
        if not os.path.isdir(d): continue
        for p in walk_entries(d):
            if type_ok(p): yield from filter_results([p],pattern)
