"""Extra practice questions and Q&A for Collection 07 · Language · Part 2 (source id 1)."""
from extras_common import Extras
X = Extras(1)
q, relate = X.q, X.relate

q(2, 'definition',
  'In the syntax-first approach, when do readers use information other than syntax?',
  'Only for repair, when something is wrong with the grouping.',
  'From the first word, together with syntax.',
  'Before any words are grouped into phrases.',
  'Never, because syntax decides the final reading.',
  'In the syntax-first approach, syntax comes first, and other information is used only for repair when something is wrong with the grouping. Late closure means the parser, which is the process that groups the words, assumes that a new word is part of the current phrase.',
  college=('Late closure describes an assumption made by the process that groups words into phrases. What is that process called?',
           'The parser.', 'The situation model.', 'The given-new contract.', 'The moving window.'),
  simple=('What does late closure assume about a new word?',
          'It is part of the current phrase and is added to it.', 'It starts a new phrase each time.', 'It is new information for the listener.', 'It is left out until the sentence ends.'))

q(4, 'design',
  '“The spy saw the man with the binoculars” and “The bird saw the man with the binoculars” are compared. Why is it useful that the two sentences have the same structure?',
  'The different reading must come from the meaning of the words.',
  'The different reading must come from the rules of late closure.',
  'The same reading shows that syntax alone decides the grouping.',
  'The same reading shows that semantics waits until syntax has failed.',
  '“The spy saw the man with the binoculars” has two readings, and “The bird saw the man with the binoculars” favors the man having the binoculars. The two sentences have the same structure, so the different reading comes from the meaning of “spy” versus “bird.” Semantics does not wait until a syntax-only reading fails.',
  college=('Two sentences have the same structure and differ in one noun, “spy” or “bird.” Only the “bird” sentence favors the man having the binoculars. What does this comparison show?',
           'Meaning influences the grouping right from the start.', 'Syntax alone decides the grouping at the start.', 'Meaning is used only after a grouping has failed.', 'Structure changes whenever one noun is replaced.'),
  simple=('Which sentence favors the man having the binoculars?',
          '“The bird saw the man with the binoculars.”', '“The spy saw the man with the binoculars.”', 'Both sentences, to the same degree.', 'Neither sentence.'))

q(5, 'researcher',
  'In the visual world paradigm of Tanenhaus and colleagues (1995), what does a change in eye movements during the instruction indicate?',
  'The interpretation of the sentence has had to be revised at that point.',
  'The listener has stopped attending to the spoken instruction.',
  'The scene has no influence on how the sentence is understood.',
  'The parser has finished grouping the words by syntax alone.',
  'In Tanenhaus and colleagues (1995), eye movements were measured while participants viewed a scene and heard an instruction. Eye movements change when the interpretation has to be revised, which supports the interactionist approach.',
  college=('Tanenhaus and colleagues (1995) found that the scene a person views influences how a sentence is interpreted. Which approach to parsing does this support?',
           'The interactionist approach.', 'The syntax-first approach.', 'The late closure approach.', 'The substrate dependence approach.'),
  simple=('What did Tanenhaus and colleagues (1995) have participants do?',
          'View a scene while hearing an instruction.', 'Read a sentence one word at a time.', 'Describe a card to another person.', 'Judge whether two blue squares matched.'))

q(6, 'researcher',
  'In Tanenhaus and colleagues (1995), the scene contains two apples and the listener hears “Place the apple on the towel in the box.” Where do the first eye movements go?',
  'To the one apple that is already on the towel.',
  'To the other towel with nothing on it.',
  'To the box where the apple will end up.',
  'To the apple that is not on the towel.',
  'With two apples, listeners expect to be told which apple is meant. “On the towel” is taken as identifying the apple on the towel, and the first eye movements go to that apple.',
  college=('In Tanenhaus and colleagues (1995), a listener viewing two apples takes “on the towel” in one particular way. What is it?',
           'As identifying which of the apples is meant.', 'As the place where the apple should go.', 'As a mistake that has to be repaired.', 'As information about where the box is.'),
  simple=('With two apples in the scene, what do listeners expect to be told?',
          'Which apple is meant.', 'Which towel is empty.', 'Which box is closer.', 'Which hand to use.'))

