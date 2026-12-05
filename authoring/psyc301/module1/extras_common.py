"""Shared helper for the Module I extras files (x01_intro.py ... x08_articles.py).

Each extras file adds practice questions (with College-Level and Simplified wordings) and Q&A questions that
relate two or more pages. Every fact comes from the reviewed Version 22 notes for the same collection
(c01_intro.py ...). The existing 208 Module I questions and the existing Q&A are not edited.
"""
KINDS = ('definition', 'application', 'researcher', 'design')


class Extras:
    def __init__(self, ID):
        self.ID = ID
        self.QUESTIONS = []   # dict(page, kind, stem, options, correct, why)
        self.V = []           # dict(college=dict(stem, options), simple=dict(stem, options)), same order
        self.RELATE = []      # (pages, question, answer, deep, score)

    def q(self, page, kind, stem, correct, d1, d2, d3, why, college, simple):
        assert kind in KINDS, kind
        assert len(college) == 5 and len(simple) == 5, stem
        self.QUESTIONS.append(dict(page=page, kind=kind, stem=stem, options=[correct, d1, d2, d3], correct=0, why=why))
        self.V.append(dict(college=dict(stem=college[0], options=list(college[1:])), simple=dict(stem=simple[0], options=list(simple[1:]))))

    def relate(self, pages, question, answer, deep, score=7):
        self.RELATE.append((list(pages), question, answer, list(deep), score))
