"""Version 23 teaching notes for Collection 12, Problem Solving and Reasoning, Part II (source id 11).

One entry per teaching page (2 to 24). Each entry is a list of (main point, [sub-points]).
Written from the page images and the existing checked notes only.
"""

V23 = {
 2: [
  ("**Problem solving** has been described in two main ways. The Gestalt view treats **problem solving as reorganization and insight**. In that view the answer comes when the solver restructures the mental representation of the problem, sometimes in a sudden flash, so the focus is on how the representation changes.", []),
  ("The second view, from **Newell and Simon (1956)**, treats **problem solving as search**. The search is what happens between the posing of the problem and its solution. The solver moves step by step through a problem space, from the initial state toward the goal, so the focus is on the steps taken.", [
   "The two views fit together. The representation decides which paths seem possible, and the search decides which path is actually followed.",
   "Each view captures something the other misses, so both are useful.",
  ]),
  ("There is **more to problem solving than specifying the problem state**. Laying out the problem space does not tell us how hard a problem will be, because **how a problem is stated can affect its difficulty**.", [
   "The **mutilated checkerboard** is the standard case. It is a checkerboard with two opposite corners removed, and the solver has to decide whether dominoes can cover what is left.",
   "Its difficulty hinges on noticing that every domino has to cover one square of each color. Wordings that highlight the two kinds of squares make the very same problem much easier.",
   "An analogy can do the same job. The answer to another problem can lead the solver to represent the board in the helpful way, which raises the issue of how one problem can help us solve another.",
  ]),
 ],
 3: [
  ("**Analogies** can help us solve problems, because using the solution to a similar problem guides the solution to a new problem. The **Russian marriage problem** is a good example of a problem whose structure is easy to see, so it can later guide a problem whose structure is hidden.", []),
  ("The story is set in a small Russian village with **32 bachelors and 32 unmarried women**. Through tireless efforts, the village matchmaker succeeded in arranging 32 highly satisfactory marriages, and the village was proud and happy.", [
   "Then one drunken night, two bachelors held a test of strength, stuffed each other with pierogies and died.",
   "The problem asks whether the matchmaker, through some quick arrangements, can come up with 31 heterosexual marriages among the 62 survivors.",
  ]),
  ("The answer is **no**. After the two deaths there are **30 men and 32 women**. Every marriage in the problem pairs one man with one woman, so no more than **30 marriages** are possible and two women are left without partners.", [
   "The number 62 is what makes 31 sound possible. Sixty-two people would make 31 pairs only if anyone could pair with anyone.",
   "Because each pair needs one person from each group, the smaller group sets the limit.",
  ]),
  ("The problem feels easy because its structure is plain. The story makes the two groups obvious, and it makes the rule of one from each group obvious, so a simple count settles it.", [
   "The mutilated checkerboard has exactly the same structure, only hidden. Each marriage pairs one man with one woman, just as each domino covers one dark square and one light square.",
   "In both problems, removing two of the same kind leaves an imbalance that no pairing can fix. That shared structure is what makes the marriage story a useful source.",
  ]),
 ],
 4: [
  ("The **mutilated checkerboard** is the problem to be solved by analogy here. Two corner squares have been taken off the board, and we have to decide whether dominoes can still cover every square that is left.", [
   "A **domino** covers two neighboring squares. On a checkerboard, two neighboring squares are always **one dark and one light**.",
  ]),
  ("The board has the same structure as the Russian marriage problem, where a village loses two bachelors and every marriage needs one man and one woman. The two colors of squares play the part of the two groups of people, and each domino plays the part of a marriage.", []),
  ("The two missing corners are opposite corners, and on this board both of them are the lighter color. So the removal takes away two squares of the **same color**.", [
   "The 62 squares that remain are **32 of one color and 30 of the other**. Covering them would take 31 dominoes, and 31 dominoes would need 31 squares of each color.",
   "The numbers of the two kinds no longer match, just as the numbers of men and women no longer match in the village.",
  ]),
  ("So the board cannot be fully covered. The two missing corners play the part of the two missing bachelors. No more than 30 dominoes can be placed, and two squares of one color are left over, like the two women left without partners.", [
   "Arranging the dominoes more cleverly cannot fix this, because the imbalance between the two kinds rules out the last pair. Counting the colors settles the answer before any domino is placed.",
   "The marriage story points straight at what matters, which is that every pair needs one of each kind. Read alongside that story, the board becomes much easier to solve.",
  ]),
 ],
 5: [
  ("**Analogical problem solving** means using the solution to a similar problem to guide the solution to a new problem. Two problems are involved, and each has a name.", [
   "The **target problem** is the problem the person is trying to solve.",
   "The **source problem** is another problem that shares some similarities with the target problem. It is the one we already understand.",
   "Here the **Russian marriage problem** is the source problem, and the **mutilated checkerboard problem** is the target problem.",
  ]),
  ("**Analogical transfer** is the transfer from one problem to another. The direction always runs from the source problem to the target problem, so transfer has succeeded when the reasoning that solved the source carries over and solves the target.", []),
  ("Learning about the Russian marriage problem **enhances the ability to solve** the mutilated checkerboard problem. Transfer works by matching the parts of the source to the parts of the target.", [
   "The men and the women match the two colors of squares.",
   "The marriages match the dominoes, because each one pairs one of each kind.",
   "The two missing bachelors match the two missing corners.",
  ]),
  ("With that mapping in place, the reasoning carries straight over. Both problems are really about pairing up two kinds of things, and the marriage story supplies the idea that pairing needs equal numbers of the two kinds.", [
   "So the solver does not have to discover the color argument alone.",
  ]),
 ],
 6: [
  ("**Duncker's radiation problem** is a classic test of analogical problem solving, and it is posed as a problem to try. Suppose you are a doctor with a patient who has a malignant tumor in his stomach. It is impossible to operate, but unless the tumor is destroyed the patient will die.", [
   "There is a kind of ray that can destroy the tumor. If the rays reach it all at once at a sufficiently high intensity, the tumor will be destroyed.",
   "Unfortunately, at that intensity the healthy tissue the rays pass through on the way to the tumor will also be destroyed.",
   "At lower intensities the rays are harmless to healthy tissue, but they will not affect the tumor either.",
   "The problem asks what type of procedure could destroy the tumor with the rays and at the same time avoid destroying the healthy tissue.",
  ]),
  ("Two demands pull against each other. The tumor needs high intensity and the healthy tissue needs low intensity, so a single ray cannot meet both. Any solution has to satisfy both demands at once.", []),
  ("The answer is to send **several low-intensity rays from different directions** so that they converge on the tumor at the same time. Each ray is weak enough to pass through healthy tissue safely. Where the rays meet at the tumor, their combined strength destroys it.", [
   "The full strength is gathered only at the tumor, which is the one place it is needed.",
  ]),
  ("**Only 10% of participants** arrive at the correct solution without help, which is about one person in ten. Splitting one strong ray into many weak ones that combine at the target is an idea few people reach on their own.", [
   "That low rate makes the problem a good test of whether an analogy helps.",
  ]),
 ],
 7: [
  ("The **fortress problem** is a story that serves as a source problem for the radiation problem. A small country was ruled by a dictator from a strong fortress. The fortress sat in the middle of the country, surrounded by farms and villages, and many roads led to it through the countryside.", [
   "A rebel general vowed to capture the fortress. He knew that an attack by his entire army would capture it, so he gathered the army at the head of one of the roads, ready to launch a full-scale direct attack.",
   "The general then learned that the dictator had planted mines on each of the roads. The mines were set so that small bodies of men could pass over them safely, because the dictator needed to move his own troops and workers to and from the fortress.",
   "Any large force would detonate the mines. That would blow up the road and also destroy many neighboring villages, so it seemed impossible to capture the fortress.",
  ]),
  ("The story holds a conflict. A large force is needed at the fortress, but only small forces can travel any single road safely. A full attack down one road would fail.", []),
  ("The general solves it by **dividing the army into small groups**. He sends the groups along different roads and has them arrive at the fortress at the same time.", [
   "Each small group crosses the mines safely. Together the groups form the whole army at the fortress, which is enough to take it.",
   "The full force exists only at the target. That is the same solution the radiation problem needs, with many weak forces converging on one place.",
   "The mines play the role of the healthy tissue. Splitting the force and having it converge meets both demands at once.",
  ]),
 ],
 8: [
  ("The **fortress problem** and the **radiation problem** are laid side by side here, and they share a single structure. In both, many paths lead from all around to one central target.", [
   "In the fortress scene, the fortress sits where several roads meet, and a small group of soldiers is coming in along each road.",
   "In the body diagram, several rays come in from different directions and meet at the tumor in the stomach.",
  ]),
  ("The parts of the two problems line up with each other.", [
   "The **fortress** matches the **tumor**, because each is the central target.",
   "The **small groups of soldiers** match the **low-intensity rays**, and the roads match the paths through healthy tissue.",
   "The mines that a large force would set off match the healthy tissue that a strong ray would destroy.",
  ]),
  ("The two solutions work in the same way. Weak forces travel safely along separate paths toward a central target and meet there, where their combined strength does the job.", [
   "Whatever travels along a single path is weak, while the combination at the center is strong. That shared principle is what makes the fortress story a good analogy for the radiation problem.",
   "Because the mapping is complete, the answer to one problem translates directly into the answer to the other.",
  ]),
  ("The surface details of the two stories are completely different. One has armies and roads, and the other has rays and organs. What they share is the structure of the solution, not the setting, and seeing that shared structure is what lets the fortress solution be used for the tumor.", []),
 ],
 9: [
  ("After reading the fortress story, **30% of participants** arrived at the correct solution to the radiation problem. That is three times the 10% who solve it without the story. The story helped, yet most participants still never used the analogy.", []),
  ("**Gick and Holyoak** described three steps in analogical problem solving. Failing at any one of them blocks the answer.", [
   "The first step is **noticing an analogous relationship** between the source and the target. This step is crucial, and it is the most difficult one, since a military story seems unrelated to a medical problem.",
   "The second step is **mapping the correspondence between source and target**. Elements of the source need to be mapped onto elements of the target, such as soldiers onto rays and roads onto paths through tissue.",
   "The third step is **applying the mapping** to generate a parallel solution in the target. This turns the mapped idea into a concrete plan for the rays.",
  ]),
  ("**70% of participants** were not able to see the correspondences by themselves. When participants were told to think about the story they had read, the success rate rose to **75%**.", [
   "The hint gave no answer. It said only that the story was relevant.",
   "Once they were pointed to the story, three quarters of participants could map it and apply it. So the hard part is noticing the analogy, not using it once it is pointed out.",
  ]),
 ],
 10: [
  ("There are **factors that facilitate the noticing and mapping steps** of analogical problem solving. Facilitate means make easier. The first factor concerns surface features.", []),
  ("One reason noticing is difficult is that people often focus on **surface features**. Surface features are the particular objects and details in a problem.", [
   "The example is the **fortress and the tumor**. The two problems share almost no surface features, since one involves armies and roads and the other involves rays and medicine.",
   "An army story calls up military knowledge, while a tumor calls up medical knowledge. Memory retrieval tends to follow surface similarity, so a source with different surface features rarely comes to mind, even when its structure matches perfectly.",
   "Different surface features hide a shared solution, which explains why the fortress story so often goes unused.",
  ]),
  ("That observation leads to a testable idea, which is whether **making the surface features similar** can make it easier to notice analogous relationships.", [
   "A source that looks more like the target might come to mind more readily. The solver could then go on to find the deeper structural match.",
   "The **lightbulb problem** was designed to test this idea.",
  ]),
 ],
 11: [
  ("The **lightbulb problem** has surface features much closer to those of the radiation problem. In a physics lab at a major university, a very expensive lightbulb was being used in some experiments. The bulb would emit precisely controlled quantities of light.", [
   "One morning Ruth, the research assistant, came into the lab and found that the lightbulb no longer worked. She noticed that the filament inside the bulb had broken into two parts.",
   "The surrounding glass bulb was completely sealed, so there was no way to open it.",
   "Ruth knew the lightbulb could be repaired if a brief, high-intensity laser beam could be used to fuse the two parts of the filament into one.",
  ]),
  ("The difficulty is the glass. A high-intensity laser beam would also break the fragile glass surrounding the filament. At lower intensities the laser would not break the glass, but neither would it fuse the filament.", [
   "The problem asks what type of procedure could fuse the filament with the laser and at the same time avoid breaking the glass.",
  ]),
  ("This problem shares both the structure and the look of the radiation problem. Both aim a powerful beam at a small target inside something fragile.", [
   "The broken filament matches the tumor, the glass matches the healthy tissue, and the laser matches the radiation.",
   "The answer is to aim **several low-intensity lasers from different directions** so that they converge on the filament.",
   "Each spot on the glass receives only a weak beam, while together the beams are strong enough to fuse the filament.",
  ]),
 ],
 12: [
  ("In this test, **Duncker's radiation problem was used as the source** and the lightbulb problem was the target. Some participants already knew about the radiation problem, and a control group did not.", [
   "**81% of participants** who knew about the radiation problem solved the lightbulb problem.",
   "**Only 10% of participants** in the control group were able to solve it. The control group had no source, so their rate tells us how hard the lightbulb problem is by itself.",
  ]),
  ("**Surface similarity helped** participants solve the problem. Both problems involve beams aimed at a small target inside something that must not be harmed.", [
   "Rays and lasers are alike, tumors and filaments are alike, and tissue and glass are alike. The two problems are close enough that the link comes to mind easily.",
  ]),
  ("The radiation problem worked far better as a source than the fortress story, which helped only 30% of participants solve its target. When the source and the target look alike, people are much more likely to connect the two.", [
   "This source shares both the structure and the surface features of the target. That makes it easy to notice and easy to map, so transfer is high.",
  ]),
 ],
 13: [
  ("The **lightbulb problem** tells us that **high surface similarities aid analogical problem solving**. **Surface features** are the specific elements of a given problem, such as lasers, glass and filaments.", [
   "Surface features help a source come to mind, so they decide whether the source is noticed at all.",
  ]),
  ("That leaves the matter of **structural features**. A structural feature is the underlying principle that governs the solution, and it decides whether the source's answer truly fits the target.", [
   "In the **radiation** problem, the structural feature is that a strong ray destroys tissue.",
   "In the **lightbulb** problem, the structural feature is that a strong laser breaks the lightbulb.",
   "In both problems a strong beam would harm what surrounds the target. That shared structure is why the beam must be split, and it is what makes the converging solution work in both.",
  ]),
  ("A source with matching surface features but a different structure would come to mind easily and then mislead. A source with matching structure but different surface features would help, but it would rarely be noticed.", [
   "Good transfer needs both, since one brings the source to mind and the other makes it useful.",
  ]),
  ("To separate the two, researchers **made two versions of the lightbulb problem**. They kept the surface features the same and varied the structural features. Both versions have the same lab, the same bulb and the same lasers.", [
   "The versions differ only in why one strong beam cannot be used. Any difference in transfer between them must come from structure, so the comparison tells us whether matching structure matters beyond matching appearance.",
  ]),
 ],
 14: [
  ("**Source problem 1** is the **fragile glass version** of the lightbulb story. In this version the source and the target have **similar structural features**. The target is the radiation problem.", [
   "The problem is stated this way. A high-intensity laser beam would break the fragile glass surrounding the filament. At lower intensities the laser would not break the glass, but neither would it fuse the filament.",
   "This matches the radiation problem, where a strong ray would destroy healthy tissue and a weak ray would not affect the tumor.",
  ]),
  ("The story then gives **Ruth's solution**. Ruth placed several lasers in a circle around the lightbulb and administered low-intensity laser beams from several directions at once.", [
   "The beams all converged on the filament, where their combined effect was enough to fuse it.",
   "Because each spot on the surrounding glass received only a low-intensity beam from each laser, the glass was left intact.",
  ]),
  ("**69% of participants** who read this solution were able to solve the radiation problem, which is about two thirds. The fragile glass plays the same role as the healthy tissue. In both problems, the reason for using several weak beams is to protect what surrounds the target.", [
   "Readers grasped why convergence was needed, and that understanding carried over. The glass maps onto the tissue, the filament onto the tumor, and the lasers onto the rays.",
   "When the reason for the solution matched, the analogy transferred well.",
  ]),
 ],
 15: [
  ("**Source problem 2** is the **insufficient intensity version** of the lightbulb story. In this version the source and the target have **different structural features**. The target is again the radiation problem.", [
   "The problem is stated this way. The laser generated only low-intensity beams that were not strong enough to fuse the filament, so a much more intense laser beam was needed.",
   "The glass is in no danger in this version. The only obstacle is that each laser is too weak, so several lasers are combined to reach enough strength.",
  ]),
  ("**Ruth's solution** stays exactly the same. Ruth placed several lasers in a circle around the lightbulb and administered low-intensity laser beams from several directions at once. The beams all converged on the filament, where their combined effect was enough to fuse it.", [
   "The procedure and the surface features are identical to the fragile glass version. Only the reason for using several beams is different, since nothing fragile needed protecting.",
  ]),
  ("**Only 33% of participants** who read this solution were able to solve the radiation problem. That is about a third, and about half the success seen after the fragile glass version.", [
   "The demand that matters in the radiation problem is protecting the surrounding tissue. Only the fragile glass version shares that demand.",
   "Knowing the steps of the solution was not enough. Readers had a method without the principle that tells them when to use it.",
   "Matching the underlying reason, and not just the steps, is what made the analogy useful. So matching structural features matters more than matching surface features.",
  ]),
 ],
 16: [
  ("**Making structural features more obvious aids analogical problem solving**. **Structural features** are the underlying principle or principles that govern the solution to a problem.", [
   "People who grasp the principle behind an answer can use it on problems that look very different. The principle travels to new problems in a way that surface details cannot.",
  ]),
  ("**Analogical encoding** is the process by which two problems are compared and the similarities between them are determined. It is an effective way to get participants to pay attention to the structural features that aid problem solving.", [
   "Having people **compare source stories** may be an effective way to force them to focus on structural features.",
  ]),
  ("Comparison works because it brings out what two stories have in common. Take two convergence stories with different details, such as one about soldiers and one about lasers. Both depend on weak forces combining at a target.", [
   "The details that belong to only one story fade, and the shared structure stands out. Comparing pushes people past the surface to the shared principle.",
   "Once the principle is free of any single setting, it can be recognized in a problem with entirely different surface features, such as a tumor treated with rays.",
  ]),
 ],
 17: [
  ("The **analogical paradox** is a mismatch between two settings. It can be difficult to apply analogies in the laboratory, but people routinely use analogies in real-world settings.", [
   "Scientists use about **3 to 15 analogies in a 1-hour lab meeting**. So people lean on analogies all the time at work, even though participants often miss them in experiments.",
  ]),
  ("The difference likely lies in how analogies are used outside the lab. In real settings, people come up with their own analogies from knowledge they understand well. In an experiment they are handed an unfamiliar story instead.", [
   "Scientists in lab meetings draw on deep knowledge of related experiments. Their analogies tend to share both surface features and structural features with the problem at hand.",
  ]),
  ("**In vivo problem-solving research** studies problem solving where it naturally happens. People are observed to determine how they solve problems in the real world. The term in vivo means in the living, which here refers to real life as opposed to the lab.", [
   "Its **advantage** is the naturalistic setting, which reveals how people actually solve problems at work.",
   "Its **disadvantages** are that it is time-consuming and that researchers cannot isolate and control variables the way they can in an experiment.",
   "This kind of observation is how we know that analogy comes naturally in everyday work even though it is hard to produce in a laboratory.",
  ]),
 ],
 18: [
  ("An **expert** is defined as “a person who, by devoting a large amount of time to learning about a field and practicing and applying that learning, has become acknowledged as being extremely knowledgeable or skilled in that field.” The definition has two parts, a large investment of time and recognition by others.", [
   "A **chess expert**, for example, is someone who has spent **10,000 to 20,000 hours** studying and playing chess.",
   "All those hours build a vast store of knowledge about positions, moves and strategies, and that knowledge belongs to chess alone. Expertise is built over a long time and is not acquired quickly.",
  ]),
  ("Experts solve problems in their field **faster and with a higher success rate** than beginners. They get correct answers more often, and they get them more quickly as well, so the advantage is in both speed and accuracy.", []),
  ("The interesting part is **why experts are better**. One possibility is that experts simply know more. Another possibility is that their knowledge is arranged in a more useful way.", [
   "Both possibilities concern long-term memory, namely how much it holds and how it is organized.",
  ]),
 ],
 19: [
  ("One reason experts are better is that **experts possess more knowledge about their fields**. The evidence comes from **Chase and Simon (1973)**, who compared a chess master with a beginner who had fewer than 100 hours of play.", [
   "Each player looked at an arrangement of pieces on a chessboard for 5 seconds. Then the player tried to reproduce the positions of the pieces.",
   "There were two conditions. In the first, the pieces were arranged in **actual game positions**. In the second, the pieces were arranged **randomly**.",
  ]),
  ("Experts did much better than non-experts in the first condition, the one with actual game positions.", [
   "The master had stored these actual positions in long-term memory, or LTM.",
   "The positions were accessed in **chunks**. A chunk here is a group of pieces that forms a familiar pattern from real games.",
   "The beginner has few stored patterns and must remember each piece on its own.",
  ]),
  ("These chunks were **not available in the random condition**, so the master's advantage mostly vanished with random boards. Random placements match nothing in memory, so the master has to remember piece by piece, just like the beginner.", [
   "The master's short-term memory is no bigger than the beginner's. The advantage comes from stored, meaningful knowledge of real game patterns and not from a better memory in general.",
   "Five seconds is too short to memorize pieces one by one. Strong recall in that time depends on recognizing whole patterns at a glance.",
  ]),
 ],
 20: [
  ("A second reason experts are better is that their knowledge is **organized so it can be accessed when needed** to work on a problem. Having the knowledge is not enough. It has to come to mind at the right moment.", []),
  ("**Chi and colleagues (1982)** presented **24 physics problems** to two groups. The experts were physics professors. The novices were students with one semester of physics.", [
   "Both groups were asked to sort the problems into groups based on their similarities.",
   "The way people group problems reveals which features they treat as important.",
  ]),
  ("The two groups sorted the problems in very different ways.", [
   "**Novices sorted based on surface features**, meaning what the objects looked like. Problems with blocks on slopes went together, and so did problems with springs.",
   "**Experts sorted based on structural features**, meaning the underlying principles involved. Problems that needed the same principle, such as conservation of energy, went together even when they looked different.",
  ]),
  ("The way knowledge is organized shapes what a person notices first. Experts arrange their knowledge around principles, so when an expert reads a new problem, the principle that solves it comes to mind.", [
   "A novice notices the objects on the surface, and the objects may have nothing to do with how the problem is solved.",
   "Because experts file problems under principles, the principle is what a new problem retrieves.",
  ]),
 ],
 21: [
  ("Examples from the sorting study by **Chi and colleagues (1982)** make the difference between a novice and an expert concrete. Three of the physics problems are drawn out, and the same problem ends up in different groups depending on who sorts it.", []),
  ("The **novice grouped problems 23 and 24 together** because they both involve similar objects, namely inclined planes.", [
   "Problem 23 has a block on a slope. Its diagram carries the labels 2 lb, a friction value of 0.2 and a starting speed of 4 feet per second.",
   "Problem 24 also has a block on a slope. Its diagram is labeled with a length along the slope and the friction symbol.",
   "The two problems look alike on the surface, and the novice's grouping is based entirely on that appearance. To a novice, problems that look alike seem to belong together.",
  ]),
  ("The **expert grouped problems 21 and 24 together** because they both involve similar physics principles, namely **conservation of energy**.", [
   "Problem 21 has a spring and a block on a flat surface, with no slope at all. The spring is labeled K, with a value of 200 newtons per meter, and two distances are marked, 0.6 meters and 0.15 meters. It looks nothing like problem 24.",
   "Both problems are solved with conservation of energy, which follows how energy changes form while the total stays the same. To an expert, problems that work the same way belong together, however different they look.",
  ]),
  ("Problem 24 lands in a different group depending on who sorts it. The novice links it to another problem by appearance, while the expert looks past the objects to the principle that solves it.", [
   "That deeper representation lets the expert pick the right method directly, without being misled by surface likeness.",
  ]),
 ],
 22: [
  ("**Experts spend more time analyzing a problem** before they try to solve it. That gives them a slower start, but the strategy usually pays off.", [
   "Novices often rush into calculations based on surface features. Experts first find the principle and choose the right method, so they avoid false starts.",
   "Understanding the problem well up front prevents wasted effort later, so experts end up faster and more accurate overall.",
  ]),
  ("Experts are **no better than novices** when given problems outside their field. Expertise belongs to a particular domain. A chess master has no special edge in physics, and a physicist has none in chess.", [
   "The advantage comes from knowledge of the field and not from a general problem-solving ability.",
  ]),
  ("**Being an expert is not always an advantage**. Experts are less likely to be open to new ways of looking at problems.", [
   "Being an expert may be a disadvantage when confronting a problem that requires **flexible thinking**.",
   "These are problems whose solution may involve rejecting the usual procedures in favor of other procedures that are less frequently used.",
   "Well-practiced methods can work like a mental set, where the usual method comes to mind first and crowds out the others. The same deep knowledge that makes experts fast can make them rigid when a problem calls for an unusual approach.",
  ]),
 ],
 23: [
  ("**Creativity** has several sides. It involves innovative thinking, novel ideas and new connections between existing ideas.", [
   "It also involves **divergent thinking**. Divergent thinking is open-ended and produces a large number of potential solutions.",
   "Divergent thinking generates many possible answers to one problem instead of narrowing down to a single answer. Having many options raises the odds that one of them will be good.",
  ]),
  ("Creative problem solving is a **process**. Most creative problem solving includes far more than just getting an idea, because it involves a lengthy period of trial and error in which ideas are tested and revised.", [
   "A good idea is the beginning of the process and not the end of it.",
  ]),
  ("The process unfolds in four stages.", [
   "**Problem generation** includes problem finding and fact finding.",
   "**Problem formulation** includes problem definition and idea finding.",
   "**Problem solving** includes evaluation and planning.",
   "**Solution implementation** is the last stage, and it means taking action.",
  ]),
  ("The stages do different jobs. The early stages find and define the problem and produce ideas. The later stages test those ideas and put the best one into action.", [
   "Trial and error runs through all of the stages, so creative work cycles through generating, testing and revising.",
  ]),
 ],
 24: [
  ("Generating ideas is **only one part of the creative process**. Ideas still have to be judged, developed and carried out before they become a solution, so having an idea and producing a solution are two different achievements.", [
   "Even so, **without ideas, the process stops**. Every later stage depends on having options to work with, so idea generation is still essential.",
  ]),
  ("**Too much knowledge can sometimes hinder creative problem solving**. Problems often require flexible thinking and rejecting accepted procedures. A person who knows the usual approach very well may struggle to set it aside.", [
   "This is the same trap that can make experts less open to new approaches when a problem calls for an unusual one.",
  ]),
  ("Creative problem solving balances knowledge against flexibility. Knowledge provides the raw material for new ideas, but it also provides accepted procedures that can block new approaches.", [
   "Flexibility is what lets a person drop the familiar method when a better one is called for.",
  ]),
  ("Producing ideas and judging them call for different kinds of thinking. Producing ideas relies on divergent thinking, which opens up many possibilities.", [
   "Judging those ideas narrows the possibilities down to one that can actually be carried out.",
  ]),
 ],
}