q(7, 'design',
  'Tanenhaus and colleagues (1995) used the same instruction with a one-apple scene and a two-apple scene. Why does keeping the instruction the same help?',
  'The different eye movements then go with the number of apples.',
  'The different eye movements then go with the wording of the sentence.',
  'The same eye movements then show that the scene has no effect.',
  'The listeners then have more time to practice the instruction.',
  'In Tanenhaus and colleagues (1995), the instruction was the same in both scenes, so the different eye movements go with the number of apples. The comparison shows that the scene changes parsing. With one apple, the listener looks at the other towel and then back at the apple on hearing “in the box.”',
  college=('In Tanenhaus and colleagues (1995), the sentence was the same and only the scene differed. What does the comparison of eye movements show?',
           'The scene changes parsing.', 'The scene is ignored at first.', 'The syntax alone sets the reading.', 'The sentence has only one reading.'),
  simple=('With only one apple, where does the listener look on hearing “in the box”?',
          'Back at the apple.', 'At the other towel.', 'At a second apple.', 'Away from the scene.'))

q(8, 'application',
  'A story is about a man with a car and a neighboring island. The next sentence begins “Every morning he drove for a few minutes, and then boarded the…” and the reader expects “ferry.” What produced this expectation?',
  'Knowledge of the situation.',
  'The rule of late closure.',
  'A repair process after an error.',
  'The grammar of the sentence alone.',
  'We use knowledge of the environment to predict what we are about to read or hear. Many nouns fit the grammar of the sentence, and knowledge of the situation picks “ferry.”',
  college=('Many nouns fit the grammar of “Every morning he drove for a few minutes, and then boarded the…” What selects one likely completion?',
           'What the reader knows about the environment and the situation described.', 'What the parser assumes under late closure.', 'What the speaker said in an earlier syntactic prime.', 'What the reader simulates about the shape of objects.'),
  simple=('What do we use knowledge of the environment to do while reading?',
          'Predict what comes next.', 'Repair a wrong grouping.', 'Match another speaker.', 'Name colors more quickly.'))

q(9, 'researcher',
  'In Fine and colleagues (2013), readers saw “The experienced soldiers warned about the dangers conducted the midnight raid” and a version containing “who were.” What happened after exposure to the construction?',
  'The difference in reading time was no longer significant.',
  'The difference in reading time became larger than at first.',
  'The version with “who were” became the slower one to read.',
  'The readers stopped making predictions about the sentence.',
  'At first, the sentence without “who were” took longer to read than the version with it. After exposure, the difference was no longer significant, so readers adjusted their expectations with experience. Parsing predictions are learned and can change.',
  college=('In Fine and colleagues (2013), which sentence took longer to read at first?',
           'The version without “who were.”', 'The version with “who were.”', 'The version read after exposure.', 'The version with an expected ending.'),
  simple=('What do the results of Fine and colleagues (2013) show about parsing predictions?',
          'They are learned and can change with experience.', 'They are fixed and stay the same.', 'They depend only on the scene.', 'They are made only after repair.'))

q(10, 'definition',
  'What are inferences in reading a story?',
  'Uses of our own knowledge to determine what the text of a story means.',
  'Simulations of the motor characteristics of actions in the text.',
  'Rules of syntax that group the words of the text into phrases.',
  'Constructions that a reader copies from the previous sentence.',
  'Inferences use our own knowledge to determine what a text means. The birdhouse passage never names the tool, and readers later accept that John used a hammer, so the hammer came from the reader’s knowledge. This connects unconscious inference with the constructive nature of memory.',
  college=('A passage says John was pounding a nail and never names the tool. Readers later accept a sentence saying John was using a hammer. What does this connect unconscious inference with?',
           'The constructive nature of memory.', 'The algorithmic level of analysis.', 'The given-new contract in conversation.', 'The late closure rule in parsing.'),
  simple=('In the birdhouse passage, where did the hammer come from?',
          'The reader’s knowledge.', 'The words of the passage.', 'A drawing shown earlier.', 'The speaker’s prime.'))

