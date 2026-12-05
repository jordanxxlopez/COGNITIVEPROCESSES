"""Extra practice questions and Q&A for Collection 03 · Perception · Part 2 (source id 2)."""
from extras_common import Extras
X = Extras(2)
q, relate = X.q, X.relate

q(2, 'definition',
  'Gestalt psychologists claimed that the laws of perceptual organization are intrinsic. What does intrinsic mean here?',
  'The laws are built in, which means they are not learned.',
  'The laws are learned slowly during early development.',
  'The laws apply only to scenes with familiar objects.',
  'The laws are updated each time new evidence arrives.',
  'Gestalt psychologists claimed that the laws of perceptual organization are intrinsic, which means built in and not learned. The law of Prägnanz is also called simplicity or good figure.',
  college=('A theorist says that grouping by good continuation, Prägnanz and similarity is built in and not learned. Which word did Gestalt psychologists use for this claim?',
           'Intrinsic', 'Semantic', 'Posterior', 'Separable'),
  simple=('What is another name for the law of Prägnanz?',
          'Simplicity or good figure', 'Good continuation', 'Similarity', 'Unconscious inference'))

q(4, 'application',
  'A designer finds that viewers notice slightly tilted lines less easily than upright or level lines. What feature of the environment goes with this difference?',
  'Vertical and horizontal edges are common in natural and built environments.',
  'Tilted edges are the most common edges in natural and built environments.',
  'Light usually comes from above in natural and built environments.',
  'Kitchens and classrooms usually contain a fixed set of expected objects.',
  'The oblique effect is that people perceive verticals and horizontals more easily than other orientations. Vertical and horizontal edges are common in natural and built environments, and sensitivity follows what is common.',
  college=('People perceive verticals and horizontals more easily than other orientations. What is this finding called?',
           'The oblique effect', 'The Müller-Lyer illusion', 'Prägnanz', 'The likelihood principle'),
  simple=('Which orientations do people perceive most easily?',
          'Vertical and horizontal', 'Slanted to the left', 'Slanted to the right', 'All orientations equally'))

q(6, 'application',
  'A photograph of a sand pattern shows shapes that look raised out of the sand. The photograph is turned, and the same shapes now look carved into the sand. What explains the change?',
  'Turning the photograph changes which reading fits light from above.',
  'Turning the photograph changes the real shape of the sand surface.',
  'Turning the photograph removes the bright and dark regions from it.',
  'Turning the photograph makes oblique edges easier to see than verticals.',
  'The bright and dark regions of the sand pattern can be seen as raised or carved. Turning the photograph changes which reading fits light from above, while the sand itself has not changed. The sand pattern is an example of the light-from-above assumption.',
  college=('A sand pattern looks raised in one orientation and carved in when the photograph is turned. What stayed the same across the two views?',
           'The surface of the sand itself', 'The depth that is seen', 'The reading that fits light from above', 'The orientation of the photograph'),
  simple=('The sand pattern is an example of which idea?',
          'The light-from-above assumption', 'The oblique effect', 'Garner interference', 'The law of similarity'))

q(7, 'application',
  'In a photograph of a deer, the deer is seen as the foreground. The photograph is then shown in a different orientation. What can happen to the same pattern of shading?',
  'It can be organized differently into foreground and background.',
  'It can no longer give any information about which contours are raised.',
  'It must still be organized with the deer as the foreground.',
  'It becomes a semantic regularity instead of a physical one.',
  'Shadows give information about which contours appear raised, which helps the deer be seen as the foreground. When the orientation changes, the same pattern can be organized differently into foreground and background.',
  college=('Shadows in a photograph of a deer give information about which contours appear raised. What does this information help the viewer do?',
           'See the deer as the foreground', 'See the deer as the background', 'Judge the length of the central lines', 'Recall what such a scene ordinarily contains'),
  simple=('In the deer photograph, what helps you see the deer as the foreground?',
          'The shadows', 'The colors', 'The movement', 'The scene schema'))

