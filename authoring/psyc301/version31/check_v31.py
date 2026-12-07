"""Check a Version 31 file against Version 30 (rules in V31-BRIEF.md).
Usage: python3 -B authoring/psyc301/version31/check_v31.py ltm|enc|kn|6|9|10|11|12|13|14
Version 31 says what Version 30 says with natural, direct sentence construction. issues(deck) returns (problems, notes, summary)."""
import re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
for d in ('version29', 'version30'): sys.path.insert(0, str(P / d))
import check_v29, check_v30
FILLER, BANNED = check_v29.FILLER, check_v29.BANNED
load, words, sentences, grade = check_v30.load, check_v30.words, check_v30.sentences, check_v30.grade
AWKWARD = re.compile(r'\b(start|starts|started|get|gets|got|set|sets|keep|keeps|kept|leave|leaves|left|send|sends|sent|have|has|had|help|helps|helped|let|lets)\s+(it|them|him|her|that|this|one|these|those)\s+[a-z]+ing\b', re.I)

def paths(a):
    if a in ('ltm', 'enc', 'kn'): return P / 'module3' / f'{a}_v30.py', P / 'module3' / f'{a}_v31.py'
    n = f'm{int(a):02d}'; return P / 'version30' / f'{n}_v30.py', P / 'version31' / f'{n}_v31.py'

def issues(a):
    p30, p31 = paths(a)
    if not p31.exists(): return [('missing file', str(p31))], [], ''
    V30 = load(p30, 'V30'); V = load(p31, 'V31'); bad, note = [], []
    if set(V) != set(V30): bad.append(('pages differ from Version 30', sorted(set(V) ^ set(V30))))
    t0 = t1 = 0; S = []
    for p in sorted(set(V) & set(V30)):
        text, old = words(V[p]), words(V30[p]); n, n0 = len(text.split()), len(old.split()); t0 += n0; t1 += n
        if not 0.90 <= n / n0 <= 1.10: bad.append((p, 'page length %.2f of Version 30 (%d vs %d), limit 0.90 to 1.10' % (n / n0, n, n0)))
        if len(V[p]) != len(V30[p]) or [len(c) for _, c in V[p]] != [len(c) for _, c in V30[p]]:
            bad.append((p, 'main points and sub-points are not in the same structure as Version 30'))
        if re.search(r'[:;=—–→\\]', text): bad.append((p, 'colon/semicolon/dash/arrow', re.findall(r'.{0,20}[:;=—–→\\].{0,8}', text)[:3]))
        if text.count('**') % 2: bad.append((p, 'unbalanced bold'))
        for run in re.findall(r'\*\*(.+?)\*\*', text):
            if len(run.split()) > 8: bad.append((p, 'long bold run', run[:50]))
        for w in BANNED:
            if re.search(r'\b' + re.escape(w) + r'\b', text, re.I): bad.append((p, 'banned', w))
        for t, ch in V[p]:
            for piece in [t] + list(ch):
                if len(piece.split()) < 4: bad.append((p, 'fragment', piece))
        for s in sentences(text):
            S.append(s)
            if len(s.split()) > 30: bad.append((p, 'sentence over 30 words', s[:80]))
            if s.count(',') >= 4: bad.append((p, 'sentence with 4+ commas', s[:80]))
            if FILLER.search(s): bad.append((p, 'sentence only announces or comments on the notes', s[:80]))
            m = AWKWARD.search(s)
            if m: bad.append((p, 'awkward causative (say the action and the result directly)', s[:90]))
        low = text.lower().replace('**', '')
        for num in set(re.findall(r'\b\d[\d,.]*\d|\b\d\b', old)):
            if num.strip('.,') not in text: bad.append((p, 'number missing', num))
        for nm in set(re.findall(r"\b[A-Z][A-Za-zé'\-]+(?:,? (?:and )?[A-Z][A-Za-zé'\-]+)*(?: and colleagues)? \(\d{4}\)", old)):
            if nm not in text: bad.append((p, 'study missing', nm))
        for run in set(re.findall(r'\*\*(.+?)\*\*', old)):
            if run.lower().strip('.,') not in low: note.append((p, 'bold term changed', run[:50]))
    k = max(len(S), 1); L = [len(s.split()) for s in S]
    tiny = 100 * sum(x < 6 for x in L) / k; avg = sum(L) / k
    ratio = t1 / max(t0, 1); a0, a1 = words([b for pg in V30.values() for b in pg]), words([b for pg in V.values() for b in pg])
    g0, g1 = grade(a0), grade(a1)
    s0 = set(sentences(a0)); changed = 100 * sum(x not in s0 for x in S) / k
    nb = max(len(re.findall(r'\*\*.+?\*\*', a0)), 1)
    for ok, msg in [(0.96 <= ratio <= 1.06, 'deck length %.2f of Version 30, limit 0.96 to 1.06' % ratio),
                    (tiny <= 9, '%.0f%% of sentences under 6 words, limit 9%%' % tiny),
                    (avg >= 11, 'average sentence %.1f words is choppy, minimum 11' % avg),
                    (changed >= 25, 'only %.0f%% of sentences were rewritten, minimum 25%%' % changed),
                    (g1 <= g0 + 0.3, 'reading grade %.1f is more than 0.3 above Version 30 (%.1f)' % (g1, g0)),
                    (len(note) <= 0.03 * nb, 'more than 3%% of the slide terms in bold were changed (%d of %d)' % (len(note), nb))]:
        if not ok: bad.append(('deck', msg))
    return bad, note, 'pages %d words %d (V30 %d) ratio %.2f avg sentence %.1f grade %.1f (V30 %.1f) rewritten %.0f%% issues %d' % (len(V), t1, t0, ratio, avg, g1, g0, changed, len(bad))

if __name__ == '__main__':
    b, n, s = issues(sys.argv[1])
    for x in b: print(x)
    print('to review:', n[:30]); print(s)