q(12, 'application',
  'A person reads “The ranger saw the eagle in the sky” and then sees a drawing of an eagle. Which drawing gets the faster response?',
  'An eagle with its wings extended.',
  'An eagle with its wings folded in.',
  'An eagle of either shape, at equal speed.',
  'An eagle shown together with a ranger.',
  '“The ranger saw the eagle in the sky” implies an eagle with its wings extended, although the sentence did not mention the wings. A drawing that matches the implied shape is responded to faster than one that does not, so readers create perceptual representations that match the situation.',
  college=('A sentence about an eagle in the sky never mentions wings, and a drawing with extended wings is still responded to faster. What does this show about readers?',
           'They create perceptual representations that match the situation.', 'They represent only the words that the sentence actually states.', 'They wait for a repair process before building any representation.', 'They copy the grammatical construction used by another speaker.'),
  simple=('After “The ranger saw the eagle in the sky,” which drawing is responded to faster?',
          'One that matches the implied shape.', 'One that does not match the implied shape.', 'Either one, at the same speed.', 'One that shows the ranger.'))

q(13, 'application',
  'A person reads a word for an action done with the leg. Which actual movement activates approximately the same cortical areas?',
  'A foot movement.',
  'A finger movement.',
  'A tongue movement.',
  'An eye movement.',
  'Approximately the same cortical areas are activated by actual movements and by reading related action words, with more extensive activation for actual movements. Foot movements go with leg words, finger movements with arm words and tongue movements with face words.',
  college=('Finger movements and reading arm words activate approximately the same cortical areas. How does the activation differ between the two?',
           'It is more extensive for actual movements.', 'It is more extensive for reading the words.', 'It appears only in the left visual field.', 'It appears only after a repair process.'),
  simple=('Tongue movements go with which kind of action words?',
          'Face words.', 'Arm words.', 'Leg words.', 'Color words.'))

q(14, 'design',
  'In Ross Metusalem and colleagues (2012), a concert passage ended with “stage,” “guitar” or “barn.” Why is the comparison between “guitar” and “barn” informative?',
  'Neither word fits the sentence, so the N400 difference comes from the link to the concert.',
  'Both words fit the sentence, so the N400 difference comes from how common each word is.',
  'Only “guitar” fits the sentence, so the N400 difference comes from the grammar of the ending.',
  'Neither word is related to concerts, so the N400 difference comes from the length of the word.',
  'Ross Metusalem and colleagues (2012) measured the size of the N400 while participants read short passages. In the concert passage, “stage” is expected, “guitar” is related and “barn” is unrelated. Neither “guitar” nor “barn” fits the sentence, so the smaller N400 for “guitar” comes from its link to the concert.',
  college=('In Ross Metusalem and colleagues (2012), what role did the ending “barn” have in the concert passage?',
           'It was the unrelated word.', 'It was the expected word.', 'It was the related word.', 'It was the given information.'),
  simple=('What did Ross Metusalem and colleagues (2012) measure?',
          'The size of the N400.', 'The direction of eye movements.', 'The time to press the space bar.', 'The form of a card description.'))

q(15, 'application',
  'One person says “I bought a bike.” Later the same person says “The bike has a flat tire.” Under the given-new contract, what is “the bike” in the second sentence?',
  'Given information, because the listener already knows it.',
  'New information, because the listener has not heard it before.',
  'A syntactic prime, because the same construction is reused.',
  'An inference, because the speaker never stated it.',
  'The given-new contract says that a speaker builds sentences with given information, which the listener already knows, and new information. New information becomes given information later in the conversation, so the bike is given information by the second sentence. Each sentence ties something new to something already shared, and this explains how a listener keeps up.',
  college=('Under the given-new contract, a speaker builds each sentence with given information and new information. Why does this help a listener keep up?',
           'Each sentence ties something new to something already shared.', 'Each sentence replaces what was shared with something new.', 'Each sentence carries only information the listener knows.', 'Each sentence reuses the construction of the one before it.'),
  simple=('In the given-new contract, what is given information?',
          'Information the listener already knows.', 'Information the listener has not heard.', 'Information the speaker leaves out.', 'Information from a confederate’s prime.'))

