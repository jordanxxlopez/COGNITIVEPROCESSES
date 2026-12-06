"""Split each notes PDF into numbered paragraph blocks, wording unchanged, bold kept as **..**.
Inline math letters that the PDF stores as separate blocks are put back into their line by position."""
import pymupdf, glob, os, json, re
OUT = os.path.dirname(os.path.abspath(__file__)) + '/notes'  # PDFs are read from ~/Downloads/<N>. NOTES ... Claude.pdf
ZW = '​‌‍﻿'
def chars_of_line(ln):
    cs = []
    for sp in ln['spans']:
        bold = bool(sp['flags'] & 16) or 'Bold' in sp['font']
        for c in sp['chars']:
            if c['c'] in ZW: continue
            cs.append({'c': c['c'], 'x0': c['bbox'][0], 'x1': c['bbox'][2], 'b': bold})
    return cs
def is_fragment(b):
    fonts = {sp['font'] for ln in b['lines'] for sp in ln['spans'] if ''.join(c['c'] for c in sp['chars']).strip()}
    lines = [''.join(c['c'] for c in chars_of_line(ln)) for ln in b['lines']]
    t = ' '.join(lines).strip()
    return bool(fonts) and not any(f.startswith('Georgia') for f in fonts) and len(t) <= 60
def line_text(cs):
    s = ''; openb = False; prevx = None
    for c in cs:
        ch = c['c']
        if prevx is not None and c['x0'] - prevx > 1.2 and not s.endswith(' ') and ch != ' ':
            s += ' '
        if ch.strip() and c['b'] != openb:
            if openb:
                stripped = s.rstrip(); s = stripped + '**' + s[len(stripped):]
            else:
                s += '**'
            openb = c['b']
        s += ch; prevx = c['x1']
    if openb:
        stripped = s.rstrip(); s = stripped + '**' + s[len(stripped):]
    return s
def tidy(s):
    s = re.sub(r'\*\*(\s*)\*\*', r'\1', s)
    s = re.sub(r'-(\s+)(?=[a-z])', '-', s) if False else s
    s = re.sub(r'\*\* \*\*', ' ', s)
    s = re.sub(r'  +', ' ', s)
    return s.strip()
def render(lines):
    s = ''
    for cs in lines:
        seg = line_text(cs)
        if not seg.strip(): continue
        if s and s.rstrip().rstrip('*').endswith('-') and not s.rstrip().rstrip('*').endswith(' -'): s = s.rstrip() + seg.lstrip()
        elif s: s = s.rstrip() + ' ' + seg.lstrip()
        else: s = seg
    return tidy(s)
def build(f):
    d = pymupdf.open(f); out = []
    for pno, p in enumerate(d):
        blocks = [b for b in p.get_text('rawdict')['blocks'] if b['type'] == 0]
        main = [b for b in blocks if not is_fragment(b)]
        frags = [b for b in blocks if is_fragment(b)]
        hosts = []  # (block, line index, y0, y1, chars)
        store = {}
        for bi, b in enumerate(main):
            store[bi] = []
            for li, ln in enumerate(b['lines']):
                cs = chars_of_line(ln); store[bi].append(cs)
                hosts.append((bi, li, ln['bbox'][1], ln['bbox'][3], ln['bbox'][0], ln['bbox'][2]))
        leftover = []
        for fb in frags:
            placed_all = True; placements = []
            for ln in fb['lines']:
                cs = chars_of_line(ln)
                if not cs: continue
                ym = (ln['bbox'][1] + ln['bbox'][3]) / 2
                # split fragment line into separate glyph groups by x gap, each placed into the host line it overlaps
                for c in cs:
                    if not c['c'].strip(): continue
                    best = None
                    for (bi, li, y0, y1, x0, x1) in hosts:
                        cy = (y0 + y1) / 2
                        if abs(cy - ym) < (y1 - y0) * 0.6 and x0 - 15 <= c['x0'] <= x1 + 15:
                            best = (bi, li); break
                    if best is None: placed_all = False; break
                    placements.append((best, c))
                if not placed_all: break
            if placed_all and placements:
                for (bi, li), c in placements:
                    L = store[bi][li]; k = 0
                    while k < len(L) and L[k]['x0'] < c['x0']: k += 1
                    nb = lambda j, step: next((L[i]['b'] for i in range(j, -1 if step < 0 else len(L), step) if L[i]['c'].strip()), False)
                    c = dict(c, b=nb(k - 1, -1) and nb(k, 1))
                    L.insert(k, c)
            else:
                leftover.append(fb)
        page_out = [{'page': pno + 1, 'x': round(b['bbox'][0]), 'y': b['bbox'][1], 'text': render(store[bi])} for bi, b in enumerate(main)]
        for fb in leftover:
            o = {'page': pno + 1, 'x': round(fb['bbox'][0]), 'y': fb['bbox'][1], 'text': render([chars_of_line(l) for l in fb['lines']]), 'display': True}
            k = next((i for i, m in enumerate(page_out) if m['y'] > o['y'] and not m.get('display')), len(page_out))
            page_out.insert(k, o)
        out.extend(page_out)
    return out
for f in sorted(glob.glob(os.path.expanduser('~/Downloads/*Claude.pdf'))):
    n = os.path.basename(f).split('.')[0]
    if not n.isdigit() or not 8 <= int(n) <= 17: continue
    raw = [o for o in build(f) if o['text']]
    blocks = []
    for o in raw:
        t = o['text'].replace('**', '').strip()
        if re.match(r'^(Course|Title of Lecture|Date|Professor):', t): o['kind'] = 'header'
        elif re.match(r'^Section \d+[:.]', t) and len(t.split()) < 20: o['kind'] = 'heading'
        elif t.lower() in ('[continue]', 'continue') or t.startswith('Continuing through the later slides'): o['kind'] = 'prompt'
        else: o['kind'] = 'text'
        blocks.append(o)
    # rejoin a paragraph that a page break or a line glitch split in two
    merged = []
    for o in blocks:
        if o['kind'] == 'text' and merged and merged[-1]['kind'] == 'text' and not merged[-1].get('display') \
           and not o.get('display') and len(merged[-1]['text'].split()) >= 8 and not re.search(r'[.?!”"):]\**$', merged[-1]['text']):
            prev = merged[-1]
            joined = prev['text'] + ' ' + o['text'].lstrip()
            joined = re.sub(r'(\w)-(\**) (\**)([a-z])', r'\1-\2\3\4', joined)
            prev['text'] = tidy(joined)
            continue
        merged.append(o)
    FIX = {'= 100 7': '7/100 = 0.7/10 < 1/10', '< 10 0.7': None, '10 1': None}
    merged = [dict(o, text=FIX[o['text']]) if o.get('display') and o['text'] in FIX else o for o in merged]
    merged = [o for o in merged if o['text'] is not None]
    k = 0
    for o in merged:
        if o['kind'] == 'text': k += 1; o['id'] = k
        o.pop('y', None)
    json.dump(merged, open(f'{OUT}/{n}.json', 'w'), indent=1, ensure_ascii=False)
    print(n, 'text blocks', k, 'display', sum(1 for o in merged if o.get('display')), 'headings', sum(o['kind'] == 'heading' for o in merged))
