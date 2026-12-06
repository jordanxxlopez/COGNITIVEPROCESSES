# Version 24 teaching notes: brief for writers and checkers

You are writing (or checking) "Version 24", a new set of slide-by-slide teaching notes for one deck of a
university cognitive psychology study site. The owner is a student who reads these notes aloud to teach the
material to themself.

## What Version 24 is
Version 23 already exists for this deck. It is accurate and complete, but the owner finds it too long.
Version 24 keeps the same style and the same content, written the way the owner's own notes are written,
and clearly more condensed. It is NOT a summary and NOT a reference sheet. It still teaches every point on
the slide in flowing spoken sentences, close to the slide's own wording but said naturally, with a little
explanation where a term or result needs it.

## Measured targets (from the owner's own notes compared with Version 23)
- The owner's notes run about 150 to 165 words per slide in a typical deck, and they VARY a lot with the
  slide: a light slide gets about 60 to 100 words, a normal concept slide about 110 to 170, a dense
  experiment slide about 180 to 240.
- Version 23 never went below about 160 words on many decks because every slide was forced to be fuller.
  That floor is gone. Let a light slide be short.
- Whole-deck target for Version 24. Collections 09 to 15 (Module II), whose Version 23 runs about 210 to 260
  words a slide, land at about 62 to 78 percent of the Version 23 word count. Collections 16 to 18 (Module
  III), whose Version 23 is already close to the owner's own notes, land at about 78 to 92 percent, mostly by
  letting light slides be short. The check script prints the ratio.
- Per slide: never longer than the Version 23 page, and never more than 240 words.
- The owner's average sentence is about 15 words. Write flowing medium sentences joined by "so", "because",
  "which", "when". Avoid runs of very short choppy sentences. Fewer than 1 in 5 sentences should be under
  9 words.

## Sources, per slide
1. The slide image (PNG) and the slide text. Open the image for every slide that has a figure, table,
   stimulus or diagram, and check what Version 23 says about it.
2. Version 23 for that slide (already checked against the slide) and the older `original` / `v22` wording.
Nothing else is a source. No textbook knowledge, no memory of the real study.

## What to keep
- Every term, researcher with year, study, condition, example, finding and conclusion that is on the slide
  or in the older notes. Names and years exactly as the existing notes give them. "and colleagues", never
  "et al." or "coworkers".
- The slide's own wording, said aloud naturally. Define a term in one plain sentence the first time it
  appears on that slide.
- For an experiment: the setup, the conditions, the result and the conclusion, each said once, compactly.
- Numbers that are on the slide text, or that define a condition or the main result.

## What to cut from Version 23
- Restatements. If a sentence says again what the last one said, cut it.
- Closing bullets that only sum up the page.
- Strings of values read off a graph or every row of a table, unless those values ARE the finding. Say the
  pattern and keep the one or two values that define it.
- Descriptions of diagrams beyond what teaches the idea (layouts, positions, colours, labels).
- Glosses of words that need no gloss, and "why it matters" sentences the slide does not support.

## Hard writing rules (the build fails on several of these)
- No colon, semicolon, em dash or en dash anywhere. Write ranges with "to". Hyphens inside words are fine.
- Banned words and phrases: slide, slides, lecture, the professor, coworkers, et al., need not, pictured,
  thus, hence, "this shows", "this illustrates", "this demonstrates", "as you can see", "remember that",
  "we now turn to", "next", "the key point", "the key conclusion", "in other words", "it is important to".
- "picture" only as a verb meaning imagine. Never "the picture" or "a picture" for a model, diagram or image.
- No "Label: sentence" lines, no analogies the slide does not make, no rhetorical questions, no arrows, no
  "term = definition" fragments. Every bullet is a full sentence or more (at least 6 words).
- `**bold**` for key terms, named studies with years, effects and core relationships. Keep bold runs short
  (a term or a name, not a whole sentence). Markers must balance.
- Each slide stands alone. No reference to other slides or to earlier or later material.

## Format
A Python file with a short docstring and one dict, same keys as the Version 23 dict for this deck:

V24 = {
 2: [("Main point text.", ["Sub-point.", "Sub-point."]),
     ("Main point text.", [])],
 ...
}

Main bullets have 1 to 4 sentences, sub-bullets 1 to 2. Use fewer bullets than Version 23 where you can.
Use curly quotes “ ” for quoted sentences or escape straight double quotes.

## Voice and length samples (the owner's own notes; style and length only; they use colons and
## "coworkers", which this site does not allow)

Sample A (one slide, about 150 words)
- The typicality effect is the finding that prototypical objects are processed preferentially. People
  handle typical category members faster and more easily than atypical ones.
- One way to measure this is the sentence verification task. Participants read a statement such as "An
  apple is a fruit" or "A pomegranate is a fruit" and answer yes or no as quickly as possible.
  - Responses were faster for prototypical items. Participants verified "An apple is a fruit" faster than
    "A pomegranate is a fruit."
  - Reaction time rose steadily as prototypicality went from high to low. The apple produced a reaction
    time of a little over 500 milliseconds, and the pomegranate about 650 milliseconds.
- A second piece of evidence comes from listing tasks. When participants list as many objects in a category
  as possible, they tend to list the most prototypical members first.

Sample B (one light slide, about 70 words)
- A category member with high prototypicality closely resembles the category prototype. For the category
  "bird," the robin has high prototypicality, because it has nearly all the features we expect a bird to have.
- A member with low prototypicality does not closely resemble the prototype. The ostrich is a bird, but it is
  very large, has long legs and cannot fly, which places it far from the typical bird.

Sample C (one experiment slide, about 190 words)
- Karpicke and Roediger (2008) studied the retrieval practice effect with word pairs. Participants went
  through repeated cycles of studying the pairs and then being tested on them, and the three groups differed
  in what they studied and what they were tested on.
  - Group 1 studied all the pairs and was tested on all the pairs in every session.
  - Group 2 studied only the pairs it had missed, but it was still tested on all of them.
  - Group 3 studied all the pairs, but it was tested only on the pairs it had missed.
- Group 3's later performance was lower than that of Groups 1 and 2. Group 3 was the only group that got
  less testing, because once it recalled a pair it was no longer tested on it. Group 2 got less studying but
  still practiced retrieving every pair, and it did just as well as Group 1.
- So testing memory through retrieval improves memory. Cutting study time did not hurt performance, but
  cutting retrieval practice did.
