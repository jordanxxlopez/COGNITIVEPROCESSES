# Version 27 teaching notes: brief for writers

Version 27 is a COMPLETE REWRITE, written fresh from the slides. The owner asked for Version 26 to be a full
rewrite, but it came out as Version 24 with its sentences patched, and they could tell. Version 27 starts from
a blank page for every slide. Work from the slide (its words and its figure) and from **Version 25**, which is the
owner's own notes for that slide and the model for the voice. Version 24 is only a checklist, to confirm you
did not miss a point. Never start from a Version 24 or Version 26 sentence. The check fails a page that reuses
their wording (ten-word runs that are not the slide's own text). Version 27 is not a copy of Version 25 either.
Write your own sentences, but it must read like Version 25 when it is said out loud.
Write every sentence yourself. Do not use scripts to join, split or transform sentences.

The owner reads these notes aloud to teach the material to themself. They found Version 24 hard to process.
It was too condensed. Its sentences packed too many items and too many commas. They kept tripping over the
wording, like a reader with ADHD or dyslexia would. Version 27 fixes that.

## What Version 27 must do, per slide
- Teach every point on the slide, slide by slide, with the slide's own terms and key phrases kept exactly.
- Expand each point the way a teacher says it out loud. Define a term in its own sentence. Then explain it.
  Then give the example. Not jargon, and not a summary.
- Cover what the slide covers, with what Version 25 covers for that page. Then use Version 24 as a checklist. Use the slide to settle
  any doubt. Nothing from outside these three sources.
- **Length sits between Version 24 and Version 25.** Version 24 is too short. Version 25 over-explains and eats
  teaching time. The check wants the deck within 0.88 to 1.12 of the midpoint between the two. Light slides
  stay short. Dense experiment slides get more.
- **Expand inside the point, as much as it needs.** Keep the slide's terms and wording (word for word is fine),
  and explain them in plain words inside the point so it makes sense said out loud. There is no fixed number of
  extra sentences. A simple term may need one plain sentence. A hard idea or an experiment needs more. The aim
  is general: more explained than Version 24, less over-explained than Version 25. The examples below show the
  idea, not a quota.

## How to write so it is easy to say and to follow
These are measured from Version 25. The check script enforces the numbers.
1. **One idea per sentence, but let it flow.** Average 12 to 16 words, like Version 25. Not choppy. Fewer than
   1 in 5 sentences under 8 words. Join a short sentence to its neighbour with “because”, “so”, “and” or “when”
   when they carry one idea. Almost never over 25 words. Never over 32.
2. **Few commas.** About 0.6 commas per sentence on average. Never 4 commas in one sentence.
3. **Set the scene first, then give the items.** Say what the thing is before you list its parts.
   Give each item its own sentence or its own sub-point. Do not pack a list of values into one sentence.
4. **No tacked-on clauses.** No appositives like “the 7, the card that could prove the rule false.” No clauses
   that hang off the end with “which” or “, so” when they carry a new idea. Make a new sentence instead.
5. **Name things in full.** Say “the 7 card”, not “it” or “this one”, when the reader could lose track.
   Repeat the noun rather than force the reader to look back.
6. **Plain order.** Subject, then verb, then what happened. Put the reason in its own sentence, starting with
   “This is because” or “The reason is that”, or join with “because” only when the sentence stays short.
7. **Experiments in steps.** Who did it and the year. What participants did. What the groups or conditions were,
   each one on its own. What happened. What it means.
8. **Bold** key terms, effects, named studies with years and the main result sentence fragments. Keep bold runs
   short (at most 8 words). Markers must balance.

## The owner's example of the right amount
Version 24 (too short): “Decisions are the process of making choices between alternatives, and reasoning is
the process of drawing conclusions.”
Version 25 (good voice, too long): four sentences on each term.
Version 27 (target):
- **Decisions** are the process of making choices between alternatives. Any time we pick one option over another,
  such as which class to take, we are making a decision.
- **Reasoning** is the process of drawing conclusions. We take information we already have and use it to reach
  something new, such as a belief or a prediction.

## Before and after (the owner's own examples of what went wrong)
Version 24 said:
  “The rule is “If drinking beer, then 21 years old,” and the cards read Beer, Soda, 16 years old and 21 years old.”
Version 27 says:
  “The rule is “If a person is drinking beer, then they must be 21 years old.” There are four cards. Each card
  shows a person's drink on one side and their age on the other. The four cards read **Beer**, **Soda**,
  **16 years old** and **21 years old**.”

Version 24 said:
  “Most participants fail to do this with letters and numbers, which is why so few chose the 7, the card that
  could prove the rule false.”
Version 27 says:
  “Most participants do not look for a way to prove the rule false. This is why so few of them chose the 7 card.
  The 7 card is the one that could prove the rule false.”

## Sample of the target voice (Version 25, the Wason page)
- In the abstract version, participants see four cards. Each card has a letter on one side and a number on the
  other. The visible faces show **E**, **K**, **4**, and **7**.
- **The E card needs to be turned over.** E is a vowel, so the rule says an even number must be on the back.
  If the back shows an odd number, the rule is broken.
- **46% of participants indicated that the 4 card would need to be turned over.** This choice is incorrect.
  - The rule says vowels must have even numbers. It does not say that even numbers must have vowels.

## Hard rules (the build fails on these)
- No colon, semicolon, em dash, en dash, arrow, equals sign or backslash in the prose. Write ranges with “to”.
  Version 25 uses colons. Version 27 must not. Rewrite “Results: X” as “The results showed X.”
- Banned words and phrases: slide, slides, lecture, the professor, coworkers, et al., need not, pictured, thus,
  hence, “this shows”, “this illustrates”, “this demonstrates”, “as you can see”, “remember that”, “we now turn
  to”, next, “the key point”, “the key conclusion”, “in other words”, “it is important to”, respectively,
  the former, the latter.
- “picture” only as a verb meaning imagine. Never “the picture” or “a picture”.
- Researchers with years, exactly as Version 23 and 24 give them. “and colleagues”, never “et al.” or
  “coworkers”. Every “Name (year)” in Version 24's page must appear in your page.
- No “Label: sentence” lines, no rhetorical questions, no analogies the sources do not make.
- Each page stands alone. No reference to other slides or to earlier or later material.
- Every bullet is a full sentence or more (at least 4 words).

## Format
A Python file with a short docstring and one dict, same page keys as the Version 24 dict for this deck:

V27 = {
 2: [("Main point text.", ["Sub-point.", "Sub-point."]),
     ("Main point text.", [])],
 ...
}
Main points hold 1 to 4 sentences. Sub-points hold 1 to 3 sentences. Use curly quotes “ ” inside strings.

## Check
Run `python3 -B /Users/jordanlopez/Documents/Codex/2026-11-02/con/work/COGNITIVEPROCESSES/authoring/psyc301/version27/check_v27.py <deck>`
until it reports issues 0. Look at the review list. A number from Version 24 that is missing must come back if
it is on the slide or defines a result. A run copied from Version 25 should be reworded into your own sentence. A page that reuses Version 24 or 26 wording
fails and must be rewritten from the slide.
