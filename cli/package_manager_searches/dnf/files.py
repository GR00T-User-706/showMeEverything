from ..backend import run_backend
from ... import config
from ...output.filtering import filter_results


def search_package_files_db(pattern=''):
    if config.REGEX or not pattern:
        out = run_backend('dnf', 'file_database_search', pattern, ['repoquery', '-l', '*'])
        yield from filter_results(out.splitlines(), pattern)
    else:
        out = run_backend('dnf', 'file_database_search', pattern, ['repoquery', '-f', f'*{pattern}*'])
        yield from out.splitlines()
