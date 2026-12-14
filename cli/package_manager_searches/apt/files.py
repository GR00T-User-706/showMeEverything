from ..backend import run_backend
from ... import config
from ...output.filtering import filter_results


def search_package_files_db(pattern=''):
    if config.REGEX or not pattern:
        out = run_backend('apt', 'file_ownership_search', pattern, ['dpkg', '-S', '*'])
        yield from filter_results(out.splitlines(), pattern)
    else:
        out = run_backend('apt', 'file_ownership_search', pattern, ['dpkg', '-S', f'*{pattern}*'])
        yield from out.splitlines()
