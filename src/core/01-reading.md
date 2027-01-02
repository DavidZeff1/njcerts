=== main-idea | Main idea, purpose, and details
tests: 5713:I
sum: The main idea is the one sentence the rest of the passage exists to support.

Read the question first, then the passage once with that question in mind. Every answer comes from the passage. If an option is true in real life but isn't in the text, it's wrong.

### Finding the main idea

Ask what the author would say if you gave them only one sentence. Then test your choice: does *each* paragraph or sentence help to support it?

```fig Each detail is a post that holds up the sign. If a sentence can't help hold it up, you have the wrong main idea.
view(0,10,0,4.8)
for x in (1.7,5,8.3): rect(x-.12,1.5,.24,1.7,"muted",rx=0)
rect(.3,3,9.4,1.5,"c5",rx=10); lines(5,3.75,["Main idea","Wild bees are pollinators that people overlook"],"on",b=True,s=15)
for x,a,b in ((1.7,"4,000 native","species"),(5,"fly in cool,","wet weather"),(8.3,"more wild species,","more fruit")): box(x-1.5,.3,3,1.2,"","acc"); lines(x,.9,[a,b])
```

Topic and main idea are different. The **topic** is a word or two: *wild bees*. The **main idea** is a full sentence that says something *about* the topic: *wild bees do more of the pollinating than people realize*. If an answer could be the title of fifty different articles, it's only a topic.

To find it, note in the margin what each part of the passage *does*: "common view", "but", "example", "example", "so what". Examples exist to support something. The thing they support is the main idea.

Wrong options fail in predictable ways:

- **Too narrow:** true, but only one detail.
- **Too broad:** covers much more than the passage does.
- **Not stated:** sounds reasonable, but the passage doesn't say it.
- **Twisted:** uses the passage's words to say something different.

The main idea is often in the first or last sentence. Also look right after words like *but*, *however*, and *yet*. Writers often give the common view first and their own point second.

```fig Too narrow, too broad, or just right: the shaded part is what each option covers
view(0,12,0,4.4,500)
for X,t,c,w,h in ((2,"too narrow","bad",.9,.35),(6,"main idea","c5",1.9,2.3),(10,"too broad","bad",3.5,3.2)):
    (rect(X-w/2,2.45-h/2,w,h,c,solid=False) if w>3 else None); page(X-.85,1.45,1.7,2,"ink",5); (rect(X-w/2,2.45-h/2,w,h,c,solid=False) if w<3 else None); label(X,.45,t,c,b=True,s=15)
```

Why does it so often follow *but*? A writer needs a reason to write. "Everyone knows honeybees are important" isn't news. The author mentions it so they can add something to it or correct it, and *but* marks the place where their own point starts. An option that matches the sentence before the *but* gives the view the author is arguing with.

### Purpose

The **main idea** is *what* the author says. The **primary purpose** is *why*: to inform, persuade, describe, compare, or question. Check the verb in each option first. If the passage is neutral, "argue" and "criticize" are out.

| The passage mostly | Purpose verbs that fit |
|---|---|
| gives facts, with no side taken | inform, explain, describe |
| wants you to believe or do something | argue, persuade, urge |
| judges a book, plan, or idea | evaluate, critique, praise |
| sets two things side by side | compare, contrast |
| tells of an event or experience | recount, narrate |

Every word in the option has to be right. "To argue that honeybees are harmful" has a believable verb but a false object, because the passage never says they're harmful.

### Supporting details

For "According to the passage", find the exact line. The right option usually says it in different words. An option that copies the passage's words is often a trap.

```fig The main idea is what is on the page. The purpose is why someone wrote it.
view(0,12,0,4.4,500)
person(1.6,1.3,2,"acc"); page(5.2,1.1,1.8,2.4,"ink",6); person(10.4,1.3,2,"c2"); arrow(2.6,2.3,4.9,2.3,"c3",3.5); arrow(7.3,2.3,9.5,2.3,"c3",3.5); label(1.6,.6,"author",b=True); label(10.4,.6,"you",b=True); label(6.1,.6,"what? main idea","acc",b=True,s=15); label(6.1,4,"why? to inform, persuade, describe…","c3",b=True,s=15)
```

!!! ex "Try it"
    > Honeybees get most of the attention, but wild bees do much of the work. Many of the 4,000 native species in North America visit flowers in cooler, wetter weather, when honeybees stay in the hive. In one study of orchards, fruit set rose with the number of wild bee species present, whether or not honeybees were nearby.

    The main idea is that wild bees are important pollinators that people overlook. "Honeybees stay in the hive in wet weather" is too narrow. "Bees are essential to life on Earth" is too broad.

Walk through the choice the way you would on the test.

1. Ask what each sentence does. Sentence 1 gives the common view and then turns with *but*. Sentence 2 gives a reason wild bees matter. Sentence 3 gives evidence.
2. Say the point in your own words *before* looking at the options: "Wild bees matter more than people think."
3. Compare. "Honeybees stay in the hive in wet weather" is true, but sentence 3 isn't about weather at all, so it can't be the sign that the whole passage holds up.

Having your own version first protects you. Wrong options are written to sound good, and they work best on a reader who hasn't decided yet.

!!! trap "Extreme words"
    *All, never, only, prove, best* are rarely supported. *Some, may, often, suggest* usually are easier to defend.

Why are strong words risky? *Some bees visit orchards* needs one example to be true. *All bees visit orchards* is destroyed by a single exception. The stronger the claim, the more proof it needs, and short passages rarely offer that much. Strong words aren't always wrong, though. If the passage itself says "never", an option that says "never" is fine.

---quiz
Q: > For decades, city planners widened roads to relieve traffic. The relief rarely lasted. New lanes made driving more attractive, people who had taken the train began to drive, and within a few years the roads were full again. Planners now call this effect "induced demand," and some cities have begun to spend road money on transit.

Which sentence best states the main idea?
* Trains are a better way to travel than cars.
* Some cities now spend road money on transit.
*= Widening roads often fails to reduce traffic for long because it encourages more driving.
* City planners have made many mistakes.
E: The passage explains why the relief doesn't last. The second option is one detail, the first isn't stated, and the last is too broad.
Q: > For decades, city planners widened roads to relieve traffic. The relief rarely lasted. New lanes made driving more attractive, people who had taken the train began to drive, and within a few years the roads were full again. Planners now call this effect "induced demand," and some cities have begun to spend road money on transit.

According to the passage, what is "induced demand"?
* The public's demand for more trains
* A plan to spend more on roads
*= Added road space leading to additional driving
* A tax on people who drive
E: "This effect" refers to the sentences just before it: new lanes made driving more attractive and filled up.
Q: > The first typewriters jammed when neighboring keys were struck quickly. One popular story says that the QWERTY layout was designed to slow typists down. The evidence for this is thin. Early drafts of the layout suggest that it was shaped at least partly by telegraph operators, who needed to transcribe Morse code quickly.

