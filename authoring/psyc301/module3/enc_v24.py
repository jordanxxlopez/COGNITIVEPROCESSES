"""Collection 17 · Long-Term Memory: Encoding, Retrieval, and Consolidation. Version 24 teaching notes.

A more condensed rewrite of Version 23 (enc_v23.py), same page keys. Each entry is a list of
(main point, [sub-points]). Written from the slide images, the slide text and the existing notes.
"""

V24 = {
 3: [
  ("**Encoding** is the process of acquiring information and transforming it into memory, which is how information gets into long-term memory, or LTM.", []),
  ("**Retrieval** is the process of transferring information from long-term memory to working memory. Encoding puts information in, and retrieval brings it back out so it can be used.", []),
  ("**Maintenance rehearsal** is the repetition of stimuli. It maintains the information but **does not transfer it to long-term memory**.",
   ["Repeating a phone number keeps it available, but once the repetition stops the number is usually lost, because repetition alone does not store it."]),
  ("**Elaborative rehearsal** uses meanings and connections to help **transfer information to long-term memory**. The person thinks about what the information means and links it to things they already know.",
   ["Both kinds of rehearsal keep information active, but only elaborative rehearsal moves it into long-term memory."]),
 ],

 4: [
  ("**Levels of processing theory** states that memory depends on **how information is encoded**. What matters is the **depth of processing** an item receives, and not simply how long it is studied.", []),
  ("**Shallow processing** gives little attention to meaning and focuses on **physical features**, such as what a word looks like. Because the meaning is mostly ignored, it leads to **poor memory**.", []),
  ("**Deep processing** gives close attention to **meaning**, so the person thinks about what the item means and how it relates to other things. Deep processing leads to **better memory**.",
   ["So the same item can be remembered well or poorly depending on which kind of processing it gets."]),
 ],

 5: [
  ("In **Craik and Tulving (1975)**, participants answered a question about each word, and the kind of question set how deeply the word was processed. This let the researchers control the depth of processing themselves.", []),
  ("**Shallow processing**, also called structural or visual processing, focused on the **physical appearance** of the word.",
   ["The question was “Is the word in capital letters?” for a word such as TABLE, so the participant only had to look at the letters and never used the meaning."]),
  ("**Intermediate processing**, also called phonemic or acoustic processing, focused on the **sound** of the word.",
   ["The question was “Does the word rhyme with weight?” for a word such as crate, which goes further than appearance but still does not reach meaning."]),
  ("**Deep processing**, also called semantic or meaning processing, focused on **meaning and context** using a fill-in-the-blank sentence.",
   ["The question asked whether a word such as FRIEND fits in “He met a ______ in the street,” so the participant had to think about what the word means and whether it makes sense there."]),
 ],

 6: [
  ("Each trial in **Craik and Tulving (1975)** had three steps. A **question** was asked, a **word** was presented, and the participant **answered**, so for the capital letters question and the word bird, written in small letters, the answer was “No.”", []),
  ("Memory for the words was tested afterward, and the **percent correct** depended on the question asked about each word.",
   ["After the **capital letters** question it was lowest, at about 15 percent, and after the **rhyme** question it was higher, at about 48 percent.",
    "After the **fill in the blanks** question it was highest, at about 80 percent."]),
  ("Memory rose step by step from appearance to sound to meaning, even though the words were the same kind in every condition and only the depth of the question changed. So **deeper processing leads to better memory**, which is what **levels of processing theory** predicts.", []),
 ],

 7: [
  ("Several other factors **aid encoding**. They are **visual imagery**, the **self-reference effect**, the **generation effect**, **organizing to-be-remembered information**, **relating words to survival value** and **retrieval practice**.",
   ["**Visual imagery** means forming a mental image that connects the items to be remembered.",
    "The **self-reference effect** is better memory for information that is related to oneself.",
    "The **generation effect** is better memory for material a person generates than for material the person only reads."]),
  ("One comparison tested visual imagery with word pairs such as boat and tree.",
   ["The **repetition group** simply repeated the pair, saying boat-tree, boat-tree, boat-tree, while the **imagery group** formed an image of a boat sitting in a tree.",
    "Percent correct recall was a little over 5 percent for repetition and about 13 percent for imagery, so recall was **more than twice as high** with imagery.",
    "Forming the image connects the two words to each other, which repetition alone does not do."]),
 ],

 9: [
  ("**Bransford and Johnson (1972)** presented information that was **difficult to comprehend**, so participants read a passage that was hard to understand on its own. The three groups differed in whether and when they saw a drawing that helped explain it.",
   ["**Experimental Group 1** saw the drawing **before** reading the passage, and **Experimental Group 2** saw it **after** reading the passage.",
    "The **Control Group** did not see the drawing at all."]),
  ("**Group 1 outperformed the others**, because having a **mental framework of comprehension** aided memory encoding and retrieval.",
   ["Group 2 saw the same drawing but did not get the same benefit, because a framework that arrives after the reading cannot organize the sentences while they are being encoded."]),
 ],

 11: [
  ("**Bransford and Johnson (1972)** used a drawing of one scene, which Group 1 saw before reading the passage. A man plays a guitar on the street below a tall building, while a loudspeaker held up by balloons hangs in front of a woman’s high window.", []),
  ("With the drawing seen first, each sentence of the hard passage can be placed into **one organized scene**, and that scene is the **mental framework** that aided memory. Participants who had it could place each sentence as they read it.", []),
 ],

 12: [
  ("**Karpicke and Roediger (2008)** ran a study-and-test experiment with **word pairs**. All groups first studied and were tested on all the pairs, and then the three groups differed in what they kept studying and what they kept being tested on.",
   ["**Group 1** studied all the words and was tested on all the words in all sessions.",
    "**Group 2** studied only the words it had missed in previous tests but was tested on all the words, so it had **less studying**.",
    "**Group 3** studied all the words but was tested only on the words it had missed in previous tests, so it had **less testing**."]),
  ("Group 3’s later performance was **lower than that of Groups 1 and 2**. Only the group that gave up some testing did worse, so testing memory retrieval can improve memory, which is the **retrieval practice effect**.", []),
 ],

 13: [
  ("In the **first study and test session** of **Karpicke and Roediger (2008)**, every group studied all pairs and was tested on all pairs. The groups differed only in the **repeat study and test sessions**.",
   ["**Group 1** kept studying and being tested on all pairs.",
    "**Group 2**, the less studying group, studied only the pairs it had not recalled in previous tests, but it was still tested on all pairs.",
    "**Group 3**, the less testing group, studied all pairs but was tested only on the pairs it had not recalled in previous tests.",
    "So Group 2 dropped already recalled pairs from studying, while Group 3 dropped them from testing."]),
  ("On a test after one week, Group 1 and Group 2 both scored **81 percent**, while Group 3 scored only **36 percent**.",
   ["Cutting back on studying cost nothing, but cutting back on testing cut later memory to less than half, so being tested is what kept the pairs in memory."]),
 ],

 15: [
  ("The first principle of effective studying is to **elaborate**, which means to associate what you are learning with what you already know.", []),
  ("The second principle is to **generate questions and self-test**, because self-testing is retrieval practice and it improves later memory.", []),
  ("The third principle is to **take breaks**. The **spacing effect** is that memory is better for multiple short study sessions than for one long session.",
   ["In addition, **consolidation is enhanced by sleep** after studying, and consolidation is the process that makes a new memory more permanent."]),
  ("The fourth principle is to avoid the **“illusion of learning,”** because **familiarity does not mean comprehension**. Rereading makes material feel familiar, and that feeling can be mistaken for understanding.", []),
 ],

 17: [
  ("**Retrieval** is the process of transferring information from long-term memory back into working memory, which is consciousness. Stored information is not in awareness until it is retrieved.", []),
  ("**Most of our failures of memory** are **failures to retrieve**. The information is often still stored, but the person cannot reach it at that moment, so forgetting often means the memory cannot be reached rather than that it is gone.",
   ["This is why the conditions at retrieval, such as which cues are available, matter so much for memory."]),
 ],

 18: [
  ("In **cued recall**, a cue, which is a word or other stimulus related to the information, is presented to aid recall. Cued recall gives **better performance than free recall**, where the person recalls without any cues.",
   ["This fits the idea that most of our failures of memory are failures to retrieve, because the cue helps reach information that is stored but hard to reach."]),
  ("Retrieval cues are most effective when they are **created by the person who uses them**, and a comparison of three conditions, measured as the percent of words produced, supports this.",
   ["Participants remembered **91 percent** of the nouns with retrieval cues they had generated themselves, but only **55 percent** with cues another person had generated.",
    "A third group never saw the nouns and was given the other person’s cues, and it produced **17 percent**, which is how much could be guessed from the cues alone.",
    "Both groups that saw the nouns scored well above guessing, but a person’s own cues were far more effective than someone else’s."]),
 ],

 19: [
  ("**Encoding specificity** is the principle that we learn information **together with its context**, such as the place where learning occurs. Because the context is stored with the information, it can later act as a retrieval cue.", []),
  ("**Baddeley’s (1975) “diving experiment”** tested this principle. Divers learned words in one location and were tested in the same location or a different one.",
   ["The best recall occurred when **encoding and retrieval occurred in the same location**, because that place was present again to help bring the words back."]),
 ],

 20: [
  ("In **Godden and Baddeley’s (1975) diving experiment**, words were learned either **underwater** or **on land** and recalled either underwater or on land, which gives four conditions. The measure was the **average percent of words recalled**.", []),
  ("When the learning and recall locations **matched**, recall was **32 percent** underwater and **38 percent** on land.", []),
  ("When the locations **did not match**, recall dropped to **23 percent** for learning underwater and recalling on land, and **24 percent** for learning on land and recalling underwater.",
   ["Neither location was better on its own, because recalling on land gave the highest score for words learned on land and the lowest for words learned underwater.",
    "So each location helped only the words learned there, which is the pattern encoding specificity predicts."]),
 ],

 21: [
  ("Three experiments share the same design, in which participants study in one of two conditions and are tested in the same condition or the other one.", []),
  ("In **Godden and Baddeley’s (1975) “diving” experiment**, the condition was a place, so participants studied and were tested underwater or on land, and recall was best when the two places matched.", []),
  ("In **Grant and colleagues’ (1998) “studying” experiment**, participants studied and were tested in noise or in quiet.",
   ["Those who studied in noise did best when tested in noise, and those who studied in quiet did best when tested in quiet."]),
  ("In **Eich and Metcalfe’s (1989) “mood” experiment**, participants studied and were tested while sad or happy.",
   ["Those who learned while sad recalled more when tested while sad, and those who learned while happy recalled more when tested while happy.",
    "Both mismatched conditions scored only 17, compared with 27 for matched sad and 32 for matched happy, so the matched happy condition was highest."]),
  ("Whether the context was a place, a noise level or a mood, memory was best when the **conditions at retrieval matched the conditions at encoding**.", []),
 ],

 22: [
  ("**State-dependent learning** is learning that is associated with a particular **internal state**, which is a condition of the person, such as a mood. The state present during learning is stored with the information.", []),
  ("Memory is better if a person’s **mood at encoding matches the mood during retrieval**, because being in the same mood again helps bring the information back.",
   ["This is the same kind of match as encoding specificity, but for an internal state instead of an outside context such as a location.",
    "So the mood experiment of **Eich and Metcalfe (1989)** is also an encoding specificity experiment, and it fits both terms."]),
 ],

 23: [
  ("**Transfer-appropriate processing** is the principle that memory task results improve if the **type of processing** used during encoding is the same as the type during retrieval. The match is between the kinds of thinking done at the two times.", []),
  ("**Morris and colleagues (1977)** tested this with two kinds of encoding followed by the same rhyming test.",
   ["With **rhyming-based encoding**, participants did a rhyming task and scored **49 percent** on the rhyming test.",
    "With **meaning-based encoding**, participants did a meaning task and scored only **33 percent** on the same test."]),
  ("For the rhyme group the processing at encoding and at retrieval was the same type, and for the meaning group it was not. Meaning-based encoding is deeper, but matching the type of processing mattered more than depth for that test.", []),
 ],

 24: [
  ("In the **encoding phase** of **Morris and colleagues (1977)**, participants read target words such as eagle or train and answered one of two types of yes or no questions, which were the two encoding conditions.",
   ["**Semantic processing**, which is deep, asked whether the word fits in “The ______ had a silver engine,” so it focused on meaning.",
    "**Rhyme processing**, which is shallow, asked a question such as “Does the word rhyme with legal?” so it focused on sound."]),
  ("In the **retrieval phase**, instead of only giving a standard meaning-based recognition test as Craik and Tulving did, Morris and colleagues gave each participant one of two tests.",
   ["The **standard recognition test** asked participants to identify the exact studied words from a list of new distractors, which are words that were not studied. This test favors meaning, or semantic, processing.",
    "The **rhyming recognition test** asked participants to identify test words that rhyme with studied words, such as seeing regal and recognizing that it rhymes with eagle.",
    "Because the rhyming test asks about the sound of the studied words, it matches rhyme processing."]),
 ],

 25: [
  ("**Morris and colleagues (1977)** had one key result for each memory test.", []),
  ("On the **standard recognition test**, **semantic processing beat rhyme processing**, 84 percent to 63 percent, which replicated the classic finding of Craik and Tulving. When the test is about the words themselves, deeper encoding gives better memory.", []),
  ("On the **rhyming recognition test**, **rhyme processing beat semantic processing**, 49 percent to 33 percent, so here shallow encoding gave better memory than deep encoding, which reverses the first result.", []),
  ("Each kind of encoding did best on the test that required the same kind of processing. This is **transfer-appropriate processing**, so deep processing is not always best.", []),
 ],

 27: [
  ("**Consolidation** transforms new memories from a **fragile state** to a **more permanent state**, so a memory that could be disrupted easily becomes more resistant to disruption.", []),
  ("Consolidation comes in two kinds, which differ in speed and in where they take place.",
   ["**Synaptic consolidation** is **rapid** and occurs at synapses, the small gaps where one neuron passes a signal to another.",
    "**Systems consolidation** is **gradual** and involves the reorganization of neural circuits, which concerns how groups of neurons in different brain areas come to be connected over a long period."]),
 ],

 28: [
  ("**Synaptic consolidation** is a **structural change at the synapse**, and it is the **faster** process because the change happens at one connection between two neurons.", []),
  ("**Systems consolidation** is the **reorganization of a neural circuit**, and it is the **slow** process because the change happens across a network of many connected neurons.",
   ["So the two work at different scales and speeds, and a single synapse is one connection inside that larger circuit."]),
 ],

 29: [
  ("In **Müller and Pilzecker (1900)**, participants memorized a list of **nonsense syllables**, List A, with syllables such as ZOF, BIK and TUP, using paired-associate learning.", []),
  ("The manipulation was the **timing of interference**. After List A, participants learned a second list, List B, and the researchers varied the **time delay** between the two lists.",
   ["The **immediate group** learned List B within seconds of finishing List A, with no delay.",
    "The **delayed group** had a **6-minute break** of quiet rest after List A before learning List B.",
    "Both groups were later tested on their memory for List A, the first list."]),
  ("Recall of List A was **28 percent** for the immediate group and **48 percent** for the delayed group.",
   ["Both groups learned the same two lists, so learning the second list right away interfered with the first list, and a 6-minute rest protected it."]),
 ],

 30: [
  ("**Müller and Pilzecker** proposed the **perseveration-consolidation hypothesis**, which states that neural activity continues, or “perseverates,” for a short period after an experience ends.", []),
  ("This period after learning is required for the fragile memory trace to **consolidate**, or harden, into a stable long-term memory. So the memory is not finished at the moment learning ends.", []),
  ("If a new cognitive task interrupts this window, **consolidation is disrupted and the memory is lost**.",
   ["This explains their result, because the immediate group began the second list during this window and lost the first list, while the delayed group rested through it."]),
 ],

 31: [
  ("**Hebb (1948)** proposed that learning and memory are represented in the brain by **physiological changes at the synapse**. These changes provide a **neural record of experience**, a physical trace left in the connections between neurons.", []),
  ("**Long-term potentiation (LTP)** is the enhanced firing of neurons after repeated stimulation, so when a synapse is stimulated again and again, the receiving neuron responds more strongly than before.",
   ["It involves **structural changes**, because the synapse itself changes physically, and **enhanced responding**, because the changed synapse produces more firing to the same stimulus."]),
 ],

 32: [
  ("Long-term potentiation can be followed in three stages at one synapse, where neuron A sends a signal to neuron B.",
   ["At the **first presentation of a stimulus**, neuron A releases a small amount of signal and neuron B fires at a low rate, with only a few nerve impulses.",
    "With **continued presentation of the stimulus**, the repeated activity at the synapse leads to **structural changes**."]),
  ("**Later, when the same stimulus is presented again**, more signal crosses the changed synapse and neuron B shows **increased firing**, which is **long-term potentiation (LTP)**.",
   ["The stimulus is the same as at the start, so the larger response comes from the change that the repeated activity made in the synapse."]),
 ],

 33: [
  ("The **standard model of consolidation** describes systems consolidation, and in this model **the activity of the hippocampus fades with time** after encoding. The hippocampus is a brain area, and the cortex is the outer layer of the brain.", []),
  ("The model can be followed in three stages.",
   ["At first, the hippocampus links together the cortical areas that were active during the experience, while the connections among those cortical areas are still weak.",
    "Over time, the connections **among the cortical areas grow stronger** and the connections with the hippocampus weaken.",
    "In the end, the cortical areas are connected directly, so the **hippocampus is no longer needed** for that memory."]),
  ("So in the standard model, the hippocampus is essential for recent memories but not for remote memories, which are memories of events from long ago.", []),
 ],

 34: [
  ("The **standard model of consolidation** is based partly on observation of memory loss that follows injury or trauma, because what people forget gives evidence about how memories are consolidated.", []),
  ("**Retrograde amnesia** is the loss of memory for events **prior to the trauma**, so the person cannot remember things that happened before the injury.", []),
  ("**Graded amnesia** means that memory for **recent events is more fragile** than memory for remote events, which are events from long ago.",
   ["The loss is worst for events just before the injury and less severe for earlier events.",
    "This fits the standard model, because recent memories have had less time to be consolidated, while older ones have had time to become stable."]),
 ],

 35: [
  ("Memory loss after an injury is described by its direction in time on a line running from the past to the future, with the **injury** marked on it.",
   ["**Retrograde** amnesia concerns the **past**, which is the period before the injury, and **anterograde** amnesia concerns the **future**, which is the period after the injury."]),
  ("**Graded amnesia** lies on the retrograde side. It affects the period just before the injury most strongly, and the loss becomes smaller for events further back, so **remote memory** is the least affected.", []),
 ],

 36: [
  ("The **multiple trace model of consolidation** states that the hippocampus stays involved in memories, including old ones, which gives it a longer-lasting role than in the standard model.", []),
  ("**Gilboa and colleagues (2004)** found that the hippocampus is activated during retrieval of **both recent and remote memories**.",
   ["This supports the multiple trace model, because in the standard model the hippocampus would not be needed for remote memories, so its activity during their retrieval does not fit that model."]),
  ("**Viskontas and colleagues (2009)** found that the **response of the hippocampus can change over time**, so its involvement can remain and change as a memory gets older.", []),
 ],

 37: [
  ("The **multiple trace model process** has two stages, and it starts the same way as the standard model, with the hippocampus connected to the cortical areas while the connections among those areas are still weak.", []),
  ("Later, the connections among the cortical areas become stronger, but the **hippocampus stays connected** to them, so it keeps taking part in the memory.",
   ["This is the difference from the standard model, in which the connections with the hippocampus fade away."]),
 ],

 38: [
  ("**Gais and colleagues (2006)** found that memory consolidation appears to be **enhanced during sleep**.",
   ["One reason is that sleeping stops **interference from environmental stimuli**, so no new experiences arrive to disrupt the memories being consolidated."]),
  ("**Wilhelm and colleagues (2011)** found that **some memories are consolidated more than others**, so sleep does not strengthen every memory equally.",
   ["Memory for a task was stronger when participants **expected to be tested** after awaking, so memories a person expects to need are more likely to be strengthened."]),
 ],

 40: [
  ("When a memory is retrieved, it becomes fragile and has to be consolidated again, and this process is called **reconsolidation**. Retrieval returns the memory to a state like that of a new memory.", []),
  ("**Nader and colleagues (2000)** studied reconsolidation in a rat experiment, and **Hupbach and colleagues (2007)** ran a human reconsolidation experiment.", []),
  ("Because of reconsolidation, memory is a **“work in progress”** that is constantly constructed and remodeled in response to learning and conditions.",
   ["A stored memory is not fixed, because each retrieval makes it fragile and open to change again."]),
 ],

 41: [
  ("In **Nader and colleagues (2000)**, researchers trained rats to associate a tone with a mild electric shock, until the tone alone triggered **freezing**, a fear response. Freezing with no shock means the rats had a memory linking the tone to the shock.", []),
  ("After the fear memory had consolidated, the researchers played the tone again, which **reactivated the memory**.",
   ["Some rats then received **anisomycin**, a drug that **inhibits protein synthesis**, in the amygdala, a brain area involved in fear.",
    "Other rats received a control infusion in its place."]),
  ("When tested later, the rats that got anisomycin after memory reactivation showed **substantially reduced freezing**, while the control rats **retained the fear response**.", []),
  ("The conclusion is that even established memories may **require protein synthesis to become stable again after retrieval**.",
   ["The memory had already consolidated, yet blocking protein synthesis after reactivation weakened it, so retrieval had made it fragile again."]),
 ],

 42: [
  ("In **Hupbach and colleagues (2007)**, participants first learned a list of objects, **List 1**. Two days later they learned **List 2** under one of two conditions.",
   ["Some returned to the same experimental context and were **reminded of the first session** before learning List 2, which reactivated their memory of List 1.",
    "Other participants learned List 2 **without the same reminder**."]),
  ("When tested on List 1 two days afterward, participants who had the reminder were more likely to make one kind of mistake. They recalled objects from **List 2 as belonging to List 1**.", []),
  ("The conclusion is that reactivating an existing memory can allow **new information to become integrated into that memory**, because objects learned right after the reminder became part of it.",
   ["This matters because reconsolidation can involve **updating memories**, and not simply strengthening them."]),
 ],

 43: [
  ("**Posttraumatic stress disorder (PTSD)** causes **severe emotional responses to traumatic memories**, and reconsolidation suggests a way to weaken those responses because a retrieved memory becomes fragile.", []),
  ("**Brunet and colleagues (2008)** set out to test whether **blocking reconsolidation after memory retrieval** reduces physiological PTSD symptoms, which are responses of the body.",
   ["The participants were individuals diagnosed with **chronic** posttraumatic stress disorder."]),
 ],

 44: [
  ("The procedure of **Brunet and colleagues (2008)** had three steps.",
   ["In **reactivation**, participants wrote a detailed script of their traumatic event, and recalling it this way made the memory fragile, or labile.",
    "In the **intervention**, immediately after recall, participants received either **propranolol**, a beta-blocker that blocks stress hormones in the amygdala, or a **placebo**.",
    "In the **test one week later**, researchers measured heart rate and skin conductance as physiological stress responses while participants listened to their trauma script."]),
  ("The propranolol group showed **significantly lower physiological fear responses** than the placebo group, yet **factual memory remained intact**.",
   ["Only the intense emotional charge was blunted, so participants still remembered what happened, but the memory produced a weaker stress response in the body."]),
 ],
}