q(8, 'definition',
  'Which statement defines semantic regularities?',
  'Characteristics associated with the functions carried out in different types of scenes.',
  'Regularly occurring physical properties of the environment such as common vertical edges.',
  'Built-in principles of grouping such as good continuation and similarity.',
  'Initial beliefs about the probability of an outcome before evidence arrives.',
  'Semantic regularities are characteristics associated with the functions carried out in different types of scenes. A scene schema is knowledge of what a given scene ordinarily contains, and its expectations come from past experience with the setting.',
  college=('A student thinks of a cognitive neuroscience classroom and expects certain objects and activities. Where do these expectations come from?',
           'Past experience with that kind of setting', 'Built-in laws of organization', 'The shading in the current image', 'Single neurons tuned to verticals'),
  simple=('What is a scene schema?',
          'Knowledge of what a scene ordinarily contains', 'Knowledge of where light ordinarily comes from', 'A region that responds strongly to scenes', 'A rule for updating a probability estimate'))

q(9, 'design',
  'In Palmer (1975), what happened on each trial?',
  'A scene was shown for two seconds, and then an object was shown to identify.',
  'An object was shown for two seconds, and then a scene was shown to identify.',
  'A scene and an object were shown together, and the scene had to be named.',
  'A scene was shown for four days, and then brain activity was measured.',
  'In Palmer (1975), a scene was shown for two seconds, and then an object was shown to identify. Only the fit between scene and object differed, so the difference in accuracy reflects whether the scene was appropriate. Accuracy was highest after an appropriate context and worst after an inappropriate context.',
  college=('In Palmer (1975), every object was identified after a scene, and only the fit between scene and object differed. What does the difference in accuracy reflect?',
           'Whether the scene was appropriate for the object', 'Whether the object was shown for long enough', 'Whether the participants had four days of training', 'Whether the object had integral or separable dimensions'),
  simple=('In Palmer (1975), when was identification accuracy worst?',
          'After an inappropriate context', 'After an appropriate context', 'After four days of training', 'After the lines were made equal'))

q(11, 'definition',
  'In Bayesian inference, what is the likelihood?',
  'The extent to which the evidence is consistent with each possible outcome.',
  'The initial belief about the probability of an outcome before the evidence.',
  'The updated estimate reached after the prior and evidence are combined.',
  'The probability of seeing the evidence under any hypothesis at all.',
  'The likelihood is the extent to which the evidence is consistent with each possible outcome. The prior probability is our initial belief about the probability of an outcome, and the updated estimate is the posterior probability.',
  college=('An estimate is formed by combining an initial belief with the support from the evidence. What is this updated estimate called?',
           'The posterior probability', 'The prior probability', 'The likelihood', 'The unconscious inference'),
  simple=('What is the prior probability?',
          'Our initial belief about an outcome', 'Our updated belief about an outcome', 'How well the evidence fits an outcome', 'How often the evidence is seen at all'))

q(12, 'definition',
  'In P(H|E) = P(E|H)P(H) / P(E), what does P(E) stand for?',
  'The probability of seeing image E under any hypothesis.',
  'The probability of seeing image E if hypothesis H is correct.',
  'The prior probability of percept H before the image arrives.',
  'The probability that percept H is correct given image E.',
  'H is a perceptual hypothesis and E is the image received. P(H) is the prior probability of percept H, P(E|H) is the probability of seeing image E if H is correct, and P(E) is the probability of seeing E under any hypothesis.',
  college=('In Bayesian hypothesis testing for perception, H and E each stand for something. What are they?',
           'H is a perceptual hypothesis and E is the image received.', 'H is the image received and E is a perceptual hypothesis.', 'H is the prior probability and E is the posterior probability.', 'H is a physical regularity and E is a semantic regularity.'),
  simple=('In Bayes’ rule for perception, which term is the prior probability of percept H?',
          'P(H)', 'P(E)', 'P(E|H)', 'P(H|E)'))

q(12, 'researcher',
  'What process do Kording and Wolpert (2006) describe?',
  'People start with a prior and use additional evidence to update it.',
  'People start with the evidence and ignore any belief held before it.',
  'People group parts of an image by built-in laws that are not learned.',
  'People classify one dimension while a second dimension varies.',
  'People start with a prior and use additional evidence to update it, as described by Kording and Wolpert (2006). The brain is proposed to pick the most probable percept given the image.',
  college=('Kording and Wolpert (2006) describe people starting with a prior and updating it with additional evidence. Under this account, which percept does the brain pick?',
           'The most probable percept given the image received', 'The simplest percept whatever the image shows', 'The percept with the lowest prior probability', 'The percept that was picked on the last trial'),
  simple=('In Kording and Wolpert (2006), what do people use to update a prior?',
          'Additional evidence', 'Built-in grouping laws', 'Recognition training', 'Irrelevant dimensions'))

