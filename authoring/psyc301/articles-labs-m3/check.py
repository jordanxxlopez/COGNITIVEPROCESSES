"""Check one Collection 19 page file (rules in BRIEF.md).
Usage: python3 -B authoring/psyc301/articles-labs-m3/check.py 07   (or 'all')"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / 'version29'))
import check_v29
FILLER = check_v29.FILLER
BANNED = ['slide', 'lecture', 'professor', 'coworkers', 'et al', 'need not', 'pictured', 'thus', 'hence', 'this shows',
          'this illustrates', 'this demonstrates', 'as you can see', 'remember that', 'in other words', 'the key point',
          'the picture', 'a picture', 'picture of', 'we start with', 'we now turn']
VERSIONS = ['v20', 'v21', 'v22', 'r20', 'r21', 'r22', 'v23', 'v24', 'v30', 'v31']


def flat(blocks):
    return ' '.join(b['text'] + ' ' + ' '.join(b['children']) for b in blocks)


def issues(n):
    p = HERE / 'pages' / f'{int(n):02d}.json'
    if not p.exists(): return [('missing', str(p))]
    d = json.loads(p.read_text()); bad = []
    for k in ['page', 'title', 'kind', 'original', 'media', 'questions', 'qa', 'remember', 'card'] + VERSIONS:
        if k not in d: bad.append(('missing field', k))
    if bad: return bad
    if d['page'] != int(n): bad.append(('page number', d['page']))
    if 'et al' in d['title']: bad.append(('title uses et al.',))
    if len(d['original']) < 2: bad.append(('original needs 2 to 4 bullets',))
    for v in VERSIONS:
        blocks = d[v]
        if not blocks or not all(isinstance(b, dict) and set(b) == {'text', 'children'} for b in blocks):
            bad.append((v, 'blocks must be {text, children}')); continue
        t = flat(blocks)
        if re.search(r'[:;—–→]', t): bad.append((v, 'colon/semicolon/dash/arrow', re.findall(r'.{0,25}[:;—–→].{0,10}', t)[:2]))
        if t.count('**') % 2: bad.append((v, 'unbalanced bold'))
        for run in re.findall(r'\*\*(.+?)\*\*', t):
            if len(run.split()) > 8: bad.append((v, 'bold run over 8 words', run[:50]))
        for w in BANNED:
            if re.search(r'\b' + re.escape(w) + r'\b', t, re.I): bad.append((v, 'banned', w))
        if re.search(r'\?', t): bad.append((v, 'question mark (no rhetorical questions)'))
        for s in re.split(r'(?<=[.!])\s+', t.replace('**', '')):
            if FILLER.search(s): bad.append((v, 'announcing sentence', s[:70]))
            if v in ('v30', 'v31') and len(s.split()) > 30: bad.append((v, 'sentence over 30 words', s[:70]))
        if v in ('v30', 'v31') and not 110 <= len(t.split()) <= 260: bad.append((v, 'length %d words, want 150 to 200' % len(t.split())))
    w = {v: len(flat(d[v]).split()) for v in VERSIONS}
    if w['v23'] <= w['v22']: bad.append(('v23 must be fuller than v22', w['v23'], w['v22']))
    if w['v24'] >= w['v23']: bad.append(('v24 must be shorter than v23', w['v24'], w['v23']))
    m = d['media']
    for k in ('imageFile', 'credit', 'description', 'doi', 'source', 'videos', 'kind'):
        if k not in m: bad.append(('media field', k))
    if m.get('imageFile') and not (ROOT / m['imageFile']).exists(): bad.append(('figure file missing', m['imageFile']))
    if m.get('imageFile') and (ROOT / m['imageFile']).exists() and (ROOT / m['imageFile']).stat().st_size > 450_000: bad.append(('figure over 450 KB',))
    if len(d['questions']) != 4: bad.append(('want 4 questions', len(d['questions'])))
    for q in d['questions']:
        for form in (q, q.get('college', {}), q.get('simple', {})):
            if len(form.get('options', [])) != 4 or len(set(form.get('options', []))) != 4: bad.append(('question needs 4 distinct options', q.get('stem', '')[:50]))
            if not form.get('stem'): bad.append(('question stem missing',))
        if q.get('correct') != 0 or q.get('kind') not in ('researcher', 'definition', 'design', 'application') or len(q.get('why', '')) < 60:
            bad.append(('question correct/kind/why', q.get('stem', '')[:50]))
        if 'et al' in json.dumps(q): bad.append(('question uses et al.',))
    if len(d['qa']) != 2: bad.append(('want 2 qa items',))
    for x in d['qa']:
        if not {'q', 'a', 'deep', 'score', 'who', 'note'} <= set(x) or not 6 <= x['score'] <= 10: bad.append(('qa fields', x.get('q', '')[:40]))
    c = d['card']
    for k in ('title', 'researcher', 'aim', 'manipulated', 'measured', 'found', 'means', 'trap', 'blocks'):
        if k not in c: bad.append(('card field', k))
    for x in d.get('contrasts', []):
        if not {'title', 'pages', 'score', 'a', 'b', 'diff', 'example', 'watch', 'blocks'} <= set(x): bad.append(('contrast fields', x.get('title')))
    for x in d.get('hard', []):
        if not {'title', 'pages', 'blocks'} <= set(x): bad.append(('hard fields', x.get('title')))
    return bad


if __name__ == '__main__':
    pages = [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14] if sys.argv[1] == 'all' else [int(sys.argv[1])]
    for n in pages:
        b = issues(n)
        print(n, 'ok' if not b else b)
