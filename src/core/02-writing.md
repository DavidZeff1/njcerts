=== sentence-structure | Fragments, run-ons, and parallel structure
tests: 5723:II
sum: Find the main subject and verb first. Most sentence errors are obvious once you have those two.

A complete sentence needs a subject, a verb, and a complete thought.

- **Fragment:** something is missing. *Because the bus was late.* → *Because the bus was late, we missed the show.* Words ending in *-ing* can't be the main verb alone: *The dog barking all night* isn't a sentence.
- **Run-on:** two sentences pushed together with nothing between them.
- **Comma splice:** two sentences joined with only a comma. *It rained, we stayed in.*

Why does *because* make a fragment? *The bus was late* is complete. Adding *because* turns it into a reason, and the reader waits to hear a reason *for what*. Words that do this include *although, when, if, since, while, unless, after,* and *until*. Read the group of words alone, as if someone walked up and said it to you. If you would answer "…and?", it's a fragment.

Length has nothing to do with it. *Stop.* is a complete sentence, because the subject *you* is understood.

### Four ways to join two sentences

| Fix | Example |
|---|---|
| period | It rained. We stayed in. |
| semicolon | It rained; we stayed in. |
| comma + *and, but, or, so, for, nor, yet* | It rained, so we stayed in. |
| make one dependent | Because it rained, we stayed in. |

```fig Two complete sentences are two train cars. Only some couplings hold.
view(0,10,0,6.4)
for i,(a,k,b,ok) in enumerate((("It rained",".","We stayed in",1),("It rained",";","we stayed in",1),("It rained",", so","we stayed in",1),("Because it rained",",","we stayed in",1),("It rained",",","we stayed in",0))):
    y=5.3-1.28*i; c="acc" if ok else "c2"
    for x,t in ((.1,a),(4.9,b)): rect(x,y,3.3,.8,c,rx=8); label(x+1.65,y+.42,t,c="on",b=True); disc(x+.6,y-.08,.14,"ink"); disc(x+2.7,y-.08,.14,"ink")
    if ok: seg(3.4,y+.4,4.9,y+.4,"ink",w=3)
    chip(4.15,y+.42,k,"c5" if ok else "c2",16); label(8.45,y+.42,"holds" if ok else "splice!",c="c5" if ok else "c2",a="start",b=True,s=13)
```

To use the table, first test each side of the comma by itself. *It rained* works alone. *We stayed in* works alone. So a comma by itself isn't strong enough, and you need one of the four. In *After it rained, we stayed in*, the first part can't stand alone, so a comma is right.

The seven small joining words are easy to remember as FANBOYS: *for, and, nor, but, or, yet, so*.

*However* and *therefore* aren't on that list. *It rained, however, we went out* is a comma splice. Write *It rained; however, we went out.*

```fig Three tests. Fail one and it's a fragment.
view(0,12,0,4.4,500)
for i,t in enumerate(("subject","verb","finished?")): label(6.9+1.9*i,4,t,b=True,s=13)
for y,t,k in ((3.1,"The dog barked.",(1,1,1)),(2,"The dog barking all night",(1,0,0)),(.9,"Because the bus was late",(1,1,0))): label(.4,y,t,a="start",b=True,s=15); [(yes if v else no)(6.9+1.9*i,y) for i,v in enumerate(k)]; seg(.4,y-.55,11.6,y-.55,"muted",w=1)
```

Why is *however* treated differently from *but*? They mean nearly the same thing. But *but* is a joining word with a fixed place between two sentences. *However* is an adverb and can move: *we went out, however* or *we, however, went out*. A word that can wander around inside one sentence can't hold two sentences together.

### Parallel structure

Items in a list or a comparison need the same form.

- ✗ She likes hiking, to swim, and bikes. → ✓ She likes hiking, swimming, and biking.
- ✗ He is not only clever but also works hard. → ✓ He is not only clever but also hard-working.

With pairs such as *either…or*, *not only…but also*, and *both…and*, whatever follows the first word must match what follows the second.

!!! ex "Checking a list"
    *The job involves answering phones, to file reports, and customer service.*

    1. Write the items in a column: *answering phones* / *to file reports* / *customer service*.
    2. Name the form of each: an *-ing* phrase, a *to* phrase, a noun.
    3. Choose one form for all: *answering phones, filing reports, and serving customers*.

    Comparisons need it as well. *The weather in Maine is colder than Florida* compares weather with a state. Write *colder than **that of** Florida* or *colder than **in** Florida*.

Parallel form helps the reader. When items have the same job in a sentence, the same shape shows it at once.

### Modifiers

A describing phrase belongs next to what it describes. An opening phrase describes the **subject that comes right after the comma**.

- ✗ *Running for the bus, my hat blew off.* The hat wasn't running.
- ✓ *As I was running for the bus, my hat blew off.*

There are two ways to repair a dangling opener. Put the right subject after the comma (*Running for the bus, **I** lost my hat*), or give the opening its own subject (*As **I** was running for the bus, my hat blew off*). Moving the phrase to the end, *My hat blew off running for the bus*, doesn't help, because the hat is still the only thing that could be running.

Modifiers in the middle can also go astray. *She served sandwiches to the children on paper plates* puts the children on the plates. Move the phrase next to *sandwiches*.

*Only*, *almost*, and *nearly* also go right before the word they limit. *She almost ate all the bread* and *She ate almost all the bread* mean different things.

```fig The opening phrase grabs whatever noun comes right after the comma
view(0,12,0,4.6,500)
for y,n,u,c in ((3,"my hat","blew off.","bad"),(1,"I","lost my hat.","c5")):
    label(.4,y,"Running for the bus,",a="start",s=17,b=True); w=len(n)*.25+.5; chip(6.2+w/2,y,n,c,17,w); label(6.4+w,y,u,a="start",s=17,b=True); curve([(2.8,y+.4),(4,y+1),(5.6,y+.95),(6.2+w/2,y+.42)],c,2.5,head=True); (no if c=="bad" else yes)(11.3,y)
```

!!! trap "Long doesn't mean run-on"
    A 40-word sentence can be correct, and a 5-word one can be a run-on: *It rained we stayed in.*

What makes a run-on is the *join* and not the length. Count the complete sentences, then count the proper joins between them. Two sentences need one join, and three need two. If a join is missing, it's a run-on, even at five words.

---quiz
Q: Which sentence is correct?
* The store was closed, we came back later.
* The store was closed, however, we came back later.
*= The store was closed, so we came back later.
* The store was closed we came back later.
E: The first two are comma splices and the last is a run-on. A comma with *so* joins them correctly.
Q: Which is a sentence fragment?
* Although tired, she finished.
* Birds sing.
*= The committee that met last Tuesday to discuss the new schedule.
* Run!
E: "That met last Tuesday…" only describes the committee. It never says what the committee did. *Run!* has an understood subject, *you*.
Q: Choose the best version of the underlined part. The coach told us to arrive early, <u>that we should bring water, and stretching</u>.
* that we should bring water, and stretching
*= to bring water, and to stretch
* bringing water, and stretching
* and that water should be brought, and to stretch
E: It must match "to arrive": *to arrive, to bring, to stretch*.
Q: Which sentence has a dangling modifier?
* Tired after the game, Lena went straight to bed.
*= Having finished the exam, the pencils were put away.
* While I was cooking, the phone rang.
* Walking to school, he saw a deer.
E: The opening phrase should describe who finished the exam, but the next word is *pencils*.
Q: Choose the best version. <u>Covered in fresh snow, we thought the mountain</u> looked beautiful.
* Covered in fresh snow, we thought the mountain
*= Covered in fresh snow, the mountain
* We, covered in fresh snow, thought the mountain
* The mountain, we thought, being covered in fresh snow
E: The mountain was covered in snow, not *we*. The last option leaves the verb without a clear structure.
Q: Which sentence uses parallel structure correctly?
* The job requires patience, being accurate, and to work fast.
* She is not only a painter but also writes.
*= He would rather walk to work than drive there.
* The plan is both simple and it costs little.
E: *Walk* and *drive* match. In the second, *a painter* should be matched with *a writer*.
Q: Which punctuation correctly fills the blank? The evidence was weak ___ nevertheless, the jury voted to convict.
* a comma
*= a semicolon
* no punctuation
* a hyphen
E: Both sides are complete sentences, and *nevertheless* can't join them with only a comma.

