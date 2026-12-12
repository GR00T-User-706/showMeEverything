from types import SimpleNamespace

FLAGS={'--ALL':'all_aggressive','-A':'all_aggressive','--all':'all','--aliases':'aliases','-a':'aliases','--bin':'bin','--boot':'boot','-B':'boot','--builtins':'builtins','-b':'builtins','--command':'command','-c':'command','--environment':'environment','--env':'environment','-e':'environment','--etc':'etc','-E':'etc','--files':'files','-F':'files','--functions':'functions','-f':'functions','--home':'home','-H':'home','--installed':'installed','-i':'installed','--lib':'lib','-L':'lib','--manpages':'manpages','--man':'manpages','-M':'manpages','--modules':'modules','-m':'modules','--not-installed':'not_installed','-n':'not_installed','--process':'process','-x':'process','--packages':'packages','-p':'packages','--pkg':'packages','--path':'path','-P':'path','--sbin':'sbin','--systemd':'systemd','-s':'systemd','--system':'system','-R':'system','--usr':'usr','-U':'usr','--var':'var','-V':'var','--opt':'opt','-O':'opt'}
MODIFIERS={'--less':'less','--sort':'sort','--pipe':'pipe','--glob':'glob','--excludeDotFiles':'exclude_dotfiles','--nodot':'exclude_dotfiles'}

def parse_arguments(argv):
    values={k:False for k in set(FLAGS.values())}
    values.update({k:False for k in ('help','full_help','version','less','sort','pipe','glob','exclude_dotfiles')})
    values['type']='f'
    terms=[]; unknown=[]; stop=False; i=0
    while i<len(argv):
        arg=argv[i]
        if stop:
            terms.append(arg); i+=1; continue
        if arg=='--':
            stop=True; i+=1; continue
        if arg=='--type':
            i+=1
            values['type']=argv[i] if i<len(argv) else 'f'
            i+=1; continue
        if arg.startswith('--type='):
            values['type']=arg[len('--type='):]
            i+=1; continue
        if arg=='--full-help':
            values['full_help']=True; i+=1; continue
        if arg in ('-h','--help'):
            values['help']=True; i+=1; continue
        if arg in ('-v','--version'):
            values['version']=True; i+=1; continue
        if arg in FLAGS:
            values[FLAGS[arg]]=True; i+=1; continue
        if arg in MODIFIERS:
            values[MODIFIERS[arg]]=True; i+=1; continue
        if arg.startswith('-') and arg!='-':
            # Looks like a flag but matches nothing: keep it as a search term
            # (old behavior) but surface it so typos like --hrlp or imagined
            # flags like --apt are visible instead of silently swallowed.
            unknown.append(arg)
        terms.append(arg); i+=1
    return SimpleNamespace(**values,search_terms=terms), unknown
