from types import SimpleNamespace

FLAGS = {
    '--ALL': 'all_aggressive', '-A': 'all_aggressive', '--all': 'all',
    '--aliases': 'aliases', '-a': 'aliases', '--bin': 'bin', '--boot': 'boot', '-B': 'boot',
    '--builtins': 'builtins', '-b': 'builtins', '--command': 'command', '-c': 'command',
    '--environment': 'environment', '--env': 'environment', '-e': 'environment',
    '--etc': 'etc', '-E': 'etc', '--files': 'files', '-F': 'files',
    '--functions': 'functions', '-f': 'functions', '--home': 'home', '-H': 'home',
    '--installed': 'installed', '-i': 'installed', '--lib': 'lib', '-L': 'lib',
    '--manpages': 'manpages', '--man': 'manpages', '-M': 'manpages',
    '--modules': 'modules', '-m': 'modules', '--not-installed': 'not_installed', '-n': 'not_installed',
    '--process': 'process', '-x': 'process', '--packages': 'packages', '-p': 'packages', '--pkg': 'packages',
    '--path': 'path', '-P': 'path', '--sbin': 'sbin', '--systemd': 'systemd', '-s': 'systemd',
    '--system': 'system', '-R': 'system', '--usr': 'usr', '-U': 'usr', '--var': 'var', '-V': 'var',
    '--opt': 'opt', '-O': 'opt', '--prefix': 'prefix', '-t': 'prefix', '--custom-path': 'custom_path',
}
MODIFIERS = {
    '--less': 'less', '--sort': 'sort', '--pipe': 'pipe', '--glob': 'glob',
    '--excludeDotFiles': 'exclude_dotfiles', '--nodot': 'exclude_dotfiles',
    '--pkg-full': 'pkg_full',
}
PACKAGE_FLAGS = {
    '--apt': 'apt', '--pacman': 'pacman', '--dnf': 'dnf',
    '--zypper': 'zypper', '--apk': 'apk',
}
PACKAGE_OPERATION_FLAGS = {
    f'--{manager}-{suffix}': (manager, operation)
    for manager in ('apt', 'pacman', 'dnf', 'zypper', 'apk')
    for suffix, operation in (
        ('installed', 'installed'),
        ('not-installed', 'not_installed'),
        ('files', 'files'),
    )
}


def parse_arguments(argv):
    values = {key: False for key in set(FLAGS.values())}
    values.update({key: False for key in (
        'help', 'full_help', 'version', 'less', 'sort', 'pipe', 'glob',
        'exclude_dotfiles', 'pkg_full',
    )})
    values['type'] = 'f'
    values['custom_path'] = None
    values['package_managers'] = []
    values['package_manager_operations'] = []
    values['include_patterns'] = []
    values['exclude_patterns'] = []
    terms = []
    unknown = []
    errors = []
    stop = False
    i = 0

    while i < len(argv):
        arg = argv[i]
        if stop:
            terms.append(arg)
            i += 1
            continue
        if arg == '--':
            stop = True
            i += 1
            continue
        if arg in ('--include', '--exclude'):
            if i + 1 >= len(argv) or argv[i + 1].startswith('--'):
                errors.append(f'{arg} requires a pattern argument')
                i += 1
                continue
            target = 'include_patterns' if arg == '--include' else 'exclude_patterns'
            values[target].append(argv[i + 1])
            i += 2
            continue
        if arg.startswith('--include=') or arg.startswith('--exclude='):
            option, pattern = arg.split('=', 1)
            target = 'include_patterns' if option == '--include' else 'exclude_patterns'
            values[target].append(pattern)
            i += 1
            continue
        if arg == '--type':
            i += 1
            if i >= len(argv) or argv[i].startswith('-'):
                errors.append('--type requires a type value')
            else:
                values['type'] = argv[i]
            i += 1
            continue
        if arg.startswith('--type='):
            values['type'] = arg[len('--type='):]
            i += 1
            continue
        if arg == '--custom-path':
            i += 1
            if i >= len(argv) or not argv[i] or argv[i].startswith('-'):
                errors.append('--custom-path requires a directory path argument')
            else:
                values['custom_path'] = argv[i]
            i += 1
            continue
        if arg == '--full-help':
            values['full_help'] = True
            i += 1
            continue
        if arg in ('-h', '--help'):
            values['help'] = True
            i += 1
            continue
        if arg in ('-v', '--version'):
            values['version'] = True
            i += 1
            continue
        if arg in PACKAGE_FLAGS:
            manager = PACKAGE_FLAGS[arg]
            if manager not in values['package_managers']:
                values['package_managers'].append(manager)
            i += 1
            continue
        if arg in PACKAGE_OPERATION_FLAGS:
            operation = PACKAGE_OPERATION_FLAGS[arg]
            values['package_manager_operations'].append(operation)
            i += 1
            continue
        if arg in FLAGS:
            values[FLAGS[arg]] = True
            i += 1
            continue
        if arg in MODIFIERS:
            values[MODIFIERS[arg]] = True
            i += 1
            continue
        if arg.startswith('-') and arg != '-':
            unknown.append(arg)
        terms.append(arg)
        i += 1

    return SimpleNamespace(**values, search_terms=terms), unknown, errors
