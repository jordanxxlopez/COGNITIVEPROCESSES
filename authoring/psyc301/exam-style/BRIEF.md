# Exam-style practice problems (PSYC301 final)

On 2026-12-08 the course posted 5 practice problems for the final, each rated for difficulty (3, 5, 7, 8 and 10
out of 10). Each had 4 options and an answer key that says why the right answer is right and why each tempting
wrong answer tempts people. You are writing NEW problems built the same way. Do not reuse his items word for word
and do not copy his scenarios, but do copy how he builds them.

## His five problems (for style only, do not reuse)

1. (3/10) A word list, one question per word. Which question gives the best later recall? Options are a capital
   letters question, a rhyme question, a "does it fit in the sentence" question, a vowel count question.
   Key: the sentence question forces meaning (deep processing). The others are about how the word looks or sounds.
2. (5/10) Godden and Baddeley's divers learned on land or underwater and were tested in one place or the other.
   Recall was best when the places matched. Which principle? Levels of processing, encoding specificity, spacing,
   generation. Key: encoding specificity. Trap: "levels of processing" catches students matching on the word
   "encoding" without asking what was manipulated.
3. (7/10) Collins and Quillian predicts more levels means slower verification. Which finding is a PROBLEM for the
   model? Right answer: "A pig is an animal" is faster than "A pig is a mammal." Traps: two options the model
   predicts correctly (tempting because they are the familiar example), and a typicality-style result.
4. (8/10) One group judges meaning, one judges rhyme, then a rhyming test. The rhyme group wins. What does this
   show? Right answer: memory is best when the processing at encoding matches the processing at retrieval
   (transfer-appropriate processing, Morris and colleagues). Trap: "shallow is generally better" over-generalizes.
   It is an 8 because students must drop the "deeper is always better" rule from problem 1.
5. (10/10) Wason four-card task with D, F, 3, 7 and the rule "if D then 3". Answer: D and 7. Trap: D and 3 is the
   confirmation-bias answer most people choose. D, 3 and 7 tempts students who know "D and 3 is wrong" but still
   do not trust leaving the 3 alone.

## What makes his problems work (copy these moves)

- The stem describes a situation, a study or a result in plain words. It rarely asks "What did X find?" It asks
  you to apply, name, predict or find the problem.
- The four options are all real course terms or real results. Wrong options are tempting for a NAMEABLE reason:
  a shared keyword, a familiar example, an over-generalized rule, the common human bias, a half-right version.
- Difficulty rises with how much thinking is needed, not with obscure facts:
  - 2–4: apply one principle to a plain new case.
  - 5–6: name the principle or effect behind a described study or everyday case, with a keyword trap.
  - 7–8: find the result that breaks a model, or an exception that overturns an earlier rule, or tell two close
    ideas apart.
  - 9–10: a logic or reasoning problem where the intuitive answer is the classic wrong one, or a two-step case
    that combines two ideas.
- Use these question moves, mixed: apply-principle, name-the-principle, model-vs-finding, exception-to-rule,
  logic-trap, close-concepts, predict-result.

## Your job

Read the notes files you are given (they are the site's own notes, which is what the exam tests). For each
collection write the number of problems given in your task, with this difficulty mix per collection: about 20%
at 2–4, 35% at 5–6, 30% at 7–8, 15% at 9–10. Spread the problems over the whole collection, but favor the
results, models and named studies that carry the most weight. Every fact must come from the notes file. If a
study, year or result is not in the notes, do not use it.

Write one JSON file per collection: `authoring/psyc301/exam-style/problems/cNN.json`, a list of objects:

```json
{
  "id": "c17-01",
  "collection": "17",
  "difficulty": 5,
  "move": "name-the-principle",
  "topic": "Encoding specificity",
  "stem": "...",
  "options": ["...", "...", "...", "..."],
  "correct": 1,
  "explain": "Why the right answer is right, 1 to 3 short sentences.",
  "traps": {"0": "Why option A tempts people and why it is wrong.", "2": "...", "3": "..."}
}
```

- `traps` has one entry for EACH wrong option (keys are the option index as a string). Say what makes it
  tempting, then why it is wrong. One or two sentences each.
- Put the correct answer at different positions. Across your file each position (0–3) should be used about
  equally. The correct option must not be the longest option most of the time.
- Options are short. No "all of the above" or "none of the above". No "both A and B" unless the logic needs it.

## Writing rules (checked by `check.py`)

- Plain everyday words, short sentences, cause and effect with "because" and "so". Use the real course terms.
- Researchers always with a year as in the notes: "Craik and Tulving (1975)", "Morris and colleagues (1977)".
  Never "et al.", never "coworkers", never "&".
- In `stem`, `explain`, `traps` and `topic`: no colons, no semicolons, no dashes of any kind, no arrows. (Quoted
  sentences inside options are fine, and a stem may quote a rule in quotation marks.)
- Never mention slides, lectures, the professor, the textbook, "the notes" or "the course". Never "picture" as a
  noun. No rhetorical questions in explanations. No analogies the notes do not make.
- Do not explain with "Students who..." more than a few times per file. Vary the trap wording.

Run `python3 authoring/psyc301/exam-style/check.py cNN` on each file and fix everything it reports. Then
read your problems once as a student would. Each one needs exactly one defensible right answer.