=== agreement-and-verbs | Agreement and verbs
tests: 5723:II
sum: Cross out everything between the subject and the verb, and the right form is usually clear.

### Subject and verb

*The box ~~of old letters~~ **is** heavy.* The subject is *box*, not *letters*. Phrases that start with *of, with, along with, as well as,* or *including* don't change the number.

```fig Skip the phrase in the middle, and connect the subject straight to its verb.
view(0,10,0,3.4)
label(.3,1,"The",a="start",s=18); chip(1.85,1,"box","acc",18,1.3); label(4.3,1,"of old letters",c="muted",s=18); seg(2.95,1,5.65,1,"c2",w=2); chip(6.5,1,"is","acc",18,1.1); label(7.4,1,"heavy.",a="start",s=18)
curve([(1.85,1.45),(3,2.35),(5.3,2.35),(6.5,1.5)],"acc",3,head=True); label(4.15,2.9,"one box, so a singular verb",c="acc",b=True)
```

The phrase in the middle causes trouble because *letters* is right next to the verb, and your ear matches neighbors. To find the real subject:

1. Find the verb: *is*.
2. Ask who or what: *What is heavy?* The box.
3. Cross out everything between them.

Words that start with *of, in, with,* or *along with* begin a phrase, and the subject of a sentence is never inside one. So *The captain, along with her players, **is** here*. If the writer had wanted two subjects, they would have used *and*.

| Subject | Verb |
|---|---|
| each, every, either, neither, anyone, everybody, one | singular |
| both, few, many, several | plural |
| some, most, all, none | depends: *most of the **cake is***, *most of the **cakes are*** |
| *A and B* | plural |
| *A or B*, *neither A nor B* | matches the nearer one |
| team, committee, family | singular in American English |
| *the number of* | singular |
| *a number of* | plural |

The odd-looking rows have reasons. *Each* and *every* look at people one at a time, so they're singular even when there are many: *Each of the 400 students **has** a locker*. *The number of* names one number: *The number of cars **is** rising*. *A number of* means "several": *A number of cars **are** parked outside*.

If the verb comes first, find the real subject: *There **are** three reasons*. *Here **come** the buses*.

```fig With "or" and "nor", the verb listens to the nearer one
view(0,12,0,4.2,500)
for y,a,b,v,u,p in ((2.9,"the cat","the dogs","are","outside.",1),(.9,"the dogs","the cat","is","outside.",0)):
    label(.3,y,"Neither",a="start",s=16); label(2.9,y,a,s=16,c="muted",b=True); label(4.6,y,"nor",s=16); chip(6.3,y,b,"c2" if p else "acc",16,2.2); chip(8.5,y,v,"c2" if p else "acc",16,1.1); label(9.3,y,u,a="start",s=16); curve([(6.3,y+.4),(7,y+.8),(7.8,y+.8),(8.5,y+.4)],"ink",2.5,head=True)
```

With *or*, the verb follows the nearer subject because the sentence isn't adding the two together. It offers one or the other. *Either the coach or the players **are** wrong. Either the players or the coach **is** wrong.* If the second one sounds awkward, putting the plural last usually fixes it.

### Verb tense

Keep the tense unless the time changes. *She opened the door and **sees** a cat* should be *saw*.

- **Past perfect** (*had left*) is for the earlier of two past events: *By the time we arrived, the train **had left**.*
- **Present perfect** (*has lived*) connects the past with now: *She **has lived** here since 2010.*
- Conditions: *If I **had known**, I **would have** called.* Not *If I would have known*.
- *If I **were** you* is used for something that isn't true.

```fig "Had left" goes further back. "Has lived" reaches up to now.
view(0,12,0,5,500)
arrow(.4,2.4,11.6,2.4,"ink",3); disc(2.2,2.4,.2,"c2"); disc(4.8,2.4,.2,"acc"); disc(10,2.4,.2,"ink"); label(2.2,3.05,"the train had left","c2",b=True,s=14); label(5.1,1.8,"we arrived","acc",b=True,s=14); label(10,3.05,"now",b=True,s=15); seg(6.2,1,10,1,"c5",w=8); disc(6.2,1,.2,"c5"); label(8.1,.4,"she has lived here since 2010","c5",b=True,s=14); seg(10,1,10,2.2,"muted",True); label(3.5,4.2,"earlier of two past events",b=True,s=12); arrow(2.9,3.95,2.4,3.35,"muted",2)
```

!!! ex "Which came first?"
    *By the time the doctor arrived, the fever ______.* (broke / had broken / has broken)

    1. There are two past events: the doctor arrived, and the fever broke.
    2. *By the time* says that the fever broke earlier.
    3. The earlier of two past events takes *had*: *had broken*.

    If the order is already clear from a word like *after* or *before*, the simple past is often accepted: *The fever broke before the doctor arrived*. Don't use *had* when there is only one past event.

Look for time words first. *Since* and *for* with an action that is still going on call for *has* or *have*. *Yesterday*, *in 1998*, and *last week* call for the simple past: *She **has lived** here in 2010* is wrong.

Watch irregular forms after *has* or *had*: *has **gone***, *had **written***, *had **drunk***, *has **begun***.

| Base | Past | After *has/had* |
|---|---|---|
| begin | began | begun |
| choose | chose | chosen |
| drink | drank | drunk |
| go | went | gone |
| lie (rest) | lay | lain |
| lay (put) | laid | laid |
| swim | swam | swum |

*I seen* and *she has went* mix the last two columns. If there is a helper (*has, have, had, was*), use the last column. If there isn't, use the middle one.

### Nouns must agree too

*The students brought their **laptops**,* not *their laptop*, if each brought one.

!!! trap "It sounds right"
    *Neither of the answers are correct* sounds normal in speech. The subject is *neither*, so it should be *is*.

It sounds right because in speech we match the verb to *answers*, the last noun we heard. Written English follows the real subject. Since your ear is trained on speech, use it to find places to check, and use the rule to decide.

---quiz
Q: Choose the correct verb. The list of approved books ___ on the website.
*= is
* are
* were
* have been
E: The subject is *list*. Cross out "of approved books".
Q: Which underlined part has an error? Neither the players <u>nor</u> the coach <u>were</u> <u>aware</u> that the game <u>had been moved</u>.
* nor
*= were
* aware
* had been moved
E: With *neither…nor*, the verb matches the nearer subject, *coach*: *was*.
Q: Choose the correct form. By the time the firefighters arrived, the neighbors ___ the fire.
* put out
* have put out
*= had put out
* will put out
E: The neighbors acted before another past event, so use the past perfect.
Q: Which sentence is correct?
* If I would have studied, I would have passed.
*= If I had studied, I would have passed.
* If I had studied, I will pass.
* If I would study, I had passed.
E: *Had studied* goes in the *if* part and *would have* in the result.
Q: Which sentence is correct?
* Each of the students have a locker.
*= A number of students have lockers.
* The number of students are growing.
* Everybody in the classes were present.
E: *A number of* means *several* and is plural. *The number of*, *each*, and *everybody* are singular.
Q: Which underlined part has an error? She <u>has went</u> to the library <u>every</u> Saturday <u>since</u> she <u>moved</u> here.
*= has went
* every
* since
* moved
E: After *has*, use *gone*.
Q: Choose the correct verb. There ___ several reasons for the delay.
* is
*= are
* was
* has been
E: The subject is *reasons*, which comes after the verb.
Q: Which underlined part has an error? The film <u>opens</u> with a storm, and then the captain <u>discovered</u> that <u>one of</u> the sailors <u>is</u> missing.
* opens
*= discovered
* one of
* is
E: The sentence is in the present tense, so it should be *discovers*. *Is* agrees with *one*.