q(16, 'definition',
  'What is syntactic coordination?',
  'Speakers using similar grammatical constructions.',
  'Speakers tying new information to given information.',
  'Readers grouping each new word into the current phrase.',
  'Readers simulating the actions described in a story.',
  'Syntactic coordination is when speakers use similar grammatical constructions. Syntactic priming occurs when one person’s use of a construction increases the chance that the other person will use it. The structure is reused even when the words are different.',
  college=('One person uses a construction, and this increases the chance that the other person will use it. What is this called?',
           'Syntactic priming.', 'Late closure.', 'The given-new contract.', 'Substrate dependence.'),
  simple=('In syntactic priming, what does the other speaker reuse?',
          'The construction.', 'The exact words.', 'The tone of voice.', 'The eye movements.'))

q(17, 'design',
  'In a syntactic priming experiment, a participant hears a prime from a confederate and then describes a card. What is scored?',
  'The grammatical form of the description that the participant gives.',
  'Whether the right card was picked by the partner.',
  'The time taken to read the prime word by word.',
  'The number of new words in the description.',
  'The confederate uses a set prime, which is “The girl gave the book to the boy” or “The girl gave the boy the book.” The participant then describes a card. The grammatical form of the description is what is scored, and picking the right card is not.',
  college=('In a syntactic priming experiment, the confederate says “The girl gave the book to the boy” or “The girl gave the boy the book.” What are these two sentences?',
           'The two forms of the set prime.', 'The two descriptions given by the participant.', 'The given information and the new information.', 'The expected ending and the unrelated ending.'),
  simple=('In a syntactic priming experiment, who uses a set prime?',
          'The confederate.', 'The participant.', 'The experimenter’s computer.', 'The second participant.'))

q(18, 'design',
  'In the syntactic priming experiment, the cards the participant described were different from the prime. Why does this help in reading the 78 percent result?',
  'The matching form then goes with the construction the confederate used.',
  'The matching form then goes with repeating the confederate’s exact words.',
  'The matching form then goes with how well the participant knew the cards.',
  'The matching form then goes with the scene the participant was looking at.',
  'In 78 percent of trials, the form of the participant’s description matched the form of the confederate’s prime. The cards described were different from the prime, so the matching form goes with the construction the confederate used. Speakers are sensitive to how other speakers talk, and they adjust to match.',
  college=('A participant’s descriptions matched the form of a confederate’s prime in 78 percent of trials, with different content. What does this show about speakers?',
           'They are sensitive to how other speakers talk and adjust to match.', 'They ignore the grammar that other speakers use.', 'They repeat only the words that other speakers say.', 'They avoid the constructions that other speakers use.'),
  simple=('In what percentage of trials did the participant’s form match the prime?',
          '78 percent.', '50 percent.', '22 percent.', '80 percent.'))

q(19, 'design',
  'In Winawer and colleagues (2007), every square shown was blue. Why does that help in interpreting the faster responses of Russian speakers?',
  'The faster response goes with whether the two colors have different names in Russian.',
  'The faster response goes with whether the two colors appear in the right visual field.',
  'The faster response goes with how much practice Russian speakers had with squares.',
  'The faster response goes with whether the two colors were seen before the test.',
  'The Sapir-Whorf hypothesis proposes that language influences thought. Russian has “siniy” for darker blue and “goluboy” for lighter blue. In Winawer and colleagues (2007), all of the squares were blue, so the faster response goes with whether the two colors have different names in Russian.',
  college=('Winawer and colleagues (2007) tested judgments of blue squares by Russian speakers. What does the Russian word “siniy” name?',
           'Darker blue.', 'Lighter blue.', 'Any shade of blue.', 'Blue and green together.'),
  simple=('What does the Sapir-Whorf hypothesis propose?',
          'Language has an influence on thought.', 'Thought is separate from language.', 'Syntax comes before semantics.', 'Memory limits constrain grammar.'))

