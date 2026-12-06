"""Collection 17 · Long-Term Memory: Encoding, Retrieval, and Consolidation. Version 26 teaching notes.

Version 24 (enc_v24.py) rewritten to read like Version 25 when said aloud, at a length between the two.
Same page keys. Each entry is a list of (main point, [sub-points]). Rules in version26/V26-BRIEF.md.
"""

V26 = {
 3: [
  ("**Encoding** is the process of acquiring information and transforming it into memory. It is how an experience, such as hearing a name, gets into **long-term memory**, or **LTM**. If an experience is never encoded, it is never stored.", []),
  ("**Retrieval** is the process of transferring information from long-term memory to **working memory**. Encoding puts information in, and retrieval brings it back out so it can be used.", ["Recalling a fact during an exam is an example of retrieval."]),
  ("**Maintenance rehearsal** is the repetition of stimuli without thinking about what they mean. It maintains the information but **does not transfer it to long-term memory**.",
   ["Repeating a phone number until you dial it keeps the number available. Once the repetition stops, the number is usually lost. Repetition alone does not store it."]),
  ("**Elaborative rehearsal** uses meanings and connections to help **transfer information to long-term memory**. The person thinks about what the information means and links it to things they already know.",
   ["Both kinds of rehearsal keep information active for a while. Only elaborative rehearsal moves it into long-term memory."]),
 ],

 4: [
  ("**Levels of processing theory** states that memory depends on **how information is encoded**. What matters is the **depth of processing** an item receives, and not simply how long it is studied.", []),
  ("**Shallow processing** gives little attention to meaning and focuses on **physical features**. Noticing that a word is printed in capital letters is an example.",
   ["Shallow processing leads to **poor memory**. This is because very little meaning gets stored with the item."]),
  ("**Deep processing** gives close attention to **meaning**. The person thinks about what the item means and how it relates to other things.",
   ["Deep processing leads to **better memory**. So the same item can be remembered well or poorly, depending on how it is processed."]),
 ],

 5: [
  ("**Craik and Tulving (1975)** put levels of processing theory to a direct test. Before each word, participants answered a question about it. The kind of question decided how deeply the word was processed.", []),
  ("**Shallow processing** is also called structural or visual processing. It focused on the **physical appearance** of the word.",
   ["The question was **“Is the word in capital letters?”** for a word such as **TABLE**. The participant only had to look at the letters and never used the meaning."]),
  ("**Intermediate processing** is also called phonemic or acoustic processing. It focused on the **sound** of the word.",
   ["The question was **“Does the word rhyme with weight?”** for a word such as **crate**. This goes further than appearance, but it still does not reach meaning."]),
  ("**Deep processing** is also called semantic or meaning processing. It focused on **meaning and context** using a fill-in-the-blank sentence.",
   ["The question asked whether a word such as **FRIEND** fits in **“He met a ______ in the street.”** To answer, the participant had to think about what the word means and whether it makes sense there."]),
 ],

 6: [
  ("Each trial in **Craik and Tulving (1975)** had three steps. A **question** was asked, a **word** was presented, and the participant **answered**.",
   ["For example, the question asked about capital letters and the word was “bird” in small letters, so the correct answer was “No.”"]),
  ("Memory for the words was tested afterward. The **percent correct** depended on the question asked about each word.",
   ["After the **capital letters** question, recall was lowest, at about 15 percent.",
    "After the **rhyme** question, recall was higher, at about 48 percent.",
    "After the **fill in the blanks** question, recall was highest, at about 80 percent."]),
  ("Memory rose step by step from appearance to sound to meaning. The words were the same kind in every condition, and only the question changed. So **deeper processing leads to better memory**, as **levels of processing theory** predicts.", []),
 ],

 7: [
  ("Several **other factors aid encoding**. Each one adds meaning or structure to the information.", []),
  ("**Visual imagery** means forming a mental image that connects the items to be remembered.",
   ["One comparison used word pairs such as boat and tree. The **repetition group** simply repeated the pair, saying “boat-tree, boat-tree, boat-tree.”",
    "The **imagery group** formed an image of a boat sitting in a tree.",
    "Recall in the two groups was a little over 5 percent for repetition and about 13 percent for imagery. So recall was **more than twice as high** with imagery, because the image linked the two words."]),
  ("The **self-reference effect** is better memory for information that is related to oneself. Asking whether a word describes you is one way to do this. It links the word to everything you know about yourself.", []),
  ("The **generation effect** is better memory for material a person generates than for material the person only reads. Coming up with an answer takes more active processing than reading it.", []),
  ("**Organizing to-be-remembered information** means grouping the items into categories or another meaningful structure. The structure makes the items easier to store and to find later.", []),
  ("**Relating words to survival value** means judging how useful an item would be for survival. **Retrieval practice** means testing yourself by pulling information out of memory.", []),
 ],

 9: [
  ("**Bransford and Johnson (1972)** presented information that was **difficult to comprehend**. Participants read a passage that was hard to understand on its own, even though each sentence was grammatical. Without context, it was very hard to tell what the passage was about.", []),
  ("The three groups differed in whether and when they saw a drawing that explained the passage.",
   ["**Experimental Group 1** saw the drawing **before** reading the passage.",
    "**Experimental Group 2** saw the drawing **after** reading the passage.",
    "The **Control Group** did not see the drawing at all."]),
  ("**Group 1 outperformed the others.** Having a **mental framework of comprehension** aided memory encoding and retrieval.",
   ["Group 2 saw the same drawing but did not get the same benefit. A framework that arrives after the reading cannot organize the sentences while they are being encoded.", "The drawing helped only when it was there during encoding."]),
 ],

 11: [
  ("**Bransford and Johnson (1972)** used a drawing of one unusual scene, which Group 1 saw before reading.",
   ["A man plays a guitar on the street below a tall building.",
    "A loudspeaker held up by balloons hangs in front of a woman’s high window. A wire leads from the speaker down to the street.", "The man is using the balloons to lift the speaker so his song can reach the woman."]),
  ("With the drawing seen first, each sentence of the hard passage fits into **one organized scene**. That scene is the **mental framework** that aided memory.",
   ["Without the scene, each sentence stands alone and is hard to remember. With it, every sentence becomes part of one connected story."]),
 ],

 12: [
  ("The **retrieval practice effect** is the finding that testing yourself improves memory. A test does more than check what you know, because it also strengthens it.", []),
  ("**Karpicke and Roediger (2008)** ran a study-and-test experiment with **word pairs**. All groups first studied and were tested on all the pairs. Then the three groups differed in what they kept studying and what they kept being tested on.",
   ["**Group 1** studied all the words and was tested on all the words in all sessions.",
    "**Group 2** studied only the words it had missed in previous tests but was tested on all the words. So Group 2 had **less studying**.",
    "**Group 3** studied all the words but was tested only on the words it had missed. So Group 3 had **less testing**."]),
  ("**Group 3’s later performance was lower** than that of Groups 1 and 2. Only the group that gave up some testing did worse.",
   ["Group 2 gave up some studying but still practiced retrieving every pair, and it did as well as Group 1.", "So **testing memory retrieval can improve memory**. Less studying did not hurt, but less retrieval practice did."]),
 ],

 13: [
  ("In the **first study and test session** of **Karpicke and Roediger (2008)**, every group studied all pairs and was tested on all pairs. The groups differed only in the **repeat study and test sessions**.",
   ["**Group 1** kept studying and being tested on all pairs.",
    "**Group 2** was the less studying group. It studied only the pairs it had not recalled in previous tests, but it was still tested on all pairs.",
    "**Group 3** was the less testing group. It studied all pairs, but it was tested only on the pairs it had not recalled in previous tests."]),
  ("Memory was measured with a **test after one week**.",
   ["Group 1 and Group 2 both scored **81 percent**.",
    "Group 3 scored only **36 percent**, even though it studied everything."]),
  ("Cutting back on studying cost nothing. Cutting back on testing cut later memory to less than half, so being tested is what kept the pairs in memory.", ["Group 3 had all the study time it wanted, but it simply had less practice pulling the answers out of memory."]),
 ],

 15: [
  ("The first principle of effective studying is to **elaborate**. This means to associate what you are learning with what you already know. New information linked to old knowledge is easier to store and to find later.", []),
  ("The second principle is to **generate questions and self-test**. Making up questions uses the generation effect, and answering them is retrieval practice. Both strengthen memory more than rereading does.", []),
  ("The third principle is to **take breaks**.",
   ["The **spacing effect** is that memory is better for multiple short study sessions than for one long session. One hour on each of four days beats four hours in one night.",
    "**Consolidation is enhanced by sleep** after studying. Consolidation is the process that makes a new memory more permanent."]),
  ("The fourth principle is to avoid the **“illusion of learning.”** Rereading makes material feel familiar, and that feeling can be mistaken for understanding.",
   ["But **familiarity does not mean comprehension**. Self-testing shows whether you can actually recall the material."]),
 ],

 17: [
  ("**Retrieval** is the process of transferring information from long-term memory back into working memory, or **consciousness**. Stored information is not in awareness until it is retrieved. A memory can be stored perfectly well and still be useless if it cannot be retrieved.", []),
  ("Most of our **failures of memory** are **failures to retrieve**. The information is often still stored, but the person cannot reach it at that moment.",
   ["Failing to recall a name and then remembering it later fits this idea, because the name was stored the whole time.",
    "This is why the conditions at retrieval, such as which cues are available, matter so much."]),
 ],

 18: [
  ("In **cued recall**, a cue is presented to aid recall. A cue is a word or other stimulus related to the information. It might be a related word, a category or the first letter of the item.", []),
  ("Cued recall gives **better performance than free recall**, where the person recalls without any cues. The cue helps reach information that is stored but hard to reach.", []),
  ("Retrieval cues are **most effective** when they are **created by the person who uses them**. One comparison of three conditions measured the percent of words produced.",
   ["Participants remembered **91 percent** of the nouns with cues they had generated themselves.",
    "Participants remembered only **55 percent** with cues another person had generated.",
    "A third group never saw the nouns and was given the other person’s cues. It produced **17 percent**, which is how much could be guessed from the cues alone.",
    "Self-generated cues work best because they match how that person stored the words."]),
 ],

 19: [
  ("**Encoding specificity** is the principle that we learn information **together with its context**, such as the place where learning occurs. The stored context can later act as a retrieval cue.", []),
  ("**Baddeley’s (1975) “diving experiment”** tested this principle. It is also known as **Godden and Baddeley (1975)**.",
   ["Divers learned words underwater or on land, and they were tested in the same place or the other one.",
    "The **best recall** occurred when encoding and retrieval occurred in the **same location**."]),
 ],

 20: [
  ("In **Godden and Baddeley (1975)**, words were learned either **underwater** or **on land**. They were recalled either underwater or on land, which gives four conditions. The measure was the **average percent of words recalled**.", []),
  ("When the locations **matched**, recall was higher.",
   ["Learning and recalling underwater gave **32 percent**.",
    "Learning and recalling on land gave **38 percent**."]),
  ("When the locations **did not match**, recall dropped.",
   ["Learning underwater and recalling on land gave **23 percent**.",
    "Learning on land and recalling underwater gave **24 percent**."]),
  ("Neither location was better on its own. Each location helped only the words learned there, which is the pattern **encoding specificity** predicts.", []),
 ],

 21: [
  ("Three experiments share the same design. Participants study in one of two conditions and are tested in the same condition or the other one.", []),
  ("**Godden and Baddeley’s (1975) “diving” experiment** used places. In **Godden and Baddeley (1975)**, recall was best when the study place and the test place matched.", []),
  ("**Grant and colleagues’ (1998) “studying” experiment** used noise levels. In **Grant and colleagues (1998)**, participants studied and were tested in noise or in quiet.",
   ["Those who studied in noise did best when tested in noise.",
    "Those who studied in quiet did best when tested in quiet."]),
  ("**Eich and Metcalfe’s (1989) “mood” experiment** used moods. In **Eich and Metcalfe (1989)**, participants studied and were tested while sad or happy.",
   ["Those who learned while sad recalled more when tested while sad. Those who learned while happy recalled more when tested while happy.",
    "Both mismatched conditions scored only 17. Matched sad scored 27, and matched happy scored 32, which was highest."]),
  ("The context can be a place, a noise level or a mood. In each case memory was best when the **conditions at retrieval matched the conditions at encoding**.", []),
 ],

 22: [
  ("**State-dependent learning** is learning that is associated with a particular **internal state**, such as a mood. The state present during learning is stored with the information.", []),
  ("Memory is better if a person’s **mood at encoding matches the mood during retrieval**. Being in the same mood again helps bring the information back.",
   ["This is the same kind of match as encoding specificity, except that the context is inside the person and not outside like a location.",
    "So the mood experiment of **Eich and Metcalfe (1989)** fits both terms. In that study, matched moods gave better recall than mismatched moods."]),
 ],

 23: [
  ("**Transfer-appropriate processing** is the principle that memory task results improve if the **type of processing** used during encoding is the same as the type during retrieval. The match is between the kinds of thinking done at the two times.", []),
  ("**Morris and colleagues (1977)** tested this with two kinds of encoding followed by the same rhyming test.",
   ["With **rhyming-based encoding**, participants did a rhyming task and scored **49 percent** on the rhyming test.",
    "With **meaning-based encoding**, participants did a meaning task and scored only **33 percent** on the same test."]),
  ("Meaning-based encoding is deeper, but it lost on this test. Matching the type of processing mattered more than depth.", []),
 ],

 24: [
  ("In the **encoding phase** of **Morris and colleagues (1977)**, participants read target words such as **eagle** or **train**. For each word they answered one of two types of yes or no questions.",
   ["**Semantic processing** is deep. It asked whether the word fits in **“The ______ had a silver engine.”** This question focused on meaning.",
    "**Rhyme processing** is shallow. It asked a question such as **“Does the word rhyme with legal?”** This question focused on sound."]),
  ("In the **retrieval phase**, Morris and colleagues did not only give a standard meaning-based recognition test, as Craik and Tulving (1975) did. Instead each participant got one of two tests.",
   ["The **standard recognition test** asked participants to identify the exact studied words from a list of new distractors. This test favors meaning, or semantic, processing.",
    "The **rhyming recognition test** asked participants to identify test words that rhyme with studied words. For example, a participant sees **regal** and recognizes that it rhymes with **eagle**.",
    "The rhyming test asks about the sound of the studied words. So it matches rhyme processing."]),
 ],

 25: [
  ("**Morris and colleagues (1977)** had one key result for each memory test.", []),
  ("On the **standard recognition test**, **semantic processing beat rhyme processing**, 84 percent to 63 percent. This replicated the classic finding of Craik and Tulving (1975).", ["When the test is about the words themselves, deeper encoding gives better memory."]),
  ("On the **rhyming recognition test**, **rhyme processing beat semantic processing**, 49 percent to 33 percent. Here shallow encoding gave better memory than deep encoding.", ["Participants who focused on sound during learning had stored the sound information this test needed."]),
  ("Each kind of encoding did best on the test that needed the same kind of processing. This is **transfer-appropriate processing**, and it means deep processing is not always best.", []),
 ],

 27: [
  ("**Consolidation** transforms new memories from a **fragile state** to a **more permanent state**. A memory that could be disrupted easily becomes resistant to disruption.", []),
  ("Consolidation comes in two kinds, which differ in speed and in where they take place.",
   ["**Synaptic consolidation** is **rapid** and occurs at synapses. A synapse is the small gap where one neuron passes a signal to another.",
    "**Systems consolidation** is **gradual** and involves the **reorganization of neural circuits**. It concerns how neurons in different brain areas become connected over a long period."]),
 ],

 28: [
  ("**Synaptic consolidation** is a **structural change at the synapse**. It is the **faster** process because the change happens at one connection between two neurons.", []),
  ("**Systems consolidation** is the **reorganization of a neural circuit**. It is the **slow** process because the change happens across a network of many connected neurons.", []),
  ("The two work at different scales and speeds. A single synapse is one connection inside the larger circuit.", ["Changes at single synapses are the building blocks that add up over longer periods to the reorganization of larger circuits."]),
 ],

 29: [
  ("In **Müller and Pilzecker (1900)**, participants memorized a list of **nonsense syllables** called **List A**. The syllables were items such as **ZOF**, **BIK** and **TUP**, learned by **paired-associate learning**.", []),
  ("The manipulation was the **timing of interference**. After List A, participants learned a second list, **List B**, and the researchers varied the **time delay** between the two lists.",
   ["The **immediate group** learned List B within seconds of finishing List A.",
    "The **delayed group** had a **6-minute break** of quiet rest before learning List B.",
    "Both groups were later tested on their memory for List A."]),
  ("Recall of List A was **28 percent** for the immediate group and **48 percent** for the delayed group.",
   ["Both groups learned the same two lists, so learning List B right away interfered with List A, and a 6-minute rest protected it."]),
 ],

 30: [
  ("**Müller and Pilzecker (1900)** proposed the **perseveration-consolidation hypothesis**. It states that neural activity continues, or “perseverates,” for a short period after an experience ends.", []),
  ("This post-learning period is required for the fragile memory trace to **consolidate**, or harden, into a stable long-term memory. So the memory is not finished when learning ends. The brain keeps working on an event for a while after it ends.", []),
  ("If a new cognitive task interrupts this window, **consolidation is disrupted and the memory is lost**.",
   ["This explains their result, because the immediate group began List B during the window and lost much of List A. The delayed group rested through the window."]),
 ],

 31: [
  ("**Hebb (1948)** proposed that learning and memory are represented in the brain by **physiological changes at the synapse**. These changes give a **neural record of experience** in the connections between neurons.", []),
  ("**Long-term potentiation (LTP)** is the enhanced firing of neurons after repeated stimulation. When a synapse is stimulated again and again, the receiving neuron responds more strongly. LTP supports the idea that Hebb proposed.",
   ["LTP involves **structural changes**, because the synapse itself changes physically.",
    "LTP also involves **enhanced responding**, because the changed synapse produces more firing to the same stimulus."]),
 ],

 32: [
  ("Long-term potentiation can be followed in three stages at one synapse. At this synapse, neuron A sends a signal to neuron B.",
   ["At the **first presentation of a stimulus**, neuron A releases a small amount of signal. Neuron B fires at a low rate.",
    "With **continued presentation of the stimulus**, the repeated activity at the synapse leads to **structural changes**."]),
  ("**Later, when the same stimulus is presented again**, more signal crosses the changed synapse. Neuron B shows **increased firing**, which is **long-term potentiation (LTP)**.",
   ["The stimulus is the same as at the start, so the larger response comes from the change in the synapse itself.", "The changed synapse is the physical trace that Hebb proposed as the basis of memory."]),
 ],

 33: [
  ("The **standard model of consolidation** describes systems consolidation. In this model, **the activity of the hippocampus fades with time** after encoding. The hippocampus is a brain area, and the cortex is the outer layer of the brain.", []),
  ("The model can be followed in three stages.",
   ["At first, the hippocampus links the cortical areas that were active during the experience. The connections among those cortical areas are still weak.",
    "Over time, the connections **among the cortical areas grow stronger**. The connections with the hippocampus weaken.",
    "In the end, the cortical areas are connected directly. The **hippocampus is no longer needed** for that memory."]),
  ("So in the standard model, the hippocampus is essential for recent memories but not for remote memories. Remote memories are memories of events from long ago.", ["The hippocampus acts as a temporary link that holds the parts of a new memory together until the cortex can store them on its own."]),
 ],

 34: [
  ("The **standard model of consolidation** is based partly on observation of memory loss after **injury or trauma**. What people forget gives evidence about how memories are consolidated.", []),
  ("**Retrograde amnesia** is the loss of memory for events **prior to the trauma**. The person cannot remember things that happened before the injury.", []),
  ("**Graded amnesia** means that memory for **recent events is more fragile** than memory for remote events. The loss is worst for events just before the injury and less severe for earlier events.",
   ["This fits the standard model. Recent memories have had less time to be consolidated, while older ones have become stable."]),
 ],

 35: [
  ("Memory loss after an injury is described by its direction in time. The time line runs from the past to the future, with the **injury** marked on it.",
   ["**Retrograde** amnesia concerns the **past**, which is the period before the injury.",
    "**Anterograde** amnesia concerns the **future**, which is the period after the injury. It affects the ability to form new memories."]),
  ("**Graded amnesia** lies on the retrograde side. It affects the period just before the injury most strongly, and **remote memory** is the least affected.", []),
 ],

 36: [
  ("The **multiple trace model of consolidation** states that the hippocampus stays involved in memories, including old ones. This gives it a longer-lasting role than in the standard model.", []),
  ("**Gilboa and colleagues (2004)** found that the hippocampus is activated during retrieval of **both recent and remote memories**.",
   ["In the standard model, the hippocampus would not be needed for remote memories. So this finding supports the multiple trace model instead."]),
  ("**Viskontas and colleagues (2009)** found that the **response of the hippocampus can change over time**. Its involvement remains, but it changes as a memory gets older.", []),
 ],

 37: [
  ("The **multiple trace model process** has two stages. It starts the same way as the standard model, with the hippocampus connected to cortical areas that are still weakly linked to each other.", []),
  ("Later, the connections among the cortical areas become stronger. But the **hippocampus stays connected** to them, so it keeps taking part in the memory.",
   ["The standard model is different, because in that model the connections with the hippocampus fade away.", "This explains why the hippocampus is active when remote memories are retrieved."]),
 ],

 38: [
  ("**Gais and colleagues (2006)** found that memory consolidation appears to be **enhanced during sleep**.",
   ["One reason is that sleeping stops **interference from environmental stimuli**. No new experiences arrive to disrupt the memories being consolidated."]),
  ("**Wilhelm and colleagues (2011)** found that **some memories are consolidated more than others**. This means that sleep does not strengthen every memory equally.",
   ["Memory for a task was stronger when participants **expected to be tested** after waking. So memories a person expects to need are more likely to be strengthened."]),
 ],

 40: [
  ("When a memory is retrieved, it becomes fragile and has to be consolidated again. This process is called **reconsolidation**.", []),
  ("**Nader and colleagues (2000)** studied reconsolidation in a rat experiment. **Hupbach and colleagues (2007)** ran a human reconsolidation experiment.", []),
  ("Because of reconsolidation, memory is a **“work in progress.”** It is **constantly constructed and remodeled** in response to learning and conditions.",
   ["A stored memory is not fixed, because each retrieval makes it fragile and open to change again."]),
 ],

 41: [
  ("In **Nader and colleagues (2000)**, researchers trained rats to associate a **tone** with a **mild electric shock**. In the end the tone alone triggered **freezing**, which is a fear response.", ["Freezing with no shock means the rats had a memory linking the tone to the shock."]),
  ("After the fear memory had consolidated, the researchers played the tone again. This **reactivated the memory**.",
   ["Some rats then received **anisomycin** in the amygdala. Anisomycin is a drug that **inhibits protein synthesis**, and the amygdala is a brain area involved in fear.",
    "Other rats received a control infusion instead."]),
  ("When tested later, the anisomycin rats showed **substantially reduced freezing**. The control rats **retained the fear response**.", []),
  ("The conclusion is that even established memories may **require protein synthesis** to become stable again after retrieval.",
   ["The memory had already consolidated, yet blocking protein synthesis after reactivation weakened it, so retrieval had made it fragile again."]),
 ],

 42: [
  ("In **Hupbach and colleagues (2007)**, participants first learned a list of objects called **List 1**. Two days later they learned **List 2** under one of two conditions.",
   ["Some returned to the same experimental context and were **reminded of the first session** before learning List 2. This reactivated their memory of List 1.",
    "Other participants learned List 2 **without the same reminder**."]),
  ("Participants were tested on List 1 two days afterward. Those who had the reminder more often recalled objects from **List 2 as belonging to List 1**.", ["The reminder made the List 1 memory fragile and open to change, and while it was in that state, the List 2 objects became mixed into it."]),
  ("The conclusion is that reactivating an existing memory can allow **new information to become integrated into that memory**.",
   ["This matters because reconsolidation can involve **updating memories**, and not simply strengthening them."]),
 ],

 43: [
  ("**Posttraumatic stress disorder (PTSD)** causes **severe emotional responses to traumatic memories**. Remembering the event brings back intense fear and strong stress reactions in the body. Reconsolidation suggests a way to weaken those responses, because a retrieved memory becomes fragile.", []),
  ("**Brunet and colleagues (2008)** tested whether **blocking reconsolidation after memory retrieval** reduces physiological PTSD symptoms. Physiological symptoms are responses of the body, such as a racing heart.",
   ["The participants were individuals diagnosed with **chronic** posttraumatic stress disorder."]),
 ],

 44: [
  ("The procedure of **Brunet and colleagues (2008)** had three steps.",
   ["In **reactivation**, participants wrote a detailed script of their traumatic event. Recalling it this way made the memory fragile, or labile.",
    "In the **intervention**, participants received either **propranolol** or a **placebo** immediately after recall. Propranolol is a beta-blocker that blocks stress hormones in the amygdala.",
    "In the **test one week later**, researchers measured heart rate and skin conductance. They did this while participants listened to their trauma script."]),
  ("The propranolol group showed **significantly lower physiological fear responses** than the placebo group. Yet **factual memory remained intact**.",
   ["Only the intense emotional charge was blunted, because participants still remembered what happened, but the memory produced a weaker stress response.", "Giving propranolol right after recall targeted the window when the memory was being reconsolidated."]),
 ],
}