What is the author's primary purpose?
* To teach readers to type faster
*= To question a common explanation for a familiar design
* To argue that QWERTY should be replaced
* To describe how telegraphs worked
E: The author gives the popular story, says that the evidence is thin, and offers another account. Nothing suggests replacing the layout.
Q: > The first typewriters jammed when neighboring keys were struck quickly. One popular story says that the QWERTY layout was designed to slow typists down. The evidence for this is thin. Early drafts of the layout suggest that it was shaped at least partly by telegraph operators, who needed to transcribe Morse code quickly.

Which detail does the author use to cast doubt on the popular story?
* Typewriters often jammed.
*= Early drafts suggest that telegraph operators influenced the layout.
* Typists today are faster than in the past.
* Neighboring keys were struck quickly.
E: That is the evidence for a different origin. The jamming is part of the popular story.
Q: > A coral reef covers less than one percent of the ocean floor, yet about a quarter of all marine species spend part of their lives there. Reefs also break up storm waves before they reach the shore. A healthy reef can reduce a wave's energy by more than ninety percent, which protects homes and roads that would be costly to defend with walls.

Which title fits the passage best?
* How Coral Reefs Form
* The World's Ocean Floor
*= Small Area, Large Value: What Reefs Provide
* Why Sea Walls Fail
E: The passage gives two benefits, wildlife and storm protection, that are large compared with the area. It says nothing about how reefs form.
Q: > A coral reef covers less than one percent of the ocean floor, yet about a quarter of all marine species spend part of their lives there. Reefs also break up storm waves before they reach the shore. A healthy reef can reduce a wave's energy by more than ninety percent, which protects homes and roads that would be costly to defend with walls.

Which statement is supported by the passage?
* All marine species depend on reefs.
* Sea walls are more effective than reefs.
*= Losing a reef could make a coast more exposed to storms.
* Reefs cover about a quarter of the ocean floor.
E: If reefs absorb wave energy, losing them removes that protection. The last option mixes up two of the numbers.
Q: > Maria's grandmother kept no written recipes. "Enough flour," she would say, or "until it smells right." Maria once followed her around the kitchen with a scale and a notebook. The bread she baked from those notes was good. It was not her grandmother's.

What is the main point of the passage?
* Written recipes are always better than memory.
* Maria was a poor baker.
*= Some of her grandmother's skill couldn't be captured in measurements.
* Bread should be made with a scale.
E: The last sentence makes the point. The measurements were careful, and something was still missing.
Q: > Most people picture deserts as hot. In fact, a desert is defined by how little rain or snow it gets, not by its temperature. By that definition the largest desert on Earth is Antarctica, where some valleys have had almost no rain for many thousands of years.

Why does the author mention Antarctica?
* To compare the animals of two deserts
* To show that deserts are getting larger
*= To give an example that shows why the common picture of deserts is wrong
* To argue that Antarctica should be protected
E: A frozen place that counts as a desert is the clearest support for the point about rain and temperature.
Q: > The town clock has been wrong since 1987. Residents correct for it without thinking: seven minutes fast, so subtract seven. When the council offered to repair it last spring, the vote was nine to two against.

What is the main point of the passage?
* The council wastes money.
* Clocks are hard to repair.
*= Residents have become attached to the clock as it is.
* The clock is seven minutes fast.
E: They voted to leave it alone. The seven minutes is only a detail.
Q: > The town clock has been wrong since 1987. Residents correct for it without thinking: seven minutes fast, so subtract seven. When the council offered to repair it last spring, the vote was nine to two against.

According to the passage, how do residents deal with the clock's error?
* They ignore the clock.
* They ask the council for the time.
*= They subtract seven minutes automatically.
* They reset their own watches to match it.
E: "Residents correct for it without thinking" says so directly.

=== inference | Inference
tests: 5713:I
sum: An inference is a small, safe step beyond what the text says, not a guess about what could be true.

"It can reasonably be inferred", "the passage suggests", and "the author implies" all ask for something that isn't stated but **must be true, or almost certainly is,** if the passage is.

```fig Take the smallest step the text allows. A guess needs facts that the passage never gave you.
view(0,10,0,4.4)
rect(0,0,3,1.5,"acc",rx=4); lines(1.5,.75,["The text:","evening visits rose"],"on",b=True)
rect(3.5,0,2.7,1.9,"c5",rx=4); lines(4.85,.95,["Safe inference:","some people","prefer evenings"],"on",b=True)
rect(8,0,2,3.1,"c2",rx=4); lines(9,1.55,["Guess:","the museum","earns more"],"on",b=True)
curve([(1.5,1.7),(3,2.7),(4.7,2.05)],"c5",3,head=True); label(3,3,"small step",c="c5",b=True)
curve([(5,2.1),(6.6,3.9),(8.8,3.25)],"c2",3,True,True); label(6.3,4.15,"leap over missing facts",c="c2",b=True)
```

Everyday life is full of these. If a friend walks in with a dripping umbrella, you infer that it's raining. You didn't see the rain, but the facts leave hardly any other explanation. "My friend hates rain" is a guess, because nothing about the umbrella shows it.

| Kind of statement | Example, if the text says "Only two of the nine bakeries stayed open" |
|---|---|
| Stated | Two bakeries stayed open. |
| Inference | Seven bakeries closed. |
| Guess | People stopped buying bread. |

### Test an inference

Ask: *Could the passage be true and this option be false?* If yes, reject it.

!!! ex "Safe and unsafe steps"
    > The museum added evening hours in March. By June, attendance on those evenings was higher than on any weekday afternoon.

    Safe: some people prefer to visit, or can only visit, in the evening. Unsafe: the museum makes more money now (evenings may be free), or people work longer hours than before (nothing says so).

```fig Does the passage leave any room for the option to be false?
view(0,12,0,4.8,500)
box(3.6,3.7,4.8,.9,"Passage true, option false:","c3"); lines(6,3.1,["can you imagine it?"],"c3",b=True,s=14); arrow(4.4,2.9,3,2.1,"bad",3); arrow(7.6,2.9,9,2.1,"c5",3); label(3.1,2.7,"yes","bad",b=True,s=15); label(8.9,2.7,"no","c5",b=True,s=15)
box(.8,.9,4.3,1.1,"reject it","bad","“The museum earns more”"); box(6.9,.9,4.3,1.1,"keep it","c5","“Some prefer the evening”")
```

Notice how small the safe step is. "Some people prefer evenings" needs only what the passage says, that more came in the evening. "The museum makes more money" needs an extra fact, that evening visitors pay. When you find yourself adding "well, probably…", you have left the passage.

### Look for

- **Contrast words** (*although, unlike, until*). "Unlike earlier maps, hers showed the river's true length" implies that earlier maps got it wrong.
- **Time words.** "She no longer writes by hand" implies that she once did.
- **What must be assumed** for a sentence to make sense.

