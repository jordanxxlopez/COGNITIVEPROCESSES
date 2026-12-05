"""Check one extras file: python3 check_extras.py x01_intro   (prints problems, exits 1 if any)."""
import importlib, json, re, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
FILES = {'x01_intro': ('c01_intro', 'a01_intro', 25, 12), 'x02_perception1': ('c02_perception1', 'a02_perception1', 24, 12),
         'x03_perception2': ('c03_perception2', 'a03_perception2', 25, 12), 'x04_attention1': ('c04_attention1', 'a04_attention1', 25, 12),
         'x05_attention2': ('c05_attention2', 'a05_attention2', 25, 12), 'x06_language1': ('c06_language1', 'a06_language1', 25, 12),
         'x07_language2': ('c07_language2', 'a07_language2', 24, 12), 'x08_articles': ('c08_articles', 'a08_articles', 19, 10)}
BANNED = ['coworkers', 'et al', 'need not', 'the lecture', 'the slide', 'the slides', 'pictured', 'thus', 'hence', 'the professor', 'this matters because',
          'the course', 'the notes', 'according to', 'all of the above', 'none of the above', 'which of the following']


def check(name):
    notes_name, aids_name, want_q, want_r = FILES[name]
    X = importlib.import_module(name).X
    notes = importlib.import_module(notes_name)
    A = importlib.import_module(aids_name).A
    assert X.ID == notes.ID
    valid = {p for p, (pts, _, _) in notes.S.items() if pts}
    existing = json.loads((HERE / 'existing' / f'questions-{X.ID}.json').read_text(encoding='utf8'))
    old_stems = {re.sub(r'\W+', ' ', q['stem'].lower()).strip() for q in existing}
    bad = []
    say = lambda *a: bad.append(' '.join(str(x) for x in a))
    if len(X.QUESTIONS) != want_q: say('need exactly', want_q, 'questions, have', len(X.QUESTIONS))
    if len(X.RELATE) != want_r: say('need exactly', want_r, 'relate items, have', len(X.RELATE))
    per_page, stems = {}, set()
    longest = dict(original=0, college=0, simple=0)
    for n, (q, v) in enumerate(zip(X.QUESTIONS, X.V)):
        tag = f'question {n + 1} (page {q["page"]})'
        if q['page'] not in valid: say(tag, 'page is not a teaching page')
        per_page[q['page']] = per_page.get(q['page'], 0) + 1
        if len(q['why']) < 80: say(tag, 'explanation under 80 characters')
        key = re.sub(r'\W+', ' ', q['stem'].lower()).strip()
        if key in old_stems: say(tag, 'stem repeats an existing question')
        if key in stems: say(tag, 'stem repeats another new question')
        stems.add(key)
        for label, item in (('original', q), ('college', v['college']), ('simple', v['simple'])):
            opts = item['options']
            if len(set(o.strip().lower() for o in opts)) != 4: say(tag, label, 'options are not four different answers')
            if len(opts[0]) > max(len(o) for o in opts[1:]): longest[label] += 1
            text = item['stem'] + ' ' + ' '.join(opts) + ' ' + item.get('why', '')
            for word in BANNED:
                if re.search(r'\b' + re.escape(word) + r'\b', text, re.I): say(tag, label, 'banned wording:', word)
            if not item['stem'].strip().endswith(('?', '.', '…', ':')) and not item['stem'].strip()[-1].isalnum(): say(tag, label, 'odd stem ending')
    for label, count in longest.items():
        if X.QUESTIONS and count / len(X.QUESTIONS) > 0.34: say(label, 'wording: the correct option is the longest in', count, 'of', len(X.QUESTIONS), '(keep it at one third or less)')
    for pg, count in per_page.items():
        if count > 3: say('page', pg, 'has', count, 'new questions (3 at most)')
    kinds = {k: sum(q['kind'] == k for q in X.QUESTIONS) for k in ('definition', 'application', 'researcher', 'design')}
    if X.QUESTIONS and kinds['definition'] > 0.5 * len(X.QUESTIONS): say('more than half the questions are definitions', kinds)
    old_relates = {re.sub(r'\W+', ' ', r[1].lower()).strip() for r in A.RELATE} | {re.sub(r'\W+', ' ', v[0].lower()).strip() for v in A.Q.values()}
    for n, (pages, question, answer, deep, score) in enumerate(X.RELATE):
        tag = f'relate {n + 1}'
        if not set(pages) <= valid: say(tag, 'page is not a teaching page', pages)
        if len(pages) < 2: say(tag, 'needs two or more pages')
        if re.sub(r'\W+', ' ', question.lower()).strip() in old_relates: say(tag, 'repeats an existing Q&A question')
        sentences = len(re.findall(r'[.?!](?:\s|$|”)', answer))
        if not 2 <= sentences <= 5: say(tag, 'answer should be 2 to 4 sentences, has', sentences)
        if not 2 <= len(deep) <= 5: say(tag, 'deep needs 2 to 5 lines')
        text = question + ' ' + answer + ' ' + ' '.join(deep)
        if text.count('**') % 2: say(tag, 'unbalanced bold')
        if '**' in answer or '**' in question: say(tag, 'bold belongs only in the deep lines')
        body = re.sub(r'\d{4}s?[–/]\d{4}s?|\d+–\d+', '', answer + ' ' + ' '.join(d[2:] if d.startswith('- ') else d for d in deep))
        if re.search(r'[:;—–]', body): say(tag, 'colon, semicolon or dash in the answer or deep lines')
        for word in BANNED:
            if re.search(r'\b' + re.escape(word) + r'\b', text, re.I): say(tag, 'banned wording:', word)
        if not 5 <= score <= 9.5: say(tag, 'score out of range')
    print(name, '·', len(X.QUESTIONS), 'questions', kinds, '·', len(X.RELATE), 'relate ·', 'correct-is-longest', longest)
    for line in bad: print('  PROBLEM:', line)
    return not bad


if __name__ == '__main__':
    ok = all([check(n) for n in (sys.argv[1:] or [n for n in FILES if (HERE / (n + '.py')).exists()])])
    sys.exit(0 if ok else 1)