q(10, 'definition',
  'In the inferential approach, what do the image and experience each contribute?',
  'The image limits what fits, and experience ranks the alternatives that fit.',
  'Experience limits what fits, and the image ranks the alternatives that fit.',
  'The image alone selects the percept, and experience is not used.',
  'Experience alone selects the percept, and the image is not used.',
  'The inferential approach combines Helmholtz’s proposal that we resolve ambiguities by the likelihood principle with the idea that regularities in the environment provide the information for resolving them. Given an image and knowledge of the regularities of the physical world, perception selects the most probable interpretation. The image limits what fits, and experience ranks the alternatives that fit.',
  college=('The inferential approach combines two ideas. One is that regularities in the environment provide the information for resolving ambiguities. What is the other idea?',
           'Helmholtz’s proposal that we resolve ambiguities by the likelihood principle', 'The Gestalt claim that the laws of organization are built in and not learned', 'The view of Fodor (1983) that vision should not vary much across people', 'The finding that irrelevant variation slows responses for integral dimensions'),
  simple=('Given an image and knowledge of the regularities of the physical world, which interpretation does perception select?',
          'The most probable interpretation', 'The simplest interpretation', 'The least familiar interpretation', 'The first interpretation that fits'))

q(13, 'application',
  'In the example of Mary’s cough, a cold is the most likely cause. What weakens each of the other two possible causes?',
  'Lung disease has a lower prior, and heartburn has a lower likelihood.',
  'Heartburn has a lower prior, and lung disease has a lower likelihood.',
  'Lung disease has a higher prior, and heartburn has a lower likelihood.',
  'Lung disease has a lower prior, and heartburn has a higher likelihood.',
  'Lung disease has a lower prior, and heartburn has a lower likelihood of causing a cough. A prior belief combined with the likelihood of the evidence gives a conclusion, and the cold is supported by both.',
  college=('A prior belief is combined with one other quantity to give a conclusion about Mary’s cough. What is the other quantity?',
           'The likelihood of the evidence', 'The orientation of the evidence', 'The posterior of the evidence', 'The semantic regularity of the scene'),
  simple=('Compared with a cold, what does lung disease have?',
          'A lower prior', 'A higher prior', 'An equal prior', 'A higher posterior'))

q(15, 'definition',
  'In the Müller-Lyer illusion, which central line appears longer?',
  'The line with outward fins appears longer.',
  'The line with inward fins appears longer.',
  'The line with no fins at all appears longer.',
  'The line that is physically longer appears longer.',
  'In the Müller-Lyer illusion, two central lines of equal length appear unequal because of the fins at their ends. The line with outward fins appears longer than the line with inward fins.',
  college=('Two central lines of equal length appear unequal because of the fins at their ends. What is this display called?',
           'The Müller-Lyer illusion', 'The oblique effect', 'Garner interference', 'The light-from-above assumption'),
  simple=('In the Müller-Lyer illusion, how do the real lengths of the two central lines compare?',
          'They are equal in length.', 'One is one fifth longer.', 'One is twice as long.', 'One is half as long.'))

q(16, 'researcher',
  'In Segall and colleagues (1966), how much longer did line a have to be before it was perceived as equal to line b?',
  'About one fifth longer, or about 20 percent.',
  'About one half longer, or about 50 percent.',
  'About one tenth longer, or about 10 percent.',
  'About two fifths longer, or about 40 percent.',
  'In Segall and colleagues (1966), line a had to be about one fifth longer than line b before the two were perceived as equal, which is an adjustment of about 20 percent. San foragers in the Kalahari were unaffected by the illusion.',
  college=('Segall and colleagues (1966) reported a population that was unaffected by the Müller-Lyer illusion. Which population was it?',
           'San foragers in the Kalahari', 'People living in carpentered environments', 'People in WEIRD countries', 'People trained for four days on novel objects'),
  simple=('In Segall and colleagues (1966), how did the Müller-Lyer illusion affect San foragers in the Kalahari?',
          'They were unaffected by the illusion.', 'They were affected most by it.', 'They saw line a as far shorter.', 'They needed a 20 percent change.'))

