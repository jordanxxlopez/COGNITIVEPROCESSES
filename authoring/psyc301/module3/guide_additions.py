"""Study guide additions for Collections 16 and 17 (added 2026-12-05 at Jordan's request).

The final study guide names researchers, patients and results that the chapter slides do not show. Jordan
asked for them to be taught where they belong. Each addition is written from the study guide line (and, for
Little Albert, from the Module I slide that teaches it). Nothing beyond that line is stated as a result.

note(): one more paragraph in the Original wording and one more point in the plain wording of a slide, so
        every note version carries it.
q():    one practice question with its College-Level and Simplified wordings. Appended, so ids stay stable.
qa():   one Q&A item, marked added=True so build.py numbers it after the existing items.
"""
import ltm_content, ltm_aids, ltm_question_versions
import enc_content, enc_aids, enc_question_versions

SETS = {'ltm': (ltm_content, ltm_aids, ltm_question_versions), 'enc': (enc_content, enc_aids, enc_question_versions)}
ADDED = {'ltm': [], 'enc': []}   # pages that received an addition, for the build check


def note(c, page, original, text, children=()):
    section = next(s for s in SETS[c][0].SECTIONS if s['page'] == page)
    section['original'].append(original)
    section['v22'].append(dict(text=text, children=list(children)))
    ADDED[c].append(page)


def q(c, page, kind, base, why, college, simple):
    content, _, versions = SETS[c]
    content.QUESTIONS.append(dict(page=page, kind=kind, stem=base[0], options=list(base[1:]), correct=0, why=why))
    versions.V[len(content.QUESTIONS) - 1] = dict(college=dict(stem=college[0], options=list(college[1:])),
                                                 simple=dict(stem=simple[0], options=list(simple[1:])))


def qa(c, slides, topic, score, question, answer, deep, who=None):
    SETS[c][1].QA.append(dict(slides=slides, topic=topic, score=score, q=question, a=answer, deep=deep, who=who,
                              bank=True, kind='slide', note=None, added=True))


def experiment(c, title, pages):
    SETS[c][0].EXPERIMENTS.append((title, pages))


# ───────────────────────── Collection 16 · Long-Term Memory: Structure ─────────────────────────

# Rundus (1971) · primacy
note('ltm', 6,
     'The rehearsal counts come from <strong>Rundus (1971)</strong>. He counted how many times each word in the list was rehearsed. The first words were rehearsed the most, and they were also recalled well.',
     '**Rundus (1971)** made the rehearsal counts. He counted how many times each word in the list was rehearsed, and the first words were rehearsed the most.')
q('ltm', 6, 'researcher',
  ('What did Rundus (1971) contribute to the explanation of the primacy effect?',
   'Rehearsal counts, which showed that the first words in a list are rehearsed the most.',
   'A 30-second delay, which showed that the last words in a list are lost.',
   'A change of word category, which showed that recall recovers on the fourth trial.',
   'A recognition test, which showed that the wording of a sentence is forgotten.'),
  'Rundus (1971) counted rehearsals for each word in a list. The first words were rehearsed the most, which supports the idea that the primacy effect comes from extra rehearsal that moves the early words into long-term memory.',
  ('Which evidence from Rundus (1971) supports the rehearsal account of the primacy effect?',
   'Counts of rehearsals, which were highest for the words at the start of the list.',
   'A filled delay before recall, which removed the advantage of the final words.',
   'A switch in the meaning category of the words, which restored recall.',
   'A sentence recognition test, which showed memory for meaning.'),
  ('What did Rundus (1971) count?',
   'How many times each word in the list was rehearsed.',
   'How many digits a person could repeat in order.',
   'How many seconds people waited before recall.',
   'How many sentences people recognized.'))
qa('ltm', [6], 1, 8.5, 'What did Rundus (1971) show about the primacy effect?',
   'Rundus (1971) counted how many times each word in a list was rehearsed. The first words were rehearsed the most, and they were recalled well. This supports the explanation that the primacy effect comes from extra rehearsal.',
   ['**Rundus (1971)** counted the **rehearsals** for each word in a list.',
    '- The **first words were rehearsed the most**, and the count dropped for later words.',
    '- Recall dropped in the same way from the first words to the middle words.',
    '- So more rehearsal goes with better recall, which fits the idea that rehearsal moves the early words into **long-term memory**.'],
   who='Rundus (1971)')

# Glanzer and Cunitz (1966) · recency
note('ltm', 7,
     'The delay test comes from <strong>Glanzer and Cunitz (1966)</strong>. Participants counted for <strong>30 seconds</strong> before recall. The counting delay wiped out the recency effect and left the primacy effect.',
     '**Glanzer and Cunitz (1966)** ran the delay test. People counted for **30 seconds** before recall. The counting delay wiped out the recency effect and left the primacy effect.',
     ['Counting kept people from rehearsing the last words, so those words were lost from short-term memory.'])
q('ltm', 7, 'researcher',
  ('What did Glanzer and Cunitz (1966) find when people counted for 30 seconds before recall?',
   'The recency effect was wiped out, and the primacy effect remained.',
   'The primacy effect was wiped out, and the recency effect remained.',
   'Both the primacy effect and the recency effect were wiped out.',
   'Both the primacy effect and the recency effect became larger.'),
  'Glanzer and Cunitz (1966) had people count for 30 seconds before recall. The last words were no longer in short-term memory, so the recency effect disappeared. The early words were already in long-term memory, so the primacy effect remained.',
  ('In Glanzer and Cunitz (1966), a 30-second counting task came between the list and recall. What happened to the serial position curve?',
   'The advantage for the final words disappeared, and the advantage for the first words stayed.',
   'The advantage for the first words disappeared, and the advantage for the final words stayed.',
   'Recall became equal at every position in the list.',
   'Recall for the middle words rose above recall for the first words.'),
  ('Which effect did the 30-second counting delay of Glanzer and Cunitz (1966) remove?',
   'The recency effect.',
   'The primacy effect.',
   'The self-reference effect.',
   'The generation effect.'))