!!! ex "Reading what a word takes for granted"
    > Even the smallest of the new ferries carries twice as many cars as the boat it replaced.

    - *Even the smallest* tells you that there are several new ferries and that the others carry more.
    - *Twice as many* tells you that the old boat also carried cars.
    - *Replaced* tells you that the old boat isn't doing that job now.

    Each of these must be true if the sentence is. But "the new ferries are faster" has no support, even though newer boats often are.

### Applying an idea

Some questions ask which new situation fits the author's idea. Say the idea in general terms first, then look for the option with the same **structure**, not the same topic.

```fig One little word tells you about the other side
view(0,12,0,4.6,500)
for y,a,w,b,c in ((3.1,"","Unlike","earlier maps, hers was right.","earlier maps were wrong"),(1,"She","no longer","writes by hand.","she once did")):
    x=.5; (label(x,y,a,a="start",s=16) if a else None); x+=.9 if a else 0; k=len(w)*.24+.4; chip(x+k/2,y,w,"c2",16,k); label(x+k+.2,y,b,a="start",s=16); arrow(x+k/2,y-.4,x+k/2+.9,y-.9,"c2",2.5); label(x+k/2+1.1,y-.95,c,"c2",a="start",b=True,s=15)
```

!!! ex "From one topic to another"
    > Roads that are widened to relieve traffic often fill up again within a few years, because the easier drive attracts new drivers.

    In general terms: *making something easier brings in more use, which cancels the gain.* A matching case is a faster checkout line that draws so many shoppers that the wait is as long as before. Not a match: a bridge that is closed for repairs and causes traffic elsewhere. That one is also about traffic, but nothing was made easier.

!!! trap "The strongest option"
    The most interesting or dramatic option usually goes too far. Choose the dullest one that you can point to evidence for.

This feels wrong at first, because in conversation the most interesting idea wins. Here you're being tested on caution. A dull option such as "at least some visitors came in the evening" may seem too obvious to be the answer. Being obvious from the passage is exactly what makes it right.

---quiz
Q: > Unlike his earlier novels, which sold out within weeks, Okafor's last book sat on the shelves for a year before critics began to call it his finest.

What can be inferred?
* Okafor's earlier novels were badly reviewed.
*= The last book wasn't an immediate commercial success.
* Critics disliked all of his earlier work.
* Okafor stopped writing because of poor sales.
E: "Sat on the shelves" contrasts with "sold out within weeks". Nothing is said about earlier reviews or why it was his last.
Q: > The town's last typesetter retired in 1994. The newspaper marked the day with a photograph of his empty stool.

What does the passage suggest about the newspaper?
*= It regarded his work with some respect.
* It had asked him to retire.
* It closed in 1994.
* It couldn't find a computer.
E: Printing a photograph to mark the day is a sign of respect. The others add facts that the passage doesn't give.
Q: > Early in the study, participants who slept six hours said they felt fine. Their reaction times, measured each morning, told a different story. By the second week their scores matched those of people who had been awake for a full day, and most still reported feeling only slightly tired.

What can reasonably be inferred?
* Everyone needs exactly eight hours of sleep.
*= People may not be good judges of how much a lack of sleep affects them.
* The participants lied to the researchers.
* Six hours of sleep is harmless for two weeks.
E: The measurements got worse while people still felt only slightly tired. "Lied" goes too far, since they may have believed it.
Q: > Early in the study, participants who slept six hours said they felt fine. Their reaction times, measured each morning, told a different story. By the second week their scores matched those of people who had been awake for a full day, and most still reported feeling only slightly tired.

Which situation is most similar to the one described?
* A driver who gets lost and asks for directions
* A runner who trains every day and gets faster
*= A student who feels sure of the material but does poorly on each quiz
* A patient who feels ill and is told that nothing is wrong
E: The structure is confidence that doesn't match measured performance. The last option is the reverse: feeling bad while measuring well.
Q: > Although the bridge was designed to carry trains, no train has ever crossed it. The railway company went bankrupt six weeks before the opening. Cyclists have used it since 1931.

Which statement must be true?
* The bridge is unsafe for trains.
*= The bridge has had a use its designers didn't plan for.
* The railway company went bankrupt because of the cost of the bridge.
* Cyclists paid for the bridge.
E: It was designed for trains, and cyclists use it. The cause of the bankruptcy isn't given.
Q: > The orchard no longer uses the spray that it relied on for thirty years. Birds have returned, the owner says, and so have the caterpillars they eat.

What is implied about the spray?
* It was more expensive than other sprays.
* It was banned by law.
*= It probably reduced the number of caterpillars.
* It was harmful to people.
E: The caterpillars came back after the spraying stopped, so the spray had probably kept them down.
Q: > Visitors to the archive often ask to see the famous letter. Staff bring it out in a sealed case, under low light, for no more than ten minutes. A copy hangs in the hallway, where most people walk past it.

What can be inferred from the passage?
* The letter is a forgery.
*= Staff believe that light could damage the letter.
* The copy is of poor quality.
* The archive has few visitors.
E: Low light and a time limit make sense only if exposure is a concern.
Q: > "I have never met a map I trusted completely," the guide told us, folding it away and looking at the clouds.

What does the guide's behavior suggest?
* She doesn't know how to read a map.
* She is lost.
*= She relies on direct observation as well as on maps.
* She thinks that it will certainly rain.
E: She has a map but looks at the sky. "Certainly" goes further than the text does.
Q: > When the factory moved its closing time from six to five, energy use fell by less than one percent. Lighting, it turned out, had been a small part of the bill all along.

Which conclusion is best supported?
* The factory should return to its earlier closing time.
* Workers were happier with the new hours.
*= Most of the factory's energy use didn't depend on that hour of lighting.
* The factory's equipment is inefficient.
E: Cutting an hour of lighting barely changed the total. Whether the equipment is inefficient isn't addressed.
Q: > The violin maker taps each piece of spruce and listens before he cuts it. He rejects about half. He can't say exactly what he hears in the others.

Which inference is best supported?
* Half of all spruce trees are diseased.
* The violin maker chooses at random.
*= His judgment depends on experience that he finds hard to put into words.
* His violins are the best in the world.
E: He makes consistent decisions but can't explain them. "At random" ignores the listening.

=== tone-and-words | Tone, word meaning, and fact or opinion
tests: 5713:II
sum: Judge tone by the words the author chose, and judge a word's meaning by the sentence it's in.

### Attitude and tone

Mark the words that carry a feeling. *Claims* is doubtful where *shows* is confident. *Merely*, *so-called*, and *supposedly* are signs of criticism. *Fortunately* and *at last* are signs of approval.

Most passages are measured, so the right answer is usually moderate: *cautious, skeptical, admiring, concerned, neutral*. Extreme options such as *furious* or *ecstatic* are rarely right. "Qualified approval" means approval with some reservations.

