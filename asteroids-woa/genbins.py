ref = "Binaries/bale_b"
ext = "firmware/uefi_b"
out = "Binaries/asteroids"

modules = {}
import glob, os, re, shutil
for d in glob.glob(f"{ext}/**/file-*", recursive=True):
    g = os.path.basename(d)[5:].upper()
    if any(f.endswith(('pe', 'te', 'raw', 'depex')) for f in os.listdir(d)):
        modules[g] = d

missed = []; done=[]
for inf in glob.glob(f"{ref}/**/*.inf", recursive=True):
    rel = os.path.relpath(inf, ref)
    txt = open(inf).read()
    guid = re.search(r'FILE_GUID\s*=\s*(\S+)', txt).group(1).upper()
    if guid not in modules:
        missed.append(rel)
        continue
    src = modules[guid]
    dst = os.path.join(out, os.path.dirname(rel))
    os.makedirs(dst, exist_ok=True)
    new = txt
    def first(sfx):
        c = sorted(f for f in os.listdir(src) if f.endswith(sfx))
        return os.path.join(src, c[0]) if c else None
    for kind, fname in re.findall(r'^\s*(\w+)\|([^|\s]+)\|', txt, re.M):
        base = fname.replace('.patched', '')
        sfx = {
            'PE32': '.pe',
            'DEPEX': '.depex',
            'DXE_DEPEX': '.depex',
            'PEI_DEPEX': '.depex',
            'SMM_DEPEX': '.depex',
            'TE': '.te',
            'BIN': '.raw',
            'RAW': '.raw'
        }.get(kind)
        s = first(sfx) if sfx else None
        if s is None:
            print("WARN No section", kind , rel)
            continue
        shutil.copyfile(s, os.path.join(dst, base))
        new = new.replace(f'|{fname}|', f'|{base}|')
    open(os.path.join(out, rel), 'w').write(new)
    done.append(rel)

print("generated", len(done))
print("missing", *missed, sep='\n ')
