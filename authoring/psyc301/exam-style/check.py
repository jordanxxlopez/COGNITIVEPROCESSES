#!/usr/bin/env python3
"""Check exam-style problem files. Usage: check.py cNN | all"""
import json, re, sys, pathlib, collections, difflib, os
TARGET = int(os.environ.get('TARGET', '40'))
HERE = pathlib.Path(__file__).parent
PROSE = ('stem', 'explain', 'topic')
BANNED = [(r'\bet al\b', 'et al.'), (r'coworker', 'coworkers'), (r'&', '&'), (r'\bslides?\b', 'slide'),
          (r'\blectures?\b', 'lecture'), (r'professor', 'professor'), (r'textbook', 'textbook'),
          (r'\bthe notes\b', 'the notes'), (r'\bthe course\b', 'the course'),
          (r'\b(the|a|this|that|whole|full|bigger|same) picture\b', 'picture as noun'), (r'pictured', 'pictured')]
HIS = ["fit in the sentence", "fell off the table", "scuba", "rhyme with train", "pig is a mammal",
       "pig is an animal", "D, F, 3", "canary can sing", "canary has skin"]
def prose_issues(where, s, allow_colon=False):
    out = []
    t = re.sub(r'[“"][^”"]*[”"]', '', s)  # quoted text may have anything
    if not allow_colon and re.search(r'[:;]', t): out.append(f'{where}: colon/semicolon')
    if re.search(r'[—–]|\s-\s|->|→', t): out.append(f'{where}: dash/arrow')
    for p, name in BANNED:
        if re.search(p, s, re.I): out.append(f'{where}: banned "{name}"')
    return out
def check(name):
    f = HERE / 'problems' / f'{name}.json'
    notes = (HERE / 'notes' / f'{name}.md').read_text()
    notes_flat = re.sub(r'\*\*', '', notes)
    data = json.loads(f.read_text())
    issues, pos, longest, ids = [], collections.Counter(), 0, set()
    diffs = collections.Counter()
    for i, q in enumerate(data):
        w = q.get('id', f'#{i}')
        for k in ('id', 'collection', 'difficulty', 'move', 'topic', 'stem', 'options', 'correct', 'explain', 'traps'):
            if k not in q: issues.append(f'{w}: missing {k}')
        if w in ids: issues.append(f'{w}: duplicate id')
        ids.add(w)
        if q.get('collection') != name[1:]: issues.append(f'{w}: collection should be {name[1:]}')
        d = q.get('difficulty', 0)
        if not (isinstance(d, int) and 1 <= d <= 10): issues.append(f'{w}: difficulty 1-10')
        diffs['2-4' if d <= 4 else '5-6' if d <= 6 else '7-8' if d <= 8 else '9-10'] += 1
        o = q.get('options', [])
        if len(o) != 4 or len(set(x.strip().lower() for x in o)) != 4: issues.append(f'{w}: need 4 distinct options')
        c = q.get('correct')
        if not isinstance(c, int) or not 0 <= c <= 3: issues.append(f'{w}: correct 0-3'); continue
        pos[c] += 1
        if o and len(o[c]) == max(len(x) for x in o) and len(o[c]) > 1.15 * sorted(len(x) for x in o)[-2]: longest += 1
        tr = q.get('traps', {})
        if set(tr) != {str(j) for j in range(4) if j != c}: issues.append(f'{w}: traps must cover each wrong option')
        for k in PROSE: issues += prose_issues(f'{w}.{k}', str(q.get(k, '')), allow_colon=False)
        for k, v in tr.items(): issues += prose_issues(f'{w}.traps.{k}', v)
        for j, x in enumerate(o):
            for p, nm in BANNED:
                if re.search(p, x, re.I): issues.append(f'{w}.options[{j}]: banned "{nm}"')
        blob = ' '.join([q.get('stem', '')] + o)
        for h in HIS:
            if h.lower() in blob.lower(): issues.append(f'{w}: reuses posted item wording "{h}"')
        if re.search(r'\?\s*$', q.get('explain', '')): issues.append(f'{w}: rhetorical question in explain')
        # researcher (year) must appear in notes
        text = ' '.join([q.get('stem', ''), q.get('explain', '')] + o + list(tr.values()))
        for m in re.finditer(r"([A-Z][A-Za-z’'\-]+)(?:,? (?:and|&) [A-Z][A-Za-z’'\-]+)*(?:’s| and colleagues(?:’)?)? \((\d{4})\)", text):
            nm, yr = m.group(1), m.group(2)
            if not re.search(re.escape(nm) + r'[^()]{0,80}\(?' + yr, notes_flat) and yr not in notes_flat:
                issues.append(f'{w}: {nm} ({yr}) not found in notes')
            elif not re.search(re.escape(nm), notes_flat):
                issues.append(f'{w}: {nm} not found in notes')
    stems = [(q.get('id'), re.sub(r'\W+', ' ', q.get('stem', '').lower())) for q in data]
    for a in range(len(stems)):
        for b in range(a + 1, len(stems)):
            if difflib.SequenceMatcher(None, stems[a][1], stems[b][1]).ratio() > 0.75:
                issues.append(f'{stems[b][0]}: stem too close to {stems[a][0]}')
    n = len(data)
    if n != TARGET: issues.append(f'need exactly {TARGET} problems, have {n}')
    if n:
        if max(pos.values()) > 0.4 * n + 1: issues.append(f'answer positions unbalanced {dict(pos)}')
        if longest > 0.35 * n: issues.append(f'correct option is clearly longest in {longest}/{n}')
        hard = diffs['7-8'] + diffs['9-10']
        if hard < 0.3 * n: issues.append(f'too few hard (7+) problems {dict(diffs)}')
    print(f'{name}: {n} problems, difficulty {dict(diffs)}, positions {dict(pos)}, issues {len(issues)}')
    for x in issues: print('  ', x)
    return len(issues)
if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else 'all'
    names = sorted(p.stem for p in (HERE / 'problems').glob('c*.json')) if arg == 'all' else [arg]
    sys.exit(1 if sum(check(n) for n in names) else 0)