```fig Most right answers sit in the middle of the dial. The ends are usually traps.
view(-5.5,5.5,-.5,4.9)
for i,c in enumerate(("c2","c4","c5","c4","c2")):
    a0,a1=180-36*i,144-36*i
    solid([(r*cos(radians(a0+(a1-a0)*k/12)),r*sin(radians(a0+(a1-a0)*k/12))) for r,ks in ((3.6,range(13)),(2.3,range(12,-1,-1))) for k in ks],c)
for a,t,an in ((162,"furious","end"),(126,"skeptical","end"),(90,"neutral","middle"),(54,"admiring","start"),(18,"ecstatic","start")): label(3.85*cos(radians(a)),3.9*sin(radians(a))+.1,t,b=True,a=an)
seg(0,0,-.9,2.5,"ink",w=5); disc(0,0,.3,"ink")
```

!!! ex "The same fact in three tones"
    - *The council approved the plan after two meetings.* Neutral.
    - *The council finally approved the long-awaited plan.* Approving.
    - *The council rushed the plan through in just two meetings.* Critical.

    The event is the same. *Finally* and *rushed* carry the attitude. When you're asked for the tone, underline words like these, and ask what a neutral writer would have written instead. The difference between the two is the tone.

Keep the author's view separate from views the author *reports*. In "Critics call the plan a disaster, yet costs fell by a third", the harsh word belongs to the critics. The author's own evidence points the other way.

### Words in context

The test chooses common words with several meanings. Cover the word, put in your own, and find the closest option. The most familiar meaning is often the trap.

!!! ex "Same word, different meaning"
    "The treaty *checked* the empire's growth." Here *checked* means stopped or limited, not examined or marked.

```fig One word, four meanings. The sentence around it picks one.
view(0,12,0,5,500)
chip(6,2.5,"checked","acc",18,2.6)
for x,y,t,u,c,h in ((2.3,4.1,"looked over","checked my work","muted",0),(9.7,4.1,"ticked","checked the box","muted",0),(2.3,.9,"left with staff","checked her coat","muted",0),(9.7,.9,"held back","checked its growth","c5",1)): box(x-1.9,y-.6,3.8,1.2,t,c,u); arrow(6+(1.4 if x>6 else -1.4),2.5+(.4 if y>2.5 else -.4),x+(-.6 if x>6 else .6),y+(-.75 if y>2.5 else .75),"c5" if h else "muted",3.5 if h else 2)
```

Here is the method on a harder word. *"She had a **liberal** supply of ink."*

1. Cover the word: *She had a ___ supply of ink.*
2. Fill it with your own: *large*, *generous*.
3. Look for the closest option. *Generous* fits. *Open-minded* and *political* are common meanings of *liberal*, but a supply can't be open-minded.

Finally, put your choice back into the sentence and read it. If it sounds odd or changes what the sentence says, try again.

### Fact or opinion

A **fact** can be shown to be true or false by looking it up or measuring. A false statement can still be a *statement of fact*. An **opinion** is a judgment, a preference, or a prediction of worth.

| Statement | Kind |
|---|---|
| The bridge opened in 1931. | fact |
| The bridge is the most beautiful in the state. | opinion |
| Most residents say that the bridge is beautiful. | fact, about what residents say |

Look for judging words: *should, best, too, beautiful, unfortunate, important*.

```fig Could you look it up or measure it? That's the whole test, even if the answer turns out to be no.
view(0,12,0,4.8,500)
box(3.7,3.6,4.6,1,"Can it be checked?","acc",s=16); arrow(4.6,3.5,3.1,2.7,"c5",3); arrow(7.4,3.5,8.9,2.7,"c2",3); label(3.2,3.3,"yes","c5",b=True,s=15); label(8.8,3.3,"no","c2",b=True,s=15)
box(.5,.4,5.2,2.2,"","c5"); label(3.1,2.15,"FACT","c5",b=True,s=16); label(3.1,1.5,"It opened in 1931.",s=14); label(3.1,.9,"Most residents like it.",s=14); box(6.3,.4,5.2,2.2,"","c2"); label(8.9,2.15,"OPINION","c2",b=True,s=16); label(8.9,1.5,"It is the most beautiful.",s=14); label(8.9,.9,"It should be repainted.",s=14)
```

The third row in the table catches many people. Whether the bridge *is* beautiful can't be checked. Whether most residents *say* so can, by asking them. So look at what the sentence really claims.

Predictions depend on their wording too. "The bridge will be closed on Monday" can be checked when Monday comes, and it's usually treated as factual information. "The new bridge will be a great improvement" depends on what someone calls great, so it's an opinion.

!!! trap "Opinions with numbers"
    "At 400 pages, the book is far too long." The page count is a fact. "Far too long" is an opinion, so the sentence as a whole gives an opinion.

One judging word turns the whole sentence into an opinion, because the sentence is true only if the judgment is. To separate the two, split it: "The book is 400 pages long" (fact) and "400 pages is far too long" (opinion). On the test, hunt for the word that would start an argument.

---quiz
Q: > The committee's report runs to 212 pages and manages to avoid a recommendation on every one of them.

What is the author's tone?
* Admiring
*= Mildly sarcastic
* Furious
* Neutral
E: "Manages to avoid" pretends to credit the report with an achievement. It isn't strong enough for "furious".
Q: > The senator's plan is a *sound* one, even if it won't be popular.

In this sentence, *sound* most nearly means
* noisy
*= sensible
* complete
* unusual
E: Your own word might be "good" or "sensible". The connection with noise is the familiar meaning and doesn't fit.
Q: Which sentence is a statement of opinion?
* The library was built in 1908.
* The library holds about 90,000 books.
*= The library deserves more funding than it receives.
* A 2019 survey found that most residents had visited the library that year.
E: "Deserves" is a judgment. The survey sentence reports a result that can be checked.
Q: > Early results are encouraging, though the sample was small and the study lasted only a month.

What is the author's attitude toward the results?
* Strong disapproval
* Complete confidence
*= Cautious optimism
* Indifference
E: "Encouraging" is positive, and "though" introduces limits.
Q: > The company had to *weather* two recessions and a fire before it made a profit.

In this sentence, *weather* most nearly means
* predict
* cause
*= survive
* damage
E: It got through hard times. Nothing here is about climate.
Q: > The so-called "miracle diet" promises a loss of ten pounds in a week. Its website lists no studies.

The words *so-called* and the second sentence together suggest that the author is
*= skeptical
* enthusiastic
* confused
* neutral
E: *So-called* puts distance between the author and the label, and the missing studies give a reason for doubt.
Q: Which sentence is a statement of fact, whether or not it's correct?
* Saturn is the most beautiful planet.
*= Saturn has more moons than Jupiter.
* Scientists should study Saturn more closely.
* Saturn's rings are its most interesting feature.
E: Counting moons would settle it. The others are judgments.
Q: > The new conductor drew a *spare*, almost bare sound from the orchestra.

In this sentence, *spare* most nearly means
* additional
* loud
*= plain and without excess
* free
E: "Almost bare" explains the word. "Additional" is the familiar meaning.

=== structure | How a passage is organized
tests: 5713:II
sum: Follow the signal words, because they show how each part relates to the one before.

