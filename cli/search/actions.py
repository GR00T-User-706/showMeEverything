from .arguments import FLAGS, PACKAGE_FLAGS, PACKAGE_OPERATION_FLAGS

AGGRESSIVE = [
    'environment', 'path', 'command', 'builtins', 'aliases', 'functions',
    'manpages', 'systemd', 'process', 'modules', 'packages', 'installed',
    'files', 'not_installed', 'home', 'system', 'prefix',
]
BROAD = [
    'environment', 'path', 'command', 'builtins', 'aliases', 'functions',
    'manpages', 'systemd', 'process', 'packages', 'installed', 'files',
    'not_installed', 'home',
]
PACKAGE_ACTIONS = ('packages', 'installed', 'not_installed', 'files')


def action_names(argv):
    flag_argv = argv[:argv.index('--')] if '--' in argv else argv
    if '--ALL' in flag_argv or '-A' in flag_argv:
        out = AGGRESSIVE[:]
    elif '--all' in flag_argv:
        out = BROAD[:]
    else:
        out = []

    if '--pkg-full' in flag_argv:
        out.extend(PACKAGE_ACTIONS)

    for arg in flag_argv:
        if arg in ('--ALL', '-A', '--all', '--pkg-full'):
            continue
        if arg in PACKAGE_OPERATION_FLAGS:
            manager, operation = PACKAGE_OPERATION_FLAGS[arg]
            action = f'{manager}_{operation}'
            if action not in out:
                out.append(action)
            continue
        if arg in FLAGS and FLAGS[arg] not in out:
            out.append(FLAGS[arg])

    has_package_action = any(
        action in PACKAGE_ACTIONS or action.split('_', 1)[-1] in PACKAGE_ACTIONS
        for action in out
    )
    if any(arg in PACKAGE_FLAGS for arg in flag_argv) and not has_package_action:
        out.append('packages')

    # Preserve order while ensuring each action runs only once.
    return list(dict.fromkeys(out))