qa('ltm', [7], 1, 9, 'What did Glanzer and Cunitz (1966) do, and what does the result show?',
   'Glanzer and Cunitz (1966) had people count for 30 seconds before recalling a list. The delay wiped out the recency effect and left the primacy effect. This shows that the recency effect depends on short-term memory and the primacy effect depends on long-term memory.',
   ['**Glanzer and Cunitz (1966)** added a **30-second counting delay** before recall.',
    '- The delay **wiped out the recency effect**. The last words were no longer in short-term memory.',
    '- The **primacy effect remained**. The early words were already in long-term memory.',
    '- So the two ends of the serial position curve come from two memory systems.'],
   who='Glanzer and Cunitz (1966)')
experiment('ltm', 'Rundus (1971), Glanzer and Cunitz (1966) · Rehearsal counts and the 30-second counting delay', [6, 7])

# Coding: physiological and mental approaches
note('ltm', 8,
     'Coding can be studied in two ways. The <strong>physiological approach to coding</strong> asks how a stimulus is represented by the firing of neurons. The <strong>mental approach to coding</strong> asks how a stimulus is represented in the mind, such as by its appearance, its sound or its meaning.',
     'Coding can be studied in two ways. The **physiological approach to coding** asks how a stimulus is represented by the firing of neurons. The **mental approach to coding** asks how a stimulus is represented in the mind.',
     ['Visual, auditory and semantic coding belong to the mental approach.'])
qa('ltm', [8], 2, 6.5, 'What is the difference between the physiological approach and the mental approach to coding?',
   'The physiological approach asks how a stimulus is represented by the firing of neurons. The mental approach asks how a stimulus is represented in the mind, such as by its appearance, its sound or its meaning.',
   ['The **physiological approach to coding** asks how a stimulus is represented by the **firing of neurons**.',
    '- The **mental approach to coding** asks how a stimulus is represented **in the mind**.',
    '- Visual, auditory and semantic coding are answers from the mental approach.'])

# H.M. on the serial position curve
note('ltm', 15,
     'H.M. had an <strong>intact digit span</strong> and a normal <strong>recency effect</strong>, and he showed <strong>no primacy effect</strong>. He kept his old memories and could still learn new motor skills. The <strong>hippocampus</strong> and the surrounding <strong>medial temporal lobe</strong> are needed to encode new long-term memories.',
     'On memory tests, H.M. had an **intact digit span** and a normal **recency effect**, and he showed **no primacy effect**.',
     ['The recency effect needs only short-term memory. The primacy effect needs new long-term memories, which H.M. could not form.',
      'H.M. kept his old memories and could still learn new motor skills.',
      'The **hippocampus** and the **medial temporal lobe** around it are needed to encode new long-term memories.'])
q('ltm', 15, 'application',
  ('H.M. is given a list of words and asked to recall them right away. Which result is expected?',
   'A normal recency effect and no primacy effect.',
   'A normal primacy effect and no recency effect.',
   'No primacy effect and no recency effect.',
   'A larger primacy effect than healthy people show.'),
  'H.M. had normal short-term memory, so the last words were still available and he showed a recency effect. The primacy effect depends on moving the early words into long-term memory, which H.M. could not do, so he showed no primacy effect.',
  ('Which serial position pattern fits a patient who has intact short-term memory and cannot form new long-term memories, as H.M. did?',
   'The advantage for the last words is present, and the advantage for the first words is absent.',
   'The advantage for the first words is present, and the advantage for the last words is absent.',
   'Both advantages are absent.',
   'Both advantages are larger than normal.'),
  ('Which of these did H.M. fail to show?',
   'The primacy effect.',
   'The recency effect.',
   'A normal digit span.',
   'Learning of a new motor skill.'))
qa('ltm', [15], 4, 8.5, 'What did H.M. show on the serial position curve, and why?',
   'H.M. showed a normal recency effect and no primacy effect. The recency effect needs only short-term memory, which he had. The primacy effect needs new long-term memories, which he could not form.',
   ['H.M. had an **intact digit span** and a normal **recency effect**.',
    '- He showed **no primacy effect**.',
    '- The recency effect needs only **short-term memory**, which still worked.',
    '- The primacy effect needs new **long-term memories**, which he could not form.',
    '- He kept his old memories and could still learn new motor skills.'])

# Clive Wearing, task difficulty, Ranganath and D'Esposito (2001)
note('ltm', 16,
     '<strong>Clive Wearing</strong> had damage to the <strong>medial temporal lobe</strong>, the part of the brain that contains the hippocampus. A double dissociation shows that the two kinds of memory are at least partly independent, and it <strong>rules out task difficulty</strong> as the explanation. If one task were simply harder, damage would always harm that task first, and no patient would show the reverse pattern.',
     '**Clive Wearing** had damage to the **medial temporal lobe**, the part of the brain that contains the hippocampus.')
note('ltm', 16,
     '<strong>Ranganath and D’Esposito (2001)</strong> scanned people during a working memory task and a long-term memory task that both used faces. The <strong>hippocampus</strong> was most active during the delay of the working memory task. The <strong>parahippocampal gyrus</strong> stayed active while faces were encoded for the long-term memory task, and it became active again at retrieval.',
     'The double dissociation shows that short-term and long-term memory are at least **partly independent**. It also **rules out task difficulty**.',
     ['If one task were simply harder, damage would always harm that task first. No patient would then show the reverse pattern.'])
note('ltm', 16,
     'So the hippocampus takes part in holding new information over a short delay as well as in long-term memory.',
     '**Ranganath and D’Esposito (2001)** scanned people during a working memory task and a long-term memory task with faces. The **hippocampus** was most active during the delay of the working memory task.',
     ['The **parahippocampal gyrus** stayed active while faces were encoded for the long-term memory task, and it became active again at retrieval.',
      'So the hippocampus also takes part in holding new information over a short delay.'])
