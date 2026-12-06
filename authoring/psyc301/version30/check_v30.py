"""Check a Version 30 file against Version 29 (rules in V30-BRIEF.md).
Usage: python3 -B authoring/psyc301/version30/check_v30.py ltm|enc|kn|6|9|10|11|12|13|14
Version 30 says what Version 29 says, in easier wording. issues(deck) returns (problems, notes, summary)."""
import importlib.util, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P / 'version29'))
import check_v29
FILLER, BANNED = check_v29.FILLER, check_v29.BANNED

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return getattr(mod, name)
def words(blocks): return ' '.join(t + ' ' + ' '.join(ch) for t, ch in blocks)
def sentences(text): return [s for s in re.split(r'(?<=[.!?])["”]?\s+', text.replace('**', '')) if len(s.split()) > 1]
def syl(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    if not w: return 0
    n = len(re.findall(r'[aeiouy]+', w)) - (1 if w.endswith('e') and not w.endswith(('le', 'ee')) else 0)
    return max(n, 1)
def plain(text):  # text outside bold terms, which stay as the slide words them
    return re.sub(r'\*\*.+?\*\*', ' ', text)
def hard_share(text):
    ws = re.findall(r"[A-Za-z][A-Za-z'\-]*", plain(text)); return sum(syl(w) >= 3 for w in ws) / max(len(ws), 1)
def grade(text):
    t = plain(text); ss = [s for s in re.split(r'(?<=[.!?])\s+', t) if len(s.split()) > 1]; ws = re.findall(r"[A-Za-z][A-Za-z'\-]*", t)
    if not ss or not ws: return 0
    return 0.39 * len(ws) / len(ss) + 11.8 * sum(syl(w) for w in ws) / len(ws) - 15.59

def paths(a):
    m3 = a in ('ltm', 'enc', 'kn')
    if m3: return P / 'module3' / f'{a}_v29.py', P / 'module3' / f'{a}_v30.py'
    n = f'm{int(a):02d}'; return P / 'version29' / f'{n}_v29.py', P / 'version30' / f'{n}_v30.py'

def issues(a):
    p29, p30 = paths(a)
    if not p30.exists(): return [('missing file', str(p30))], [], ''
    V29 = load(p29, 'V29'); V = load(p30, 'V30'); bad, note = [], []
    if set(V) != set(V29): bad.append(('pages differ from Version 29', sorted(set(V) ^ set(V29))))
    t29 = t30 = 0; S = []; g = h = 0
    for p in sorted(set(V) & set(V29)):
        text, old = words(V[p]), words(V29[p]); n, n0 = len(text.split()), len(old.split()); t29 += n0; t30 += n
        if not 0.88 <= n / n0 <= 1.12: bad.append((p, 'page length %.2f of Version 29 (%d vs %d), limit 0.88 to 1.12' % (n / n0, n, n0)))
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
            S.append(s); w = len(s.split())
            if w > 30: bad.append((p, 'sentence over 30 words', s[:80]))
            if s.count(',') >= 4: bad.append((p, 'sentence with 4+ commas', s[:80]))
            if FILLER.search(s): bad.append((p, 'sentence only announces or comments on the notes', s[:80]))
        # every number, researcher with year, and slide term (bold) of Version 29 must survive
        low = text.lower().replace('**', '')
        for num in set(re.findall(r'\b\d[\d,.]*\d|\b\d\b', old)):
            if num.strip('.,') not in text: bad.append((p, 'number missing', num))
        for nm in set(re.findall(r"\b[A-Z][A-Za-zé'\-]+(?:,? (?:and )?[A-Z][A-Za-zé'\-]+)*(?: and colleagues)? \(\d{4}\)", old)):
            if nm not in text: bad.append((p, 'study missing', nm))
        for run in set(re.findall(r'\*\*(.+?)\*\*', old)):
            if run.lower().strip('.,') not in low: note.append((p, 'bold term changed', run[:50]))
    k = max(len(S), 1); L = [len(s.split()) for s in S]
    tiny = 100 * sum(x < 6 for x in L) / k; avg = sum(L) / k
    ratio = t30 / max(t29, 1); a29, a30 = words([b for pg in V29.values() for b in pg]), words([b for pg in V.values() for b in pg])
    gr29, gr30, hs29, hs30 = grade(a29), grade(a30), hard_share(a29), hard_share(a30)
    for ok, msg in [(0.95 <= ratio <= 1.05, 'deck length %.2f of Version 29, limit 0.95 to 1.05' % ratio),
                    (tiny <= 9, '%.0f%% of sentences under 6 words, limit 9%%' % tiny),
                    (avg >= 11, 'average sentence %.1f words is choppy, minimum 11' % avg),
                    (gr30 <= gr29 - 0.4, 'reading grade %.1f is not at least 0.4 below Version 29 (%.1f)' % (gr30, gr29)),
                    (hs30 <= hs29 * 0.92, 'long-word share %.1f%% is not at least 8%% below Version 29 (%.1f%%)' % (100 * hs30, 100 * hs29)),
                    (len([n for n in note if n[1] == 'bold term changed']) <= 0.06 * max(len(re.findall(r'\*\*.+?\*\*', a29)), 1), 'more than 6%% of the slide terms in bold were changed')]:
        if not ok: bad.append(('deck', msg))
    return bad, note, 'pages %d words %d (V29 %d) ratio %.2f avg sentence %.1f grade %.1f (V29 %.1f) long words %.1f%% (V29 %.1f%%) issues %d' % (len(V), t30, t29, ratio, avg, gr30, gr29, 100 * hs30, 100 * hs29, len(bad))

if __name__ == '__main__':
    b, n, s = issues(sys.argv[1])
    for x in b: print(x)
    print('to review:', n[:30]); print(s)
