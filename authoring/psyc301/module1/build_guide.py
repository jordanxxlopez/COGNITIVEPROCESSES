"""Guide topics, core review groups, experiments, question kinds and the ranked practice set for Module I.

The shared workspace screens (What to know by the end, Must know, Experiments to know, practice test) read
these lists for whichever module is open. Topics are the same topics the Module I workspace tools use
(a01_intro.py ...). Experiments are the existing Module I experiment list, plus the labs and articles.
"""
import importlib, re

AIDS = ['a01_intro', 'a02_perception1', 'a03_perception2', 'a04_attention1', 'a05_attention2', 'a06_language1', 'a07_language2', 'a08_articles']
NAMED = re.compile(r'[A-Z][a-zé]+(?:,? (?:and|&) [A-Z][a-zé]+| and colleagues)? \(\d{4}')
DESIGN = re.compile(r'manipulat|measur|control (?:group|condition)|compar|independent variable|dependent variable|confound|condition', re.I)
DEFINE = re.compile(r'^(?:what is|what are|which term|what does .* mean|.* is defined as|.* refers to)', re.I)


def names(notes):
    """Surnames of the researchers the notes name with a year, e.g. Donders from **Donders (1868)**."""
    text = ' '.join(' '.join(pts) for pts, _, _ in notes.S.values())
    found = set()
    for who in re.findall(r'\*\*([A-Z][^*(]*?)\s*\((?:\d{4})', text):
        found |= {w for w in re.findall(r'[A-Z][a-zé]{3,}', who) if w not in ('Little', 'Albert', 'English', 'Mandarin')}
    return found


def kind(q, who=()):
    if NAMED.search(q['stem'] + ' ' + q['why']) or any(re.search(r'\b' + w + r'\b', q['stem']) for w in who):
        return 'design' if DESIGN.search(q['stem']) else 'researcher'
    if DESIGN.search(q['stem']):
        return 'design'
    return 'definition' if DEFINE.search(q['stem']) or len(q['stem']) < 70 else 'application'


def lists(DATA, MODULES, bank):
    ids = bank['modules']
    topics, core, experiments = [], [], []
    for name in AIDS:
        A = importlib.import_module(name).A
        teach = {s['page'] for s in MODULES[A.ID]['sections'] if s['bullets']}
        must = {s['page'] for s in MODULES[A.ID]['sections'] if s.get('examPriorityE', {}).get('mustKnow')}
        for title, pages, _ in A.TOPICS:
            pages = [p for p in pages if p in teach]
            if not pages:
                continue
            topics.append(dict(module=A.ID, title=title, pages=pages, progressKey=f'm1-topic-{A.ID}-{pages[0]}'))
            if must & set(pages):
                core.append(dict(module=A.ID, title=title, pages=[p for p in pages if p in must]))
        if A.ID == 0:   # labs and articles: one entry per study or lab, from the experiment cards
            experiments += [dict(module=0, title=c['title'], pages=c['pages']) for c in A.CARDS]
    listed = []
    for e in DATA['experiments']:
        by = {}
        for cid, page in e['refs']:
            by.setdefault(cid, []).append(page)
        listed += [dict(module=cid, title=e['title'], pages=pages) for cid, pages in by.items() if cid in ids]
    experiments = sorted(listed, key=lambda e: (ids.index(e['module']), e['pages'][0])) + experiments
    # Question kinds for the existing bank, and the ranked set: must-know pages and named studies first.
    who = {importlib.import_module('c' + name[1:]).ID: names(importlib.import_module('c' + name[1:])) for name in AIDS}
    kinds = {q['id']: kind(q, who[q['module']]) for q in DATA['questions'] if q['module'] in ids}
    pool = [dict(q, kind=kinds[q['id']]) for q in DATA['questions'] if q['module'] in ids] + bank['questions']
    likely = []
    share = max(6, 50 // len(ids))
    for cid in ids:
        must = {s['page'] for s in MODULES[cid]['sections'] if s.get('examPriorityE', {}).get('mustKnow')}
        ranked = sorted(((2 * (q['page'] in must) + 1.5 * (q['kind'] in ('researcher', 'design')) + min(q.get('priority', 1), 1.5), -n, q['id'])
                         for n, q in enumerate(x for x in pool if x['module'] == cid)), reverse=True)
        likely += [qid for _, _, qid in ranked[:share]]
    sizes = [sum(q['module'] == cid for q in pool) for cid in ids]
    return dict(topics=topics, coreReview=core, experiments=experiments, kinds={str(k): v for k, v in kinds.items()}, likely=likely,
                lectureQuizSize=50, practiceTestSize=min(100, min(sizes) * len(sizes)))