q('ltm', 16, 'researcher',
  ('What did Ranganath and D’Esposito (2001) find about the hippocampus?',
   'It was most active during the delay of a working memory task with faces.',
   'It was silent during every working memory task.',
   'It was active only when people retrieved facts they had learned years earlier.',
   'It was most active when people repeated strings of digits.'),
  'Ranganath and D’Esposito (2001) scanned people during a working memory task and a long-term memory task with faces. The hippocampus was most active during the working memory delay. The parahippocampal gyrus stayed active during encoding for the long-term memory task and became active again at retrieval.',
  ('In the face tasks of Ranganath and D’Esposito (2001), when was the hippocampus most active?',
   'While a face was being held across the delay of the working memory task.',
   'While old facts were being retrieved from semantic memory.',
   'While people rested between the two tasks.',
   'While people repeated a list of digits out loud.'),
  ('Which brain area was most active during the working memory delay in Ranganath and D’Esposito (2001)?',
   'The hippocampus.',
   'The parietal lobe.',
   'The cerebellum.',
   'The occipital lobe.'))
q('ltm', 16, 'design',
  ('Why does a double dissociation rule out task difficulty as the explanation for a patient’s deficit?',
   'If one task were simply harder, no patient would fail the other task while passing that one.',
   'A double dissociation uses the same task for both patients.',
   'Patients in a double dissociation are tested only on easy tasks.',
   'Task difficulty changes memory only in healthy people.'),
  'If one task were simply harder, brain damage would always harm that task first. A double dissociation includes a patient with the reverse pattern, who does well on the supposedly harder task and poorly on the other one. So difficulty cannot explain the results.',
  ('H.M. fails long-term memory tasks and passes short-term memory tasks. K.F. shows the reverse. Why can the difficulty of the tasks not explain this?',
   'If one task were harder, both patients would fail that task. Here each patient fails a different task.',
   'Both patients were given tasks of exactly equal length.',
   'Difficulty affects only healthy participants.',
   'The two patients were tested by the same researcher.'),
  ('What does a double dissociation rule out?',
   'That one task is simply harder than the other.',
   'That the brain is involved in memory.',
   'That patients can have memory loss.',
   'That short-term memory exists.'))
qa('ltm', [16], 4, 8, 'What did Ranganath and D’Esposito (2001) find?',
   'Ranganath and D’Esposito (2001) scanned people during a working memory task and a long-term memory task with faces. The hippocampus was most active during the delay of the working memory task. The parahippocampal gyrus stayed active during encoding for the long-term memory task and became active again at retrieval.',
   ['**Ranganath and D’Esposito (2001)** used a **working memory task** and a **long-term memory task**, both with faces.',
    '- The **hippocampus** was most active during the **delay of the working memory task**.',
    '- The **parahippocampal gyrus** stayed active while faces were encoded for the long-term memory task.',
    '- The parahippocampal gyrus became active again at retrieval.',
    '- So the hippocampus also takes part in holding new information over a short delay.'],
   who='Ranganath and D’Esposito (2001)')
qa('ltm', [16], 4, 8, 'Who was Clive Wearing, and why does the double dissociation rule out task difficulty?',
   'Clive Wearing had damage to the medial temporal lobe. Like H.M., he had normal short-term memory and impaired long-term memory. The double dissociation rules out task difficulty because each patient fails a different task. If one task were simply harder, that task would fail in every patient.',
   ['**Clive Wearing** had damage to the **medial temporal lobe**, which contains the hippocampus.',
    '- Like H.M., he had **normal short-term memory** and **impaired long-term memory**.',
    '- **K.F.** had the reverse pattern.',
    '- If one task were simply harder, damage would always harm that task first.',
    '- Each patient fails a different task, so **task difficulty cannot explain the results**. The two kinds of memory are at least partly independent.'])
experiment('ltm', 'Ranganath and D’Esposito (2001) · Hippocampus during a working memory delay', [16])

# Barclay and Wellman (1986) · episodic memory is not guaranteed to be accurate
note('ltm', 18,
     'Reliving an event does <strong>not guarantee that the memory is accurate</strong>. In a diary study, <strong>Barclay and Wellman (1986)</strong> tested people on entries from their own diaries. People recognized <strong>94 percent</strong> of their real entries. They also accepted <strong>50 percent</strong> of entries that had been altered and <strong>23 percent</strong> of entries that were new, and the errors grew with time.',
     'Reliving an event does **not guarantee that the memory is accurate**. **Barclay and Wellman (1986)** ran a diary study and tested people on entries from their own diaries.',
     ['People recognized **94 percent** of their real entries.',
      'They also accepted **50 percent** of entries that had been altered and **23 percent** of entries that were new.',
      'The errors grew as more time passed.'])
q('ltm', 18, 'researcher',
  ('What did the diary study of Barclay and Wellman (1986) show about episodic memory?',
   'People recognized most real entries and also accepted many altered or new entries as their own.',
   'People rejected every entry that had been altered.',
   'People recognized fewer than half of their real entries.',
   'People remembered the wording of entries better than the events.'),
  'In Barclay and Wellman (1986), people recognized 94 percent of their real diary entries. They also accepted 50 percent of altered entries and 23 percent of new entries, and this grew worse with time. So episodic memory comes with no guarantee of accuracy.',
  ('In Barclay and Wellman (1986), people were tested on real, altered and new diary entries. Which outcome was found?',
   'High recognition of real entries, with half of the altered entries also accepted.',
   'High recognition of real entries, with every altered entry rejected.',
   'Low recognition of real entries and of altered entries.',
   'Equal acceptance of real, altered and new entries.'),
  ('What does Barclay and Wellman (1986) show about episodic memories?',
   'They are not guaranteed to be accurate.',
   'They are always accurate.',
   'They do not involve personal events.',
   'They cannot be tested.'))
