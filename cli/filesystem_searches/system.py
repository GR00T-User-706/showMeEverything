import os
from ..output.filtering import filter_results
from .common import walk_entries,type_ok

ROOTS=(
    '/bin',
    '/boot',
    '/dev',
    '/etc',
    '/home',
    '/lib',
    '/lib64',
    '/mnt',
    '/opt',
    '/proc',
    '/run',
    '/sbin',
    '/srv',
    '/sys',
    '/tmp',
    '/usr',
    '/var',
)

def search_system_dirs(pattern=''):
    for root in ROOTS:
        if not os.path.isdir(root):
            continue
        for p in walk_entries(root):
            if type_ok(p):
                yield from filter_results([p], pattern)