=== pronouns-and-usage | Pronouns, adverbs, and confused words
tests: 5723:II
sum: Every pronoun needs one clear noun to point to, and it has to match that noun.

```fig A pronoun must point to one noun only
view(0,10,0,4.6)
label(2.3,4.3,"Unclear",c="c2",b=True,s=15); label(7.7,4.3,"Clear",c="c5",b=True,s=15); seg(5,.1,5,4.5,"grid",w=2)
chip(1,3,"Mia","acc",15,1.5); chip(3.6,3,"Rosa","acc",15,1.5); chip(2.3,1.1,"she","c2",15,1.4)
curve([(2,1.5),(1.3,2),(1.05,2.6)],"c2",2.5,True,True); curve([(2.6,1.5),(3.3,2),(3.55,2.6)],"c2",2.5,True,True); label(2.3,2.1,"?",c="c2",b=True,s=24); label(2.3,.35,"Which one was nervous?",c="muted")
chip(7.7,3,"the dog","acc",15,2); chip(7.7,1.1,"its","c5",15,1.4); arrow(7.7,1.5,7.7,2.6,"c5",3); label(7.7,.35,"Only one noun fits.",c="muted")
```

### Which form?

Take out the other person and listen: *Give it to Sam and (I / me)* → *Give it to **me***. So *Sam and me*.

- Subjects: *I, he, she, we, they, who*
- Objects: *me, him, her, us, them, whom*. Use these after a preposition: *between you and **me***.
- *Who* or *whom*: if *he* fits, use *who*. If *him* fits, use *whom*.
- *Myself* is only for when the subject is also *I* (*I hurt myself*) or for emphasis (*I baked it myself*). *Contact Ana or myself* is wrong.

```fig Cover the other person and your ear gives you the answer
view(0,12,0,4.4,500)
label(.5,3.5,"Give it to",a="start",s=18); label(3.5,3.5,"Sam and",a="start",s=18); label(5.9,3.5,"I / me ?","c3",a="start",b=True,s=18); arrow(4.3,2.9,4.3,2.2,"ink",2.5)
for y,w,c in ((1.5,"me.","c5"),(.5,"I.","bad")): label(.5,y,"Give it to",a="start",s=18); rect(3.4,y-.35,2.2,.7,"muted"); label(5.9,y,w,c,a="start",b=True,s=18); (yes if c=="c5" else no)(7.4,y)
label(8.2,1.5,"so: Sam and me","c5",a="start",b=True,s=15)
```

Why do so many people write *between you and I*? As children they said *me and Sam went* and were corrected to *Sam and I*. They learned "*I* is the polite one" and now use it everywhere. The form depends only on the pronoun's job. If it does the action, use *I*. If something is done to it, or it follows a preposition, use *me*. Nobody says *Give it to I*, and adding Sam doesn't change that.

!!! ex "Who or whom?"
    - *The woman ___ called is my aunt.* She called. *She* fits, so *who*.
    - *The woman ___ I called is my aunt.* I called her. *Her* fits, so *whom*.
    - *___ do you think will win?* You think *he* will win, so *who*. Ignore *do you think*.

    The *m* helps: *him* and *whom* both end in *m*.

### Clear reference

*When Mia met Rosa, **she** was nervous.* Who was? Replace the pronoun with a name. *This*, *it*, and *they* also need something definite: *They say it will rain* → *Forecasters say…*

Don't change person in the middle: *When **one** travels, **you** learn* → *When **you** travel, **you** learn*.

Singular *they* is widely accepted now, but on this test an option that rewrites the sentence to be clearly singular or plural is safest.

A pronoun must also match its noun in number. In *The company raised **their** prices*, a company is one thing, so write ***its** prices*. In *Each of the girls brought **her** ball*, *each* is singular.

Here's how to check any sentence. Circle the pronoun, draw a line back to the noun it replaces, and ask three things. Is there exactly one noun it could mean? Does it match in number? Is the noun really there? In *In the article, it says that prices rose*, there is no noun for *it*. Write *The article says that prices rose*.

### Adjective or adverb

Adjectives describe nouns, and adverbs describe verbs: *She drives **carefully***. After *is, seem, feel, look, taste*, use an adjective: *The soup tastes **good***. *Well* is the adverb of *good*. Use *-er* or *more* for two, *-est* or *most* for three or more.

Why do *is*, *seem*, and *taste* take an adjective? These verbs don't describe an action here. They work like an equals sign: *the soup = good*. The word describes the soup, which is a noun. Compare *He looked angry* (describes him) with *He looked angrily at the dog* (describes how he looked). *I feel badly* would mean that your fingers don't work well.

Don't use two comparisons at once: *more better* and *most fastest* are both wrong.

### Words often confused

| | |
|---|---|
| affect (verb), effect (noun) | Rain *affects* crops. Rain has an *effect*. |
| its, it's | *its* shows ownership, *it's* = it is |
| than, then | *than* compares, *then* is time |
| fewer, less | *fewer* books (you can count them), *less* water |
| between, among | two, more than two |
| accept, except | receive, leaving out |
| principal, principle | head of a school (or main), rule |
| imply, infer | the speaker implies, the listener infers |
| lie, lay | you *lie* down, you *lay* something down |
| who, which, that | people, things |

```fig Count it, and it's "fewer". Measure it, and it's "less".
view(0,12,0,4.4,500)
for i in range(5): c=("acc","c2","c5","c3","c4")[i]; rect(1+.6*i,1.3,.5,2+.3*(i%2),c if i<3 else "muted",solid=i<3,rx=2)
label(2.5,.7,"fewer books","acc",b=True,s=17)
for X,h in ((7.2,1.9),(9.7,.8)): rect(X,1.3,1.5,h,"acc",rx=0); seg(X,1.3,X,3.7); seg(X+1.5,1.3,X+1.5,3.7); seg(X,1.3,X+1.5,1.3)
arrow(8.85,2.4,9.55,2.4,"ink",2.5); label(9.2,.7,"less water","acc",b=True,s=17)
```

Swapping tests for the hardest pairs:

- *Affect* or *effect*: put in *influence*. If it fits, you want the verb *affect*. If *result* fits, you want the noun *effect*.
- *Then* or *than*: if you're comparing, use *than*. Both *than* and *compare* have an *a*.
- *Lie* or *lay*: put in *place*. If it fits, use *lay*: *Lay the book down.* People lie and hens lay, because eggs are what gets put down. The confusing part is that the past of *lie* is *lay*: *Yesterday I lay in bed.*
- *Fewer* or *less*: if you can put a number in front, use *fewer*. An exception is time, money, and distance taken as one amount: *less than five miles*.

### Idioms and wordiness

Some words go together by custom: *different **from***, *capable **of***, *prefer X **to** Y*, *regard **as***. Cut repeats: *return ~~back~~*, *~~past~~ history*, *the reason is ~~because~~ **that***.

!!! ex "Cutting the extra words"
    | Wordy | Better | Why |
    |---|---|---|
    | due to the fact that | because | five words for one |
    | each and every | each | both mean the same |
    | in my opinion, I think | I think | says it twice |
    | at 6 a.m. in the morning | at 6 a.m. | *a.m.* already says it |
    | combine together | combine | it can't be done apart |

    When two options mean the same and both are correct, the shorter one is usually the answer. But don't choose a short one that drops part of the meaning.

!!! trap "Its and it's"
    Read it as *it is*. *The dog wagged it is tail* makes no sense, so there's no apostrophe.

This one is confusing because apostrophes usually *do* show ownership: *the dog's tail*. But no possessive pronoun has one: *his, hers, ours, theirs, its*. You would never write *hi's*. In *it's*, the apostrophe marks missing letters, as in *don't*.