qa('ltm', [18], 5, 8.5, 'What did Barclay and Wellman (1986) find in their diary study?',
   'People recognized 94 percent of their real diary entries. They also accepted 50 percent of entries that had been altered and 23 percent of entries that were new, and the errors grew with time. So an episodic memory can feel relived and still be wrong.',
   ['**Barclay and Wellman (1986)** tested people on entries from their own diaries.',
    '- People recognized **94 percent** of their real entries.',
    '- They accepted **50 percent** of altered entries and **23 percent** of new entries.',
    '- The errors grew as more time passed.',
    '- So episodic memory comes with **no guarantee of accuracy**.'],
   who='Barclay and Wellman (1986)')
experiment('ltm', 'Barclay and Wellman (1986) · Diary study of episodic memory', [18])

# Levine: overlapping and distinct regions
note('ltm', 21,
     'The two kinds of retrieval also activated some of the same areas. So the brain regions for episodic and semantic memory are <strong>partly overlapping and partly distinct</strong>.',
     'The two kinds of retrieval also activated some of the same areas. So the brain regions for episodic and semantic memory are **partly overlapping and partly distinct**.')

# Curling example and source amnesia
note('ltm', 22,
     '<strong>Knowledge shapes what a person notices and remembers.</strong> A person who knows the rules of curling, a sport played on ice, notices and remembers more of a match than a person who does not know them. When a person keeps a fact but loses the memory of when and where it was learned, this is called <strong>source amnesia</strong>.',
     '**Knowledge shapes what a person notices and remembers.** A person who knows the rules of curling, a sport played on ice, notices and remembers more of a match than a person who does not know them.',
     ['So semantic memory guides what goes into episodic memory.',
      'Keeping a fact but losing the memory of when and where it was learned is called **source amnesia**.'])
q('ltm', 22, 'application',
  ('Two people watch the same curling match. One knows the rules of curling and one does not. What is expected?',
   'The person who knows the rules notices and remembers more of the match.',
   'The person who does not know the rules remembers more, because everything is new.',
   'Both people remember the match equally, because they saw the same events.',
   'Neither person forms an episodic memory of the match.'),
  'Knowledge shapes what a person notices and remembers. The person with semantic knowledge of curling understands what is happening, so more of the match is noticed and stored in episodic memory.',
  ('Which outcome shows semantic memory influencing episodic memory in the curling example?',
   'A viewer who knows the sport forms a richer memory of the match than a viewer who does not.',
   'A viewer who has never seen the sport forms the most detailed memory of the match.',
   'Two viewers form identical memories because the match was the same.',
   'A viewer forgets the rules of the sport after watching one match.'),
  ('Who remembers more of a curling match?',
   'A person who knows the rules of curling.',
   'A person who does not know the rules.',
   'Both remember the same amount.',
   'Neither remembers anything.'))
qa('ltm', [22], 6, 7.5, 'What does the curling example show, and what is source amnesia?',
   'A person who knows the rules of curling notices and remembers more of a match than a person who does not. This shows that knowledge shapes what a person notices and remembers. Source amnesia is keeping a fact but losing the memory of when and where it was learned.',
   ['**Knowledge shapes what a person notices and remembers.**',
    '- A person who knows the rules of curling notices and remembers more of a match.',
    '- So **semantic memory** guides what goes into **episodic memory**.',
    '- **Source amnesia** is keeping a fact but losing the memory of when and where it was learned.'])

# K.C. and D.B. · imagining the future
note('ltm', 26,
     'Patients support the link between memory and the future. <strong>K.C.</strong> and <strong>D.B.</strong> had lost episodic memory, and they <strong>could not imagine their own future</strong>. D.B. could still imagine public events.',
     'Patients support the link between memory and the future. **K.C.** and **D.B.** had lost episodic memory, and they **could not imagine their own future**.',
     ['D.B. could still imagine public events.',
      'So imagining a personal future depends on episodic memory.'])
q('ltm', 26, 'application',
  ('K.C. and D.B. had lost episodic memory. What else were they unable to do?',
   'Imagine events in their own future.',
   'Recall general facts about the world.',
   'Hold a string of digits for a few seconds.',
   'Learn a new motor skill with practice.'),
  'K.C. and D.B. could not imagine their own future. This fits the idea that episodic memories supply the details a person uses to imagine future events. D.B. could still imagine public events, which do not depend on personal episodic memory.',
  ('Which finding from patients K.C. and D.B. supports a link between episodic memory and thinking about the future?',
   'Both had lost episodic memory, and neither could imagine a personal future.',
   'Both had lost semantic memory, and neither could state general facts.',
   'Both had lost short-term memory, and neither could repeat digits.',
   'Both had lost procedural memory, and neither could learn a skill.'),
  ('What could D.B. still imagine?',
   'Public events.',
   'Events in his own future.',
   'His own past experiences in detail.',
   'Nothing at all.'))
qa('ltm', [26], 8, 8, 'What do K.C. and D.B. show about memory and the future?',
   'K.C. and D.B. had lost episodic memory, and they could not imagine their own future. D.B. could still imagine public events. This shows that imagining a personal future depends on episodic memory.',
   ['**K.C.** and **D.B.** had lost **episodic memory**.',
    '- Both **could not imagine their own future**.',
    '- D.B. could still imagine **public events**.',
    '- So imagining a personal future depends on episodic memory.',
    '- This agrees with **Addis and colleagues (2007)**, who found that remembering the past and imagining the future use a shared network.'])

# Knowlton and colleagues (1996) · weather-prediction task
note('ltm', 30,
     '<strong>Knowlton and colleagues (1996)</strong> used a <strong>weather-prediction task</strong>, which is learned by practice. <strong>Amnesic patients learned the task</strong> but could not answer questions about it. <strong>Patients with Parkinson’s disease showed the reverse.</strong>',
     '**Knowlton and colleagues (1996)** used a **weather-prediction task**, which is learned by practice. **Amnesic patients learned the task** but could not answer questions about it.',
     ['**Patients with Parkinson’s disease showed the reverse.** They could answer questions about the task but did not learn it.',
      'So learning a task and remembering facts about the task can be separated.'])
