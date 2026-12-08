import os
from .. import config
from ..output.filtering import filter_results
from .common import walk_entries,type_ok
def search_home_directory(pattern=''):
    home=os.path.expanduser('~')
    def dot(path): return config.EXCLUDE_DOTFILES and os.path.basename(path).startswith('.')
    for p in walk_entries(home,prune_dir=dot,skip_entry=dot):
        if type_ok(p): yield from filter_results([p],pattern)
