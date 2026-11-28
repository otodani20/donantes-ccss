import re, json, sys

src, out = sys.argv[1], sys.argv[2]
raw = open(src, encoding='utf-8').read().split('\n')

HDR = ('CAJA COSTARRICENSE', 'GERENCIA MÉDICA', 'DIRECCIÓN DE DESARROLLO', 'ÁREA DE REGULACIÓN',
       'COORDINACIÓN NACIONAL DE LABORATORIO', 'LINEAMIENTO PARA LA SELECCIÓN DE DONANTES DE SANGRE',
       'L.GM.DDSS.ARSDT.LC 13102021')
lines = []  # (text, filepage)
pg = 0
for l in raw:
    s = l.strip()
    m = re.match(r'^=====PAG (\d+)=====$', s)
    if m:
        pg = int(m.group(1)); continue
    if re.match(r'^Página \d+ de \d+$', s) or any(s.startswith(h) for h in HDR):
        continue
    lines.append((s, pg))

# TOC: number -> title start
toc = {}
toclines = [s for s, pp in lines if 3 <= pp <= 11]
for k, s in enumerate(toclines):
    m = re.match(r'^(\d+(?:\.\d+)*)\.?\s*(.*)$', s)
    if m and re.match(r'^\d+(\.\d+)*\.?$', s.split(' ')[0]):
        rest = m.group(2) or (toclines[k+1] if k+1 < len(toclines) else '')
        rest = re.sub(r'\s*\.{3,}.*$', '', rest).strip()
        if rest and not rest[0].isdigit():
            toc[m.group(1)] = rest[:14]

body = [(s, p) for s, p in lines if 12 <= p <= 90]  # up to end of Anexo 1 (file page ~90)

def is_entry(s):
    if not s.endswith(':') or len(s) < 4:
        return False
    head = s.split('(')[0].rstrip(': ')
    letters = [c for c in head if c.isalpha()]
    return len(letters) >= 3 and all(c.isupper() for c in letters)

secs, cur, group = [], None, 'General'
i = 0
while i < len(body):
    s, p = body[i]
    title = None
    m1 = re.match(r'^(\d+(?:\.\d+)*)\.?$', s)
    m2 = re.match(r'^(\d+(?:\.\d+)*)\.?\s+(\S.*)$', s)
    if m1 and m1.group(1) in toc and i + 1 < len(body) and body[i + 1][0].startswith(toc[m1.group(1)][:10]):
        title = m1.group(1) + ' ' + body[i + 1][0]; i += 1
    elif m2 and m2.group(1) in toc and m2.group(2).startswith(toc[m2.group(1)][:10]) and len(s) < 130 and '.' in m2.group(1) + '.' and not (group == 'Anexo' and not m2.group(1).startswith('13')):
        title = s
    if title:
        num = title.split()[0]
        if num.startswith('6.4'):
            group = 'Criterios A–Z'
        elif num.split('.')[0] in ('7', '8', '9', '10', '11', '12'):
            group = 'Final'
        elif num.startswith('13'):
            group = 'Anexo'
        cur = {'t': title, 'g': 'General' if group in ('General', 'Criterios A–Z') and not num.startswith('6.4') else group, 'p': [], 'pg': [p]}
        if num.startswith('6.4'): cur['g'] = 'General'
        secs.append(cur); i += 1; continue
    if group == 'Criterios A–Z' and is_entry(s):
        cur = {'t': s.rstrip(': ').strip(), 'g': 'Criterios A–Z', 'p': [], 'pg': [p]}
        secs.append(cur); i += 1; continue
    if cur is not None:
        cur['p'].append(s)
        if p not in cur['pg']: cur['pg'].append(p)
    i += 1

BUL = ('•', '-', '▪', 'o', '', '➢', '✓', '', '●')
def blocks(ls):
    res, buf = [], None
    for s in ls:
        if s == '':
            if buf: res.append(buf); buf = None
            continue
        if s in BUL:
            if buf: res.append(buf)
            buf = {'b': 1, 'x': ''}; continue
        if s[:2] in ('• ', '- ', '● '):
            if buf: res.append(buf)
            buf = {'b': 1, 'x': s[2:]}; continue
        if buf is None: buf = {'b': 0, 'x': s}
        else: buf['x'] = (buf['x'] + ' ' + s).strip()
    if buf: res.append(buf)
    return [b for b in res if b['x']]

data = []
for s in secs:
    bl = blocks(s['p'])
    if not bl: continue
    data.append({'t': s['t'], 'g': s['g'], 'pg': s['pg'],
                 'b': [[b['b'], re.sub(r'\s{2,}', ' ', b['x'])] for b in bl]})

json.dump(data, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
sys.stdout.reconfigure(encoding='utf-8')
print(len(data), 'secciones')
for d in data:
    if d['g'] != 'Criterios A–Z':
        print(d['g'], '|', d['t'][:80], '|', d['pg'])
print(sum(1 for d in data if d['g'] == 'Criterios A–Z'), 'criterios A-Z')