```fig Six shapes a passage can take
view(0,10,0,6.6)
for i,t in enumerate(("Cause and effect","Problem and solution","Compare and contrast","Sequence","Claim and support","General to specific")): label(1.65+3.35*(i%3),.35+3.4*(1-i//3),t,b=True,s=13)
disc(.7,5,.45,"acc"); arrow(1.25,5,2,5,"ink"); disc(2.5,5,.45,"c2")
solid([(4.3,4.5),(5.3,4.5),(4.8,5.5)],"c2"); label(4.8,4.8,"!",c="on",b=True,s=16); arrow(5.35,5,5.85,5,"ink"); rect(5.95,4.65,.7,.7,"c5")
circ(7.9,5,.8,"acc",True); circ(8.9,5,.8,"c2",True)
for i in range(4): disc(.5+.78*i,1.7,.26,"c3"); label(.5+.78*i,1.7,i+1,c="on",b=True,s=13)
for x in (4.1,5,5.9): seg(5,2.2,x,1.25,"ink"); disc(x,1.2,.24,"c4")
rect(4.2,2,1.6,.55,"acc"); label(5,2.27,"claim",c="on",b=True,s=13)
for i,w in enumerate((2.4,1.5,.7)): rect(8.35-w/2,2.1-.55*i,w,.42,("acc","c3","c2")[i])
```

| Pattern | Signals |
|---|---|
| Cause and effect | because, as a result, therefore, led to |
| Problem and solution | the difficulty, one answer, to address this |
| Compare and contrast | similarly, however, on the other hand, whereas |
| Sequence | first, then, by 1950, finally |
| Claim and support | for example, in one study, indeed |
| General to specific | in particular, one such |

Signal words help, but they can mislead. *First* might begin a list of reasons and not a sequence in time. So ask what the parts *do* for each other. If you could shuffle them without harm, it's a list. If each step depends on the one before, it's a sequence or a chain of causes.

!!! ex "Naming a structure"
    > For decades, doctors told patients with back pain to stay in bed. In the 1990s, several trials compared bed rest with light activity. The active patients recovered sooner. Most guidelines now advise people to keep moving.

    Label each sentence: old belief, test, result, new advice. So: "A long-held practice is described, evidence against it is presented, and the change that followed is noted." An option that says "two treatments are compared and neither is preferred" gets the first half right and the second half wrong.

"How is the passage organized?" options describe the shape in general terms: "A common belief is presented and then questioned." Match each half of the option to the text. If half of it is wrong, all of it is wrong.

### The role of a sentence

For "What is the function of the third sentence?" look at what comes just before and after. It may:

- give evidence or an example
- raise an objection
- answer an objection
- define a term
- draw a conclusion
- move to a new topic

```fig The job of a sentence depends on its neighbors
view(0,12,0,5,500)
L=(("The town should plant more trees.","claim","acc"),("Shaded streets were 4 degrees cooler.","evidence","c5"),("Some say that trees cost too much.","objection","bad"),("But the shade cuts cooling bills.","answer","c3"))
for i,(t,u,c) in enumerate(L): y=3.9-1.15*i; rect(.4,y,7.9,.85,c,solid=False); label(.7,y+.42,t,a="start",s=14,b=True); chip(10.1,y+.42,u,c,14,2.6)
```

Ask what would be lost if the sentence were deleted. If a claim would stand there unsupported, the sentence was evidence. If the next sentence would be answering nobody, it was an objection. If a word would be unexplained, it was a definition.

Don't confuse what a sentence *says* with what it *does*. "It says that trees lower temperatures" is content. "It gives evidence for the claim in the first sentence" is function, and that's what these questions want.

### Choosing a transition

Cover the blank. Decide how the two ideas relate, and only then look at the options.

| Relationship | Words |
|---|---|
| same direction | moreover, in addition, likewise |
| opposite | however, nevertheless, by contrast |
| result | therefore, consequently, thus |
| example | for instance, specifically |
| concession | admittedly, although, granted |

```fig A transition is a road sign: it tells the reader which way the next idea goes
view(0,12,0,4.4,500)
K=(("moreover","acc"),("however","bad"),("therefore","c5"),("for instance","c3"))
for i,(t,c) in enumerate(K): X=1.5+3*i; rect(X-1.1,1.4,2.2,2.2,c,solid=False,rx=10); label(X,.8,t,c,b=True,s=16); label(X,.3,("same way","turn back","leads to","zoom in")[i],s=12)
arrow(.8,2.5,2.2,2.5,"acc",5); curve([(4,1.8),(4,2.7),(4.45,3.15),(4.95,2.7),(4.95,1.9)],"bad",5,head=True); disc(6.9,2.5,.24,"c5"); arrow(7.2,2.5,7.75,2.5,"c5",4); disc(8.1,2.5,.28,"c5"); circ(10.4,2.65,.55,"c3"); seg(10.8,2.25,11.25,1.75,"c3",w=6); disc(10.4,2.65,.14,"c3")
```

*Nevertheless* means "in spite of what I just said". *Granted* admits a point before arguing against it.

!!! ex "Working out the relationship first"
    *The bakery's bread won three awards. ______, it closed within a year.*

    1. Awards suggest success. Closing is the opposite of what you'd expect.
    2. So you need a word for contrast: *nevertheless*, *however*, *even so*.
    3. *Therefore* would claim that the awards caused the closing. *Similarly* would claim that the two facts are alike.

    Read the two sentences with no transition, and ask, "Am I surprised by the second one?" If you are, it's contrast. If you expected it, it's a result. If it's just more of the same, it's addition.

!!! trap "However in the middle"
    "The method is slow. It is, however, accurate." The contrast is with the sentence *before*, even though *however* comes later.
---quiz
Q: > Many gardeners water in the evening to avoid the heat. Leaves that stay wet overnight, however, are more likely to develop mildew. Watering at dawn avoids both problems.

How is the passage organized?
* Two theories are compared and one is proved.
*= A common practice is described, a drawback is given, and an alternative is offered.
* A process is explained step by step.
* A question is asked and left open.
E: Practice, then problem (*however*), then solution.
Q: > The painting was long credited to a student of the master. ______, X-rays taken in 2011 revealed corrections that only the original artist would have made.

Which word best fits the blank?
* Similarly
* Therefore
*= However
* For example
E: The X-rays go against the earlier belief, so a contrast is needed.
Q: > Granted, electric buses cost more to buy. Over twelve years, though, savings on fuel and repairs more than make up the difference.

What is the function of the first sentence?
* It states the author's conclusion.
*= It admits a point that could be used against the author's position.
* It gives evidence for the second sentence.
* It defines a term.
E: *Granted* signals a concession. The author's own point follows *though*.
Q: > Copper kills many bacteria on contact. Some hospitals have therefore begun to replace steel door handles with copper ones.

What is the relationship between the two sentences?
* Problem and solution to a different problem
*= Cause and result
* General statement and exception
* Two opposite opinions
E: *Therefore* shows that the property of copper led to the change.
Q: > (1) Owls can turn their heads about 270 degrees. (2) A person who tried this would tear the arteries that feed the brain. (3) Owls have wide spaces in the bones of the neck that leave room for the arteries to move. (4) They also have small reservoirs that hold extra blood.