q(20, 'researcher',
  'What task did participants perform in Gilbert and colleagues (2006)?',
  'They said which side contained the odd color.',
  'They chose the matching card after turning 180 degrees.',
  'They named each color aloud in Russian and in Dutch.',
  'They read color words one at a time at their own pace.',
  'In Gilbert and colleagues (2006), the task was to say which side contained the odd color. The category effect was stronger in the right visual field, which projects first to the left hemisphere. Language is more strongly associated with the left hemisphere.',
  college=('Gilbert and colleagues (2006) tested the two hemispheres separately. In which visual field was the effect of color categories stronger?',
           'The right visual field.', 'The left visual field.', 'Both fields equally.', 'The center of the visual field.'),
  simple=('Which hemisphere is language more strongly associated with?',
          'The left hemisphere.', 'The right hemisphere.', 'Both hemispheres equally.', 'Neither hemisphere.'))

q(21, 'application',
  'A speaker says “Raise your east hand.” The listener turns around and now has to raise the other hand. Which kind of direction is the speaker using?',
  'An absolute direction.',
  'An egocentric direction.',
  'A front and back direction.',
  'A body-centered direction.',
  'Egocentric directions such as left and right change when the speaker turns. Absolute directions, which Tzeltal uses much more, depend on the environment and not on the body, as in “Raise your east hand.”',
  college=('A direction word such as “left” refers to a different side of the room after the speaker turns around. What kind of description is this?',
           'Egocentric.', 'Absolute.', 'Cardinal.', 'Landmark-based.'),
  simple=('Which language uses absolute directions much more?',
          'Tzeltal.', 'Dutch.', 'Russian.', 'English.'))

q(22, 'researcher',
  'A Tzeltal speaker in an unfamiliar city at night asked whether the hot tap was the uphill or the downhill tap. What do Levinson and colleagues (2002) connect this with?',
  'Keeping track of orientation, even far from home.',
  'Describing space relative to the body.',
  'Confusing left and right after turning.',
  'Matching the grammar of another speaker.',
  'Tzeltal uphill and downhill work as cardinal directions, with uphill as south and downhill as north. Levinson and colleagues (2002) connect the hot tap question with keeping track of orientation. The direction words are used even indoors and far from home.',
  college=('In Tzeltal, uphill is south and downhill is north. Why does this make the system absolute?',
           'The two words work as cardinal directions.', 'The two words change when the speaker turns.', 'The two words are used only near the home hills.', 'The two words describe the front and back of the body.'),
  simple=('In Tzeltal, which direction is uphill?',
          'South.', 'North.', 'East.', 'West.'))

q(23, 'application',
  'In the chips task, a participant sees the large dot on the left of the card. After turning 180 degrees, the participant chooses the card with the large dot still on the left of the body. What kind of response is this?',
  'A relative response.',
  'An absolute response.',
  'A cardinal response.',
  'An inconsistent response.',
  'A relative response keeps the arrangement the same with respect to the body, and an absolute response keeps it the same with respect to the environment. Dutch responses were mostly relative, and Tzeltal responses favored absolute direction.',
  college=('In the chips task, one kind of response keeps the arrangement of the dots the same with respect to the environment. What is it called, and which group favored it?',
           'Absolute, favored by Tzeltal speakers.', 'Absolute, favored by Dutch speakers.', 'Relative, favored by Tzeltal speakers.', 'Relative, favored by Dutch speakers.'),
  simple=('How were most Dutch responses in the chips task classified?',
          'Relative.', 'Absolute.', 'Inconsistent.', 'Cardinal.'))

q(23, 'design',
  'In the chips task, participants were turned 180 degrees before choosing a card. What does the rotation do for the test?',
  'It makes the two frames of reference give different answers.',
  'It makes the two groups of speakers give the same answers.',
  'It makes the card harder to remember after thirty seconds.',
  'It makes the participants rely on an uphill landmark.',
  'The rotation makes the two frames of reference give different answers. A consistent speaker used one response style on at least six of the eight trials. Among consistent Tzeltal speakers, over 80 percent were absolute.',
  college=('In the chips task, when was a speaker counted as consistent?',
           'One response style on at least six of the eight trials.', 'One response style on every one of the eight trials.', 'The same card chosen at both of the two tables.', 'An absolute response on over 80 percent of the trials.'),
  simple=('Among consistent Tzeltal speakers in the chips task, what share gave absolute responses?',
          'Over 80 percent.', 'About 50 percent.', 'Under 20 percent.', '78 percent.'))