q(16, 'design',
  'In Segall and colleagues (1966), the lines were the same for every group. What does this allow the difference in the size of the illusion to be linked to?',
  'The population that was tested in each group.',
  'The length of the central lines.',
  'The direction of the fins on each line.',
  'The time each display stayed in view.',
  'In Segall and colleagues (1966), the lines were the same for every group, so the difference in the size of the illusion goes with the population. Experience and environment are linked to differences in perceived length.',
  college=('The strength of the Müller-Lyer illusion differed across populations in Segall and colleagues (1966). Which feature of the study shows that the display did not cause the difference?',
           'The lines shown were the same for every group tested.', 'The lines were longer for some groups than others.', 'The fins were removed for the San foragers.', 'The groups were trained for four days first.'),
  simple=('In Segall and colleagues (1966), what was linked to differences in perceived length?',
          'Experience and environment', 'Brightness and saturation', 'Shape and color of the fins', 'Faces and places in scenes'))

q(17, 'researcher',
  'Which view is associated with Fodor (1983)?',
  'Low-level processes such as vision should not vary much across people.',
  'Low-level processes such as vision vary substantially across populations.',
  'Low-level processes such as vision depend on carpentered corners.',
  'Low-level processes such as vision are found only in WEIRD samples.',
  'The view that low-level processes such as vision should not vary much across people is associated with Fodor (1983). Henrich and colleagues (2010) suggest that even visual perception can vary substantially across populations. Henrich (2008) connects the Müller-Lyer illusion with carpentered corners, which are the right-angled corners of built environments.',
  college=('One view holds that low-level processes such as vision should not vary much across people. Who is this view associated with?',
           'Fodor (1983)', 'Henrich (2008)', 'Palmer (1975)', 'Segall and colleagues (1966)'),
  simple=('What are carpentered corners in Henrich (2008)?',
          'The right-angled corners of built environments', 'The outward fins on a Müller-Lyer line', 'The vertical stripes in a rearing space', 'The curved edges found in natural environments'))

q(18, 'definition',
  'The MYOPICS critique is related to which other critique about who is tested?',
  'WEIRD, the critique of generalizing from heavily studied populations.',
  'Carpentered corners, the account of the illusion in Henrich (2008).',
  'The view of Fodor (1983) that vision should not vary much across people.',
  'The Müller-Lyer result of Segall and colleagues (1966).',
  'MYOPICS stands for Materialist, Young, Obsessed with self, Pleasure-seeking, Isolated, Consumerist and Sedentary. It is a critique related to WEIRD, which means Western, Educated, Industrialized, Rich and Democratic. Much psychological research is done in these countries, and Henrich, Heine and Norenzayan (2010) challenge generalizing from these heavily studied populations.',
  college=('WEIRD and MYOPICS are related critiques, and each has a word for the letter I. What does the letter I stand for in MYOPICS?',
           'Isolated', 'Industrialized', 'Individualist', 'Inactive'),
  simple=('What do Henrich, Heine and Norenzayan (2010) challenge?',
          'Generalizing from heavily studied populations', 'Testing people outside Western countries', 'Using visual illusions in any research', 'Comparing results across different populations'))

q(20, 'design',
  'What kinds of evidence show that some neurons respond best to things that occur regularly in the environment?',
  'Single-neuron recordings in monkey visual cortex and brain scanning in humans.',
  'Single-neuron recordings in human visual cortex and brain scanning in monkeys.',
  'Identification accuracy after appropriate and inappropriate scenes.',
  'Classification speed when an irrelevant dimension varies across trials.',
  'Some neurons respond best to things that occur regularly in the environment, such as horizontals and verticals. The evidence comes from single-neuron recordings in monkey visual cortex and from brain scanning in humans. Natural selection favors characteristics that enhance survival and reproduction, and learning can also shape how neurons respond, so the tuning could come from either source.',
  college=('Some neurons respond best to horizontals and verticals. Which two sources could have produced this tuning?',
           'Natural selection and learning', 'Garner interference and attention', 'Scene schemas and context', 'Sticky mittens and manual exploration'),
  simple=('What does natural selection favor?',
          'Characteristics that enhance survival and reproduction', 'Characteristics that are learned in four days of training', 'Characteristics that occur rarely in the environment', 'Characteristics that make illusions stronger in everyone'))

