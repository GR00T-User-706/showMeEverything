from ..backend import run_backend
from ...output.filtering import filter_results

def search_package_files_db(pattern=''):
    out = run_backend('pacman', 'file_database_search', pattern, ['pacman', '-Fx', '.*'])
    yield from filter_results(out.splitlines(), pattern)