q(24, 'researcher',
  'What did Chomsky’s 1959 review argue in response to Skinner’s Verbal Behavior?',
  'It argued for internal cognitive structure.',
  'It argued for operant conditioning of speech.',
  'It argued for leaving internal states out of science.',
  'It argued for studying only how the brain is built.',
  'Skinner’s Verbal Behavior explained language learning by operant conditioning. Chomsky’s 1959 review challenged that account and argued for internal cognitive structure, which was an important part of the cognitive revolution.',
  college=('A work from the period explained language learning by operant conditioning. Which work gave this account?',
           'Skinner’s Verbal Behavior.', 'Chomsky’s 1959 review.', 'Marr’s three levels of analysis.', 'Elman’s letter prediction model.'),
  simple=('Chomsky’s 1959 review was an important part of what?',
          'The cognitive revolution.', 'The Sapir-Whorf hypothesis.', 'The visual world paradigm.', 'The given-new contract.'))

q(28, 'definition',
  'What are Type I problems?',
  'Problems that can be studied one level at a time.',
  'Problems that must include how the brain works.',
  'Problems that are solved by operant conditioning.',
  'Problems that have only an implementational level.',
  'Type I problems can be studied one level at a time. Treating language as Type I allows computational work such as Universal Grammar without explaining implementation at first. Treating language this way is the opposite position to substrate dependence.',
  college=('Treating language as a problem that can be studied one level at a time allows work at the computational level without explaining implementation at first. What is an example of that computational work?',
           'Universal Grammar.', 'Associative learning.', 'Memory limits.', 'Operant conditioning.'),
  simple=('Which position is the opposite of treating language as a Type I problem?',
          'Substrate dependence.', 'Universal Grammar.', 'The computational level.', 'Late closure.'))

q(29, 'application',
  'A model like Elman’s predicts each next letter in a continuous sequence with no spaces. Its prediction error goes down for several letters and then rises. What does the rise most likely mark?',
  'A boundary between two words.',
  'The middle of a single word.',
  'A letter that is easy to predict.',
  'The end of the whole sequence.',
  'A model that predicts the next letter can find words in a continuous sequence with no spaces. In Elman’s model, prediction error goes down within a word and rises where the next letter is less predictable. Learning which letters follow which gives information about word boundaries.',
  college=('In Elman’s model, what happens to prediction error within a word?',
           'It goes down.', 'It goes up.', 'It stays the same.', 'It rises and falls at random.'),
  simple=('What does Elman’s model predict?',
          'The next letter.', 'The next sentence.', 'The size of the N400.', 'The speaker’s eye movements.'))


relate([2, 4, 5, 6, 7], 'How do the eye movements in Tanenhaus and colleagues (1995) help decide between the syntax-first and interactionist approaches?',
       'The syntax-first approach says words are grouped by syntax at first, and other information is used only for repair. In Tanenhaus and colleagues (1995), the same instruction gave different eye movements with one apple and with two apples. The scene decided how “on the towel” was read, which supports the interactionist approach.',
       ['In the **syntax-first approach**, grouping is governed at first by rules based on syntax, such as **late closure**.',
        'In the **interactionist approach**, semantics and syntax both influence processing as a sentence is read.',
        'In **Tanenhaus and colleagues (1995)**, the instruction was the same in both scenes, so the different eye movements go with the number of apples.',
        '- With two apples, the first eye movements go to the apple on the towel.',
        '- With one apple, the listener looks at the other towel and then back at the apple.'], 9.5)

relate([5, 9], 'How do the visual world paradigm and the moving window paradigm differ, and what did each one show?',
       'In the visual world paradigm, eye movements are measured while a person views a scene and hears an instruction. In the moving window paradigm, a person reads one word at a time and presses the space bar for the next word. Tanenhaus and colleagues (1995) used the first to show that the scene influences interpretation. Fine and colleagues (2013) used the second to show that experience with a construction changes how long it takes to read.',
       ['**Tanenhaus and colleagues (1995)** used the **visual world paradigm**, in which eye movements change when the interpretation has to be revised.',
        '**Fine and colleagues (2013)** used the **moving window paradigm**, in which participants read one word at a time.',
        '- At first the sentence without “who were” took longer to read, and after exposure the difference was no longer significant.',
        'Both methods follow a sentence as it is processed, one by listening with a scene and one by reading.'], 8.5)

