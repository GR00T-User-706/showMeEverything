import os
import stat

from .. import config

_TYPE_CHECKS = {
    'b': stat.S_ISBLK,
    'c': stat.S_ISCHR,
    'd': stat.S_ISDIR,
    'p': stat.S_ISFIFO,
    'f': stat.S_ISREG,
    'l': stat.S_ISLNK,
    's': stat.S_ISSOCK,
}


def active_types():
    letters = (config.SME_TYPES or 'f').split(',')
    letters = [c for c in letters if c in _TYPE_CHECKS or c == 'D']
    return letters or ['f']


def type_ok(path):
    try:
        mode = os.lstat(path).st_mode
    except OSError:
        return False
    for c in active_types():
        if c != 'D' and _TYPE_CHECKS[c](mode):
            return True
    return False


def walk_entries(root, prune_dir=None, skip_entry=None):
    for directory, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x != '.cache' and not (prune_dir and prune_dir(os.path.join(directory, x)))]
        for name in files:
            path = os.path.join(directory, name)
            if skip_entry and skip_entry(path):
                continue
            yield path
        if 'd' in active_types():
            for name in dirs:
                yield os.path.join(directory, name)