---quiz
Q: Choose the correct pronoun. The principal gave the award to Dana and ___.
* I
*= me
* myself
* she
E: Take out Dana: *gave the award to me*.
Q: Which underlined part has an error? The new schedule will <u>effect</u> everyone <u>who</u> rides the bus, <u>especially</u> those <u>who</u> live far away.
*= effect
* who (first)
* especially
* who (second)
E: A verb is needed, so it's *affect*.
Q: Which sentence is clear and correct?
* When the vase hit the table, it broke.
* Jorge told Luis that he had won.
*= When Ava called Nina, Ava was already at the station.
* They say on the news that taxes will rise.
E: In the first, *it* could be the vase or the table. In the second, *he* could be either person. In the fourth, *they* refers to nobody in particular.
Q: Choose the correct word. There were ___ cars on the road than usual.
* less
*= fewer
* lesser
* least
E: Cars can be counted.
Q: Which underlined part has an error? The company <u>has</u> raised <u>it's</u> prices <u>more</u> this year <u>than</u> last year.
* has
*= it's
* more
* than
E: *It's* means *it is*. Ownership is *its*.
Q: Choose the best version. <u>The reason she left is because</u> she found a better job.
* The reason she left is because
* The reason why she left is because
*= She left because
* She left due to the fact that
E: *Reason* and *because* say the same thing twice. The shortest correct version is best.
Q: Choose the correct sentence.
* The violin sounds beautifully.
*= The violin sounds beautiful.
* She plays the violin beautiful.
* She plays the violin good.
E: *Sounds* links the subject to a description, so it takes an adjective. *Plays* takes an adverb: *beautifully* or *well*.
Q: Choose the correct word. ___ did the committee choose?
* Who
*= Whom
* Whose
* Which one's
E: The committee chose *him*, so use *whom*. (In everyday speech *who* is common.)

=== punctuation | Commas, semicolons, apostrophes, and capitals
tests: 5723:II
sum: Every punctuation mark has a job. If you can't name the job, leave it out.

```fig Read punctuation like road signs
view(0,12,0,4.2,480)
def dia(x,c): solid([(x-1.2,2.8),(x,4),(x+1.2,2.8),(x,1.6)],c)
dia(1.5,"c4"); label(1.5,2.85,",",c="on4",b=True,s=40)
solid([(3.4,3.9),(5.6,3.9),(4.5,1.8)],"c2"); label(4.5,3.2,";",c="on",b=True,s=32)
rect(6.5,1.9,2,1.9,"acc",rx=6); label(7.5,2.9,":",c="on",b=True,s=40)
solid([(10.5+1.25*cos(radians(22.5+45*k)),2.8+1.25*sin(radians(22.5+45*k))) for k in range(8)],"bad"); label(10.5,3.1,".",c="on",b=True,s=46)
for x,a,b in ((1.5,"Slow down","inside a sentence"),(4.5,"Yield: another","full sentence comes"),(7.5,"Look ahead: the","list or reason comes"),(10.5,"Stop: the","sentence is over")): lines(x,.75,[a,b],b=False,s=12)
```

### Commas

1. **Before** *and, but, or, so…* when it joins two complete sentences: *I called, but nobody answered.* No comma in *I called and left a message*, because the second part has no subject.
2. **After an opening phrase or clause:** *After the game, we ate.*
3. **Around extra information:** *My brother, who lives in Ohio, is visiting.* Use two commas, one on each side. If the information is needed to know which one you mean, use none: *Students who study pass.*
4. **Between items in a list:** *red, white, and blue.*
5. **Between adjectives** if you could say *and*: *a long, difficult day*.

How can you tell extra information from needed information? Take it out and see what happens to the meaning. *My brother is visiting* says the same thing with less detail, so *who lives in Ohio* was extra. But *Students pass* isn't what *Students who study pass* means. The phrase tells you *which* students, so it's needed, and it gets no commas.

Commas around extra information are like parentheses. You would never open a parenthesis and forget to close it.

**Never** put a single comma between a subject and its verb: ✗ *The man in the red coat, is my uncle.*

```fig Lift out the part between the commas. If the meaning holds, both commas are right.
view(0,12,0,4.6,500)
label(.5,1.2,"My brother",a="start",b=True,s=18); label(6.7,1.2,"is visiting.",a="start",b=True,s=18); label(3.05,1.15,",","c2",b=True,s=30); label(6.35,1.15,",","c2",b=True,s=30); rect(3.3,.8,2.8,.8,"muted",solid=False); box(3.1,2.7,3.3,.9,"who lives in Ohio","c2",s=16); arrow(4.7,1.7,4.7,2.6,"c2",3); label(7,3.15,"extra information","c2",a="start",b=True,s=14)
```

Why not between subject and verb? They are the two halves of one thought, and a comma would pull them apart. People put one there because they'd pause for breath in a long sentence. But commas mark structure and not breathing. Two commas around an extra phrase are fine: *The man, who wore a red coat, is my uncle.* A single one isn't.

### Semicolon and colon

- A **semicolon** joins two complete sentences that are closely related. It also separates list items that already have commas: *Paris, France; Rome, Italy; and Bern, Switzerland*.
- A **colon** comes after a complete sentence and introduces a list, an explanation, or a quotation. ✗ *We need: eggs and milk.* ✓ *We need two things: eggs and milk.*

A quick test for each mark:

- **Semicolon:** could you put a period there instead? If not, the semicolon is wrong. *Although it rained; we went* fails, because *Although it rained* can't stand alone.
- **Colon:** could you stop right before it and have a full sentence? *We need* fails. *We need two things* passes.
- **Dash:** marks a sharp break or an aside: *The answer—if there is one—can wait.* Like commas, dashes around an aside come in pairs.

!!! ex "Fixing one sentence"
    *The trip has three stops, Dover, Trenton, and Camden.* Everything before the first comma is a complete sentence, and a list follows that explains *three stops*. So use a colon: *The trip has three stops: Dover, Trenton, and Camden.*

### Apostrophes

| Ownership | Form |
|---|---|
| one owner | the dog's bowl, James's car |
| plural that ends in *s* | the dogs' bowls |
| plural that doesn't | the children's books |

Never use an apostrophe to make a plural: ✗ *apple's for sale*. The words *its, hers, ours, theirs, whose* have none.

```fig Find the owner first, then put the apostrophe right after it
view(0,12,0,4.6,500)
for X,n,o,t in ((2,1,"dog","the dog's bowl"),(6,2,"dogs","the dogs' bowls"),(10,2,"children","the children's books")):
    for i in range(n): person(X+(i-(n-1)/2)*1,2.5,1.2,"c5") if o=="children" else (ell(X+(i-(n-1)/2)*1.3,2.95,.42,.45,"c2",fill=True),[ell(X+(i-(n-1)/2)*1.3+s*.42,3.05,.13,.35,"c2",fill=True) for s in (-1,1)],[disc(X+(i-(n-1)/2)*1.3+s*.15,3.05,.05,"ink") for s in (-1,1)],disc(X+(i-(n-1)/2)*1.3,2.82,.08,"ink"))
    label(X,1.6,"owner: "+o,"muted",b=True,s=13); label(X,.8,t,"acc",b=True,s=17)
```

Work in two steps and it always comes out right. First write the owner, completely spelled: *dog*, *dogs*, *children*, *James*. Then add the ending after it: *'s*, or only an apostrophe if the owner is a plural ending in *s*. The mistake *childrens'* comes from putting the apostrophe by habit at the end. The owner is *children*, so it's *children's*.

If two people share one thing, mark only the second: *Ana and Ben's car*. If each has their own, mark both: *Ana's and Ben's cars*.

### Capitals

Capitalize names of particular people, places, days, months, languages, and titles before a name: *Mayor Ruiz*, but *the mayor*. *Lake Erie*, but *the lake*. *My mother*, but *Hello, Mother*. Directions are lower-case (*drive north*) unless they name a region (*the North*). Seasons are lower-case.

!!! trap "Essential or extra"
    *My sister Ana* (I have several sisters) and *my sister, Ana,* (I have one) are both correct, with different meanings.

The commas answer the question "Do I need the name to know who you mean?" With several sisters, you need it, so there are no commas. With only one, *my sister* was already enough, and *Ana* is a bonus. On the test, look at the rest of the passage to find out how many there are.