relate([8, 14], 'How do the “ferry” example and the result of Ross Metusalem and colleagues (2012) both show knowledge of situations at work?',
       'In the “ferry” example, many nouns fit the grammar, and knowledge of the car and the neighboring island makes “ferry” likely. In Ross Metusalem and colleagues (2012), “guitar” did not fit the sentence and still produced a smaller N400 than “barn.” In both cases, knowledge of the situation shapes what a reader expects next.',
       ['We use **knowledge of the environment** to predict what we are about to read or hear.',
        '- “Every morning he drove for a few minutes, and then boarded the…” is likely completed with “ferry.”',
        '**Ross Metusalem and colleagues (2012)** measured the **N400** for “stage,” “guitar” and “barn” at the end of a concert passage.',
        '- “Guitar” is related to the concert and “barn” is unrelated, and “guitar” produced the smaller N400.',
        'A **situation model** activates knowledge of the whole event, so a related word is partly expected.'], 9)

relate([10, 12], 'What do the hammer in the birdhouse passage and the wings of the eagle have in common?',
       'Neither detail is stated in the text. The birdhouse passage never names the tool, and readers later accept a sentence saying John was using a hammer. The eagle sentence never mentions wings, and a drawing with extended wings is responded to faster. In both cases the reader supplies a detail that the words left out.',
       ['**Inferences** use our own knowledge to determine what a text means.',
        '- Readers accept that John was using a hammer, which connects **unconscious inference** with the **constructive nature of memory**.',
        '“The ranger saw the eagle in the sky” implies an eagle with its wings extended.',
        '- A drawing that matches the implied shape is responded to faster, so readers create **perceptual representations** that match the situation.'], 8)

relate([11, 13], 'What two kinds of evidence support the idea that readers simulate what a text describes?',
       'One kind is behavioral. After “He hammered the nail into the wall,” a horizontal nail is identified faster than a nail in an orientation that does not match. The other kind is physiological, because reading action words activates approximately the same cortical areas as the actual movements.',
       ['A **situation model** includes **simulations** of the perceptual and motor characteristics of objects and actions in a story.',
        'The nail was the same object in both drawings, so the faster response reflects the orientation that matches the sentence.',
        'Reading action words activates approximately the same cortical areas as actual movements, with more extensive activation for actual movements.',
        '- Foot movements go with leg words, finger movements with arm words and tongue movements with face words.'], 8.5)

relate([15, 16, 18], 'How do the given-new contract and syntactic coordination each help a conversation go smoothly?',
       'Under the given-new contract, each sentence ties new information to information the listener already knows. In syntactic coordination, speakers use similar grammatical constructions, which reduces the work of conversation. The first is about shared knowledge and the second is about shared sentence forms.',
       ['**Conversation** is dynamic and rapid, and it depends on shared knowledge.',
        'The **given-new contract** says a speaker builds sentences with **given information** and **new information**.',
        '- New information becomes given information later in the conversation.',
        '**Syntactic coordination** is when speakers use similar grammatical constructions.',
        '- In the syntactic priming experiment, the participant’s form matched the confederate’s prime in 78 percent of trials.'], 7.5)

relate([17, 18], 'Which features of the syntactic priming experiment allow the 78 percent result to be read as priming of grammar?',
       'A confederate used a set prime, so the construction the participant heard was controlled. The cards the participant described were different from the prime, so the construction was reused with different words. What was scored was the grammatical form of the description, and it matched the prime in 78 percent of trials.',
       ['The **confederate** used a set prime, “The girl gave the book to the boy” or “The girl gave the boy the book.”',
        'The participant then described a card, and the **grammatical form** of the description was scored.',
        '- Picking the right card is not what is scored.',
        'The cards described were different from the prime, so the matching form goes with the construction the confederate used.',
        'The 78 percent match is the evidence for **syntactic priming**.'], 8.5)

