from ..backend import run_backend
from ...output.filtering import filter_results


def search_package_files_db(pattern=''):
    out = run_backend('apk', 'file_database_search', pattern, ['apk', 'info', '-L'])
    yield from filter_results(out.splitlines(), pattern)
