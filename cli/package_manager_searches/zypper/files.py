from ..backend import run_backend
from ...output.filtering import filter_results


def search_package_files_db(pattern=''):
    out = run_backend('zypper', 'file_database_search', pattern, ['rpm', '-qal'])
    yield from filter_results(out.splitlines(), pattern)