q('ltm', 30, 'researcher',
  ('What did Knowlton and colleagues (1996) find with the weather-prediction task?',
   'Amnesic patients learned the task but could not answer questions about it, and Parkinson’s patients showed the reverse.',
   'Amnesic patients and Parkinson’s patients both failed to learn the task.',
   'Amnesic patients could answer questions about the task but could not learn it, and Parkinson’s patients did both.',
   'Parkinson’s patients learned the task faster than healthy people.'),
  'In Knowlton and colleagues (1996), amnesic patients learned the weather-prediction task but could not answer questions about it. Parkinson’s patients showed the reverse. The two groups form a double dissociation between learning a task by practice and explicit memory for the task.',
  ('Which pattern in Knowlton and colleagues (1996) forms a double dissociation?',
   'Amnesic patients learned the task without explicit memory for it, and Parkinson’s patients had the explicit memory without the learning.',
   'Both patient groups learned the task and both remembered the training.',
   'Neither patient group learned the task or remembered the training.',
   'Healthy people learned the task and both patient groups did not.'),
  ('In Knowlton and colleagues (1996), which patients learned the weather-prediction task but could not answer questions about it?',
   'Amnesic patients.',
   'Parkinson’s patients.',
   'Patients with a reduced digit span.',
   'No patients.'))
qa('ltm', [30], 10, 8.5, 'What did Knowlton and colleagues (1996) find with the weather-prediction task?',
   'Amnesic patients learned the weather-prediction task but could not answer questions about it. Patients with Parkinson’s disease showed the reverse. This separates learning a task by practice from explicit memory for the task.',
   ['**Knowlton and colleagues (1996)** used a **weather-prediction task**, which is learned by practice.',
    '- **Amnesic patients learned the task** but could not answer questions about it.',
    '- **Parkinson’s patients showed the reverse.**',
    '- The two groups form a **double dissociation**.',
    '- So learning a task by practice is separate from explicit memory for the task.'],
   who='Knowlton and colleagues (1996)')
experiment('ltm', 'Knowlton and colleagues (1996) · Weather-prediction task', [30])

# Little Albert and the feeling about a person
note('ltm', 39,
     'The <strong>“Little Albert” experiment</strong> of <strong>Watson and Rayner (1920)</strong> is an example of classical conditioning. A loud noise was paired with every presentation of a rat, and the 9-month-old became frightened by the rat. Conditioning can also leave a feeling about a person. Someone can feel good or bad on meeting a person and still be unable to recall the person’s name.',
     'The **“Little Albert” experiment** of **Watson and Rayner (1920)** is an example of classical conditioning. A loud noise was paired with every presentation of a rat, and the 9-month-old became frightened by the rat.',
     ['The rat was the neutral stimulus, and the fear came from the loud noise.',
      'Conditioning can also leave a feeling about a person. Someone can feel good or bad on meeting a person and still be unable to recall the person’s name.'])
q('ltm', 39, 'researcher',
  ('What happened in the “Little Albert” experiment of Watson and Rayner (1920)?',
   'A loud noise was paired with a rat, and the child became frightened by the rat.',
   'A child practiced mirror drawing, and his errors dropped across days.',
   'A child completed word fragments with words he had seen earlier.',
   'A child rated statements he had heard before as more true.'),
  'In Watson and Rayner (1920), a loud noise was paired with every presentation of a rat, and the 9-month-old became frightened by the rat. This is classical conditioning, in which a neutral stimulus comes to produce a response after being paired with something that causes the response.',
  ('Which kind of learning does the “Little Albert” experiment of Watson and Rayner (1920) demonstrate?',
   'Classical conditioning, because a neutral stimulus came to produce fear after being paired with a loud noise.',
   'Procedural memory, because a motor skill improved with practice.',
   'Repetition priming, because seeing a word once made the same word faster to respond to later.',
   'Episodic memory, because the child relived an earlier event.'),
  ('What was “Little Albert” conditioned to fear?',
   'A rat.',
   'A bright light.',
   'A mirror.',
   'A list of words.'))
qa('ltm', [39], 13, 8, 'What was the “Little Albert” experiment, and how can conditioning explain a feeling about a person?',
   'In the “Little Albert” experiment of Watson and Rayner (1920), a loud noise was paired with every presentation of a rat, and the 9-month-old became frightened by the rat. Conditioning can also leave a feeling about a person, so someone can feel good or bad about a person without being able to recall the person’s name.',
   ['**Watson and Rayner (1920)** ran the **“Little Albert” experiment**.',
    '- A **loud noise** was paired with every presentation of a **rat**.',
    '- The 9-month-old **became frightened by the rat**.',
    '- This is **classical conditioning**, because a neutral stimulus came to produce the response.',
    '- Conditioning can also leave a **feeling about a person** whose name cannot be recalled.'],
   who='Watson and Rayner (1920)')


# ───────────────── Collection 17 · LTM: Encoding, Retrieval, and Consolidation ─────────────────

# Craik and Lockhart (1972) and the circularity critique
note('enc', 4,
     'Levels of processing theory was proposed by <strong>Craik and Lockhart (1972)</strong>. A criticism of the theory is that it is <strong>circular</strong>. Depth of processing is <strong>not defined independently of memory performance</strong>, so processing is called deep because memory was good, and then the good memory is explained by deep processing.',
     'Levels of processing theory was proposed by **Craik and Lockhart (1972)**.')
note('enc', 4,
     'This is called the <strong>circularity critique</strong>.',
     'A criticism of the theory is that it is **circular**. Depth of processing is **not defined independently of memory performance**.',
     ['Processing is called deep because memory was good, and then the good memory is explained by deep processing.',
      'This is called the **circularity critique**.'])