q(21, 'researcher',
  'In Blakemore and Cooper (1970), how did the kittens reared with vertical stripes behave toward moving sticks?',
  'They batted at a vertical stick and ignored horizontal sticks.',
  'They batted at horizontal sticks and ignored a vertical stick.',
  'They batted at sticks of every orientation equally often.',
  'They ignored every stick whatever its orientation was.',
  'Blakemore and Cooper (1970) reared kittens in a space containing vertical black and white stripes. The kittens batted at a moving vertical stick and ignored horizontal sticks, and their visual cortex contained neurons that responded mainly to vertical orientations. The restricted environment changed both behavior and neural tuning. This is experience-dependent plasticity, the mechanism through which the structure of the brain is changed by experience.',
  college=('Blakemore and Cooper (1970) found that a restricted environment changed two things in kittens. What were they?',
           'Behavior and neural tuning', 'Scene schemas and prior beliefs', 'FFA and PPA activation', 'Brightness and saturation'),
  simple=('What is experience-dependent plasticity?',
          'The brain’s structure is changed by experience.', 'The brain’s structure is fully fixed before any experience.', 'The brain groups features by built-in laws.', 'The brain ignores what is common around it.'))

q(23, 'application',
  'A participant views photographs of kitchens, streets and fields. What response is expected in the ventral visual system?',
  'The PPA responds strongly to these scenes.',
  'The FFA responds most strongly to these scenes.',
  'The PPA and the FFA both stop responding.',
  'Only neurons tuned to oblique lines respond.',
  'The parahippocampal place area (PPA) responds strongly to places and scenes. Its preference differs from the FFA’s stronger response to faces.',
  college=('What does the parahippocampal place area (PPA) respond strongly to?',
           'Places and scenes', 'Faces only', 'Shading and shadows', 'Brightness and saturation'),
  simple=('The PPA responds strongly to places and scenes. What does the FFA respond more strongly to?',
          'Faces', 'Places', 'Scenes', 'Shadows'))

q(28, 'application',
  'Why can a horse walking across a field be easier to make out than the same horse standing still in the distance?',
  'A moving object gives dynamic information.',
  'A moving object is always closer to the observer.',
  'A still object has no contours to group.',
  'A still object activates the FFA instead.',
  'Movement helps us perceive things more accurately than still images do, so a horse standing still in the distance can be harder to make out than the same horse walking across a field. A moving object gives dynamic information, and a moving observer who walks around the horse gets more viewpoints.',
  college=('An observer walks around a horse to see it from different angles. What does the moving observer get?',
           'More viewpoints', 'A higher prior', 'A scene schema', 'Separable dimensions'),
  simple=('Compared with still images, how does movement affect perception?',
          'It helps us perceive things more accurately.', 'It makes things harder to make out.', 'It makes no difference to accuracy.', 'It removes the need for different viewpoints.'))

q(26, 'researcher',
  'In Gauthier and colleagues (1999), FFA activation for Greebles rose to the level reported for faces after four days of training. What question about face selectivity does this result raise?',
  'Whether a lifetime of experience with faces makes the FFA respond strongly to faces.',
  'Whether a built-in law of organization makes the FFA respond to nothing except faces.',
  'Whether a lifetime of experience with places makes the FFA respond strongly to faces.',
  'Whether a lack of experience with faces makes the FFA respond strongly to faces.',
  'In Gauthier and colleagues (1999), FFA activation for Greebles rose after four days of training to the level reported for faces. This raises the question of whether a lifetime of experience with faces is what makes the FFA respond so strongly to faces. That is an experience-based explanation for face selectivity, and the study is an example of experience-dependent plasticity.',
  college=('Gauthier and colleagues (1999) offer an experience-based explanation for face selectivity. The study is an example of which mechanism?',
           'Experience-dependent plasticity', 'The light-from-above assumption', 'Garner interference', 'Natural selection over generations'),
  simple=('In Gauthier and colleagues (1999), how long was the Greeble training?',
          'Four days', 'Two seconds', 'Two days', 'Two months'))

q(27, 'researcher',
  'In Gauthier and colleagues (1999), learning about Greebles changed two things. What were they?',
  'How well people told the objects apart and how the brain responded to them.',
  'How well people told faces apart and how the brain responded to places.',
  'How long the objects were shown and how bright the objects appeared.',
  'How the objects were shaped and how many objects were in the set.',
  'Gauthier and colleagues (1999) compared responses to Greebles before and after recognition training, which is a comparison of novices and experts. Learning changed how well people told the objects apart and how the brain responded to them. Greater expertise went with stronger activity in face-associated ventral regions.',
  college=('Gauthier and colleagues (1999) compared Greeble responses before and after recognition training. Which two groups does this comparison stand for?',
           'Novices and experts', 'Infants and adults', 'Monkeys and humans', 'WEIRD and San samples'),
  simple=('In Gauthier and colleagues (1999), what went with greater expertise?',
          'Stronger activity in face-associated ventral regions', 'Weaker activity in face-associated ventral regions', 'Stronger activity only in place-associated regions', 'No change in activity in any of the ventral regions at all'))