---quiz
Q: Which sentence is punctuated correctly?
* The students, who finished early left the room.
* The students who finished early, left the room.
*= The students who finished early left the room.
* The students who, finished early, left the room.
E: "Who finished early" tells which students, so it's essential and takes no commas.
Q: Which sentence is punctuated correctly?
* I bought: pens, paper, and tape.
*= I bought three things: pens, paper, and tape.
* I bought three things; pens, paper, and tape.
* I bought three things, pens, paper, and tape.
E: The words before a colon must form a complete sentence. A semicolon needs a complete sentence on both sides.
Q: Choose the correct form. The two ___ reports disagree.
* scientist's
*= scientists'
* scientists
* scientists's
E: There are two scientists, and the plural ends in *s*, so the apostrophe goes after it.
Q: Which underlined part has an error? <u>In the spring,</u> my family visited <u>the Rocky mountains</u> <u>and</u> <u>Lake Louise</u>.
* In the spring,
*= the Rocky mountains
* and
* Lake Louise
E: *Mountains* is part of the name: *the Rocky Mountains*. *Spring* is correctly lower-case.
Q: Which sentence needs no change?
* She opened the letter, and read it aloud.
*= She opened the letter and read it aloud.
* She opened the letter; and read it aloud.
* She opened, the letter and read it aloud.
E: "Read it aloud" has no subject of its own, so there's no comma before *and*.
Q: Which sentence is punctuated correctly?
* The museum which opened in 1920, is closed.
* The museum, which opened in 1920 is closed.
*= The museum, which opened in 1920, is closed.
* The museum which, opened in 1920 is closed.
E: Extra information needs a comma on both sides.
Q: Choose the correct version. <u>Its unusual for a bird to leave it's nest</u> so early.
* Its unusual for a bird to leave it's nest
* Its unusual for a bird to leave its nest
* It's unusual for a bird to leave it's nest
*= It's unusual for a bird to leave its nest
E: *It is* unusual, and the nest belongs to the bird.

=== research-skills | Research, sources, and citation
tests: 5723:II
sum: Judge a source by who made it, why, when, and what evidence it gives. Then say exactly where you got each idea.

### Judging a source

- **Author:** what expertise?
- **Purpose:** to inform, or to sell or persuade?
- **Date:** recent enough for the topic? For a new technology, five years is old. For a letter from 1863, old is the point.
- **Evidence:** does it name its own sources?
- **Relevance:** reliable but off the topic is still no use.

A website ending in .gov or .edu is usually more reliable than a personal blog, but check the author anyway.

Why do these five matter? You usually can't check a claim yourself, so you check whether the source is in a position to know it and has a reason to be honest. A company's study of its own product might be correct, but it has something to gain. That's a reason to look for a second source and not proof that the first is wrong.

!!! ex "Comparing sources"
    Question: *Does later school start time improve attendance?*

    | Source | Verdict |
    |---|---|
    | A 2021 journal article that compares 30 districts | strongest: expert, recent, shows its data |
    | A newspaper story about that study | useful, but go to the study itself |
    | A mattress company's blog | has something to sell |
    | A 1974 book on school buses | too old, and off the topic |

### Primary and secondary

A **primary** source comes from the time or the event: a diary, a photo, raw data, a law, an interview. A **secondary** source discusses it: a textbook, a biography, a review article. The same work can be either. A 1950s textbook is a primary source for a study of 1950s teaching.

```fig Primary sources come straight from the event. Secondary sources look back at it.
view(0,10,0,4)
disc(1.1,2,1.05,"c4"); lines(1.1,2,["The","event"],"on4",b=True,s=15)
arrow(2.2,2,2.9,2,"ink",3); box(2.9,.6,3,2.8,"","acc"); label(4.4,3,"Primary",c="acc",b=True,s=15); lines(4.4,1.75,["diary, photo","raw data, law","interview"])
arrow(5.9,2,6.8,2,"ink",3); box(6.8,.6,3.1,2.8,"","c3"); label(8.35,3,"Secondary",c="c3",b=True,s=15); lines(8.35,1.75,["textbook","biography","review article"])
```

To decide which kind a source is, ask two things: *What am I studying?* and *Was this made by the thing I'm studying, or by someone looking at it?* If you study the Civil War, a soldier's letter is primary and a 2015 history book is secondary. If you study how historians in 2015 wrote about the war, that book becomes primary.

Primary sources aren't automatically more truthful. A soldier may exaggerate. They're valuable because they're direct, and secondary sources are valuable because they compare many views.

### Search

Start with a question narrow enough to answer. "Pollution" is too broad. "How has lead in Newark's drinking water changed since 2016?" can be answered. Use key words, then follow the sources that good articles cite.

```fig Narrow the topic until one paper could answer it
view(0,12,0,4.8,500)
for i,(t,w,c) in enumerate((("pollution",9.5,"bad"),("water pollution",7.9,"c2"),("lead in drinking water",6.3,"c3"),("lead in Newark's water since 2016",5.9,"c5"))): y=3.8-1.1*i; rect(5-w/2+.2,y,w,.85,c,solid=False,rx=10); label(5.2,y+.42,t,b=True,s=14)
label(10.2,4.2,"too broad","bad",a="start",b=True,s=13); label(8.4,.9,"can be answered","c5",a="start",b=True,s=13)
```

How do you narrow a topic? Add *who*, *where*, *when*, or *what aspect* until it fits. *Sleep* → *sleep and students* → *sleep and high school students' grades* → *How does starting school after 8:30 affect high school students' grades?*

Databases understand simple commands. *AND* narrows (both words must appear), *OR* widens (either one), and *NOT* removes. Quotation marks keep a phrase together: *"start time"*.

### Citations

A book entry needs the author, title, publisher, and year. An article needs the author, article title, journal, volume and issue, year, and pages. For a website, add the site name, the URL, and often the date you visited.

Citations do two jobs. They give credit, and they let a reader find your source and check it. That tells you what to include: whatever someone needs to find the exact page you used. For an article, the volume and page lead them to it. A website can change, so you give the date you saw it.

### Using sources honestly

- **Quote:** exact words in quotation marks, with a citation.
- **Paraphrase:** your own words *and* sentence structure, **still with a citation**.
- **Common knowledge** (water freezes at 0°C) needs none.

Changing a few words of the original is plagiarism, even with a citation, if you don't mark the borrowed words.

```fig Three honest ways to use a source, and one that isn't
view(0,12,0,4.6,500)
for i,(t,u,v,c,ok) in enumerate((("quote","“exact words”","+ citation","c5",1),("paraphrase","your own words","+ citation","c5",1),("common fact","ice melts at 0°C","no citation","c5",1),("a few words|changed","no quote marks","even if cited","bad",0))): X=.25+2.95*i; rect(X,1.1,2.7,3.1,c,solid=False); lines(X+1.35,3.5,t.split("|"),c,b=True,s=15); label(X+1.35,2.4,u,s=13); label(X+1.35,1.75,v,b=True,s=13); (yes if ok else no)(X+1.35,.6)
```

!!! ex "Original, copied, and paraphrased"
    Original: *"The canal cut the cost of moving grain by nine-tenths and turned a small port into a city."*

    - **Plagiarism:** The canal cut the price of moving grain by nine-tenths and made a small port a city (Hale). *The sentence is the author's with a few words swapped.*
    - **Quotation:** Hale writes that the canal "turned a small port into a city."
    - **Paraphrase:** According to Hale, grain became about 90 percent cheaper to ship once the canal opened, and the port grew rapidly as a result.

    To paraphrase honestly, read the passage, look away, and say it aloud to someone. Write down what you said, then compare it with the original. If you look at the sentence as you write, you'll copy its shape.

!!! trap "The best source for this question"
    Several options may be good sources. Choose the one that answers *this* question most directly.