relate([19, 23], 'How are Winawer and colleagues (2007) and the chips task alike as tests of whether language influences thought?',
       'Both give the same task to people whose languages differ and then compare the responses. In Winawer and colleagues (2007), Russian speakers responded more quickly when two blues came from different categories. In the chips task, Dutch responses were mostly relative and Tzeltal responses favored absolute direction. In both, the pattern of responses followed the language.',
       ['The **Sapir-Whorf hypothesis** proposes that language influences thought.',
        'In **Winawer and colleagues (2007)**, all of the squares were blue, so the faster response goes with whether the two colors have different names in Russian.',
        '- Russian has “siniy” for darker blue and “goluboy” for lighter blue, and the result differed between cultures.',
        'In the **chips task**, the task was the same for both groups, so the different choices go with the language each group speaks.',
        '- Among consistent Tzeltal speakers, over 80 percent were absolute.'], 9)

relate([21, 22, 23], 'Why does the way Tzeltal describes space fit the responses of Tzeltal speakers in the chips task?',
       'Tzeltal describes things as uphill or downhill from one another, and these words work as cardinal directions. Speakers use them even indoors and far from home, so they have to keep track of their orientation. In the chips task, an absolute response keeps the arrangement the same with respect to the environment, and Tzeltal responses favored it.',
       ['**Egocentric** directions such as left and right change when the speaker turns.',
        '**Tzeltal** uses **absolute directions** much more, with **uphill** as south and **downhill** as north.',
        '- **Levinson and colleagues (2002)** connect the hot tap question with keeping track of orientation.',
        'In the **chips task**, the 180 degree rotation makes the two frames of reference give different answers.',
        '- Dutch responses were mostly relative, and among consistent Tzeltal speakers over 80 percent were absolute.'], 9)

relate([24, 26, 28], 'How does Chomsky’s approach to language connect with Marr’s levels of analysis?',
       'Chomsky’s 1959 review challenged Skinner’s account and argued for internal cognitive structure. Chomsky’s formal approach is associated with Marr’s computational level, which states the problem and its purpose. Treating language as a Type I problem allows that computational work, such as Universal Grammar, without explaining implementation at first.',
       ['**Chomsky’s 1959 review** of **Skinner’s Verbal Behavior** was an important part of the **cognitive revolution**.',
        '**David Marr** distinguished the **computational**, **algorithmic** and **implementational** levels.',
        '- Chomsky’s formal approach is associated with the computational level.',
        '**Type I problems** can be studied one level at a time, which allows work on **Universal Grammar** at the computational level.',
        'Chomsky’s critique came about a decade before Marr’s theoretical work, and both influenced artificial intelligence and **GOFAI**.'], 8.5)

relate([25, 27], 'How does the cash register example differ from what substrate dependence says about language?',
       'For a cash register, the function can be described without choosing the hardware, because different devices or programs can do the same calculations. Substrate dependence says a theory of language may have to include how the brain carries language out. For language, an abstract description may not be enough.',
       ['For a **cash register**, the computational level is finding the amount due and the change due, and the algorithmic level is addition and subtraction.',
        '- At the **implementational level**, different devices or programs can do those calculations.',
        '**Substrate dependence** means a theory of language may have to include how the brain carries language out.',
        '- The brain can constrain learning and processing through memory limits, errors and associative learning.'], 8)

relate([8, 9, 29], 'What three roles does prediction have in language across the “ferry” example, Fine and colleagues (2013) and Elman’s model?',
       'Knowledge of the environment lets a reader predict the next word, as with “ferry.” In Fine and colleagues (2013), experience with a construction changed predictions about how a sentence would be organized. In Elman’s model, predicting the next letter finds words in a sequence with no spaces.',
       ['Knowledge of the situation selects a likely completion when many nouns fit the grammar.',
        'In **Fine and colleagues (2013)**, the reading cost of the sentence without “who were” was no longer significant after exposure.',
        '- Parsing predictions are learned and can change.',
        'In **Elman’s model**, prediction error goes down within a word and rises where the next letter is less predictable.',
        '- This connects **prediction** with **segmentation**.'], 8)