q(29, 'application',
  'A person reaches to pick up a cup from a table. Which information about the cup is used as the hand approaches?',
  'Location and shape information', 'Brightness and saturation information', 'Prior and posterior information', 'Semantic and scene information',
  'Picking up a cup has three steps, which are perceiving the cup, reaching for it and grasping it. Location and shape information are used as the hand approaches. Acting on the environment involves a constant stream of updated perceptions, because perception guides the next part of an action and the action then produces new input.',
  college=('While a person reaches for a cup, perception guides the next part of the action. What does the action then do?',
           'It produces new input.', 'It stops perception until the grasp ends.', 'It replaces perception with a stored plan.', 'It fixes the percept that was made before moving.'),
  simple=('What does acting on the environment involve?',
          'A constant stream of updated perceptions', 'A single perception made before moving', 'A perception made only after the action', 'A set of built-in laws that are not learned'))

q(31, 'design',
  'In a Garner interference task, what happens to the second, irrelevant dimension?',
  'It stays fixed or varies from trial to trial.',
  'It is the dimension that participants classify.',
  'It is removed from the stimuli on every trial.',
  'It is trained for four days before the task.',
  'In Garner interference, participants classify stimuli on one dimension while a second, irrelevant dimension stays fixed or varies from trial to trial. For integral dimensions, such as brightness and saturation, the irrelevant variation slows responses. For separable dimensions, such as shape and color, there is little or no cost.',
  college=('Participants sort objects by shape while color varies from trial to trial, and their responses show little or no slowing. What kind of dimensions are shape and color?',
           'Separable dimensions', 'Integral dimensions', 'Semantic dimensions', 'Intrinsic dimensions'),
  simple=('Which pair is an example of integral dimensions?',
          'Brightness and saturation', 'Shape and color', 'Vertical and horizontal edges', 'Location and shape'))

q(32, 'application',
  'Two people look at the same ambiguous image and report different percepts. What explains this?',
  'They bring different knowledge and experience to the input.',
  'They apply the same built-in laws to the same input.',
  'The stimulus alone sets the percept for each person.',
  'They classify integral dimensions at different speeds.',
  'Two people can experience different percepts from the same stimulus because they bring different knowledge and experience to ambiguous input. Perception is not set by the stimulus alone. Perception depends on knowledge about the characteristics of the environment, and experience-dependent plasticity can tune the brain to things that are likely to appear.',
  college=('Experience-dependent plasticity can tune the brain. What does it tune the brain to?',
           'Things that are likely to appear', 'Things that have never appeared', 'Things that are built in at birth', 'Things that only experts can name'),
  simple=('Can two people experience different percepts from the same stimulus?',
          'Yes, because they bring different knowledge.', 'Yes, because the stimulus changes for each.', 'No, because the stimulus alone sets the percept.', 'No, because knowledge has no role in perception.'))


relate([2, 14], 'How does the classical Gestalt position differ from modern accounts of where the laws of organization come from?',
       'Gestalt psychologists claimed the laws of perceptual organization are intrinsic, which means built in and not learned. The classical position emphasizes built-in principles that can override experience. Modern accounts propose that the laws of organization could also be shaped by experience.',
       ['The **Gestalt laws of perceptual organization** include good continuation, Prägnanz and similarity, and they were claimed to be **intrinsic**.',
        '- Intrinsic means built in and not learned.',
        'The classical **Gestalt** position emphasizes built-in principles that can override experience.',
        'Modern accounts propose that the laws of organization could also be shaped by **experience**.'], 7.5)

relate([4, 20], 'How does the oblique effect connect with the way some neurons respond?',
       'The oblique effect is that people perceive verticals and horizontals more easily than other orientations. Vertical and horizontal edges are common in natural and built environments. Some neurons respond best to things that occur regularly in the environment, and horizontals and verticals are examples.',
       ['The **oblique effect** is that people perceive verticals and horizontals more easily than other orientations.',
        'Vertical and horizontal edges are common in natural and built environments, and sensitivity follows what is common.',
        'Some neurons respond best to **horizontals and verticals**, which occur regularly in the environment.',
        '- The evidence comes from **single-neuron recordings** in monkey visual cortex and from brain scanning in humans.'], 8)