---quiz
Q: A student is writing about daily life for soldiers in the Civil War. Which is a primary source?
* A 2015 biography of a general
* An encyclopedia article on the war
*= Letters that a soldier wrote home in 1863
* A film made in 1990
E: It was written by a participant at the time.
Q: Which source would be most reliable for current information on side effects of a medicine?
* A blog post by a patient
* An advertisement by the company that makes it
* A 1998 medical encyclopedia
*= A recent page from the National Institutes of Health
E: It is expert, current, and isn't trying to sell anything.
Q: Which of these needs a citation?
* Your own opinion of a novel
* The fact that Trenton is the capital of New Jersey
*= A researcher's idea that you put into your own words
* A result from a survey you carried out yourself
E: Paraphrasing changes the words, but the idea still belongs to someone else.
Q: Which research question is the most suitable for a five-page paper?
* What is education?
* Did a school in Ohio open in 1954?
*= How did a later start time affect attendance in one Seattle high school?
* What is the history of all schools in the United States?
E: It's narrow enough to cover, and it needs evidence and analysis. The second is answered in one word.
Q: > Alvarez, M. "Bees in the City." *Urban Ecology*, vol. 12, no. 3, 2021, pp. 45–60.

In this citation, what is *Urban Ecology*?
* The author
* The article's title
*= The journal in which the article appeared
* The publisher of a book
E: The article's title is in quotation marks. The volume, issue, and page numbers show that it comes from a journal.
Q: A student is writing about how cities can reduce flooding. Which source is reliable but not relevant?
* A city engineer's report on storm drains
*= A geologist's article on how volcanoes form
* An anonymous post about flooding
* A study of parks that absorb rainwater
E: The geologist is an expert, but on a different subject. The anonymous post is relevant but not reliable.

=== revising-text | Revising a passage
tests: 5723:I
sum: Read the sentences before and after, because the best choice depends on what the paragraph is doing.

In revision-in-context questions you get a draft with numbered sentences and choose the best change. Read the whole draft first.

### What to look for, in order

```fig Work from the big problems down to the small ones. There's no point in repairing a sentence you'll delete.
view(0,10,0,5.2)
for i,(t,q) in enumerate((("Focus","Does it belong?"),("Order","Does it follow?"),("Transition","Does the link fit?"),("Clarity","Is it the shortest clear version?"),("Tone","Does it match the piece?"),("Grammar","Is it correct?"))):
    x=.55*i; y=4.3-.82*i; rect(x,y,2.5,.68,("acc","acc","c3","c3","c5","c5")[i]); label(x+1.25,y+.34,t,c="on",b=True); label(x+2.75,y+.34,q,a="start",s=13)
```

!!! ex "A short draft, revised"
    > (1) Community gardens do more than grow food. (2) In Camden, neighbors who had never spoken now meet there every week. (3) Tomatoes come from South America. (4) This shows that a shared task can build trust.

    - **Focus:** sentence 3 is true and even about gardening, but the paragraph is about *people meeting*. Delete it.
    - **Order:** with 3 gone, *This* in sentence 4 points back to the neighbors who now meet. Before, it seemed to point to tomatoes.
    - **Clarity:** *This shows* could be *Their weekly meetings show*, so that nobody has to guess.

    One deletion fixed two problems. That's why you work from large to small.

1. **Focus.** Does the sentence belong? If it doesn't support the paragraph's main point, delete it, even if it's interesting.
2. **Order.** Does each sentence follow from the one before? Watch *this*, *such*, and *these*, which must point back to something.
3. **Transition.** Does the linking word match the relationship?
4. **Clarity and length.** Use the shortest version that keeps the full meaning.
5. **Tone.** Don't put slang in a formal piece, or stiff language in a friendly one.
6. **Grammar.**

### Combining sentences

*The bridge was old. The bridge was narrow. The city replaced it.* → *Because the bridge was old and narrow, the city replaced it.* The best combination shows how the ideas are related and repeats nothing.

```fig Three choppy sentences become one, and now you can see why the city acted
view(0,12,0,4.6,500)
for i,t in enumerate(("The bridge was old.","The bridge was narrow.","The city replaced it.")): rect(.3,3.3-1.15*i,3.9,.85,("acc","acc","c2")[i],solid=False); label(2.25,3.72-1.15*i,t,s=14); arrow(4.35,3.72-1.15*i,5.5,2.85-.3*i,"ink",2)
rect(5.7,1.7,6,1.7,"c5",solid=False); lines(8.7,2.55,["Because the bridge was old and","narrow, the city replaced it."],b=True,s=14)
```

How do you choose how to combine? Name the relationship, then use the word for it: a cause (*because*), a contrast (*although*), a time (*when*), or extra detail (*which*). Using *and* for everything is correct grammar, but it leaves the reader to work out the connection: *The bridge was old and the city replaced it.*

### Precise words

*The thing had a bad effect on a lot of people* → *The closure left 300 workers without jobs.* Choose the option that says what happened to whom.

Vague words to watch for are *thing, stuff, very, a lot, good, bad,* and *aspect*. Ask "which one?", "how many?", or "how do you know?" and put in the answer. *The meeting went very badly* could become *Half the members walked out of the meeting.* The second one lets the reader decide that it went badly.

### Active and passive

*The ball was thrown by Sam* → *Sam threw the ball*. Active is usually better. Passive is right when nobody knows or cares who did it: *My car was stolen.*

To spot the passive, look for a form of *be* plus a past form (*was thrown, were told, has been closed*), and ask whether you could add *by someone*. It isn't a grammar mistake. It's a choice about what comes first. Science writing often uses it because the result matters more than the person: *The samples were heated to 90°C.* It's a poor choice when it hides who is responsible: *Mistakes were made.*

### Topic and closing sentences

A topic sentence covers the paragraph and no more. A closing sentence should finish the idea without a new subject.

```fig In the active version, the doer comes first and the sentence gets shorter
view(0,12,0,4.4,500)
for y,L,t in ((3,(("The ball","c2",2.1),("was thrown by","muted",3.1),("Sam.","acc",1.3)),"passive"),(1,(("Sam","acc",1.2),("threw","muted",1.5),("the ball.","c2",2.1)),"active")):
    x=2.6; label(2.2,y,t,a="end",b=True,s=15)
    for w,c,k in L: chip(x+k/2,y,w,c,16,k); x+=k+.15
    label(x+.25,y,"6 words" if y==3 else "4 words",a="start",s=14,b=True)
arrow(8.4,2.55,3.4,1.5,"acc",2.5); arrow(3.7,2.55,6.3,1.5,"c2",2.5)
```

To write or choose a topic sentence, list what each sentence in the paragraph is about, and then find the one idea that covers them all. If the sentences are about a garden's cost, its water use, and the time it takes, then *Starting a garden takes more planning than people expect* covers them. *Gardens are beautiful* covers none of them, and *Planning matters in life* covers too much.

!!! trap "Correct isn't always best"
    Several options may be grammatical. The answer is the one that's clearest *and* fits the paragraph.

So don't stop at the first option without an error. Compare the ones that are left, and ask, "Which makes this paragraph easier to follow?" If the question states a goal, such as "to emphasize the cost", choose the option that meets *that* goal, even if you like another one better.

---quiz
Q: > (1) Community gardens do more than supply vegetables. (2) They give neighbors a reason to meet. (3) Tomatoes are originally from South America. (4) In one city, streets near gardens reported fewer complaints about noise and litter.

Which sentence should be deleted?
* Sentence 1
* Sentence 2
*= Sentence 3
* Sentence 4
E: The paragraph is about what gardens do for a community. The origin of tomatoes doesn't support that.
Q: > (1) The city planned to close the pool. (2) Residents collected 4,000 signatures in a week. (3) The council voted to keep it open.

Which word is best at the beginning of sentence 3?
* Similarly,
*= As a result,
* For example,
* Nevertheless,
E: The vote followed from the signatures.
Q: Which is the best way to combine these sentences? *The library has a new wing. The wing opened in May. It has study rooms.*
* The library has a new wing, and it opened in May, and it has study rooms.
* The library has a new wing, it opened in May with study rooms.
*= The library's new wing, which opened in May, has study rooms.
* Opening in May, the study rooms are in the library's new wing.
E: It makes one main point and tucks the date inside. The second is a comma splice, and the last says that the study rooms opened in May.
Q: > The results of the trial were good. The new drug lowered blood pressure in most patients.

