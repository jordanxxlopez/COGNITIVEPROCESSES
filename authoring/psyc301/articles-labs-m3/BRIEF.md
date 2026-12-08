# Collection 19 · Articles and Labs (Module III): brief for writers

Collection 19 is the Module III version of Collection 15 (Module II "Articles and Labs"). It covers the labs and the
presentation papers that came after Exam 2. It must look and work exactly like Collection 15, so study Collection 15
first:
- `authoring/psyc301/articles-labs/text.json` (Original, v20, v21, v22 per page) and `text-rewrite.json` (r20, r21, r22)
- `authoring/psyc301/articles-labs/media.json` and `media/collection15/` (one real figure per page, credit, DOI)
- `authoring/psyc301/articles-labs/questions-*.json` and `variants-*.json` (quiz questions and their wordings)
- Version 23, 24, 30 and 31 text of Collection 15: run
  `node -e "global.window={};require('./psyc301-v31-data.js');console.log(JSON.stringify(window.PSYC301_V31.c15['13'],null,1))"`
  (same for psyc301-v23-data.js / V23, v24 / V24, v30 / V30)
- `EXAMPLE-c15-page13.json` in this folder (one article page with every version side by side)
- Module III workspace aids format: `authoring/psyc301/module3/kn_aids.py` (QA, CARDS, CONTRASTS, HARD, REMEMBER)

## Pages (id 18 in the code, shown as Collection 19)
1 Production Effect (lab) · 2 Sternberg Search (lab) · 3 Levels of Processing (lab) · 4 Encoding Specificity (lab)
5 Typical Reasoning (lab, copied from Collection 15 by the build, nobody writes it) · 6 Prototypes (lab)
7 Oeberst, Wachendörfer, Imhoff and Blank (2021), rich false memories of autobiographical events can be reversed (PNAS)
8 İnan and Tekman (2022), influences of fluency and familiarity misattribution on autobiographical memory judgments
9 Lambert and colleagues (2020), hippocampal interictal spikes during sleep and long-term memory consolidation
10 Henkel (2014), point-and-shoot memories, taking photos and memory for a museum tour (Psychological Science)
11 Barcaui (2025), ChatGPT as a cognitive crutch, knowledge retention (Social Sciences and Humanities Open)
12 Binz and Schulz (2023), using cognitive psychology to understand GPT-3 (PNAS)
13 Kelemen and Bloom (1994), domain-specific knowledge in simple categorization tasks
14 Chen, Varghese and Jagust (2022), a double-edged sword, the role of prior knowledge in memory aging (Frontiers in Aging Neuroscience)
Check each year and author list against the paper itself. If a year differs from this list, use the paper's year and say so in your report.

## How to teach each page (the owner's rules)
- Read the actual paper (open-access full text where it exists: PMC, Europe PMC, publisher page; otherwise the
  abstract plus reliable descriptions of it). For a lab, write from the classic study behind it and what the lab
  demonstrates, the way Collection 15 lab pages do (CogLab-style task, the effect, what it means).
- Teach conceptually: what the researchers did in general terms, what they found, and what it means. The order is
  free. No methods detail beyond one plain sentence of what people did, no step-by-step procedure, no axes, no
  numbers read off figures, no statistics. The exam asks "what did Researcher (year) find?".
- Never invent a finding. If you could only read the abstract, keep to what the abstract says and note it in your report.
- Researcher and year at first mention, "and colleagues" for three or more authors, never "et al." or "coworkers".
- Connect to the Module III lectures where the paper itself makes the link (false memory, misattribution, fluency,
  consolidation and sleep, encoding, levels of processing, categories and prototypes), without outside claims.