relate([5, 6, 7], 'How do the sand pattern and the deer photograph both show the light-from-above assumption at work?',
       'The light-from-above assumption is that light comes from above, as it usually does. In the sand pattern, turning the photograph changes whether the shapes look raised or carved in. In the deer photograph, the shadows show which contours appear raised, which helps the deer be seen as the foreground.',
       ['Under the **light-from-above assumption**, a pattern of shading can look raised or indented depending on the assumed direction of light.',
        'The bright and dark regions of the **sand pattern** can be seen as shapes raised out of the sand or carved into it.',
        '- Turning the photograph changes which reading fits light from above, while the sand itself has not changed.',
        'In the **deer photograph**, shadows give information about which contours appear raised, and the deer is seen as the foreground.',
        '- When the orientation changes, the same pattern can be organized differently into foreground and background.'], 7.5)

relate([8, 9], 'How does a scene schema explain the result of Palmer (1975)?',
       'A scene schema is knowledge of what a given scene ordinarily contains. In Palmer (1975), participants identified objects most accurately after an appropriate scene and worst after an inappropriate scene. The expectations from a scene narrow what an ambiguous object could be, and scene information contributed to recognizing the object.',
       ['A **scene schema** is knowledge of what a given scene ordinarily contains, and its expectations come from past experience with the setting.',
        'In **Palmer (1975)**, a scene was shown for two seconds, and then an object was shown to identify.',
        '- A kitchen is appropriate for a loaf of bread and inappropriate for a mailbox.',
        '- Accuracy was highest after an appropriate context and worst after an inappropriate context.',
        'Only the fit between scene and object differed, so the difference in accuracy reflects whether the scene was appropriate.'], 9)

relate([11, 17], 'In Bayesian terms, where do priors come from, and how does this apply to the Müller-Lyer illusion?',
       'The prior probability is our initial belief about the probability of an outcome. In Bayesian terms, our priors are set by experience with a particular kind of environment. Henrich (2008) connects the Müller-Lyer illusion with carpentered corners, which are the right-angled corners of built environments.',
       ['The **prior probability** is the initial belief, and the **posterior probability** is the updated estimate that combines the prior with the support from the evidence.',
        '**Henrich (2008)** connects the Müller-Lyer illusion with **carpentered corners**, which are the right-angled corners of built environments.',
        '- This gives an experience-based reason for the illusion.',
        'In Bayesian terms, priors are set by experience with a particular kind of environment.'], 8)

relate([16, 18], 'How does the result of Segall and colleagues (1966) support the WEIRD critique?',
       'In Segall and colleagues (1966), the strength of the Müller-Lyer illusion differed across populations, and San foragers in the Kalahari were unaffected. WEIRD means Western, Educated, Industrialized, Rich and Democratic, and much psychological research is done in these countries. Henrich, Heine and Norenzayan (2010) challenge generalizing from these heavily studied populations, because who is tested affects what is found.',
       ['In **Segall and colleagues (1966)**, line a had to be about one fifth longer than line b before the two were perceived as equal.',
        '- **San foragers in the Kalahari** were unaffected by the illusion.',
        '- The lines were the same for every group, so the difference in the size of the illusion goes with the population.',
        '**Henrich, Heine and Norenzayan (2010)** challenge generalizing from **WEIRD** populations.',
        'Sampling matters even for processes assumed to be basic.'], 9)

relate([3, 20, 21], 'Some neurons respond best to regular features such as verticals. How could phylogeny and ontogeny each produce this tuning, and what do Blakemore and Cooper (1970) show?',
       'Phylogeny is evolutionary history, and natural selection favors characteristics that enhance survival and reproduction. Ontogeny is the development of one individual, and learning can also shape how neurons respond. Blakemore and Cooper (1970) show a role for experience, because kittens reared with vertical stripes had neurons that responded mainly to vertical orientations.',
       ['**Phylogeny** is evolutionary history, and **natural selection** favors characteristics that enhance survival and reproduction.',
        '**Ontogeny** is the development of one individual, and learning can shape how neurons respond.',
        'In **Blakemore and Cooper (1970)**, kittens were reared in a space containing vertical black and white stripes.',
        '- Their visual cortex contained neurons that responded mainly to vertical orientations, so the tuning reflects the environment they were reared in.',
        'Tuning to regularities could come from evolution, from experience or from both, and the two contributions have to be told apart.'], 8.5)

