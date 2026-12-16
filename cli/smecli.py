#!/usr/bin/env python3
import os,sys,re,shutil,tempfile,termios,tty,subprocess
from . import config
from .help.help import show_help, show_full_help
from .search.arguments import parse_arguments
from .search.actions import action_names
from .search.search import execute

def pager(path):
    if not(sys.stdin.isatty() and sys.stdout.isatty()):
        with open(path,encoding='utf-8',errors='replace') as f: shutil.copyfileobj(f,sys.stdout)
        return
    rows=max(1,shutil.get_terminal_size((80,24)).lines-1); fd=sys.stdin.fileno(); old=termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        with open(path,encoding='utf-8',errors='replace') as f:
            buf=[]
            while True:
                while len(buf)<rows:
                    line=f.readline()
                    if not line: break
                    buf.append(line.rstrip('\n'))
                if not buf: break
                sys.stdout.write('\x1b[H\x1b[2J'+'\n'.join(buf)+'\n\x1b[7m-- SME pager -- q quit, Space page, Enter line --\x1b[0m'); sys.stdout.flush()
                k=os.read(fd,1)
                if k in (b'q',b'Q'): break
                buf=[] if k==b' ' else buf[1:]
    finally:
        termios.tcsetattr(fd,termios.TCSADRAIN,old); print()

def emit(actions,terms,use_pager,include_patterns=(),exclude_patterns=()):
    terms = terms or [""]
    live_pager = use_pager and sys.stdin.isatty() and sys.stdout.isatty() and shutil.which('less')
    fallback_pager = use_pager and sys.stdin.isatty() and sys.stdout.isatty() and not live_pager
    stream = tempfile.NamedTemporaryFile('w+',encoding='utf-8',delete=False) if fallback_pager else None
    path = stream.name if stream else None
    process = subprocess.Popen(['less','-R'],stdin=subprocess.PIPE,text=True) if live_pager else None
    output = stream if stream else (process.stdin if process else sys.stdout)
    try:
        for term in terms:
            for name,results in execute(actions,term,include_patterns,exclude_patterns):
                if not config.PIPE_MODE:
                    output.write('#=========================================================#\nSearching '+name+' for '+term+'...\n#=========================================================#\n')
                    output.flush()
                for result in results:
                    output.write(result+'\n')
                    output.flush()
        if not config.PIPE_MODE:
            output.write('#=========================================================#\n'+config.terminal_info()+'\n#=========================================================#\n')
            output.flush()
    except BrokenPipeError:
        pass
    finally:
        if process:
            try:
                process.stdin.close()
            except (BrokenPipeError, OSError):
                pass
            process.wait()
        if stream:
            stream.close()
        if fallback_pager:
            pager(path)
        if path:
            try: os.unlink(path)
            except OSError: pass

def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv); args,unknown,errors=parse_arguments(argv)
    if errors:
        for error in errors: print('smecli2: ERROR: '+error,file=sys.stderr)
        return 2
    if args.full_help: show_full_help(); return 0
    if args.help: show_help(); return 0
    if args.version:
        print('SME_VERSION: '+config.SME_VERSION); print('SME_SIGNATURE: '+config.SME_SIGNATURE); return 0
    flag_argv=argv[:argv.index('--')] if '--' in argv else argv
    broad={'--ALL','-A','--all','--system','-R'}
    if sum(x in flag_argv for x in broad)>1:
        print('WARNING: conflicting flags detected: ALL|all|system are mutually exclusive.',file=sys.stderr); return 1
    sme_types=args.type or 'f'
    if not re.fullmatch(r'[bcdflpsD]+(,[bcdflpsD]+)*',sme_types):
        print("smecli2: invalid --type value '%s' (allowed letters: b c d p f l s D, comma-separated)"%sme_types,file=sys.stderr); return 1
    config.SME_TYPES=sme_types
    config.CUSTOM_SEARCH_PATH=args.custom_path or None
    if config.CUSTOM_SEARCH_PATH and not os.path.isdir(config.CUSTOM_SEARCH_PATH):
        print('smecli2: ERROR: custom search path is not a directory: '+config.CUSTOM_SEARCH_PATH,file=sys.stderr)
        return 2
    config.PACKAGE_MANAGER_FILTERS=args.package_managers
    actions=action_names(argv)
    broad_mode=any(flag in flag_argv for flag in ('--ALL','-A','--all'))
    if broad_mode:
        allowed={'environment','path','command','builtins','aliases','functions','manpages','systemd','process','modules','packages','installed','files','not_installed','home','system','prefix'}
        rejected=[name for name in actions if name not in allowed]
        if rejected:
            print('smecli2: when using --all/--ALL, custom searches and non-group actions are not allowed alongside.',file=sys.stderr)
            return 1
    if args.package_managers or args.package_manager_operations:
        from .package_manager_searches.detection import get_package_managers
        selected_managers=config.PACKAGE_MANAGER_FILTERS
        config.PACKAGE_MANAGER_FILTERS=[]
        available=get_package_managers()
        config.PACKAGE_MANAGER_FILTERS=selected_managers
        requested=set(args.package_managers) | {manager for manager, _ in args.package_manager_operations}
        missing=sorted(requested - set(available))
        if missing:
            print('smecli2: requested package manager(s) unavailable: '+', '.join(missing),file=sys.stderr)
            return 2
    if not actions:
        print('smecli2: No search flags given'); print('smecli2: for more information try [smecli2 --help]'); return 1
    config.PIPE_MODE=args.pipe; config.COLOR_MODE=not args.pipe; config.REGEX=not args.glob; config.SORT_MODE=args.sort; config.EXCLUDE_DOTFILES=args.exclude_dotfiles; config.INCLUDE_MOUNTS=args.include_mounts
        print('smecli2: No search flags given',file=sys.stderr); print('smecli2: for more information try [smecli2 --help]',file=sys.stderr); return 1
    config.PIPE_MODE=args.pipe; config.COLOR_MODE=not args.pipe; config.REGEX=not args.glob; config.SORT_MODE=args.sort; config.EXCLUDE_DOTFILES=args.exclude_dotfiles
    terms=list(args.search_terms)+list(unknown)
    if unknown:
        print('smecli2: WARNING: unknown option(s) '+' '.join(unknown)+' treated as search term(s); for valid flags try [smecli2 --help]',file=sys.stderr)
    try: emit(actions,terms,args.less and not args.pipe,args.include_patterns,args.exclude_patterns)
    except KeyboardInterrupt: print('smecli2: interrupted',file=sys.stderr); return 130
    except Exception as exc: print('smecli2: '+str(exc),file=sys.stderr); return 1
    from .package_manager_searches.backend import diagnostics
    errors_logged, error_log = diagnostics()
    if errors_logged and not config.PIPE_MODE:
        print(f'Package-manager errors were logged to: {error_log}', file=sys.stderr)
    return 0

if __name__=='__main__': sys.exit(main())
