"""Check a Version 29 file (rules in V29-BRIEF.md). Version 29 is written fresh from the slides in the way of Version 25.
Usage: python3 -B authoring/psyc301/version29/check_v29.py ltm|enc|kn|6|9|10|11|12|13|14
issues(deck) returns (problems, things to review, summary line). Problems fail the build."""
import importlib.util, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P / 'version25'))
import v25
FILLER = re.compile(r"^(We (start|begin) (with (two|three|four|the) |by )|We then commit|Here (is|are) the\b|There (is|are) (also )?\*\*|There is also a\b|Together,? (these|those|they) (problems|findings|effects|points|results)|The (basic|main) effect is simple|[^.]*\btells? (one|a different|different) stor|[^.]*\bbelong together|[^.]*\bmakes? a useful contrast|[^.]*\bruns as follows|[^.]*\bfits this method|The scores follow a pattern|[^.]*\b(is|was|are) (a )?(striking|enormous)\b|[^.]*\bsplit in a striking|[^.]*\bpoints? to a new view|The example links|The diagram traces)")
BANNED = ['slide', 'slides', 'lecture', 'professor', 'coworkers', 'et al', 'need not', 'pictured', 'thus', 'hence',
          'this shows', 'this illustrates', 'this demonstrates', 'as you can see', 'remember that', 'we now turn',
          'the key point', 'the key conclusion', 'in other words', 'it is important to', 'picture of', 'the picture',
          'a picture', 'next', 'respectively', 'the former', 'the latter', 'aforementioned']


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return getattr(mod, name)


def words(blocks): return ' '.join(t + ' ' + ' '.join(ch) for t, ch in blocks)
def sentences(text): return [s for s in re.split(r'(?<=[.!?])["”]?\s+', text.replace('**', '')) if len(s.split()) > 1]


def issues(a):
    a = str(a); m3 = a in ('ltm', 'enc', 'kn')
    if m3: V23 = load(P / 'module3' / f'{a}_v23.py', 'V23'); V24 = load(P / 'module3' / f'{a}_v24.py', 'V24'); V = load(P / 'module3' / f'{a}_v29.py', 'V29'); V26 = load(P / 'module3' / f'{a}_v26.py', 'V26')
    else:
        n = 'm%02d' % int(a)
        V23 = load(P / 'version23' / f'{n}_v23.py', 'V23'); V24 = load(P / 'version24' / f'{n}_v24.py', 'V24'); V = load(P / 'version29' / f'{n}_v29.py', 'V29'); V26 = load(P / 'version26' / f'{n}_v26.py', 'V26')
    V25 = v25.pages(a)
    SL = {'6': 'm06', '9': 'm09', '10': 'm10', '11': 'm11', '12': 'm12', '13': 'm13', 'ltm': '16', 'enc': '17', 'kn': '18'}
    slide = {}
    src = Path('/private/tmp/claude-501/s/679438629705/scratchpad/pages') / SL.get(a, '-') / 'text.txt'
    if src.exists():
        for m in re.finditer(r'===== PAGE (\d+) =====\n(.*?)(?=\n===== PAGE|\Z)', src.read_text(), re.S): slide[int(m.group(1))] = m.group(2).replace('dripping was', 'dripping wax')  # slide typo
    norm = lambda t: ' ' + ' '.join(re.sub(r'\W+', ' ', t.replace('**', '').lower()).split()) + ' '
    bad, review = [], []
    if set(V) != set(V24): bad.append(('pages differ from Version 24', sorted(set(V) ^ set(V24))))
    tot = tot25 = 0; S = []
    tot24 = sum(len(words(V24[p]).split()) for p in V24)
    for p in sorted(V):
        text = words(V[p]); n = len(text.split()); tot += n; tot25 += len(words(V25.get(p, [])).split())
        if n > 420: bad.append((p, 'over 420 words', n))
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
            if w > 32: bad.append((p, 'sentence over 32 words', s[:80]))
            if s.count(',') >= 4: bad.append((p, 'sentence with 4+ commas', s[:80]))
            if FILLER.search(s) or (w <= 8 and re.match(r'(Take|Look at) ', s)): bad.append((p, 'sentence only announces or comments on the notes', s[:80]))
        old = words(V23.get(p, [])) + ' ' + words(V24[p])
        for nm in set(re.findall(r"\b[A-Z][A-Za-zé'\-]+(?:,? (?:and )?[A-Z][A-Za-zé'\-]+)*(?: and colleagues)? \(\d{4}\)", old)):
            yr = nm[-6:]; last = nm.split()[0].rstrip(',')
            if not re.search(re.escape(last) + r'[^()]{0,60}' + re.escape(yr), text): bad.append((p, 'study missing', nm))
        for num in set(re.findall(r'\b\d[\d,.]*\d|\b\d\b', words(V24[p]))):
            if num.strip('.,') not in text: review.append((p, num))
        mine = re.sub(r'\W+', ' ', text.replace('**', '').lower()).split()
        sl = norm(slide.get(p, '')); old24 = norm(words(V24[p])); old26 = norm(words(V26[p])); copied = 0
        for i in range(0, max(len(mine) - 9, 0)):
            run = ' ' + ' '.join(mine[i:i + 10]) + ' '
            if (run in old24 or run in old26) and run not in sl: copied += 1
        if copied > 4: bad.append((p, 'reuses Version 24 or 26 wording (%d ten-word runs); write it fresh' % copied))
        theirs = ' ' + ' '.join(re.sub(r'\W+', ' ', words(V25.get(p, [])).replace('**', '').lower()).split()) + ' '
        for i in range(0, max(len(mine) - 14, 0), 5):
            if ' ' + ' '.join(mine[i:i + 15]) + ' ' in theirs: review.append((p, 'copies Version 25', ' '.join(mine[i:i + 15]))); break
    L = [len(s.split()) for s in S]; C = [s.count(',') for s in S]; k = max(len(S), 1)
    avg = sum(L) / k; long_ = 100 * sum(x > 25 for x in L) / k; commas = sum(C) / k; c3 = 100 * sum(c >= 3 for c in C) / k
    tiny = 100 * sum(x < 5 for x in L) / k; choppy = 100 * sum(x < 8 for x in L) / k; mid = (tot24 + tot25) / 2; ratio = tot / max(mid, 1)
    for cond, msg in [(12 <= avg <= 16.5, 'average sentence %.1f words, target 12 to 16.5 like Version 25' % avg), (long_ <= 6, '%.0f%% of sentences over 25 words, limit 6%%' % long_),
                      (commas <= 0.85, '%.2f commas per sentence, limit 0.85' % commas), (c3 <= 5, '%.0f%% of sentences with 3+ commas, limit 5%%' % c3),
                      (tiny <= 8, '%.0f%% of sentences under 5 words, limit 8%%' % tiny), (choppy <= 22, '%.0f%% of sentences under 8 words, limit 22%%' % choppy), (0.88 <= ratio <= 1.12, 'length %.2f of the midpoint between Version 24 and Version 25 (%d words), target 0.88 to 1.12' % (ratio, mid))]:
        if not cond: bad.append(('deck', msg))
    line = ('pages %d words %d target %d ratio %.2f avg sentence %.1f long %.0f%% commas %.2f 3+commas %.0f%% issues %d'
            % (len(V), tot, mid, ratio, avg, long_, commas, c3, len(bad)))
    return bad, review, line


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    bad, review, line = issues(sys.argv[1])
    for b in bad: print(b)
    print('to review (numbers in Version 24 not in Version 26, runs copied from Version 25):', review[:40])
    print(line)