relate([22, 25, 26], 'The FFA responds to faces. What do Gauthier and colleagues (1999) suggest about why?',
       'The fusiform face area is a region in the ventral visual system where faces produce stronger activity than comparison categories. In Gauthier and colleagues (1999), after four days of Greeble recognition training, the FFA responded as much to Greebles as to faces. Expertise is a possible reason for the FFA’s response. This raises the question of whether a lifetime of experience with faces is what makes the FFA respond so strongly to faces.',
       ['The **fusiform face area (FFA)** responds to faces, and faces produce stronger activity there than comparison categories.',
        '**Gauthier and colleagues (1999)** asked whether **experience-dependent plasticity** plays a role in FFA activation.',
        '- Greebles are a set of novel objects, and participants completed four days of recognition training.',
        '- After training, the FFA responded as much to Greebles as to faces.',
        'The Greebles were the same before and after, so the stronger FFA response comes from the training. This makes **expertise** a possible reason for the FFA’s response.'], 9)

relate([21, 27], 'In Blakemore and Cooper (1970) and Gauthier and colleagues (1999), what two kinds of change followed experience?',
       'In both studies, experience changed behavior and the response of the brain. In Blakemore and Cooper (1970), the kittens batted at a vertical stick and ignored horizontal sticks, and their neurons responded mainly to vertical orientations. In Gauthier and colleagues (1999), learning changed how well people told Greebles apart and how the brain responded to them.',
       ['In **Blakemore and Cooper (1970)**, a restricted environment changed both **behavior** and **neural tuning**.',
        '- The kittens batted at a moving vertical stick and ignored horizontal sticks.',
        '- Their visual cortex contained neurons that responded mainly to vertical orientations.',
        'In **Gauthier and colleagues (1999)**, responses to Greebles were compared before and after recognition training, which is a comparison of novices and experts.',
        '- Greater **expertise** went with stronger activity in face-associated ventral regions, and learning also changed how well people told the objects apart.'], 8.5)

relate([28, 29, 30], 'What do the walking horse, the cup and sticky mittens together show about perception and action?',
       'Movement helps us perceive things more accurately than still images do, as with a horse walking across a field. Picking up a cup uses a constant stream of updated perceptions as the hand approaches. Sticky mittens let infants act on objects before they can grasp well, which connects action with visual development.',
       ['A moving object gives **dynamic information**, and a moving observer gets more viewpoints.',
        'Picking up a cup has three steps, which are perceiving the cup, reaching for it and grasping it.',
        '- Perception guides the next part of the action, and the action then produces new input.',
        '**Sticky mittens** let infants contact and act on objects before they can grasp well.',
        '- Some aspects of visual development may be sped up by improving infants’ ability to explore objects with their hands.'], 7)

relate([9, 16, 25], 'In Palmer (1975), Segall and colleagues (1966) and Gauthier and colleagues (1999), what was kept the same, and what does that allow each study to conclude?',
       'Each study kept one thing the same so that a single factor explains the result. In Palmer (1975), each object was identified after a scene and only the fit between scene and object differed, so accuracy reflects whether the scene was appropriate. In Segall and colleagues (1966), the lines were the same for every group, so the size of the illusion goes with the population. In Gauthier and colleagues (1999), the Greebles were the same before and after, so the stronger FFA response comes from the training.',
       ['In **Palmer (1975)**, only the **fit between scene and object** differed, so the difference in identification accuracy reflects whether the scene was appropriate.',
        'In **Segall and colleagues (1966)**, the lines were the same for every group, so the difference in the size of the illusion goes with the **population**.',
        'In **Gauthier and colleagues (1999)**, the Greebles were the same before and after, so the stronger FFA response comes from the **training**.'], 7.5)

relate([10, 32], 'How does the inferential approach explain why two people can perceive the same stimulus differently?',
       'In the inferential approach, perception selects the most probable interpretation from the image and knowledge of the regularities of the physical world. The image limits what fits, and experience ranks the alternatives that fit. Two people bring different knowledge and experience to ambiguous input, so they can experience different percepts from the same stimulus.',
       ['The **inferential approach** combines Helmholtz’s **likelihood principle** with the idea that regularities in the environment provide the information for resolving ambiguities.',
        'The image limits what fits, and experience ranks the alternatives that fit.',
        'Two people bring different knowledge and experience to ambiguous input, so the same stimulus can give them different percepts.',
        '- **Experience-dependent plasticity** can tune the brain to things that are likely to appear.'], 8)
