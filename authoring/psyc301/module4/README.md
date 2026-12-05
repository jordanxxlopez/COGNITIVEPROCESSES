# PSYC301 Module IV · Cumulative final

Module IV covers everything in Module II and Module III (collections 09 to 18). It owns no lecture, no notes
and no questions. It is a fourth coverage scope of the shared workspace.

- `psyc301-module4.js` joins the Module II and Module III lists (collections, questions, guide topics, core
  review, experiments) when the page loads and registers them as scope 4 (`PsycModule3.setScope(4)`). It also
  draws the Module IV home page, the connections page, the sources page and the one explanation-version
  control shared by all ten collections.
- `psyc301-module4-data.js` is built by `build.py` from `connections.json` (the connections across the two
  modules) and the home page words in `build.py`. This is the only text written for Module IV.
- Shared scripts that know about scope 4: `psyc301-module3.js` (setScope, missed questions),
  `psyc301-course-focus.js` (module choice, heading, practice sets started in Module IV),
  `quiz-progress.js` (saved sets get the `|module4` slot), `psyc301-videos/videos.js`,
  `course-module-buttons.js` (the switcher label).

## Study pages (same layout as the LING406 and LING285 cumulative modules)

`psyc301-module4.js` draws four pages for Module IV only: Study this first · Final (`m2first`), Notes by topic
(`m2bytopic`), What you can be asked (`m2ask`, card layout) and the Final review guide (`m2review`). All notes,
questions and answers are read from Modules II and III. `review-guide.json` maps each section of the final
study guide to note pages and question ids (ids from `dump_questions.cjs`), with the guide lines the notes do
not cover (`missing`) and the results the notes teach without the guide's researcher name (`unnamed`).
Questions on pages the guide does not name are listed last as "Also fair game".

## Rules

- Fix content in Module II or Module III. Module IV shows it with no rebuild.
- A collection added to Module III later (presentations, articles and labs) joins Module IV by itself. The
  practice test stays balanced across however many collections there are, 100 questions at most.
- Every connection cites at least one Module II page and one Module III page, and states only what those
  pages state. `build.py` checks the page ids and the banned wording.

## Rebuild

1. Edit `connections.json` (or HERO / REVISION in `build.py`).
2. `python3 authoring/psyc301/module4/build.py`
3. Bump `psyc301-module4-data.js?v=` in `index.html`.
4. `node tests/psyc301-module4.test.cjs`
