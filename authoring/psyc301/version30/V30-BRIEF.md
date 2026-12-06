# Version 30 teaching notes: brief for writers

Version 30 says exactly what Version 29 says, in easier wording. The owner reads these notes aloud to teach the
material to themself, and some of Version 29 is hard to follow because of formal or abstract wording. Version 30
fixes only that. It is a plain-language rewrite of each page, not new notes.

## What stays the same (the build fails if these change)
- Every fact, number, researcher with year, example, finding and conclusion on the page. Nothing added, nothing
  dropped, no new example, no new study, no outside knowledge.
- The slide's own terms and definitions. A term in **bold** stays in the same words, because that is what the exam
  uses. The slide's definition of a term stays in the slide's words the first time it appears. Then say what it
  means in plain words in the next sentence.
- The same pages, and the same main points and sub-points in the same order and nesting (V30 = {page: [(main, [subs])]}).
- Researcher names and years exactly as Version 29 gives them. "and colleagues", never "et al." or "coworkers".
- The same length. Each page must stay within 12% of its Version 29 length and the whole deck within 5%. Do not
  shorten by cutting content and do not pad. Easier wording often needs a few more words, so trade short
  hard words for longer plain ones and balance with the places where Version 29 was wordy.

## What changes
1. Replace formal or abstract words with everyday ones. Examples: utilize to use, approximately to about,
   demonstrate to show, subsequently to later, individuals to people, in order to to to, prior to before,
   commence to start, sufficient to enough, numerous to many, obtain to get, require to need, indicate to
   show, constitute to make up, representation to a mental picture or description (say what it is),
   mechanism to system or process, selective attention to paying attention to only some things.
2. Turn noun-heavy phrases into plain verbs and people doing things. "Selective attention to the stereotypical
   behaviors makes these behaviors more available" becomes "When people notice only the behaviors that fit the
   stereotype, those behaviors come to mind most easily, so they feel more available."
3. One idea at a time, in full sentences that join to each other with "so", "because", "which means", "but", "and
   then". Say who does what. No stacked clauses, no lists crammed into one sentence, no dropped subjects. A typical
   sentence is 12 to 20 words. Do not make the text choppy: keep the sentences connected so it flows when said aloud.
   No more than 9% of sentences under 6 words.
4. When a technical word has to stay, because the slide uses it, give a short plain meaning right where it first
   appears on the page, in the same sentence or the next one. If Version 29 already does this, keep it.
5. Say what a number or comparison means in plain words ("about half", "twice as many") next to the number.
   Keep the exact number too.
6. Easier does not mean childish. Keep the exact terms and keep the ideas whole.

## Before and after examples (from Version 29)
- Before: Illusory correlation is also closely related to the **availability heuristic** because selective attention to the stereotypical behaviors makes these behaviors more “available.”
  After: Illusory correlation is also closely tied to the **availability heuristic**. People notice the behaviors that fit the stereotype, so those behaviors come to mind most easily and feel more “available.”
- Before: Amnesia wrecks explicit recall yet spares repetition priming, so explicit and implicit memory depend on separate mechanisms.
  After: People with amnesia lose explicit recall, but they still show **repetition priming**. So explicit memory and implicit memory depend on different systems.
- Before: That imagined situation can be used to help determine the validity of syllogisms in deductive reasoning.
  After: We can use that imagined situation to decide whether a syllogism is valid, which means its conclusion has to be true whenever its premises are true.
- Before: Because of this overlap, mechanical devices have a widely distributed semantic representation.
  After: Because of this overlap, **mechanical devices** have a widely spread **semantic representation**, which means the knowledge about them is stored across many areas. (Only add a plain meaning like this when the page already supports it.)
- Before: The other aim was to learn whether Iranians who treat the Iranian nuclear program as a sacred value would be amenable to material incentives/disincentives to compromise.
  After: The other aim was to find out whether Iranians who treat the nuclear program as a sacred value would be open to material rewards or penalties for compromising.

## Hard writing rules (the build fails on these)
- No colon, semicolon, em dash, en dash or arrow anywhere. Write ranges with "to". Hyphens inside words are fine.
- Banned: slide, lecture, the professor, coworkers, et al., need not, pictured, thus, hence, this shows,
  this illustrates, this demonstrates, as you can see, remember that, we now turn to, the key point, the key
  conclusion, in other words, it is important to, "picture of", "the picture", "a picture".
- "picture" only as a verb meaning imagine.
- No sentence that only announces or comments on the notes ("We start with two terms", "Here is the problem",
  "Take gambling", "There is divergent thinking", "Together these problems point to one conclusion", "The three
  effects tell one story", "The basic effect is simple"). Every sentence states a fact about the topic.
- No "Label: sentence" lines, no analogies the slide does not make, no rhetorical questions.
- `**bold**` markers balance. Bold runs stay short (8 words or fewer).
- Each text piece is at least 4 words. Sentences under 31 words, fewer than 4 commas in any sentence.
- Use double-quoted Python strings. Curly quotes for quoted speech as in Version 29.

## Sources
1. The Version 29 file for your deck (the thing you rewrite). It already says what each slide says.
2. The slide text of your deck, for the exact words of terms and definitions (path given in your task).
Nothing else is a source. You do not need to open slide images. When Version 29 reads a number or a
relationship off a figure, keep that reading as it is.

## Output
A Python file with a one-line docstring and `V30 = {...}`, same pages and same structure as the Version 29 file.
Work through the file page by page. Write the file in several pieces if it is long (create it, then append the
rest with a shell heredoc), then run the check and fix everything it reports:
    python3 -B authoring/psyc301/version30/check_v30.py <deck>
(deck is 6, 9, 10, 11, 12, 13, 14, ltm, enc or kn). The check also requires an easier deck overall: a lower
reading grade and at least 8% fewer long words (3 or more syllables) outside bold terms than Version 29. If it
says the deck is not easy enough, go back over the pages and replace more formal words and noun phrases. If it
says the length is off, fix the pages it names.
