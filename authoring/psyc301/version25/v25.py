"""Version 25: the owner's own notes (the ten "NOTES ... Claude" PDFs), word for word, placed slide by slide.

notes/<N>.json holds each PDF split into paragraphs by extract.py, with the wording unchanged and bold kept as **..**.
The owner's section headings are dropped, because Version 25 is slide by slide. map/<N>.json says which
paragraphs go on which page. A paragraph indented in the PDF becomes a sub-point of the paragraph above it.
N is the owner's file number: 8 Short-Term Memory (Collection 09) ... 17 Knowledge (Collection 18).
"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
DECKS = {k: v for k, v in json.load(open(HERE / 'decks.json')).items()}   # N -> [key, slides, v24 file, title]
BY_KEY = {v[0]: int(k) for k, v in DECKS.items()}                          # '6' / 'ltm' -> N


def pages(key):
    """{page: [(main, [subs]), ...]} for a deck key ('6', '9' ... '14', 'ltm', 'enc', 'kn'). Every paragraph is used once."""
    n = BY_KEY[str(key)]
    blocks = {o['id']: o for o in json.load(open(HERE / f'notes/{n}.json')) if o['kind'] == 'text'}
    mapping = {int(p): ids for p, ids in json.load(open(HERE / f'map/{n}.json')).items()}
    used = [i for p in sorted(mapping) for i in mapping[p]]
    assert sorted(used) == sorted(blocks), (key, 'every paragraph placed exactly once')
    out = {}
    for p in sorted(mapping):
        entry = []
        for i in mapping[p]:
            o = blocks[i]
            sub = o.get('display') or o['x'] >= 100
            if sub and entry: entry[-1][1].append(o['text'])
            else: entry.append((o['text'], []))
        out[p] = entry
    return out