q('enc', 4, 'definition',
  ('What is the circularity critique of levels of processing theory?',
   'Depth of processing is not defined independently of memory performance.',
   'Deep processing always takes more time than shallow processing.',
   'Shallow processing sometimes pays attention to meaning.',
   'Memory tests cannot measure how well a word was encoded.'),
  'The circularity critique is that depth of processing is not defined independently of memory performance. Processing is called deep because memory was good, and then the good memory is explained by deep processing, so the explanation goes in a circle.',
  ('Why has levels of processing theory, proposed by Craik and Lockhart (1972), been called circular?',
   'Depth is identified from how well something is remembered, and then used to explain that same memory.',
   'Depth is measured with brain scans that change from day to day.',
   'Depth can be applied to words but not to faces.',
   'Depth predicts worse memory for meaningful material.'),
  ('Who proposed levels of processing theory?',
   'Craik and Lockhart (1972).',
   'Müller and Pilzecker (1900).',
   'Bransford and Johnson (1972).',
   'Godden and Baddeley (1975).'))
qa('enc', [4], 1, 8, 'Who proposed levels of processing theory, and what is the circularity critique?',
   'Craik and Lockhart (1972) proposed levels of processing theory. The circularity critique is that depth of processing is not defined independently of memory performance. Processing is called deep because memory was good, and then the good memory is explained by deep processing.',
   ['**Craik and Lockhart (1972)** proposed **levels of processing theory**.',
    '- The **circularity critique** is that depth is **not defined independently of memory performance**.',
    '- Processing is called deep because memory was good.',
    '- Then the good memory is explained by deep processing, so the explanation goes in a circle.'],
   who='Craik and Lockhart (1972)')

# Von Restorff (isolation) effect
note('enc', 7,
     'The <strong>Von Restorff effect</strong>, also called the <strong>isolation effect</strong>, is better memory for an item that is <strong>distinctive</strong>. An item that stands out from the others is remembered better.',
     'The **Von Restorff effect**, also called the **isolation effect**, is better memory for an item that is **distinctive**.',
     ['An item that stands out from the others is remembered better.'])
q('enc', 7, 'definition',
  ('What is the Von Restorff effect, also called the isolation effect?',
   'Distinctive items are remembered better.',
   'Items related to oneself are remembered better.',
   'Items a person generates are remembered better than items a person reads.',
   'Items at the end of a list are remembered better.'),
  'The Von Restorff effect, or isolation effect, is better memory for distinctive items. An item that stands out from the others is remembered better. The other options describe the self-reference effect, the generation effect and the recency effect.',
  ('One word in a list is printed in red and all the others are in black. The red word is remembered best. Which effect is this?',
   'The Von Restorff effect, because a distinctive item is remembered better.',
   'The self-reference effect, because the word is related to oneself.',
   'The generation effect, because the word was produced by the learner.',
   'The retrieval practice effect, because the word was tested.'),
  ('Which items does the Von Restorff effect say are remembered better?',
   'Items that stand out.',
   'Items that are repeated.',
   'Items at the start of a list.',
   'Items that rhyme.'))
qa('enc', [7], 2, 7.5, 'What is the Von Restorff effect?',
   'The Von Restorff effect, also called the isolation effect, is better memory for an item that is distinctive. An item that stands out from the others is remembered better.',
   ['The **Von Restorff effect** is also called the **isolation effect**.',
    '- It is better memory for an item that is **distinctive**.',
    '- An item that stands out from the others is remembered better.'])

# Roediger and Karpicke (2006) · testing effect
note('enc', 12,
     '<strong>Roediger and Karpicke (2006)</strong> showed the <strong>testing effect</strong>. After a delay, people who had practiced retrieving the material remembered more than people who had reread it.',
     '**Roediger and Karpicke (2006)** showed the **testing effect**. After a delay, people who had practiced retrieving the material remembered more than people who had reread it.')
q('enc', 12, 'researcher',
  ('What did Roediger and Karpicke (2006) show about the testing effect?',
   'After a delay, retrieval practice led to better memory than rereading.',
   'After a delay, rereading led to better memory than retrieval practice.',
   'Testing and rereading always lead to the same memory.',
   'Testing helps memory only when the test is taken underwater.'),
  'Roediger and Karpicke (2006) showed the testing effect. After a delay, people who had practiced retrieving the material remembered more than people who had reread it.',
  ('Two students prepare for an exam next week. One rereads the material and one practices retrieving it. What does Roediger and Karpicke (2006) predict?',
   'The student who practices retrieval remembers more on the delayed exam.',
   'The student who rereads remembers more on the delayed exam.',
   'Both students remember the same amount on the delayed exam.',
   'Neither student remembers anything after a week.'),
  ('According to Roediger and Karpicke (2006), which works better after a delay?',
   'Practicing retrieval.',
   'Rereading.',
   'Highlighting.',
   'Copying the material.'))
qa('enc', [12], 4, 8, 'What did Roediger and Karpicke (2006) find?',
   'Roediger and Karpicke (2006) showed the testing effect. After a delay, people who had practiced retrieving the material remembered more than people who had reread it.',
   ['**Roediger and Karpicke (2006)** showed the **testing effect**.',
    '- One way of studying was to **reread** the material.',
    '- The other way was to **practice retrieving** it.',
    '- **After a delay**, retrieval practice led to better memory than rereading.'],
   who='Roediger and Karpicke (2006)')
experiment('enc', 'Roediger and Karpicke (2006) · Testing effect', [12])

# Mantyla (1986) · self-generated cues
note('enc', 18,
     'These results come from <strong>Mantyla (1986)</strong>, who showed that cues are most effective when a person generates them.',
     'These results come from **Mantyla (1986)**, who showed that cues are most effective when a person generates them.')
q('enc', 18, 'researcher',
  ('What did Mantyla (1986) show about retrieval cues?',
   'Cues are most effective when the person who uses them generated them.',
   'Cues are most effective when another person generated them.',
   'Cues work only when the person is in the same mood as at study.',
   'Cues lower recall compared with free recall.'),
  'Mantyla (1986) showed that retrieval cues are most effective when a person generates them. People recalled 91 percent of the nouns with their own cues and 55 percent with cues another person had made.',
  ('Which result is from Mantyla (1986)?',
   'Recall was highest when people used retrieval cues they had created themselves.',
   'Recall was highest when people studied and were tested underwater.',
   'Recall was highest when people answered rhyme questions and took a rhyme test.',
   'Recall was highest when a second list was delayed by six minutes.'),
  ('In Mantyla (1986), which cues worked best?',
   'Cues the person made.',
   'Cues another person made.',
   'Cues chosen at random.',
   'No cues at all.'))
