"""Add Collection 19 (Articles and Labs, Module III, source id 18): the labs and presentation papers after Exam 2.

Reads one file per page from authoring/psyc301/articles-labs-m3/pages/ (rules in that folder's BRIEF.md and check.py).
Page 5, Typical Reasoning, is the Collection 15 page 8 text, copied as it is. Writes psyc301-c19-data.js, which adds
the collection to window.THIRD_PART (Module III) and its workspace items to window.THIRD_AIDS at load time, the way
psyc301-c15-data.js adds Collection 15 to Module II. psyc301-module3-data.js is never edited. Safe to re-run.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'authoring/psyc301/articles-labs-m3'
C15 = ROOT / 'authoring/psyc301/articles-labs'
sys.path.insert(0, str(SRC))
import check  # noqa: E402

ID, NUMBER, REVISION = 18, '19', 'articles-labs-m3-1'
FIRST_Q, FIRST_QA = 9301, 9300
TYPICAL = 5            # Collection 19 page that copies Collection 15 page 8
C15_TYPICAL = 8
VERSIONS = ['v20', 'v21', 'v22', 'r20', 'r21', 'r22', 'v23', 'v24', 'v30', 'v31']
LABELS = {'A': 'Original', '20': 'Version 20 · natural teaching transcript', '21': 'Version 21 · natural teaching notes',
          '22': 'Version 22 · natural teaching notes with researchers and years',
          'r20': 'Version 20 (rewritten) · each study on its own', 'r21': 'Version 21 (rewritten) · each study on its own',
          'r22': 'Version 22 (rewritten) · each study on its own, with researchers and years',
          '23': 'Version 23 · fuller teaching notes, article by article', '24': 'Version 24 · condensed teaching notes, article by article',
          '30': 'Version 30 · plain-wording teaching notes, article by article',
          '31': 'Version 31 · natural-sentence teaching notes, article by article'}
KEY = {v: (v[1:] if v.startswith('v') else v) for v in VERSIONS}


def node(expr, files):
    js = "global.window={};for(const f of %s)require('%s/'+f);console.log(JSON.stringify(%s))" % (json.dumps(files), ROOT, expr)
    return json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)


def typical_page():
    """Collection 15 page 8, every version and its quiz items, as Collection 19 page 5."""
    sec = next(s for s in json.loads((C15 / 'text.json').read_text())['sections'] if s['page'] == C15_TYPICAL)
    rw = json.loads((C15 / 'text-rewrite.json').read_text())[str(C15_TYPICAL)]
    media = json.loads((C15 / 'media.json').read_text())[str(C15_TYPICAL)]
    later = {v: node(f"window.PSYC301_V{v}.c15['{C15_TYPICAL}']", [f'psyc301-v{v}-data.js']) for v in ('23', '24', '30', '31')}
    qs = [q for q in json.loads((C15 / 'questions-labs.json').read_text())['questions'] if q['page'] == C15_TYPICAL]
    var = {v['id']: v for v in json.loads((C15 / 'variants-labs.json').read_text())}
    questions = []
    for q in qs:
        v = var[q['id']]
        simple = v.get('simple') or v.get('simplified')
        questions.append(dict(kind=q['kind'], stem=q['stem'], options=q['options'], correct=0, why=q['why'],
                              college=dict(stem=v['college']['stem'], options=v['college']['options']),
                              simple=dict(stem=simple['stem'], options=simple['options'])))
    extra = json.loads((SRC / 'page05-aids.json').read_text())
    return dict(page=TYPICAL, title=sec['title'], kind='lab', original=sec['original'], v20=sec['v20'], v21=sec['v21'], v22=sec['v22'],
                r20=rw['r20'], r21=rw['r21'], r22=rw['r22'], v23=later['23'], v24=later['24'], v30=later['30'], v31=later['31'],
                media=dict(media, kind=media.get('kind', 'lab')), questions=questions, **extra)


pages = []
for n in range(1, 15):
    if n == TYPICAL:
        pages.append(typical_page()); continue
    bad = check.issues(n)
    assert not bad, (n, bad[:5])
    pages.append(json.loads((SRC / 'pages' / f'{n:02d}.json').read_text()))

sections = [dict(page=p['page'], title=p['title'], bullets=p['original'], image=i) for i, p in enumerate(pages)]
collection = dict(id=ID, title='Articles and Labs', file='PSYC301 Module III labs and articles', sections=sections,
                  original=[p['media']['imageFile'] or 'media/collection19/no-figure.png' for p in pages], optional=False)
CORE = [('Long-term memory labs', [1, 2, 3, 4]), ('Knowledge and reasoning labs', [5, 6]),
        ('Long-term memory papers', [7, 8, 9, 10, 11]), ('Knowledge papers', [12, 13, 14])]
questions, qversions = [], {}
for p in pages:
    for q in p['questions']:
        qid = FIRST_Q + len(questions)
        questions.append(dict(id=qid, module=ID, page=p['page'], kind=q['kind'], stem=q['stem'], options=q['options'], correct=0, why=q['why']))
        qversions[str(qid)] = {'college': dict(q['college'], correct=0), 'simple': dict(q['simple'], correct=0)}
by_page = {q['page']: [] for q in questions}
for q in questions: by_page[q['page']].append(q)
likely = [qs[0]['id'] for qs in by_page.values()]  # one question per page in the ranked practice set
bank = dict(collection=collection, questions=questions, questionVersions=qversions, revision=REVISION, lectureNumber=NUMBER, likely=likely,
            topics=[dict(module=ID, title=p['title'], pages=[p['page']], progressKey=f"m3-topic-{ID}-{p['page']}") for p in pages],
            experiments=[dict(module=ID, title=p['title'], pages=[p['page']]) for p in pages],
            coreReview=[dict(module=ID, title=t, pages=pg) for t, pg in CORE])
text = {'A': None}
text.pop('A')
for v in VERSIONS:
    text[KEY[v]] = {str(p['page']): p[v] for p in pages}
media = {str(p['page']): dict(credit=p['media']['credit'], description=p['media']['description'], doi=p['media'].get('doi', ''),
                              source=p['media'].get('source', ''), videos=p['media'].get('videos', []), kind=p['media'].get('kind', 'article'))
         for p in pages}


def tier(score, high=8.5, mid=6.5):
    return 'high' if score >= high else 'mid' if score >= mid else 'low'


aids = dict(ask=[], cards=[], cardsV4=[], contrasts=[], contrastsV2=[], contrastsV3=[], contrastsV21=[], explainers=[], topicsV4=[],
            qaBank=[], qaV3=[], qaV4=[], qaV5=[])
qa_n = 0
for p in pages:
    pg = [p['page']]
    aids['ask'].append(dict(module=ID, topic=p['title'], pages=pg, questions=[x['q'] for x in p['qa']], answers=[x['a'] for x in p['qa']], remember=p['remember']))
    for x in p['qa']:
        qid = FIRST_QA + qa_n; qa_n += 1
        base = dict(module=ID, slides=pg, q=x['q'], a=x['a'], score=x['score'], tier=tier(x['score']))
        if x.get('note'): base['note'] = x['note']
        aids['qaBank'].append({**base, **({'who': x['who']} if x.get('who') else {})})
        aids['qaV3'].append(dict(base, kind='slide', id=qid))
        aids['qaV4'].append(dict(id=qid, a=x['deep']))
        aids['qaV5'].append(dict(id=qid, a=[' '.join(line[2:] if line.startswith('- ') else line for line in x['deep'])]))
    c = p['card']
    aids['cards'].append({k: v for k, v in dict(module=ID, title=c['title'], pages=pg, researcher=c['researcher'], aim=c['aim'], manipulated=c['manipulated'],
                                                  measured=c['measured'], found=c['found'], means=c['means'], trap=c['trap']).items() if v})
    aids['cardsV4'].append(dict(module=ID, title=c['title'], researcher=c['researcher'], pages=pg, blocks=c['blocks']))
    for x in p.get('contrasts', []):
        head = dict(module=ID, title=x['title'], pages=[q for q in x['pages'] if 1 <= q <= 14] or pg, a=x['a'], b=x['b'])
        rank = dict(score=x['score'], tier=tier(x['score'], 9, 7.5), basis='named study, stated result and must-know pages')
        aids['contrasts'].append(dict(head, tell=x['diff'], example=x['example']))
        aids['contrastsV2'].append(dict(head, diff=x['diff'], example=x['example'], watch=x['watch'], **rank))
        aids['contrastsV3'].append(dict(head, blocks=x['blocks'], **rank))
        aids['contrastsV21'].append(dict(head, blocks=x['blocks'], **rank))
    for x in p.get('hard', []):
        aids['topicsV4'].append(dict(module=ID, title=x['title'], pages=[q for q in x['pages'] if 1 <= q <= 14] or pg, blocks=x['blocks']))
        aids['explainers'].append(dict(module=ID, title=x['title'], pages=x['pages'], another=[],
                                       explain=[' '.join([b['text']] + b['children']).replace('**', '') for b in x['blocks']]))

MERGE = """(()=>{const t=window.THIRD_PART,a=window.THIRD_AIDS,c=window.C19_BANK,x=window.C19_AIDS;if(!t||!c)return;const id=c.collection.id;
 t.collections=t.collections.filter(m=>m.id!==id).concat([c.collection]);
 t.questions=t.questions.filter(q=>q.module!==id).concat(c.questions);
 t.modules=t.modules.filter(m=>m!==id).concat([id]);
 t.lectureNumbers[id]=c.lectureNumber;if(t.hero&&!t.hero.text.includes('labs'))t.hero.text=t.hero.text.replace('Original slides','Collection 19 adds the labs and presentation papers. Original slides');t.revision=t.revision+'+'+c.revision;
 Object.assign(t.questionVersions,c.questionVersions);
 t.likely=t.likely.filter(q=>!c.likely.includes(q)).concat(c.likely);
 for(const key of ['topics','coreReview','experiments'])t[key]=t[key].filter(g=>g.module!==id).concat(c[key]);
 const pools=t.modules.map(m=>t.questions.filter(q=>q.module===m).length);t.practiceTestSize=Math.min(100,Math.min(...pools)*pools.length);
 if(a&&x)for(const key of Object.keys(x))a[key]=(a[key]||[]).filter(g=>g.module!==id&&!(key.startsWith('qaV')&&g.id>=9300&&g.id<9400)).concat(x[key]);
 const later=new Set([...(window.SECOND_HALF?.modules||[]),...t.modules]);window.PsycLater=m=>later.has(m);})();
"""
out = ('// Generated by authoring/psyc301/build_articles_labs_m3.py. Adds Collection 19 to window.THIRD_PART; psyc301-module3-data.js is unchanged.\n'
       'window.C19_BANK = ' + json.dumps(bank, ensure_ascii=False) + ';\n'
       'window.C19_TEXT = ' + json.dumps(text, ensure_ascii=False) + ';\n'
       'window.C19_LABELS = ' + json.dumps(list(LABELS.items()), ensure_ascii=False) + ';\n'
       'window.C19_MEDIA = ' + json.dumps(dict(sections=media), ensure_ascii=False) + ';\n'
       'window.C19_AIDS = ' + json.dumps(aids, ensure_ascii=False) + ';\n' + MERGE)
(ROOT / 'psyc301-c19-data.js').write_text(out, encoding='utf8')
print('Added Collection 19:', len(pages), 'pages,', len(questions), 'questions,', qa_n, 'Q&A,', len(aids['cards']), 'cards,',
      len(aids['contrasts']), 'contrasts,', len(aids['topicsV4']), 'hard topics ·', (ROOT / 'psyc301-c19-data.js').stat().st_size, 'bytes')
