"""Check a Version 24 file against its Version 23 (rules in V24-BRIEF.md).
Usage: python3 authoring/psyc301/version24/check_v24.py ltm|enc|kn|6|9|10|11|12|13|14
issues(deck) returns (problems, numbers to review, summary line). Problems fail the build."""
import importlib.util, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
BANNED = ['slide', 'slides', 'lecture', 'professor', 'coworkers', 'et al', 'need not', 'pictured', 'thus', 'hence',
          'this shows', 'this illustrates', 'this demonstrates', 'as you can see', 'remember that', 'we now turn',
          'the key point', 'the key conclusion', 'in other words', 'it is important to', 'picture of', 'the picture',
          'a picture', 'next']


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return getattr(mod, name)


def words(blocks): return ' '.join(t + ' ' + ' '.join(ch) for t, ch in blocks)


def issues(a):
    a = str(a); m3 = a in ('ltm', 'enc', 'kn')
    if m3: V23 = load(P / 'module3' / f'{a}_v23.py', 'V23'); V = load(P / 'module3' / f'{a}_v24.py', 'V24')
    else:
        n = 'm%02d' % int(a)
        V23 = load(P / 'version23' / f'{n}_v23.py', 'V23'); V = load(P / 'version24' / f'{n}_v24.py', 'V24')
    cap = 185 if a == '14' else 240
    bad, review = [], []
    if set(V) != set(V23): bad.append(('pages differ from Version 23', sorted(set(V) ^ set(V23))))
    tot = tot23 = short = sents = 0
    for p in sorted(V):
        text = words(V[p]); n = len(text.split()); tot += n
        old = words(V23.get(p, [])); n23 = len(old.split()); tot23 += n23
        if n > n23: bad.append((p, 'longer than Version 23', n, n23))
        if n > cap: bad.append((p, 'over %d words' % cap, n))
        if re.search(r'[:;=—–→\\]', text): bad.append((p, 'colon/semicolon/dash/arrow', re.findall(r'.{0,20}[:;=—–→\\].{0,8}', text)[:3]))
        if text.count('**') % 2: bad.append((p, 'unbalanced bold'))
        for run in re.findall(r'\*\*(.+?)\*\*', text):
            if len(run.split()) > 9: bad.append((p, 'long bold run', run[:50]))
        for w in BANNED:
            if re.search(r'\b' + re.escape(w) + r'\b', text, re.I): bad.append((p, 'banned', w))
        for t, ch in V[p]:
            for piece in [t] + list(ch):
                if len(piece.split()) < 6: bad.append((p, 'fragment', piece))
        for s in re.split(r'(?<=[.!?])\s+', text.replace('**', '')):
            if len(s.split()) > 1: sents += 1; short += len(s.split()) < 9
        for nm in set(re.findall(r"\b[A-Z][A-Za-zé'\-]+(?:,? (?:and )?[A-Z][A-Za-zé'\-]+)*(?: and colleagues)? \(\d{4}\)", old)):
            yr = nm[-6:]; last = nm.split()[0].rstrip(',')
            if not re.search(re.escape(last) + r'[^()]{0,60}' + re.escape(yr), text): bad.append((p, 'study missing', nm))
        for num in set(re.findall(r'\b\d[\d,.]*\d|\b\d\b', old)):
            if num.strip('.,') not in text: review.append((p, num))
    ratio = tot / max(tot23, 1); sp = 100 * short // max(sents, 1)
    lo, hi = (0.78, 0.92) if m3 else (0.62, 0.78)
    if not lo <= ratio <= hi: bad.append(('deck', 'length %.2f of Version 23, target %.2f to %.2f' % (ratio, lo, hi)))
    if sp > 20: bad.append(('deck', 'short sentences %d%%, limit 20%%' % sp))
    line = 'pages %d words %d v23 %d ratio %.2f short sentences %d%% issues %d' % (len(V), tot, tot23, ratio, sp, len(bad))
    return bad, review, line


if __name__ == '__main__':
    bad, review, line = issues(sys.argv[1])
    for b in bad: print(b)
    print('numbers in Version 23 not in Version 24 (review, not errors):', review[:60])
    print(line)