qa('enc', [18], 6, 8.5, 'What did Mantyla (1986) find about retrieval cues?',
   'Mantyla (1986) showed that retrieval cues are most effective when a person generates them. People recalled 91 percent of the nouns with their own cues and 55 percent with cues another person had made. People who had never seen the nouns produced 17 percent of them from another person’s cues.',
   ['**Mantyla (1986)** tested recall with retrieval cues.',
    '- With cues the person had **generated**, recall was **91 percent**.',
    '- With cues **another person** had made, recall was **55 percent**.',
    '- People who had never seen the nouns produced **17 percent** from another person’s cues.',
    '- So **cues are most effective when a person generates them**.'],
   who='Mantyla (1986)')

# Viskontas and colleagues (2009) · remember and know responses
note('enc', 36,
     '<strong>Viskontas and colleagues (2009)</strong> measured this with <strong>remember and know responses</strong>. A remember response means the person relives the event, and a know response means the item is only familiar.',
     '**Viskontas and colleagues (2009)** measured this with **remember and know responses**.',
     ['A remember response means the person relives the event. A know response means the item is only familiar.'])

# Hupbach and colleagues (2007) · the percentages
note('enc', 42,
     'The reminder group recalled <strong>36 percent</strong> of List 1, and the group with no reminder recalled <strong>45 percent</strong>. The reminder group mixed in <strong>24 percent</strong> of the List 2 objects, and the group with no reminder mixed in <strong>5 percent</strong>.',
     'The reminder group recalled **36 percent** of List 1, and the group with no reminder recalled **45 percent**.',
     ['The reminder group mixed in **24 percent** of the List 2 objects, and the group with no reminder mixed in **5 percent**.'])
q('enc', 42, 'researcher',
  ('In Hupbach and colleagues (2007), how did the reminder group differ from the group with no reminder when tested on List 1?',
   'It recalled less of List 1 and mixed in more List 2 objects.',
   'It recalled more of List 1 and mixed in fewer List 2 objects.',
   'It recalled the same amount of List 1 and mixed in no List 2 objects.',
   'It recalled none of List 1.'),
  'The reminder group recalled 36 percent of List 1, and the group with no reminder recalled 45 percent. The reminder group mixed in 24 percent of the List 2 objects, and the group with no reminder mixed in 5 percent. Bringing the List 1 memory back to mind let new information become part of it.',
  ('Which numbers describe the reminder group in Hupbach and colleagues (2007)?',
   'It recalled 36 percent of List 1 and mixed in 24 percent of the List 2 objects.',
   'It recalled 45 percent of List 1 and mixed in 5 percent of the List 2 objects.',
   'It recalled 91 percent of List 1 and mixed in 17 percent of the List 2 objects.',
   'It recalled 81 percent of List 1 and mixed in 36 percent of the List 2 objects.'),
  ('In Hupbach and colleagues (2007), which group mixed more List 2 objects into List 1?',
   'The group that got the reminder.',
   'The group with no reminder.',
   'Both groups equally.',
   'Neither group.'))
qa('enc', [42], 14, 8.5, 'What were the numbers in Hupbach and colleagues (2007)?',
   'The reminder group recalled 36 percent of List 1, and the group with no reminder recalled 45 percent. The reminder group mixed in 24 percent of the List 2 objects, and the group with no reminder mixed in 5 percent.',
   ['In **Hupbach and colleagues (2007)**, both groups were tested on **List 1**.',
    '- The **reminder group** recalled **36 percent** of List 1. The group with **no reminder** recalled **45 percent**.',
    '- The reminder group mixed in **24 percent** of the List 2 objects. The group with no reminder mixed in **5 percent**.',
    '- So reactivating a memory lets new information become part of it.'],
   who='Hupbach and colleagues (2007)')


# ───────────────── Side-by-side contrasts for the study guide items (added 2026-12-08) ─────────────────
# Each pair uses only what the notes above already state.

def contrast(c, title, pages, score, a, b, diff, example, watch, blocks):
    SETS[c][1].contrast(title, pages, score, a, b, diff, example, watch, blocks)


contrast('ltm', 'K.C. vs D.B.', [26], 8.5,
         ('K.C.', 'K.C. had lost episodic memory, and he could not imagine his own future.'),
         ('D.B.', 'D.B. had also lost episodic memory and could not imagine a personal future. D.B. could still imagine public events.'),
         'Both patients lost episodic memory and lost the ability to imagine a personal future. D.B. shows that imagining public events can survive.',
         'Neither patient could imagine events in their own future. Only D.B. is reported to imagine public events.',
         'This is not a double dissociation. The two patients share the same loss, and together they link episodic memory to imagining the future.',
         [('**K.C.** and **D.B.** both had lost **episodic memory**, and both **could not imagine their own future**.', []),
          ('**D.B.** could still imagine **public events**, which do not depend on personal episodic memory.',
           ['So imagining a personal future depends on episodic memory.'])])
contrast('ltm', 'H.M. vs Clive Wearing', [15, 16], 7.5,
         ('H.M.', 'Surgery removed H.M.’s hippocampus. He had an intact digit span and a normal recency effect, and he showed no primacy effect.'),
         ('Clive Wearing', 'Clive Wearing had damage to the medial temporal lobe, the part of the brain that contains the hippocampus.'),
         'Both had normal short-term memory and impaired long-term memory. Each is a patient on the same side of the double dissociation, and K.F. is the patient with the reverse pattern.',
         'H.M. lost the hippocampus through surgery. Clive Wearing lost the medial temporal lobe through damage.',
         'Neither patient forms the double dissociation alone. It needs K.F., who shows the reverse pattern.',
         [('**H.M.** and **Clive Wearing** both had **normal short-term memory** and **impaired long-term memory**.', []),
          ('H.M. lost the **hippocampus** through surgery, and Clive Wearing had damage to the **medial temporal lobe** around it.',
           ['**K.F.** shows the reverse pattern, which completes the double dissociation.'])])