What is the function of sentence 2?
* It gives an example of the ability described in sentence 1.
* It draws a conclusion from sentence 4.
*= It shows why the ability in sentence 1 needs an explanation.
* It disagrees with sentence 1.
E: It raises the puzzle that sentences 3 and 4 solve.
Q: > The first year was a failure. The seedlings froze, and the well ran dry. ______, the family planted again in April.

Which word best fits the blank?
*= Nevertheless
* Consequently
* Likewise
* For instance
E: They planted in spite of the failure. *Consequently* would make the failure the reason for planting.
Q: > Tea arrived in England as a rare medicine. By 1700 it was a luxury for the rich. A century later, after taxes were cut, laborers drank it daily.

Which pattern organizes the passage?
* Problem and solution
*= Time order
* Compare and contrast two opinions
* Definition and example
E: The dates and "a century later" take you through the stages in order.
Q: > Critics say that the museum should charge admission. But a fee of even five dollars cut visits by low-income families in half at a similar museum nearby. The museum's founders wanted it open to all.

What is the function of the second sentence?
* It supports the critics' view.
*= It gives evidence against the critics' suggestion.
* It explains why the museum was founded.
* It suggests a lower fee.
E: *But* turns against the critics, and the figure is evidence that a fee would keep people out.

=== arguments-and-charts | Arguments, charts, and paired passages
tests: 5713:III
sum: Separate the conclusion from the evidence, then find the unstated idea that joins them.

### Taking an argument apart

- **Conclusion:** what the author wants you to accept. Look for *so, therefore, should*.
- **Evidence:** the reasons given.
- **Assumption:** something that the author needs but doesn't say.

!!! ex "Find the gap"
    "Sales rose after we changed the logo, so the new logo works." Evidence: sales rose. Conclusion: the logo caused it. Assumption: nothing else changed. If a competitor closed that month, the argument is weaker.

```fig The assumption is the bridge. Knock it out and the conclusion can't be reached.
view(0,10,0,3.8)
rect(0,0,10,.5,"soft",rx=0)
rect(0,.2,2.9,1.9,"acc",rx=3); lines(1.45,1.15,["Evidence","Sales rose after","the new logo"],"on",b=True)
rect(7.1,.2,2.9,1.9,"c5",rx=3); lines(8.55,1.15,["Conclusion","The logo","works"],"on",b=True)
rect(2.8,2.1,4.4,.35,"c2",rx=0); curve([(2.9,1.9),(5,.9),(7.1,1.9)],"c2",3,True)
lines(5,3.1,["Unstated assumption:","nothing else changed"],"c2",b=True,s=14)
```

!!! ex "Labeling the parts"
    *The library should stay open on Sundays. Last year 300 people signed a petition asking for it, and the town next to ours has had Sunday hours since 2019.*

    - Conclusion: the library should open on Sundays. Notice that it comes *first*. Position doesn't tell you, and *should* does.
    - Evidence: the petition, and the neighboring town.
    - Assumptions: that people who signed would really come, that what works next door works here, and that the cost is acceptable.

    If you aren't sure which statement is the conclusion, put *because* between two of them. "The library should open *because* 300 people signed" makes sense. The reverse doesn't.

To test an assumption, **negate** it. "Something else caused the rise" destroys the argument, so the author was relying on the opposite.

- To **strengthen**: add evidence, or rule out another explanation.
- To **weaken**: give another explanation, a counterexample, or show that the sample isn't typical.

You're asked to judge the *effect if the option is true*. Don't argue with the option itself.

```fig To weaken a cause, offer another one
view(0,12,0,4.8,500)
box(.5,2.9,3.7,1.1,"new logo","acc"); box(7.8,1.9,3.7,1.1,"sales rose","c5"); box(.5,.8,3.7,1.1,"competitor closed","c2"); arrow(4.4,3.4,7.6,2.7,"acc",3); arrow(4.4,1.4,7.6,2.2,"c2",3); label(6,3.6,"maybe","acc",b=True,s=15); label(6,1.2,"or this?","c2",b=True,s=15)
```

!!! ex "Strengthen or weaken?"
    *Argument: Students who take music score higher in math, so music lessons improve math skills.*

    | New fact | Effect |
    |---|---|
    | Students were assigned to music by lottery. | strengthens, because it rules out that stronger students chose music |
    | Music students already scored higher before their first lesson. | weakens, because the gap came first |
    | Most music students play the piano. | no effect |
    | Music lessons are popular. | no effect |

    The last two are about music, so they feel relevant. But they don't touch the link between the evidence and the conclusion, and that link is the only thing that matters here.

### Common weak arguments

- **After, therefore because of:** one thing followed another.
- **Hasty generalization:** a few cases stand for all.
- **False choice:** only two options are given when there are more.
- **Attacking the person** and not the argument.

Why are these weak? Each leaves a gap that looks filled.

- *After, therefore because of.* The rooster crows before sunrise, but it doesn't bring up the sun. Order in time is needed for a cause, but it isn't enough.
- *Hasty generalization.* Two rude drivers don't tell you about a whole city, because you don't know if they're typical.
- *False choice.* "Either we cut the arts or we go broke" hides every option in between.
- *Attacking the person.* A dentist with bad teeth can still be right about flossing.

### Charts and graphs

Read the title, the axes, the units, and the key before the numbers. Then answer only from what's shown. Watch the difference between *a percent* and *a number*: 40% of a small group can be fewer than 10% of a large one. A graph shows *what* happened and almost never *why*.

```fig 40% of 50 people is 20. 10% of 1,000 people is 100.
view(0,12,0,4.8,500)
r1=sqrt(50)*.062; r2=sqrt(1000)*.062; circ(2.6,2.7,r1,"acc",fill=True); wedge(2.6,2.7,r1,90-144,90,"c2",tint=False); circ(8,2.7,r2,"acc",fill=True); wedge(8,2.7,r2,54,90,"c2",tint=False)
label(2.6,3.7,"40%","c2",b=True,s=18); label(2.6,1.6,"20 people","c2",b=True,s=15); label(2.6,.35,"small group",b=True,s=13); label(9.9,4.5,"10%","c2",a="start",b=True,s=18); label(9.9,4,"100 people","c2",a="start",b=True,s=15); label(8,.35,"large group",b=True,s=13)
```

!!! ex "Reading one carefully"
    A bar chart titled "Visitors per month, in thousands" has a vertical axis that starts at 40. June is at 50 and July at 60. July's bar looks *twice* as tall, because the first 40 is cut off. The real change is from 50,000 to 60,000, a rise of 20%.

    Three checks would catch this: where does the axis start, what are the units, and does the question ask for a difference (10,000) or a percent change (20%)?

### Paired passages

Read passage 1 and sum it up in a few words. Do the same with passage 2, then name the relationship: do they disagree, does one give an example of the other, or do they look at different sides? For "How would the author of passage 2 respond?", use only what that author says.