## Fields to write per page (one JSON file per page: pages/NN.json, NN two digits)
```
{"page": 7, "title": "Oeberst and colleagues (2021): Rich false memories of autobiographical events can be reversed",
 "kind": "article" | "lab",
 "original": [3 short HTML bullets with <strong> on key terms, like Collection 15 Original],
 "v20": [...], "v21": [...], "v22": [...], "r20": [...], "r21": [...], "r22": [...],
 "v23": [...], "v24": [...], "v30": [...], "v31": [...],
 "media": {"imageFile": "media/collection19/<file>", "credit": "Author (year), Figure N", "description": "...",
           "doi": "...", "source": "<url of the open-access page or ''>", "license": "<license text or ''>",
           "videos": [], "kind": "article" | "lab" | "related"},
 "questions": [...], "qa": [...], "remember": "...", "card": {...},
 "contrasts": [...], "hard": [...]}
```
Each version is a list of blocks `{"text": "...", "children": ["...", ...]}` with `**bold**` key terms.
- original: 3 HTML bullets, compact, the Collection 15 Original style.
- v20: natural teaching transcript, researchers in bold with year, 3 main points with sub-points (Collection 15 v20).
- v21: natural teaching notes, plain, the Collection 15 v21 style.
- v22: natural teaching notes with researchers and years (Collection 15 v22).
- r20, r21, r22: rewritten editions where the study is explained on its own, with no other researchers (Collection 15 text-rewrite.json).
- v23: fuller teaching notes, longer than v22 (Collection 15 Version 23).
- v24: v23 condensed, flowing, about 60 to 70 percent of v23.
- v30: plain everyday wording in connected full sentences of 12 to 20 words (authoring/psyc301/version30/V30-BRIEF.md), about the length of Collection 15 Version 30 pages (150 to 200 words).
- v31: v30 with natural, direct sentence construction (authoring/psyc301/version31/V31-BRIEF.md): who does what, actions in the order they happen, no ambiguous "it/this", no "start it swinging" constructions.
- Writing rules for every version except original: no colon, semicolon, em or en dash, or arrow. Banned words: slide,
  lecture, professor, coworkers, et al., need not, pictured, thus, hence, this shows, this illustrates, this
  demonstrates, as you can see, remember that, in other words, the key point. "picture" only as a verb meaning
  imagine. No sentence that only announces ("We start with", "Here is", "Take X"). No "Label: sentence" lines,
  no rhetorical questions, no analogies the paper does not make. Bold runs 8 words or fewer, balanced `**`.
- questions: 4 per page. `{"kind": "researcher"|"definition"|"design"|"application", "stem", "options": [4 distinct, the
  correct one FIRST], "correct": 0, "why": "...", "college": {"stem", "options"}, "simple": {"stem", "options"}}`.
  college and simple are the same question in college-level and simplified wording, correct option first. Distractors
  plausible and about the same length as the answer. Conceptual only, no numbers.
- qa: 2 items. `{"q", "a" (2 to 4 sentences), "deep": ["**lead sentence**", "- sub point", ...], "score": 7 to 9.5, "who": "Researcher (year)" or null, "note": null}`.
- remember: one sentence to remember for the page.
- card (experiment card, kn_aids.py CARDS format): title, researcher, aim, manipulated, measured, found, means, trap, blocks. Plain, no numbers.
- contrasts: 0 to 2 contrasts between ideas in your pages or with Module III lecture ideas (kn_aids.py CONTRASTS format, pages = your page numbers only).
- hard: 0 to 1 hard topic (kn_aids.py HARD format, pages = your page numbers only).

## Figures
One real figure per page, from the paper itself (articles) or from a published open-access study of the same effect
(labs, kind "related" when it is not the classic study). Prefer PMC / Europe PMC open-access figures, saved with
curl into `media/collection19/` as .png or .jpg, under 400 KB (resize with `sips -Z 1400` if needed). Never generate
or draw an image. If no figure can be fetched for a paywalled paper, use the first-page abstract figure from an
open source only if it is truly from that paper; otherwise leave imageFile "" and say so in your report.
Videos: only a playable academic demonstration of the same effect on YouTube that you verified exists; otherwise [].

## Check
Run `python3 -B authoring/psyc301/articles-labs-m3/check.py NN` for each of your pages and fix everything it reports.
Do not edit any file outside your own pages/NN.json files and your figures. Do not build, do not commit.