Which replacement for *were good* is the most precise?
* were really good
* were nice
*= exceeded those of the standard treatment
* were what people wanted
E: It says how they were good and compared with what.
Q: > Dear Members of the Board: I am writing about the proposed schedule. ______ Many parents work until six.

Which sentence best fits the blank, in a consistent tone?
* It's a total mess, honestly.
*= I am concerned that the earlier dismissal time will be difficult for families.
* You guys need to rethink this.
* Schedules are interesting things.
E: It is formal and leads to the reason in the next sentence.
Q: > (1) First, soak the beans overnight. (2) Then simmer them for an hour. (3) Drain them in the morning and rinse them well. (4) Add salt only at the end.

What is the best order?
* 1, 2, 3, 4
*= 1, 3, 2, 4
* 3, 1, 2, 4
* 1, 4, 3, 2
E: You drain in the morning after soaking overnight, and before cooking.
Q: Which version is the most concise without losing meaning?
* Due to the fact that it was raining, the game was postponed until a later time.
* The game was postponed to a later date because of the rain that was falling.
*= The game was postponed because of rain.
* The game was postponed.
E: *Postponed* already means moved to a later time. The last option loses the reason.
Q: > Wind farms have grown quickly in the last decade. ______ One turbine can now power about 1,500 homes.

Which sentence best connects the two?
* Some people dislike how they look.
* Coal was once the main source of power.
*= One reason is that turbines have become much more powerful.
* Wind is caused by differences in air pressure.
E: The last sentence gives a figure for a turbine's power, so the sentence before it should introduce that idea.
Q: Which topic sentence best fits a paragraph that describes how a town repaired its park, trained volunteers, and started weekly concerts?
* Parks are found in most towns.
* The concerts were held on Fridays.
*= With a few steady efforts, the town brought its neglected park back to life.
* Volunteers are important in every community.
E: It covers all three actions. The others are too broad or only one detail.

=== argumentative-essay | The argumentative essay
tests: 5723:I
sum: Take one clear side in the first paragraph, give two developed reasons, answer one objection, and leave time to check.

You have 30 minutes. The prompt gives a statement, and you say how far you agree, with reasons and examples from your reading, experience, or observation. No outside facts are required. Which side you take doesn't affect the score.

### A plan for 30 minutes

| Minutes | Do |
|---|---|
| 0–5 | choose a side, list two reasons with one specific example each, and one objection |
| 5–25 | write four or five paragraphs |
| 25–30 | read it through and correct errors |

```fig Thirty minutes, drawn to scale
view(0,30,0,9.4,460,150)
for a,b,t,c in ((0,5,"Plan","c4"),(5,25,"Write four or five paragraphs","acc"),(25,30,"Check","c5")): rect(a+.1,5,b-a-.2,3,c,rx=6); label((a+b)/2,6.5,t,c="on4" if c=="c4" else "on",b=True)
for m in (0,5,25,30): seg(m,4.6,m,3.8,"ink"); label(m,2.6,str(m),b=True,a="start" if m==0 else "end" if m==30 else "middle",s=13)
label(15,1,"minutes",c="muted",s=13)
```

How do you choose a side quickly? Don't ask which side you believe. Ask for which side you can think of two *specific* examples in one minute. An essay is only as good as its examples, and nobody checks whether you agree with yourself.

!!! ex "Five minutes of planning"
    Prompt: *"Schools should require all students to do community service."*

    - **Side:** agree, if students can choose the work.
    - **Reason 1:** it builds skills that classes don't. *Example: my summer at a food bank, learning to run a schedule.*
    - **Reason 2:** it connects students with people they'd never meet. *Example: a class that visits a nursing home.*
    - **Objection:** forced service isn't real service. *Reply: reading is required too, and plenty of people come to love it.*

    That's five short lines, and the essay is already built.

### Structure

1. **Introduction:** the issue in a sentence or two, then your thesis. *Schools should teach personal finance because it prepares students for decisions they'll face at once and because many families don't discuss it.*
2. **Reason 1:** topic sentence, a specific example, and an explanation of how it supports the thesis.
3. **Reason 2:** the same.
4. **Objection and reply:** *Some say the day is already full. But a unit could replace part of an existing math course.*
5. **Conclusion:** say why it matters. Don't only repeat.

```fig Each paragraph has one job, and every one of them leans on the thesis
view(0,12,0,5.2,500)
rect(1.5,4.1,9,.85,"acc"); label(6,4.52,"Introduction: issue, then thesis","on",b=True,s=15)
for i,(t,u,c) in enumerate((("Reason 1","example + why","c5"),("Reason 2","example + why","c5"),("Objection","and your reply","c2"))): X=1.5+3.1*i; box(X,1.6,2.8,1.8,t,c,u,s=15); arrow(X+1.4,3.45,X+1.4,4.05,"ink",2.5)
rect(1.5,.3,9,.85,"acc"); label(6,.72,"Conclusion: why it matters","on",b=True,s=15)
```

A strong body paragraph has four parts:

1. **Point:** the reason, in one sentence.
2. **Example:** one specific case, with names, numbers, or details.
3. **Explanation:** *how* the example shows the point. This is the part people leave out.
4. **Link:** back to the thesis.

Why does the explanation matter so much? The reader can't see the connection in your head. "My cousin had three credit cards" is only a story until you say what it proves.

**Why include an objection?** A reader who disagrees is thinking of it anyway. If you ignore it, you seem not to have noticed. If you answer it, you look fair and your case is stronger. Choose a *real* objection. Knocking down a silly one convinces nobody.

### What separates a 4 from a 6

Scores go from 1 to 6 and depend on the overall quality. A 4 has a position and adequate support. A 6 has **insightful, well-developed** support, clear links between ideas, varied sentences, and few errors.

!!! ex "Developing an example"
    Thin: *Financial education is useful because people get into debt.*

    Developed: *My cousin signed up for three credit cards in his first month of college because each came with a free shirt. Nobody had told him what 27 percent interest means. One class period on how interest compounds would have cost his school less than those shirts cost him.*

```fig Thin examples stop at the first step. Strong ones climb all the way.
view(0,12,0,4.8,500)
for i,(t,u,c) in enumerate((("claim","debt is common","muted"),("who and when","cousin, month one","acc"),("detail","3 cards, 27 percent","acc"),("so what?","a lesson costs less","c5"))): X=.4+2.85*i; h=1+.75*i; rect(X,.3,2.75,h,c,solid=False,rx=2); label(X+1.37,h-.05,t,c if c!="muted" else "ink",b=True,s=15); label(X+1.37,h-.5,u,s=11.5)
label(1.8,1.9,"thin stops here","bad",b=True,s=13); arrow(1.8,1.7,1.8,1.38,"bad",2)
```

Look at what changed between the two. The thin version makes a claim about everyone. The developed one has a person (*my cousin*), a time (*first month of college*), a number (*three*, *27 percent*), a cause (*a free shirt*), and a last sentence that ties it to the thesis. None of it needed research.

**Varied sentences.** If every sentence has about 15 words, the writing drones. Follow a long sentence with a short one. It gets noticed.

### Practice prompts

Write for 30 minutes on each. Then score yourself with the list below.

- "Schools should require all students to do community service."
- "It is better to have broad knowledge of many subjects than deep knowledge of one."
- "Technology in the classroom does more harm than good."

**Self-check:** Is my position clear by the end of paragraph 1? Does every paragraph support it? Did I explain my examples, not just mention them? Did I deal with the other side? Are my sentences different in length?

!!! trap "Sitting on the fence"
    "There are good points on both sides" isn't a thesis. You can take a qualified position, such as *Yes, but only in high school*, as long as it's definite.

If you truly see both sides, say *when* each one is right: "Service should be required in high school, but not in elementary school, because…" That's a position someone could disagree with, and that's the test of a thesis. Nobody can disagree with "There are good points on both sides".