Two authors may agree on the facts and disagree on what to do. Look for the point on which *both* have an opinion.

!!! ex "Naming the relationship"
    Passage 1: *Zoos save species by breeding animals that are vanishing in the wild.* Passage 2: *Most zoo animals aren't endangered, and money spent on them could protect habitat instead.*

    Both accept that protecting species matters. They disagree about whether zoos are the best way. So "Both authors would agree that endangered species deserve protection" is supported. "Both would agree that zoos should be closed" isn't, because passage 1 defends them, and passage 2 never goes that far.

!!! trap "Only one author said it"
    For "Both authors agree that…", the most common wrong option is something that only one of them says.

Check each author separately. Point to the line in passage 1, and then to the line in passage 2. If you can find only one line, the option is wrong, however true it is for that author.

---quiz
Q: > Our town should ban plastic bags. After the next town did, the litter on its beaches fell by a third.

Which statement, if true, most weakens the argument?
* Some residents like plastic bags.
*= The other town also doubled its beach cleaning crew that year.
* Paper bags cost more than plastic ones.
* The town has two beaches.
E: The cleaning crew is another explanation for the drop. The cost may matter to the decision, but it doesn't touch the claim about litter.
Q: > Our town should ban plastic bags. After the next town did, the litter on its beaches fell by a third.

Which is an assumption of the argument?
* Plastic bags are the only kind of litter.
* Every town with a beach should ban bags.
*= The ban, and not something else, caused much of the drop in litter.
* Residents of both towns shop at the same stores.
E: Negate it: if something else caused the drop, the evidence no longer supports the ban.
Q: > Average commute (minutes) in one city
>
> 2000: car 24, bus 38
>
> 2010: car 29, bus 37
>
> 2020: car 35, bus 36

Which statement is supported by the data?
* More people took the bus in 2020 than in 2000.
*= The gap between car and bus commute times became smaller.
* Buses became more comfortable.
* Car commutes will be longer than bus commutes in 2030.
E: The gap went from 14 minutes to 1. The data gives times, not numbers of riders, and predicting 2030 goes beyond it.
V: 38-24==14 and 36-35==1
Q: > Average commute (minutes) in one city
>
> 2000: car 24, bus 38
>
> 2010: car 29, bus 37
>
> 2020: car 35, bus 36

By about what percent did the average car commute increase from 2000 to 2020?
* 11%
* 31%
*= 46%
* 146%
E: It rose by 11 minutes from 24: $\frac{11}{24}\approx46\%$. Dividing by 35 gives 31%.
V: abs(R(11,24)-R(46,100))<R(1,100)
Q: > **Passage 1:** School should start later. Teenagers' body clocks shift, and districts that moved to 8:30 saw better attendance.
>
> **Passage 2:** Later start times help some students sleep, but they push practices and jobs into the evening. A district should solve those conflicts before it changes the schedule.

On which point would the two authors most likely agree?
* Every district should start at 8:30.
* After-school jobs are more important than sleep.
*= A later start can benefit some students' sleep.
* Attendance is the best measure of a schedule.
E: Passage 2 says directly that it helps some students sleep. Only passage 1 recommends the change now and mentions attendance.
Q: > **Passage 1:** School should start later. Teenagers' body clocks shift, and districts that moved to 8:30 saw better attendance.
>
> **Passage 2:** Later start times help some students sleep, but they push practices and jobs into the evening. A district should solve those conflicts before it changes the schedule.

Which best describes how passage 2 relates to passage 1?
* It gives an example of the claim in passage 1.
* It denies the evidence in passage 1.
*= It accepts part of passage 1 but raises practical concerns.
* It discusses a different topic.
E: "But" marks the turn from agreement to concern. It doesn't dispute the attendance figures.
Q: > Of 50 people who took the supplement, 40 felt better within two weeks. The supplement clearly works.

What information would be most useful in judging the argument?
* The color of the supplement
*= How many similar people felt better in two weeks without it
* How many stores sell the supplement
* Whether the 50 people know one another
E: Most people recover from minor problems anyway. Without a comparison group, 40 of 50 means little.
Q: > We can either cut the arts program or go into debt.

What is the main weakness of this statement?
* It attacks a person instead of an idea.
*= It presents only two choices when there may be others.
* It uses too small a sample.
* It confuses cause and effect.
E: Raising money or cutting something else are also possible. This is a false choice.
Q: > The bakery's sales chart shows bread at 60% of sales in 2015 and 45% in 2020.

Which conclusion is supported by this information alone?
* The bakery sold less bread in 2020 than in 2015.
*= Bread made up a smaller share of sales in 2020 than in 2015.
* Customers prefer cake to bread.
* The bakery's total sales fell.
E: If total sales grew, 45% could be more bread than before. Percents alone don't give amounts.
Q: > All of the applicants we interviewed from that college were well prepared. We should hire only from that college.

Which statement, if true, most weakens the argument?
* The college is large.
*= Only three applicants from that college were interviewed.
* The company has hired from that college before.
* The interviews lasted an hour.
E: Three people are too few to judge everyone from the college, or to rule out everyone else.

=== comparing-ideas | Applying and comparing ideas
tests: 5713:III
sum: Strip an idea down to its structure, and you can recognize it in a new setting.

These questions move an idea somewhere else. "Which situation is most similar?" "Which would the author most likely support?" "Which example fits the theory?"

### A method

1. Say the idea in general words, with no topic. "A measure meant to reduce X ends up increasing it."
2. Check each option for the same parts in the same relationship.
3. Ignore options that only share the *subject*.

Why ignore the subject? The question tests whether you understood the *idea*, and a real understanding survives a change of topic. If you know what "biting the hand that feeds you" means, you can use it about a company, a pet, or a politician. The test writers know that readers are drawn to familiar words, so a wrong option often shares the passage's topic.

!!! ex "Same structure, different subject"
    > Offering a reward for each rat's tail led people to breed rats.

    General idea: a reward for a sign of progress encourages people to produce the sign and not the progress. A match: paying programmers for each bug they repair leads some to write more bugs. Not a match: poison that kills rats also kills cats. That's an unintended effect, but not one caused by a reward.

```fig Different subjects, same structure
view(0,10,0,5.2)
for y,a,b,c in ((3.5,"Reward for each","rat's tail","acc"),(.2,"Pay for each","bug repaired","c3")):
    box(0,y,3.1,1.4,"",c); lines(1.55,y+.7,[a,b],b=True)
    arrow(3.1,y+.7,6.9,y+.7,c,3)
    box(6.9,y,3.1,1.4,"",c); lines(8.45,y+.7,["People breed","more rats"] if c=="acc" else ["Programmers write","more bugs"],b=True)
chip(5,2.55,"reward the sign, get more of the sign","c4",14); seg(5,4.1,5,2.9,"muted",True); seg(5,2.2,5,1,"muted",True)
```