contrast('ltm', 'Rundus (1971) vs Glanzer and Cunitz (1966)', [6, 7], 9,
         ('Rundus (1971)', 'Rundus counted how many times each word in a list was rehearsed. The first words were rehearsed the most.'),
         ('Glanzer and Cunitz (1966)', 'Glanzer and Cunitz had people count for 30 seconds before recall. The delay wiped out the recency effect and left the primacy effect.'),
         'Rundus explains the primacy effect, and Glanzer and Cunitz explain the recency effect.',
         'More rehearsal moves the first words into long-term memory. Counting blocks rehearsal of the last words, so they are lost from short-term memory.',
         'The 30-second delay belongs to Glanzer and Cunitz, and the rehearsal counts belong to Rundus.',
         [('**Rundus (1971)** counted rehearsals and found the **first words were rehearsed the most**, which explains the **primacy effect**.', []),
          ('**Glanzer and Cunitz (1966)** added a **30-second counting delay**, which wiped out the **recency effect** and left the primacy effect.',
           ['So the primacy effect comes from long-term memory and the recency effect from short-term memory.'])])
contrast('ltm', 'Physiological vs mental approach to coding', [8], 6.5,
         ('Physiological approach', 'The physiological approach to coding asks how a stimulus is represented by the firing of neurons.'),
         ('Mental approach', 'The mental approach to coding asks how a stimulus is represented in the mind, such as by its appearance, its sound or its meaning.'),
         'One looks at neurons and the other looks at the mind.',
         'Visual, auditory and semantic coding are answers from the mental approach.',
         'Semantic coding is a mental approach answer, even though it concerns meaning stored in the brain.',
         [('The **physiological approach to coding** asks how a stimulus is represented by the **firing of neurons**.', []),
          ('The **mental approach to coding** asks how a stimulus is represented **in the mind**.',
           ['Visual, auditory and semantic coding belong to the mental approach.'])])
contrast('ltm', 'Amnesic patients vs Parkinson’s patients (Knowlton and colleagues, 1996)', [30], 8,
         ('Amnesic patients', 'Amnesic patients learned the weather-prediction task but could not answer questions about it.'),
         ('Parkinson’s patients', 'Patients with Parkinson’s disease could answer questions about the task but did not learn it.'),
         'The two groups show the reverse patterns, so learning a task and remembering facts about it can be separated.',
         'An amnesic patient gets better at predicting the weather and cannot say anything about the training.',
         'The task is learned by practice, so learning it is implicit. Answering questions about it is explicit.',
         [('In **Knowlton and colleagues (1996)**, **amnesic patients** learned the **weather-prediction task** but could not answer questions about it.', []),
          ('**Parkinson’s patients** showed the **reverse**.',
           ['This is a double dissociation between learning a task by practice and explicit memory for the task.'])])
contrast('ltm', 'Real vs altered vs new diary entries (Barclay and Wellman, 1986)', [18], 7,
         ('Real entries', 'People recognized 94 percent of the real entries from their own diaries.'),
         ('Altered and new entries', 'People also accepted 50 percent of altered entries and 23 percent of new entries as their own.'),
         'Reliving an event does not guarantee that the memory is accurate.',
         'Half of the altered entries were accepted, and the errors grew as more time passed.',
         'High recognition of real entries does not mean episodic memory is accurate.',
         [('In **Barclay and Wellman (1986)**, people recognized **94 percent** of their **real** diary entries.', []),
          ('They also accepted **50 percent** of **altered** entries and **23 percent** of **new** entries.',
           ['The errors grew with time, so episodic memory is not guaranteed to be accurate.'])])
contrast('enc', 'Roediger and Karpicke (2006) vs Karpicke and Roediger (2008)', [12, 13], 8,
         ('Roediger and Karpicke (2006)', 'After a delay, people who practiced retrieving the material remembered more than people who reread it.'),
         ('Karpicke and Roediger (2008)', 'Dropping pairs from studying did not hurt memory after one week, and dropping pairs from testing did. Group 2 scored 81 percent and Group 3 scored 36 percent.'),
         'Both show the testing effect. The 2006 study compares retrieval practice with rereading, and the 2008 study drops either studying or testing.',
         'A student who practices retrieval beats one who rereads, and cutting tests hurts more than cutting study.',
         'The 81 and 36 percent scores belong to Karpicke and Roediger (2008).',
         [('**Roediger and Karpicke (2006)** found that **retrieval practice** beat **rereading** after a delay.', []),
          ('**Karpicke and Roediger (2008)** found that **less testing** hurt memory and **less studying** did not.',
           ['Both show that testing memory retrieval improves memory.'])])
contrast('enc', 'Reminder group vs no-reminder group (Hupbach and colleagues, 2007)', [42], 8,
         ('Reminder group', 'The reminder group recalled 36 percent of List 1 and mixed in 24 percent of the List 2 objects.'),
         ('No-reminder group', 'The group with no reminder recalled 45 percent of List 1 and mixed in 5 percent of the List 2 objects.'),
         'The reminder brought the List 1 memory back to mind before List 2, so new information became part of it.',
         'The reminder group mixed far more List 2 objects into List 1, 24 percent against 5 percent.',
         'The reminder made List 1 recall worse, not better.',
         [('In **Hupbach and colleagues (2007)**, the **reminder group** recalled **36 percent** of List 1 and the **no-reminder group** recalled **45 percent**.', []),
          ('The reminder group mixed in **24 percent** of the List 2 objects, against **5 percent**.',
           ['So reactivating a memory lets new information become part of it.'])])
