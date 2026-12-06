"""Version 24 teaching notes for Collection 12, Problem Solving and Reasoning, Part II (source id 11).

One entry per teaching page (2 to 24). Each entry is a list of (main point, [sub-points]).
A condensed rewrite of Version 23, written from the page images and the existing checked notes only.
"""

V24 = {
 2: [
  ("**Problem solving** can be understood in two main ways. The Gestalt view treats **problem solving as reorganization and insight**, so the answer comes when the solver restructures how the problem is represented, sometimes in a sudden flash. The focus is on how the representation changes.", []),
  ("The second view, from **Newell and Simon (1956)**, treats **problem solving as search**. This is a search that occurs between the posing of the problem and its solution, as the solver moves step by step from the initial state toward the goal.", [
   "The two views fit together, because the representation decides which paths seem possible and the search decides which path is actually followed.",
  ]),
  ("There is **more to problem solving than specifying the problem state**, because **how a problem is stated can affect its difficulty**. In the **mutilated checkerboard**, the solver decides whether dominoes can cover a board with two opposite corners removed, and wordings that highlight the two kinds of squares make the same problem much easier.", [
   "An analogy can do the same job, because the answer to another problem can lead the solver to represent the board in the helpful way.",
  ]),
 ],
 3: [
  ("**Analogies** can help us solve problems, because using the solution to a similar problem guides the solution to a new problem. The **Russian marriage problem** is a problem whose structure is easy to see.", []),
  ("A small Russian village had **32 bachelors and 32 unmarried women**, and through tireless efforts the village matchmaker arranged 32 highly satisfactory marriages. Then one drunken night, two bachelors held a test of strength, stuffed each other with pierogies and died.", [
   "The problem asks whether the matchmaker, through some quick arrangements, can come up with 31 heterosexual marriages among the 62 survivors.",
  ]),
  ("The answer is **no**, because after the two deaths there are **30 men and 32 women**. Every marriage pairs one man with one woman, so no more than **30 marriages** are possible and two women are left without partners.", [
   "The story makes the two groups and the rule of one from each group obvious, so a simple count settles it. The mutilated checkerboard has exactly this structure, only hidden.",
   "The number 62 is what makes 31 sound possible, but because each pair needs one person from each group, the smaller group sets the limit.",
  ]),
 ],
 4: [
  ("The **mutilated checkerboard** is the problem to be solved by analogy. Two corner squares have been taken off the board, and we have to decide whether dominoes can still cover every square that is left.", [
   "A **domino** covers two neighboring squares, and two neighboring squares are always **one dark and one light**.",
  ]),
  ("The two missing corners are opposite corners of the **same color**, so the 62 squares left are **32 of one color and 30 of the other**. Covering them would take 31 dominoes, which would need 31 squares of each color.", []),
  ("So the board cannot be fully covered, just as the village cannot form 31 marriages. The colors play the part of the two groups of people, each domino plays the part of a marriage, and the missing corners play the part of the missing bachelors.", [
   "No clever arrangement can fix the imbalance, so counting the colors settles the answer before any domino is placed.",
  ]),
 ],
 5: [
  ("**Analogical problem solving** means using the solution to a similar problem to guide the solution to a new problem. Here the **Russian marriage problem** is the source problem and the **mutilated checkerboard problem** is the target problem.", [
   "The **target problem** is the problem the person is trying to solve.",
   "The **source problem** is another problem that shares some similarities with the target problem.",
  ]),
  ("**Analogical transfer** is the transfer from one problem to another, and it always runs from the source problem to the target problem. Learning about the Russian marriage problem **enhances the ability to solve** the mutilated checkerboard problem.", [
   "Transfer works by matching parts, so the men and women match the two colors, the marriages match the dominoes, and the two missing bachelors match the two missing corners.",
  ]),
 ],
 6: [
  ("**Duncker's radiation problem** is a classic test of analogical problem solving. Suppose you are a doctor whose patient has a malignant tumor in his stomach. It is impossible to operate, but unless the tumor is destroyed the patient will die.", [
   "A kind of ray can destroy the tumor if the rays reach it all at once at a sufficiently high intensity. Unfortunately, at that intensity the healthy tissue the rays pass through will also be destroyed.",
   "At lower intensities the rays are harmless to healthy tissue, but they will not affect the tumor either. The problem asks what procedure could destroy the tumor and at the same time avoid destroying the healthy tissue.",
  ]),
  ("The answer is to send **several low-intensity rays from different directions** so that they converge on the tumor. Each ray is weak enough to pass through healthy tissue safely, and where the rays meet, their combined strength destroys the tumor.", []),
  ("**Only 10% of participants** arrive at the correct solution without help, so the problem is a good test of whether an analogy helps.", []),
 ],
 7: [
  ("The **fortress problem** is a story that serves as a source for the radiation problem. A small country was ruled by a dictator from a strong fortress in the middle of the country, surrounded by farms and villages, and many roads led to it.", [
   "A rebel general knew an attack by his entire army would capture the fortress, so he gathered the army at the head of one road for a full-scale direct attack.",
   "He then learned the dictator had planted mines on each road. Small bodies of men could pass safely, because the dictator needed to move his own troops and workers.",
   "Any large force would detonate the mines, blowing up the road and destroying many neighboring villages, so capturing the fortress seemed impossible.",
  ]),
  ("The general solves it by **dividing the army into small groups** that travel along different roads and arrive at the fortress at the same time. Each group crosses the mines safely, and together they form the whole army at the fortress, which is the same solution the radiation problem needs.", [
   "The mines play the role of the healthy tissue, because only a weak force can cross either one safely.",
  ]),
 ],
 8: [
  ("The **fortress problem** and the **radiation problem** share a single structure, with many paths leading from all around to one central target. Small groups of soldiers come in along several roads to the fortress, and several rays come in from different directions to the tumor.", [
   "The **fortress** matches the **tumor**, and the **small groups of soldiers** match the **low-intensity rays**.",
   "The mines that a large force would set off match the healthy tissue that a strong ray would destroy.",
  ]),
  ("In both solutions, whatever travels along a single path is weak, while the combination at the center is strong. The surface details are completely different, armies and roads in one and rays and organs in the other, so what they share is the structure of the solution and not the setting.", []),
 ],
 9: [
  ("After reading the fortress story, **30% of participants** arrived at the correct solution to the radiation problem. That is three times the 10% who solve it alone, yet most participants still never used the analogy.", []),
  ("**Gick and Holyoak** described three steps in analogical problem solving.", [
   "The first step is **noticing an analogous relationship** between source and target. This step is crucial, and it is the most difficult one.",
   "The second step is **mapping the correspondence between source and target**, so elements of the source are mapped to elements of the target, such as soldiers onto rays and roads onto paths through tissue.",
   "The third step is **applying the mapping** to generate a parallel solution in the target, which turns the mapped idea into a concrete plan for the rays.",
  ]),
  ("**70% of participants** were not able to see the correspondences on their own. When participants were told to think about the story they had read, the success rate rose to **75%**.", [
   "The hint gave no answer and said only that the story was relevant, so the hard part is noticing the analogy, not using it once it is pointed out.",
  ]),
 ],
 10: [
  ("There are **factors that facilitate the noticing and mapping steps**, which means factors that make them easier. One reason noticing is difficult is that people often focus on **surface features**, the particular objects and details in a problem.", [
   "The **fortress and the tumor** share almost no surface features, since one involves armies and roads and the other involves rays and medicine. Memory retrieval tends to follow surface similarity, so the fortress story rarely comes to mind even though its structure matches.",
  ]),
  ("That leads to a testable idea, which is whether **making the surface features similar** can make it easier to notice analogous relationships. A source that looks more like the target might come to mind more readily, and the **lightbulb problem** was designed to test this.", []),
 ],
 11: [
  ("The **lightbulb problem** has surface features much closer to those of the radiation problem. In a physics lab at a major university, a very expensive lightbulb that emitted precisely controlled quantities of light was being used in experiments.", [
   "One morning Ruth, the research assistant, found that the bulb no longer worked because the filament inside had broken into two parts. The surrounding glass bulb was completely sealed, so there was no way to open it.",
   "Ruth knew the bulb could be repaired if a brief, high-intensity laser beam could fuse the two parts of the filament into one.",
  ]),
  ("However, a high-intensity laser beam would also break the fragile glass around the filament. At lower intensities the laser would not break the glass, but neither would it fuse the filament.", [
   "The problem asks what procedure could fuse the filament with the laser and at the same time avoid breaking the glass.",
   "The filament matches the tumor, the glass matches the healthy tissue, and the laser matches the radiation, so the answer is **several low-intensity lasers from different directions** that converge on the filament.",
  ]),
 ],
 12: [
  ("In this test, **Duncker's radiation problem was used as the source** and the lightbulb problem was the target.", [
   "**81% of participants** who knew about the radiation problem solved the lightbulb problem.",
   "**Only 10% of participants** in the control group, who had no source, were able to solve it.",
  ]),
  ("**Surface similarity helped** participants solve the problem, because rays and lasers, tumors and filaments, and tissue and glass are all alike. The radiation problem worked far better as a source than the fortress story, which helped only 30% of participants, so when source and target look alike people are much more likely to connect them.", []),
 ],
 13: [
  ("The **lightbulb problem** tells us that **high surface similarities aid analogical problem solving**. **Surface features** are the specific elements of a given problem, such as lasers, glass and filaments, and they help a source come to mind.", []),
  ("That leaves **structural features**, which are the underlying principle that governs the solution.", [
   "In the **radiation** problem, the structural feature is that a strong ray destroys tissue.",
   "In the **lightbulb** problem, the structural feature is that a strong laser breaks the lightbulb.",
   "In both, a strong beam would harm what surrounds the target, which is why the beam must be split.",
  ]),
  ("A source with matching surface features but a different structure would come to mind easily and then mislead, while a source with matching structure but different surface features would help but rarely be noticed. Good transfer needs both.", []),
  ("To separate the two, researchers **made two versions of the lightbulb problem**, keeping the surface features the same and varying the structural features. Both versions have the same lab, bulb and lasers, so any difference in transfer must come from structure.", []),
 ],
 14: [
  ("**Source problem 1** is the **fragile glass version**, where the source and the target have **similar structural features**. The problem is that a high-intensity laser beam would break the fragile glass surrounding the filament, while at lower intensities the laser would not break the glass but neither would it fuse the filament.", []),
  ("In **Ruth's solution**, Ruth placed several lasers in a circle around the lightbulb and administered low-intensity beams from several directions at once. The beams converged on the filament, where their combined effect fused it, and because each spot on the glass received only a low-intensity beam, the glass was left intact.", []),
  ("**69% of participants** who read this solution were able to solve the radiation problem. The fragile glass plays the same role as the healthy tissue, because in both problems the weak beams are there to protect what surrounds the target.", []),
 ],
 15: [
  ("**Source problem 2** is the **insufficient intensity version**, where the source and the target have **different structural features**. The problem is that the laser generated only low-intensity beams that were not strong enough to fuse the filament, so a much more intense beam was needed.", [
   "The glass is in no danger here, so the only obstacle is that each laser is too weak.",
  ]),
  ("**Ruth's solution** stays exactly the same. She placed several lasers in a circle around the lightbulb and administered low-intensity beams from several directions at once, and the beams converged on the filament, where their combined effect fused it.", []),
  ("**Only 33% of participants** who read this solution were able to solve the radiation problem, about half the success seen after the fragile glass version. The surface features and steps were identical, and only the reason for using several beams differed.", [
   "The demand that matters in the radiation problem is protecting the surrounding tissue, and only the fragile glass version shares it. So matching the underlying structure, and not just the steps, is what made the analogy useful.",
  ]),
 ],
 16: [
  ("**Making structural features more obvious aids analogical problem solving**. **Structural features** are the underlying principle or principles that govern the solution to a problem.", []),
  ("**Analogical encoding** is the process by which two problems are compared and the similarities between them are determined. It is an effective way to get participants to pay attention to the structural features that aid problem solving.", [
   "Having people **compare source stories** may be an effective way to force them to focus on structural features.",
   "When two convergence stories with different details are compared, such as one about soldiers and one about lasers, the details that belong to only one story fade and the shared principle stands out.",
   "Once the principle is free of any single setting, it can be recognized in a problem with entirely different surface features, such as a tumor treated with rays.",
  ]),
 ],
 17: [
  ("The **analogical paradox** is that it can be difficult to apply analogies in the laboratory, but people routinely use analogies in real-world settings. Scientists use about **3 to 15 analogies in a 1-hour lab meeting**.", [
   "In real settings people come up with their own analogies from knowledge they understand well, while in an experiment they are handed an unfamiliar story.",
   "Scientists in lab meetings draw on deep knowledge of related experiments, so their analogies tend to share both surface and structural features with the problem at hand.",
  ]),
  ("**In vivo problem-solving research** observes people to determine how they solve problems in the real world. In vivo means in the living, which here refers to real life as opposed to the lab.", [
   "Its **advantage** is the naturalistic setting, which reveals how people actually solve problems at work.",
   "Its **disadvantages** are that it is time-consuming and that researchers cannot isolate and control variables.",
  ]),
 ],
 18: [
  ("An **expert** is defined as “a person who, by devoting a large amount of time to learning about a field and practicing and applying that learning, has become acknowledged as being extremely knowledgeable or skilled in that field.” A **chess expert**, for example, is someone who has spent **10,000 to 20,000 hours** studying and playing chess.", [
   "The definition has two parts, a large investment of time and recognition by others, so expertise is built over a long time and is not acquired quickly.",
  ]),
  ("Experts solve problems in their field **faster and with a higher success rate** than beginners. The question is **why experts are better**, whether they simply know more or whether their knowledge is arranged in a more useful way. Both possibilities concern long-term memory, namely how much it holds and how it is organized.", []),
 ],
 19: [
  ("One reason experts are better is that **experts possess more knowledge about their fields**. **Chase and Simon (1973)** compared how well a chess master and a beginner with fewer than 100 hours of play could reproduce the positions of pieces on a chessboard after looking at an arrangement for 5 seconds.", [
   "In one condition the pieces were arranged in **actual game positions**, and in the other they were arranged **randomly**.",
  ]),
  ("Experts did much better than non-experts in the first condition, with actual game positions. The master had stored these positions in long-term memory, or LTM, and accessed them in **chunks**, groups of pieces that form familiar patterns from real games.", []),
  ("These chunks were **not available in the random condition**, so the master had to remember piece by piece, just like the beginner. The advantage comes from stored knowledge of real game patterns and not from a better memory in general.", [
   "Five seconds is too short to memorize pieces one by one, so strong recall in that time depends on recognizing whole patterns at a glance.",
  ]),
 ],
 20: [
  ("A second reason experts are better is that their knowledge is **organized so it can be accessed when needed** to work on a problem.", []),
  ("**Chi and colleagues (1982)** presented **24 physics problems** to experts, who were physics professors, and novices, who were students with one semester of physics. Both groups were asked to sort the problems into groups based on their similarities, and the way people group problems reveals which features they treat as important.", [
   "**Novices sorted based on surface features**, meaning what the objects looked like, such as blocks on slopes.",
   "**Experts sorted based on structural features**, meaning the underlying principles involved, such as conservation of energy, even when the problems looked different.",
  ]),
  ("Because experts arrange their knowledge around principles, the principle that solves a new problem is what comes to mind. A novice notices the objects on the surface, which may have nothing to do with how the problem is solved.", []),
 ],
 21: [
  ("Examples from **Chi and colleagues (1982)** show the same problem landing in different groups depending on who sorts it.", []),
  ("The **novice grouped problems 23 and 24 together** because they both involve similar objects, namely inclined planes. Each one shows a block on a slope, so the grouping rests entirely on appearance.", []),
  ("The **expert grouped problems 21 and 24 together** because they both involve similar physics principles, namely **conservation of energy**. Problem 21 has a spring and a block on a flat surface with no slope at all, so it looks nothing like problem 24, but both are solved by following how energy changes form while the total stays the same.", []),
 ],
 22: [
  ("**Experts spend more time analyzing a problem** before they try to solve it, which gives them a slower start, but the strategy usually pays off. Novices often rush into calculations, while experts first find the principle and choose the right method.", []),
  ("Experts are **no better than novices** when given problems outside their field, because the advantage comes from knowledge of the field and not from a general problem-solving ability.", []),
  ("**Being an expert is not always an advantage**, because experts are less likely to be open to new ways of looking at problems. Being an expert may be a disadvantage when confronting a problem that requires **flexible thinking**.", [
   "These are problems whose solution may involve rejecting the usual procedures in favor of other procedures that are less frequently used.",
   "Well-practiced methods can work like a mental set, where the usual method comes to mind first and crowds out the others, so the same knowledge that makes experts fast can make them rigid.",
  ]),
 ],
 23: [
  ("**Creativity** involves innovative thinking, novel ideas and new connections between existing ideas. It also involves **divergent thinking**, which is open-ended and produces a large number of potential solutions instead of narrowing down to one answer.", []),
  ("Creative problem solving is a **process**, because it includes far more than just getting an idea. It involves a lengthy period of trial and error in which ideas are tested and revised, and it unfolds in four stages.", [
   "**Problem generation** includes problem finding and fact finding.",
   "**Problem formulation** includes problem definition and idea finding.",
   "**Problem solving** includes evaluation and planning.",
   "**Solution implementation** is the last stage, and it means taking action.",
  ]),
 ],
 24: [
  ("Generating ideas is **only one part of the creative process**, because ideas still have to be judged, developed and carried out. Even so, **without ideas, the process stops**, since every later stage depends on having options to work with.", []),
  ("**Too much knowledge can sometimes hinder creative problem solving**. Problems often require flexible thinking and rejecting accepted procedures, and a person who knows the usual approach very well may struggle to set it aside.", [
   "Knowledge provides the raw material for new ideas, but it also provides accepted procedures that can block new approaches.",
  ]),
  ("Producing ideas relies on divergent thinking, which opens up many possibilities, while judging those ideas narrows them down to one that can actually be carried out.", []),
 ],
}