```fig Swap the topic out and keep the shape
view(0,12,0,5,500)
box(3.4,3.7,5.2,1.1,"pay for a sign of progress","c3","→ people make the sign"); 
for X,t,u,c,ok in ((.3,"pay per rat tail","people breed rats","acc",1),(4.3,"pay per bug fixed","more bugs written","c5",1),(8.3,"poison the rats","cats die too","bad",0)): box(X,1,3.4,1.3,t,c,u); arrow(6+(X-4.3)*.35,3.6,X+1.7,2.45,c,2.5); (yes if ok else no)(X+1.7,.5)
```

It can help to write the structure as a small diagram with blanks: *someone wants ___, so they reward ___, and people respond by ___.* Then fill in the blanks for each option. If one blank can't be filled, the option fails.

### What would the author say?

Collect the author's stated views and their strength. If the author says a method is "promising", don't choose an option in which they call for it to be required everywhere.

!!! ex "Matching strength"
    > Early results from school gardens are promising. Children who grow vegetables try more of them, though few studies have lasted longer than a year.

    | Would the author agree? | Why |
    |---|---|
    | Longer studies would be useful. | Yes. They point out that the studies were short. |
    | Gardens may improve what children eat. | Yes. *May* matches *promising*. |
    | Every school should build a garden now. | No. This is far stronger than *promising*. |
    | Gardens have no real effect. | No. This goes against the evidence they give. |

    Place the author on a scale from "strongly against" to "strongly for", and choose the option nearest to that spot.

### Two texts on one subject

They can differ in **purpose** (one explains, one persuades), **evidence** (a story or a study), **scope** (one town or the world), or **tone**. A question may ask which feature is in one passage and *not* in the other. Check both.

```fig What both passages say goes in the middle. What only one says stays on its own side.
view(0,12,0,4.8,500)
circ(4.75,2.4,2.3,"acc",fill=True); circ(7.25,2.4,2.3,"c2",fill=True); label(3.5,3.5,"Text 1","acc",b=True,s=15); label(8.5,3.5,"Text 2","c2",b=True,s=15); lines(3.6,2.3,["one town","a story"],s=13); lines(8.4,2.3,["the world","a study"],s=13); lines(6,2.4,["rivers are","getting","warmer"],b=True,s=13)
```

As you read the second text, keep asking, "Would the first author nod, object, or shrug?" A nod marks agreement. An objection marks the point of disagreement. A shrug means that the first text doesn't discuss it, and that's often the answer to "which is in one passage but not the other?"

### Judging evidence

Good evidence is **relevant** (it's about this claim), **sufficient** (enough of it), and **representative** (typical cases). A moving personal story can be true and still be weak evidence for a general claim.

!!! ex "Three pieces of evidence"
    Claim: *The new bus route has made commuting faster.*

    - *Riders say the seats are comfortable.* Not relevant. Comfort isn't speed.
    - *One rider saves 20 minutes a day.* Relevant, but one person isn't sufficient.
    - *Timed trips by 400 randomly chosen riders fell by 6 minutes on average.* Relevant, sufficient, and representative.

!!! trap "Right idea, wrong direction"
    Check who does what to whom. "A benefit that hides a cost" isn't the same as "a cost that turns out to be a benefit".

Direction errors are easy to miss because all the right words are there. "Teachers learn from their students" and "students learn from their teachers" share every noun. Draw an arrow for the passage, draw one for the option, and see whether they point the same way.

---quiz
Q: > When the zoo widened the viewing window, visitors spent less time at each exhibit. With a clear view at once, they had no reason to wait.

Which situation is most similar?
* A store lowers its prices and sells more.
*= A novel that reveals its ending on page one is put down by many readers.
* A road is widened and traffic becomes slower.
* A school buys larger desks and students sit more comfortably.
E: The structure is that giving people everything at once removes the reason to stay. The road example shares only the word "widened".
Q: > A good teacher makes herself less necessary each week.

Which action would the author most likely support?
* Giving students the answers when they get stuck
*= Slowly removing hints as students become able to work alone
* Extending each lesson so that more can be covered
* Letting students choose not to attend
E: The aim is independence through gradual support. Giving answers increases dependence.
Q: > Because the forest hadn't burned for eighty years, dead wood had built up. When fire finally came, it destroyed even the oldest trees, which had survived many smaller fires.

Which general principle does the passage illustrate?
* Old things are always weaker than new things.
*= Preventing small problems can sometimes allow a much larger one to develop.
* Fires are becoming more common.
* Nature repairs itself quickly.
E: The absence of small fires led to one large one.
Q: > Because the forest hadn't burned for eighty years, dead wood had built up. When fire finally came, it destroyed even the oldest trees, which had survived many smaller fires.

Which is the closest parallel?
* A man buys insurance after a fire.
* A river dries up during a drought.
*= A couple never mentions small annoyances, and one day has a bitter argument.
* A town builds a second fire station.
E: Small releases are avoided, pressure builds up, and the result is worse.
Q: > **Passage 1** describes one farmer's success with a new seed. **Passage 2** reports the average yield on 300 farms that used the seed, which rose slightly.

Which statement best compares the evidence in the passages?
* Passage 1 is stronger because it is personal.
*= Passage 2 is better support for a general claim about the seed.
* Neither passage has any evidence.
* The two passages contradict each other.
E: Three hundred farms are more representative than one. One farmer's great success and a slight average rise can both be true.
Q: > The author writes that a new test for the disease is "promising, but not yet ready for general use."

With which statement would the author most likely agree?
* The test should be given to everyone at once.
* The test has failed.
*= The test should be studied further.
* The disease can't be detected.
E: It matches both halves: hopeful, but not ready.
Q: Which evidence would best support the claim "Students in this district read more than they did ten years ago"?
* A letter from a parent whose child loves to read
* A list of the books in the high school library
*= Library checkout records per student for each of the last ten years
* A survey of students in another state
E: It is relevant, covers the whole district, and spans the time in the claim. The others are too narrow or about something else.
Q: > Seat belts were resisted at first. Drivers called them uncomfortable and a threat to their freedom. Within a generation, not wearing one seemed strange.

Which statement would the author most likely use to finish the passage?
* Seat belts should never have been required.
* Drivers today are less careful than in the past.
*= What feels like an intrusion today may be ordinary habit tomorrow.
* Freedom matters more than safety.
E: It extends the pattern: resistance, then acceptance as normal.
Q: > A writer argues that cities should copy the bicycle program in Copenhagen, where nearly half of commuters cycle.

Which fact would be the best reason to be cautious about the argument?
* Copenhagen is an old city.
*= Copenhagen is flat and compact, and many other cities are not.
* Bicycles are inexpensive.
* Some Copenhagen residents drive.
E: A comparison is only as good as the similarity between the cases. This is a relevant difference.
Q: > "The more precisely a forecast is stated," the economist said, "the less I believe it."

Which forecast would the economist probably trust most?
* Prices will rise 2.37% by June.
* Prices will rise 2.4% by the second week of June.
*= Prices will probably rise somewhat by summer.
* Prices will rise 2.374% on June 3.
E: It is the least precise of the four.
