"""Convert a pvbrain2.yaml with one package key per device into the single pvbrain2_packages list format.

Usage: python convert_packages.py old.yaml > pvbrain2.yaml
"""
import re, sys, pathlib

src = pathlib.Path(sys.argv[1]).read_text().splitlines()
start = next(i for i, l in enumerate(src) if l.rstrip() == 'packages:')
head, body = src[:start], src[start + 1:]
SPECIAL = {'url', 'ref', 'refresh', 'files', 'vars', 'file'}
blocks, pending = [], []          # block: dict(active, file, vars[(k,v|None heading)], lead)
cur = None


def indent_of(l):
    m = re.match(r'^(\s*)(#\s*)?', l)
    return len(m.group(0))


def heading(l):
    return re.sub(r'#+', '', l).strip()


for l in body:
    s = l.strip()
    if not s:
        continue
    active = not s.startswith('#')
    if '###' in s and not re.match(r'^(#\s*)?\w+:', s):
        pending.append(heading(l))
        continue
    if s.startswith('#') and re.match(r'^#\s*#', s):     # '# # url: ...' old commented remote lines
        continue
    m = re.match(r'^(?:#\s*)?-\s*path:\s*(\S+)', s)
    if m:
        cur['file'] = m.group(1).strip('\'"'); continue
    m = re.match(r'^(?:#\s*)?file:\s*(\S+)', s)
    if m:
        cur['file'] = m.group(1).strip('\'"'); continue
    m = re.match(r'^(?:#\s*)?([A-Za-z0-9_]+):\s*(.*?)\s*$', s)
    if not m:
        continue
    k, v = m.groups()
    col = indent_of(l)
    if k in SPECIAL:
        continue
    if col <= 5 and (v == '' or v == '!include'):
        cur = {'active': active, 'local': active and v == '!include', 'file': None, 'vars': [], 'lead': pending, 'key': k}
        pending = []
        blocks.append(cur)
    else:
        for h in pending:
            cur['vars'].append((None, h))
        pending = []
        cur['vars'].append((k, v))
trail = pending


def norm(b):
    d = {k: re.sub(r'\s+#.*$', '', v).strip() for k, v in b['vars'] if k}
    return (b['file'], tuple(sorted(d.items())))


active_sigs = {norm(b) for b in blocks if b['active']}
out = head + ['packages:', '']
for b in blocks:
    if b['local']:
        for h in b['lead']:
            out += [f'  ############ {h} ############']
        out += [f'  {b["key"]}: !include', f'    file: {b["file"]}']
        if b['vars']:
            out.append('    vars:')
        out += [f'      {k}: {v}' if k else f'      ############ {v} ############' for k, v in b['vars']]
        out.append('')
out += ['  pvbrain2_packages:', '    url: https://github.com/SeByDocKy/pvbrain2',
        '    ref: main', '    refresh: 0s', '    files:']
dropped = 0
for b in blocks:
    if b['local']:
        continue
    if not b['active'] and norm(b) in active_sigs:
        dropped += 1
        continue
    pre = '      ' + ('' if b['active'] else '# ')
    for h in b['lead']:
        out += ['', f'      ############ {h} ############']
    out.append(f'{pre}- path: {b["file"]}')
    if b['vars']:
        out.append(f'{pre}  vars:')
    for k, v in b['vars']:
        if k is None:
            out.append(f'{pre}    ############ {v} ############')
        else:
            out.append(f'{pre}    {k}: {v}'.rstrip() if v else f'{pre}    {k}:')
for h in trail:
    out += ['', f'      ############ {h} ############']
sys.stdout.write('\n'.join(out) + '\n')
sys.stderr.write(f'{len(blocks)} blocks, {sum(b["active"] for b in blocks)} active, {dropped} duplicate commented dropped\n')
