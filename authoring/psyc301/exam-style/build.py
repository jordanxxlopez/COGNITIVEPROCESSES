#!/usr/bin/env python3
"""Build psyc301-exam-style-data.js: the 5 posted practice problems plus new problems written the same way.
Run from the repo root: python3 authoring/psyc301/exam-style/build.py"""
import json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parents[2]
REVISION = 'exam-style-1'
MODULE = lambda n: 6 if n == '09' else int(n) - 1   # collection number -> module id used by the site

MOVES = {
    'apply-principle': 'Apply a principle to a new case',
    'name-the-principle': 'Name the principle behind a study',
    'model-vs-finding': 'Find the result that breaks a model',
    'exception-to-rule': 'Spot the exception to a rule',
    'close-concepts': 'Tell two close ideas apart',
    'predict-result': 'Predict the result',
    'logic-trap': 'Reasoning problem with a classic wrong answer',
}
LADDER = [
    ['2–4', 'Apply one principle to a plain new case. In the posted set, pick the question that makes you think about meaning.'],
    ['5–6', 'Name the principle behind a described study. A wrong option shares a keyword with the study, so ask what was actually changed.'],
    ['7–8', 'Find the result that breaks a model, or the exception that overturns an earlier rule. Wrong options are results the model gets right, or the rule from an easier question.'],
    ['9–10', 'A reasoning problem where the answer that feels right is the classic wrong one, such as the confirmation bias choice in the four-card problem.'],
]
SUGGESTS = [
    'Expect a study or an everyday case described in plain words, then a question about which principle it shows. Few questions ask only what a researcher found.',
    'Know where each model fails, not only what it predicts. The posted model question asks for the result that goes against the model.',
    'Know the exceptions. Transfer-appropriate processing is the exception to “deeper is always better,” and the posted set tests both on purpose.',
    'Wrong options are real terms from nearby topics. So the work is telling close ideas apart, such as levels of processing and encoding specificity.',
    'Five problems is a small sample. They show how the questions are built, not which topics will be on the final, and everything in Modules II and III can be asked.',
]

def load(p):
    return json.loads(p.read_text())

def main():
    if subprocess.run([sys.executable, str(HERE / 'check.py'), 'all']).returncode:
        sys.exit('check.py reported issues')
    posted = load(HERE / 'posted.json')
    problems = []
    for f in sorted((HERE / 'problems').glob('c*.json')):
        problems += load(f)
    for q in posted + problems:
        q['module'] = MODULE(q['collection'])
        assert q['move'] in MOVES, q['id']
    problems.sort(key=lambda q: (q['module'], q['difficulty']))
    data = {'revision': REVISION, 'moves': MOVES, 'ladder': LADDER, 'suggests': SUGGESTS,
            'posted': posted, 'problems': problems}
    out = ROOT / 'psyc301-exam-style-data.js'
    out.write_text('window.PSYC301_EXAM_STYLE = ' + json.dumps(data, ensure_ascii=False) + ';\n')
    counts = {}
    for q in problems: counts[q['collection']] = counts.get(q['collection'], 0) + 1
    print(f'{out.name}: {len(posted)} posted + {len(problems)} new problems', counts)

if __name__ == '__main__':
    main()
