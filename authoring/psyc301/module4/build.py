#!/usr/bin/env python3
"""Build psyc301-module4-data.js, the only data Module IV (the cumulative final) owns.

Module IV has no lectures, notes or questions of its own. psyc301-module4.js joins the Module II and
Module III coverage in the browser. This script only packs the home page words (HERO below) and the
connections across the two modules (connections.json), after checking them against the writing rules.

Run:  python3 authoring/psyc301/module4/build.py     (from the repo root or from this folder)
Then bump the psyc301-module4-data.js ?v= value in index.html.
"""
import json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REVISION = 'module4-2'
HERO = {
    'title': ['The cumulative final.', 'Modules II and III in one place.'],
    'text': ('Module IV covers everything in Module II and Module III. That is short-term memory, working memory, '
             'problem solving, judgment, decision making and reasoning, the articles and labs, long-term memory, '
             'and knowledge. Every collection keeps the teaching notes, read marks and personal notes it has in '
             'its own module. The questions, cards and contrasts are the same ones too, so work done here also '
             'counts there.'),
}
MODULE2 = {6, 9, 10, 11, 12, 13, 14}

BANNED = [r'\bcoworkers?\b', r'\bet al\b', r'\bthus\b', r'\bhence\b', r'\blectures?\b', r'\bslides?\b', r'\bprofessor\b',
          r'\bthe notes\b', r'\bthis connection\b', r'\bcollections?\b', r'\bmodules?\b', r'\bthe course\b',
          r'\bpictures?\b(?! (a|an|the|that|how|what)\b)', r'[;:—–]', r' - ']


def pages():
    """Every source page id:page that exists, read from the built data with node."""
    js = r"""
const fs=require('fs');global.window={};
const html=fs.readFileSync('index.html','utf8');
(0,eval)(fs.readFileSync('psyc301-module3-data.js','utf8'));
const out=[];
for(const c of window.THIRD_PART.collections)for(const s of c.sections)if(!s.sourceOnly)out.push(c.id+':'+s.page);
for(const f of ['psyc301-v22-data.js','psyc301-c15-data.js'])(0,eval)(fs.readFileSync(f,'utf8'));
out.push(...Object.keys(window.PSYC301_V22.scripts));
out.push(...Object.keys(window.C15_TEXT['22']).map(p=>'14:'+p));
console.log(JSON.stringify(out));
"""
    return set(json.loads(subprocess.run(['node', '-e', js], cwd=ROOT, capture_output=True, text=True, check=True).stdout))


def check(items):
    known, errors, keys = pages(), [], set()
    for n, c in enumerate(items, 1):
        where = f'connection {n} ({c.get("title", "?")})'
        for field in ('key', 'title', 'points', 'refs', 'asks'):
            if not c.get(field):
                errors.append(f'{where}: missing {field}')
        if c.get('key') in keys:
            errors.append(f'{where}: repeated key')
        keys.add(c.get('key'))
        if not 3 <= len(c.get('points', [])) <= 5:
            errors.append(f'{where}: needs 3 to 5 points')
        if len(c.get('asks', [])) != 2:
            errors.append(f'{where}: needs exactly 2 questions')
        ids = [int(r.split(':')[0]) for r in c.get('refs', [])]
        if not (set(ids) & MODULE2 and set(ids) - MODULE2):
            errors.append(f'{where}: refs must include a Module II page and a Module III page')
        for r in c.get('refs', []):
            if r not in known:
                errors.append(f'{where}: no such page {r}')
        texts = [c.get('title', '')] + c.get('points', []) + [x for a in c.get('asks', []) for x in (a['q'], a['a'])]
        for t in texts:
            plain = t.replace('**', '')
            for pattern in BANNED:
                m = re.search(pattern, plain, re.I)
                if m:
                    errors.append(f'{where}: "{m.group(0)}" in: {plain[:90]}')
            if t.count('**') % 2:
                errors.append(f'{where}: unbalanced bold in: {plain[:90]}')
    return errors


def review(known):
    """review-guide.json maps the final study guide, section by section, to note pages and to question ids
    (ids come from dump_questions.cjs). The ids are resolved to the question text here."""
    path = HERE / 'review-guide.json'
    if not path.exists():
        return {'units': []}, []
    guide = json.loads(path.read_text())
    dump = json.loads(subprocess.run(['node', str(HERE / 'dump_questions.cjs')], capture_output=True, text=True, check=True).stdout)
    by_id = {q['id']: q for q in dump['questions']}
    errors, used = [], set()
    for unit in guide['units']:
        for sec in unit['sections']:
            where = f"review guide {unit['title']} / {sec['title']}"
            for r in sec['refs']:
                if r not in known:
                    errors.append(f'{where}: no such page {r}')
            resolved = []
            for qid in sec.get('questions', []):
                q = by_id.get(qid)
                if not q:
                    errors.append(f'{where}: no such question {qid}')
                elif qid in used:
                    errors.append(f'{where}: question {qid} used twice')
                else:
                    used.add(qid)
                    resolved.append({'module': q['module'], 'q': q['q']})
            sec['questions'] = resolved
            for u in sec.get('unnamed', []):
                if u['ref'] not in known:
                    errors.append(f"{where}: no such page {u['ref']}")
    return guide, errors


def main():
    items = json.loads((HERE / 'connections.json').read_text())
    errors = check(items)
    guide, more = review(pages())
    errors += more
    if errors:
        print('\n'.join(errors))
        sys.exit(1)
    data = {'revision': REVISION, 'hero': HERO, 'connections': items, 'review': guide}
    out = ('// Built by authoring/psyc301/module4/build.py. Do not edit by hand.\n'
           'window.FOURTH_PART=' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
    (ROOT / 'psyc301-module4-data.js').write_text(out)
    print(f"psyc301-module4-data.js: {len(items)} connections, {sum(len(u['sections']) for u in guide['units'])} review sections, revision {REVISION}")


if __name__ == '__main__':
    main()
