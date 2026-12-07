# Version 31 teaching notes: brief for writers

Version 31 is Version 30 with better sentence construction. Version 30 is excellent in structure, content, level
of detail, formatting and teaching approach, and all of that stays exactly as it is. The only change is how the
sentences are built, so that each one is understood on the first reading.

## What stays the same (the build fails if these change)
- Every fact, number, researcher with year, example, finding, conclusion and bold slide term. Nothing added, dropped
  or made less detailed. Do not simplify the science and do not remove terminology.
- The same pages, with the same main points and sub-points in the same order and nesting. Same teaching voice.
- Same length. Each page within 10% of Version 30, the deck within 6%.
- All hard writing rules of Version 30 (V30-BRIEF.md): no colon, semicolon, dash or arrow; no "slide", "lecture",
  "professor", "et al.", "thus", "hence", "in other words"; "picture" only as a verb meaning imagine; no
  announcing or commenting sentences; no "Label: sentence"; no rhetorical questions; "and colleagues" for
  several authors; sentences under 31 words with fewer than 4 commas; each text piece at least 4 words;
  balanced `**bold**`; double-quoted Python strings; curly quotes for quoted speech.

## What changes: sentence construction, not vocabulary
The owner's example. Version 30 said "The solution is to tie the pliers onto the bottom of one string and start
it swinging." That is grammatically correct, but "start it swinging" is an indirect causative with a pronoun the
reader has to resolve, so it trips them up. Better: "The solution is to tie the pliers to the bottom of one
string and then set the string in motion so that it swings back and forth." It names the action and then the result.

Go through every sentence and ask whether it can be understood immediately on the first reading, without mentally
rearranging the words or working out what a phrase refers to. If not, rebuild the sentence, do not just swap a word.

1. Natural, direct structure. Subject, then verb, then object, in the order things happen. Say who does what.
2. Fix indirect causatives and phrasal tricks: "start it swinging", "get them talking", "leave it out", "set X going",
   "have people do X", "make it so that". Say the action and then the result, in two clauses or two sentences.
3. Fix ambiguous pronouns. If "it", "this", "that", "they" or "these" could point at more than one thing, or at
   something a sentence back, repeat the noun. Never open a sentence with "This" or "That" alone as the subject
   when it refers to a whole previous sentence. Name what it is ("This result", "This problem").
4. Describe actions and processes explicitly and in the natural order of events ("first", "then", "so", "because"),
   not compressed into noun phrases or participle tricks.
5. Break up sentences that make the reader hold a long clause in mind before the verb arrives. Move the verb earlier.
6. Fix unusual or awkward grammar: dangling or stacked participles, "which" referring to a whole clause without
   saying what, passive voice that hides who acts, inverted order, "such that", "whereby", "hence", sentence-final
   prepositions that sound odd, noun piles ("the neighboring squares color rule").
7. Keep an academically appropriate explaining voice. Not robotic, not childish, not stiff. Plain direct English
   that a smart student would say aloud.
8. A sentence that already reads naturally stays as it is. Expect roughly a third to half of the sentences to change.
   But look at every sentence, do not skim.

## Before and after examples
- Before: The solution is to tie the pliers onto the bottom of one string and start it swinging.
  After: The solution is to tie the pliers to the bottom of one string and then set the string in motion so that it swings back and forth.
- Before: People leave these coping mechanisms out when they forecast.
  After: When people forecast how they will feel, they forget to include these coping mechanisms.
- Before: Fixation means getting stuck on one feature of a problem so that the solution stays out of reach.
  After: Fixation means getting stuck on one feature of a problem, so the person cannot reach the solution.
- Before: That imagined situation helps with deciding validity. This is because it shows the conclusion.
  After: The imagined situation helps a person decide whether a syllogism is valid, because it shows whether the conclusion has to follow.

## Sources
The Version 30 file for your deck is the text to rebuild. The slide text for exact terms is under
/private/tmp/claude-501/s/679438629705/scratchpad/pages/ (only if a term is in doubt). Nothing else is a source.

## Output and check
Edit the file given in your task (it already starts as a copy of Version 30 with the names changed to V31).
Edit in place, page by page, working through every page. Write with Python or sed-free tools, whatever works,
but do not break the dict structure. Then run
    python3 -B authoring/psyc301/version31/check_v31.py <deck>
(deck is 6, 9, 10, 11, 12, 13, 14, ltm, enc or kn) and fix everything it reports. It requires the same structure,
numbers, researchers and bold terms, similar length, at least 25% of sentences rewritten, and none of the banned
patterns. Do not run the build and do not touch any other file.