---quiz
Q: Which is the best thesis for an essay on whether schools should ban phones?
* Phones are a big topic in schools today.
* This essay will discuss phones in schools.
* There are advantages and disadvantages to phones.
*= Schools should ban phones during lessons because they divide attention and weaken conversation.
E: It takes a position and shows the reasons that will follow. The others announce or avoid a position.
Q: Which sentence best develops the claim "Community service teaches responsibility"?
* Responsibility is a very important quality.
* Many people agree with this.
*= When my class ran a food pantry, missing a shift meant that someone went without groceries, and we stopped missing shifts.
* Community service should be required.
E: It gives a specific example and shows how it led to responsibility.
Q: Why include an opposing view in an argumentative essay?
* To show that you haven't decided
* To make the essay longer
*= To answer a likely objection and make your position more convincing
* Because the essay must be neutral
E: Dealing with the best objection shows careful thinking. You still keep your own position.
Q: With five minutes left, you have finished two body paragraphs but no conclusion. What is the best use of the time?
* Start a third example
*= Write a short conclusion, then check for errors
* Rewrite the introduction
* Count the words
E: A finished essay with a brief ending scores better than one that stops suddenly.

=== source-based-essay | The source-based essay
tests: 5723:I
sum: Explain the issue using both sources, and credit each idea to its source. Don't argue your own side.

You have 30 minutes, with two short sources on one subject. You're asked to identify the **most important concerns** about the issue and explain **why they matter**, using information from both.

It differs from the argumentative essay in one main way: this is an **explanation**. Your opinion of who is right isn't asked for.

### A plan for 30 minutes

| Minutes | Do |
|---|---|
| 0–8 | read both sources, and note each one's main point and two useful details |
| 8–10 | find two or three concerns that *both* sources touch |
| 10–26 | write |
| 26–30 | check that each source is credited, and correct errors |

```fig Spend a third of the time before you write a word
view(-1.5,31.5,-2.2,6,500,170)
for a,b,t,c in ((0,8,"read","acc"),(8,10,"","c3"),(10,26,"write","c5"),(26,30,"check","c2")): rect(a,1.5,b-a,2.2,c,rx=0); label((a+b)/2,2.6,t,"on",b=True,s=15)
[label(v,.6,v,b=True,s=13) for v in (0,8,10,26,30)]; label(9,5,"choose 2 or 3 concerns","c3",b=True,s=13); seg(9,3.9,9,4.5,"c3"); label(15,-1,"minutes",s=13)
```

What counts as a *concern*? It's something at stake in the issue: cost, safety, fairness, health, privacy, or who gets to decide. A concern is usually wider than either author's position. Two writers who disagree about a new road may share the concern of safety, with one saying the road will reduce accidents and the other saying it will increase them.

!!! ex "From notes to concerns"
    | | Source A (Rivera) | Source B (Chen) |
    |---|---|---|
    | Cost | 40 new buses needed | a third of seats are empty now |
    | Fairness | rural students ride 70 minutes | — |
    | Sleep | teens start too early | sleep gains fade after a year |

    Cost and sleep have something in both columns, so they make the best paragraphs. Fairness appears in only one. You can mention it, but don't build a paragraph on it. Making this table takes about three minutes and gives you the whole outline.

### Organize by concern, not by source

Weak: paragraph 1 is about source A, and paragraph 2 is about source B. That's two summaries.

Strong: each paragraph takes one concern and brings the sources **together**.

```fig Every body paragraph draws on both sources
view(0,10,0,5)
for x,t,c in ((1.9,"Source A","acc"),(6.1,"Source B","c2")): rect(x,3.9,2.1,.9,c,rx=6); label(x+1.05,4.35,t,c="on",b=True,s=15)
for x in (.2,3.5,6.8): arrow(2.95,3.85,x+1.2,1.95,"acc",2.5); arrow(7.15,3.85,x+1.8,1.95,"c2",2.5)
for i,x in enumerate((.2,3.5,6.8)): rect(x,.3,3,1.6,"bg",rx=6); box(x,.3,3,1.6,"","c3"); lines(x+1.5,1.1,["Paragraph "+str(i+1),("one concern","a second concern","a third, if needed")[i]],s=13)
```

!!! ex "Synthesis"
    *A major concern is cost. Rivera estimates that the change would require 40 new buses, while Chen points out that the district already leaves a third of its seats empty (Chen). Together these suggest that the real question isn't how many buses there are but how they are scheduled.*

    The last sentence is the synthesis. It says something that neither source says alone.

```fig Synthesis: put two facts side by side and say what neither says alone
view(0,12,0,5,500)
box(.4,3.3,4.6,1.3,"Rivera","acc","40 new buses needed"); box(7,3.3,4.6,1.3,"Chen","c2","a third of seats are empty"); arrow(3.4,3.15,4.9,2.1,"acc",3); arrow(8.6,3.15,7.1,2.1,"c2",3); rect(2.2,.5,7.6,1.5,"c5"); lines(6,1.25,["The problem isn't the number of buses.","It's how they're scheduled."],"on",b=True,s=14)
```

Here is a pattern for a body paragraph:

1. Name the concern and say why people care about it.
2. Give what the first source says, with credit.
3. Give what the second source says, and show how it relates: *agrees, adds to, limits, contradicts*.
4. Say what the two together mean for the issue.

Words that connect sources do a lot of the work: *similarly*, *by contrast*, *this complicates*, *Chen's figures explain why*. If you could swap your two source sentences without changing anything, you've listed them and haven't yet connected them.

### Citing

Name the author or title in the sentence, or put it in parentheses. Do it for paraphrases too. Put quotation marks around any words you copy. Quote little: a few words at a time.

Useful verbs: *reports, argues, points out, warns, concedes, questions.* Choose one that fits. *Claims* sounds doubtful.

!!! ex "An introduction that explains and doesn't argue"
    *Districts across the country are debating whether high schools should start later. Although Rivera and Chen reach different conclusions, both point to the same two concerns: what a new schedule would cost, and whether students would really sleep more.*

    It names the issue, both sources, and the concerns to come. It doesn't say which author is right. *Schools should obviously start later* would be an opinion and belongs in the other essay.

### Self-check

- Did I use **both** sources?
- Is every borrowed idea credited?
- Does each paragraph explain why the concern matters, and to whom?
- Did I keep my own opinion out?

!!! trap "Leaving a source out"
    An essay that uses only one source can't get a high score, however well it's written.

Keep a simple tally as you write. Each body paragraph should name both authors at least once. If one name is missing, add a sentence that says what that source would say about this concern, even if it's only to note that the author says nothing about it: *Rivera doesn't address what happens after the first year.*

---quiz
Q: What is the main difference between the source-based essay and the argumentative essay?
* The source-based essay has no time limit
*= The source-based essay explains an issue from the sources and doesn't argue a personal position
* The source-based essay must be longer
* The argumentative essay must cite two sources
E: One explains and the other persuades. Each has 30 minutes.
Q: Which plan is best for a source-based essay on later school start times?
* A paragraph on source 1, then a paragraph on source 2
* Three paragraphs on the writer's own experience
*= A paragraph on students' health and a paragraph on family schedules, each using both sources
* One long quotation from each source
E: Organizing by concern lets you bring the sources together.
Q: Which sentence uses a source correctly?
* Teenagers' body clocks shift about two hours later.
*= According to Rivera, teenagers' body clocks shift about two hours later.
* Everyone knows that teenagers' body clocks shift.
* I believe that teenagers' body clocks shift.
E: The idea came from the source, so it needs credit even though it's paraphrased.
Q: Which sentence best synthesizes two sources?
* Rivera discusses cost. Chen discusses cost.
* Chen's article is better than Rivera's.
*= Although Rivera stresses the cost of new buses and Chen the empty seats on old ones, both see scheduling as the key problem.
* Rivera says that 40 buses are needed.
E: It relates the two sources to each other and draws out what they share.
