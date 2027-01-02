=== scientific-method | How science works
tests: 5442:I
sum: A scientific idea must be testable, and it stays only as long as the evidence supports it.

Science starts with a question that evidence can answer. "Which soil grows taller beans?" can be tested. "Which flower is prettiest?" can't.

### A fair test

- **Independent variable:** the one thing you change.
- **Dependent variable:** what you measure.
- **Controlled variables:** everything you keep the same.
- **Control group:** gets no treatment, so you have something to compare with.

!!! ex "Beans and fertilizer"
    Change the amount of fertilizer (independent). Measure the height after 3 weeks (dependent). Keep the water, light, soil, and seed type the same (controlled). One group gets no fertilizer (control group). Use several plants in each group, because one plant might be unusual.

If you change two things at once, you can't tell which one caused the result.

```fig Only the fertilizer changes. Sun, water, soil, and seed are the same for every pot.
view(0,12,0,5,500)
for k,(h,t) in enumerate(((1.1,"none"),(1.8,"5 g"),(2.3,"10 g"))):
    X=3+3.3*k; solid([(X-.6,1.6),(X+.6,1.6),(X+.45,.75),(X-.45,.75)],"c2"); seg(X,1.6,X,1.6+h,"c5",w=4); [ell(X+.3*s,1.75+j,.28,.13,"c5",fill=True) for j in (.5,1,1.5,2) if j<h for s in (1,-1)]; disc(X,1.7+h,.17,"c5"); label(X,.35,t,"acc",b=True,s=15)
    seg(X+1,1.6,X+1,1.6+h,"c3",w=2); seg(X+.88,1.6,X+1.12,1.6,"c3"); seg(X+.88,1.6+h,X+1.12,1.6+h,"c3")
label(1.9,.35,"you change:","acc",a="end",b=True,s=12); label(1.9,2.5,"you measure:","c3",a="end",b=True,s=12); label(3,3.45,"control group",b=True,s=13)
```

Why does changing two things spoil the test? Suppose the beans with fertilizer also get more water, and they grow taller. It could be the fertilizer, the water, or both, and nothing in your results can tell you which. Keeping everything else the same leaves only one explanation.

The control group answers a different question: *what would have happened anyway?* Beans grow without fertilizer too. If you don't know how much, you can't say how much the fertilizer added.

!!! ex "Find the flaw"
    A student tests whether music helps people remember words. Ten friends study a list with music in the morning. Another ten study it in silence after lunch. The music group remembers more.

    - Independent variable: music or silence. Dependent variable: words remembered.
    - Flaw: the time of day changed too. Maybe people simply remember better in the morning.
    - Repair: test both groups at the same time, and decide by chance who goes in which group.

### Words that mean something special

| Word | In science |
|---|---|
| Hypothesis | a testable explanation or prediction |
| Theory | a broad explanation supported by a great deal of evidence, such as cell theory |
| Law | a description of a pattern, often an equation, such as the law of gravity |
| Model | a simplified version used to explain or predict |

A theory doesn't grow up to become a law. A law says **what** happens and a theory says **why**.

An example makes the difference clear. The *law* of gravity lets you calculate how hard two masses pull on each other. It doesn't say why masses pull at all. Einstein's *theory* explains that mass bends space and time. Both are well supported, and they do different jobs.

A good hypothesis must be **falsifiable**: some result could show that it's wrong. "Plants grow taller with more light" could fail. "Plants grow as much as they're meant to" can't fail, because any height would fit it, so it tells you nothing.

### Accuracy and precision

**Accurate** means close to the true value. **Precise** means that repeated measurements are close to each other. A scale that always reads 2 grams too high is precise but not accurate. That is a **systematic error**, and repeating the measurement won't remove it. **Random errors** scatter both ways, and averaging many trials reduces them.

```fig Accuracy is about the bull's-eye. Precision is about the grouping.
view(0,12,0,4,480)
for X,a,b,pts in ((1.5,"accurate","and precise",((-.1,.12),(.14,.05),(-.02,-.14),(.1,-.1))),(4.5,"precise,","not accurate",((.72,.72),(.9,.62),(.8,.9),(.95,.82))),(7.5,"accurate on average,","not precise",((-.7,.5),(.75,.35),(.05,-.95),(-.1,.1))),(10.5,"neither","",((-.9,-.3),(.1,-.95),(-.5,-.85),(.6,-.3)))):
    for r,c in ((1.3,"acc"),(.87,"bg"),(.43,"bad")): disc(X,2.5,r,c)
    for p in pts: disc(X+p[0],2.5+p[1],.13,"c4","ink")
    lines(X,.55,[a,b] if b else [a],b=True,s=12)
```

```fig Averaging many readings cancels random error. It can't cancel a scale that always reads 2 g high.
view(44.5,57,-.9,3.6,500,190)
for y,t,V in ((2.3,"random",(47.6,48.4,49,49.5,50.1,50.6,51.2,51.9,52.4)),(.7,"systematic",(51.7,51.9,52.1,52.3))): seg(47,y,54,y,"muted",w=1.5); [disc(v,y,.13,"c2" if y<1 else "acc") for v in V]; label(46.7,y,t,a="end",b=True)
seg(50,-.1,50,3,"c5",w=2.5); label(50,3.25,"true mass: 50 g","c5",b=True); label(54.3,2.3,"average 50","acc",a="start",b=True,s=13); label(54.3,.7,"average 52","c2",a="start",b=True,s=13); [label(v,-.5,v,s=12) for v in (48,50,52,54)]
```

!!! ex "Which kind of error?"
    The true mass is 50.0 g.

    | Scale | Readings | Verdict |
    |---|---|---|
    | A | 52.0, 52.1, 52.0 | precise, not accurate: a systematic error |
    | B | 48.5, 51.6, 49.9 | average 50.0, so accurate on average but not precise |
    | C | 50.0, 50.1, 49.9 | both |

    Scale A can be repaired by resetting it to zero, or by subtracting 2 from each reading. More trials won't help, because every one is wrong in the same direction. Scale B is helped by more trials, because high and low readings cancel.

Scientists publish their methods so that others can repeat the work (**replication**) and experts can check it (**peer review**). Ideas change when better evidence appears. That's a strength.

!!! trap "Only a theory"
    Students use "theory" to mean a guess. In science it's the strongest kind of explanation.

The same gap shows up in daily speech: "I have a theory about who ate the cake" means a hunch. A useful classroom answer is to ask what scientists call an untested idea (a *hypothesis*) and then list what a theory has behind it: many tests, by many people, over many years.

---quiz
Q: A student tests how temperature affects how fast sugar dissolves. What is the dependent variable?
* The temperature of the water
* The amount of sugar
*= The time the sugar takes to dissolve
* The size of the beaker
E: The dependent variable is what you measure. Temperature is what you change, and the others should be kept the same.
Q: Which statement best describes a scientific theory?
* An educated guess that hasn't been tested
*= An explanation supported by many kinds of evidence
* A law that hasn't been proved yet
* A fact that can never change
E: Theories explain, and they can be revised when new evidence appears.
Q: A balance gives 10.42 g, 10.41 g, and 10.42 g for a mass that is really 10.00 g. How would you describe the results?
* Accurate and precise
* Accurate but not precise
*= Precise but not accurate
* Neither accurate nor precise
E: They agree with each other but are all too high, which suggests a systematic error.
Q: A student grows one group of plants in sunlight with fertilizer and another in shade without fertilizer. What is wrong with the design?
* There is no dependent variable
*= Two variables were changed at once
* Plants can't be used in experiments
* The hypothesis is missing
E: If the groups differ, it could be because of the light or the fertilizer.
Q: Which question can be answered by a scientific investigation?
* Is it wrong to keep animals in zoos?
* Is winter better than summer?
*= Do seeds sprout faster in warm soil than in cold soil?
* Which song is the most relaxing piece of art?
E: It names something to change and something to measure. The others ask for values or tastes.
Q: Why do scientists repeat an experiment many times?
* To remove all systematic error
*= To reduce the effect of random error and check that the result is reliable
* To turn a theory into a law
* To make the dependent variable independent
E: Averaging smooths out random scatter. A badly set instrument stays wrong however often you use it.

=== engineering-and-safety | Engineering design and lab safety
tests: 5442:I
sum: Science asks how the world works. Engineering asks how to solve a problem within limits.

### Engineering design

1. **Define the problem.** **Criteria** are what a solution must do. **Constraints** are the limits: cost, time, materials, safety.
2. **Think of several solutions.**
3. **Build and test a prototype.**
4. **Improve** and test again.

```fig The design cycle. A failed test sends you back with better information.
view(0,10,0,5)
box(.2,3.3,3.3,1.2,"Define","acc","criteria and limits"); box(6.5,3.3,3.3,1.2,"Imagine","c3","several solutions"); box(6.5,.4,3.3,1.2,"Build and test","c2","a prototype"); box(.2,.4,3.3,1.2,"Improve","c5","trade-offs")
arrow(3.5,3.9,6.5,3.9,"ink",3); arrow(8.15,3.3,8.15,1.6,"ink",3); arrow(6.5,.8,3.5,.8,"ink",3); curve([(3.3,1.65),(5,2.5),(6.7,1.75)],"c5",3,True,True); label(5,2.75,"test again",c="c5",b=True)
```

It's a cycle, and a failed test gives useful information. The best design is a **trade-off**: a stronger bridge may cost more. "Optimize" means find the best balance for the criteria, not the maximum of everything.

How is this different from science? A scientist asks, "Why does this happen?" An engineer asks, "How can we solve this?" The scientist ends with an explanation and the engineer with a design. They need each other: you can't design a good lunch box without knowing how heat moves.

!!! ex "Criteria or constraint?"
    An insulated lunch box must keep food below 5°C for 4 hours (criterion), cost under \$10, and fit in a backpack (constraints).

To choose between designs, engineers often use a table of scores. Say that keeping food cold counts three times as much as price:

| Design | Cold (×3) | Price (×1) | Total |
|---|---|---|---|
| Foam | 4 | 5 | $12+5=17$ |
| Vacuum flask | 5 | 1 | $15+1=16$ |
| Paper | 1 | 5 | $3+5=8$ |

Foam wins, although it's not the best at keeping food cold. If the price had mattered less, the flask would have won. So decide what matters *before* you score, or you'll be tempted to choose the numbers that favor the design you already like.

### Lab safety

- Wear goggles with chemicals, glass, or heat. Tie back hair and loose sleeves.
- **Add acid to water,** never water to acid. Mixing gives off heat, and a little water on strong acid can boil and spray.
- Smell by **wafting** with your hand. Never taste.
- Point a heated test tube away from people.
- Never put unused chemicals back in the bottle. It could contaminate all of it.
- Wash chemicals off skin with plenty of water, and use the eyewash for 15 minutes.
- Put broken glass in its own container, not the trash.
- Know where the extinguisher, fire blanket, eyewash, and exits are. A **safety data sheet (SDS)** lists each chemical's dangers.

These rules are easier to remember when you know the reason:

| Rule | Why |
|---|---|
| Waft | A deep breath of a strong vapor can burn your lungs before you notice. |
| Don't return chemicals | One dirty spoonful can ruin the whole bottle, and nobody would know. |
| Point the tube away | Liquid at the bottom can boil suddenly and shoot out. |
| Separate glass bin | The person who empties the trash could be cut. |
| Tie back hair | Hair catches fire in an instant, and you can't see it. |

Hot glass looks exactly like cold glass. Hold the back of your hand near it before you touch it.

### Choosing equipment

| To measure | Use |
|---|---|
| a liquid's volume accurately | graduated cylinder, read at the bottom of the curve (meniscus) |
| mass | balance |
| force or weight | spring scale |
| temperature | thermometer |
| tiny objects | microscope |
| current, voltage | ammeter, voltmeter |

```fig Water curves up at the glass. Get your eye level with it and read the bottom of the curve: 36 mL.
view(0,12,0,5,500)
solid([(4.1,.4),(6.1,.4),(6.1,3.35),(5.8,3.1),(5.5,2.98),(5.1,2.95),(4.7,2.98),(4.4,3.1),(4.1,3.35)],"acc"); seg(4.1,.4,4.1,4.8); seg(6.1,.4,6.1,4.8); seg(3.6,.4,6.6,.4,w=4)
for i in range(15): y=.9+.25625*i; (seg(4.1,y,4.1+(.7 if i%5==2 else .35),y,"ink",w=1.5), label(3.9,y,28+i,a="end",b=True,s=12) if i%5==2 else None)
seg(5.1,2.95-.0,8.8,2.95,"c2",True,2); ell(9.3,2.95,.5,.28,"ink",fill=True); disc(9.15,2.95,.13,"ink"); label(9.3,2.3,"eye level",b=True); label(7.3,3.25,"36 mL","c2",b=True,s=15); arrow(8.6,4.4,6.3,3.4,"bad",2); label(9.4,4.75,"too high: wrong reading","bad",b=True,s=12)
```

A beaker is for holding and mixing. Its marks are only rough.

To find the volume of an odd-shaped solid, drop it in water and see how far the level rises (**displacement**).

```fig The water rises from 40 to 55 mL, so the stone takes up 15 mL, which is 15 cm³
view(0,12,0,4.6,500)
for X,h in ((3,2),(8,2.75)): rect(X,.5,1.8,h,"acc",solid=False,rx=0); seg(X,.5,X,4.2); seg(X+1.8,.5,X+1.8,4.2); seg(X-.3,.5,X+2.1,.5,w=4); seg(X,.5+h,X+1.8,.5+h,"acc",w=3)
blob([(8.3,.8),(8.5,1.5),(9.1,1.6),(9.5,1.1),(9.3,.65),(8.7,.6)],"muted",True); label(2.7,2.5,"40 mL",a="end",b=True,s=15); label(10.1,3.25,"55 mL",a="start",b=True,s=15); seg(4.9,2.5,7.9,2.5,"muted",True,1.5); arrow(7.6,2.5,7.6,3.25,"c2",3); label(7.3,2.95,"+15","c2",a="end",b=True,s=15); arrow(5.3,1.4,7.3,1.4,"ink",2.5); label(6.3,1.75,"drop it in",s=13)
```

!!! ex "Volume by displacement"
    Water in a graduated cylinder stands at 40 mL. You lower in a stone, and the level rises to 52 mL. The stone takes up the space of the water it pushed aside: $52-40=12$ mL, which is the same as 12 cm³. If its mass is 36 g, its density is $36\div12=3$ g/cm³.

    This works because two things can't be in the same place. It wouldn't work for a sponge, which soaks the water up, or for a piece of wood that floats, unless you push it under.

Read the *bottom* of the curve with your eyes at the same level. Looking from above makes the reading too high, and from below, too low.

!!! trap "Clearing up spills"
    If a student spills acid, the first step is to protect people: rinse the skin and clear the area. Reporting and cleaning come next.
---quiz
Q: When diluting a strong acid, what is the correct procedure?
* Pour the water quickly into the acid
*= Pour the acid slowly into the water while stirring
* Mix them in a closed container
* Heat the acid first
E: The large amount of water absorbs the heat that is released.
Q: A team must design a water filter that removes sand, costs less than \$5, and can be built in one day. Which is a criterion, not a constraint?
*= It removes sand
* It costs less than \$5
* It can be built in one day
* It uses only materials in the classroom
E: A criterion is what the solution has to achieve. The others are limits.
Q: Which tool is best for measuring 35 mL of water accurately?
* A 100 mL beaker
*= A 50 mL graduated cylinder
* A 250 mL flask
* A test tube
E: Its marks are fine and accurate. Beakers and flasks give only an approximate volume.
Q: A stone is placed in a graduated cylinder holding 40 mL of water, and the level rises to 52 mL. What is the volume of the stone, in cubic centimeters?
N: 12
E: The stone pushes aside its own volume: $52-40=12$ mL, and 1 mL equals 1 cubic centimeter.
Q: A prototype bridge breaks at half of its target load. What should the engineers do next?
* Lower the target so that the bridge passes
* Give up on the design process
*= Find where and why it failed, change the design, and test again
* Test the same bridge again
E: Testing and improving is the center of engineering. The criterion comes from the problem, so you can't just lower it.

=== environment-and-resources | Resources and human impact
tests: 5442:I
sum: Every energy source has costs. The question is which costs, and who or what pays them.

### Energy sources

| Source | Renewable? | For | Against |
|---|---|---|---|
| Coal, oil, gas | no | reliable, existing equipment | carbon dioxide, air pollution, mining |
| Nuclear | no (uses uranium) | very little carbon dioxide, constant | radioactive waste, high cost |
| Solar | yes | no fuel | varies with sunlight, needs land and storage |
| Wind | yes | no fuel | varies with wind, noise, birds |
| Hydroelectric | yes | constant, stores energy | floods land, blocks fish |
| Geothermal | yes | constant | only in some places |
| Biomass | yes, if replanted | uses waste | burning releases carbon dioxide |

**Renewable** means that it's replaced as fast as we use it. It doesn't mean harmless.

Why isn't there one best source? Each has to answer several questions: does it run when we need it, what does it cost, what does it leave behind, and is it available *here*? Solar fits a desert and geothermal fits Iceland. Most plans combine several, so that the weakness of one is covered by another. A calm night has no sun and no wind, which is why **storage** matters so much.

**Nonrenewable** is about time. Coal took hundreds of millions of years to form, and we burn it in minutes. More coal is still forming, but far too slowly to matter to us.

### Environmental problems and their causes

Keep these four apart. Questions mix them on purpose.

| Problem | Main cause | Effect |
|---|---|---|
| **Climate change** | carbon dioxide, methane | traps heat: warming, rising seas |
| **Ozone depletion** | CFCs from old refrigerators and sprays | more ultraviolet light reaches the ground |
| **Acid rain** | sulfur dioxide and nitrogen oxides from burning fuels | damages lakes, forests, stone |
| **Eutrophication** | fertilizer washing into water | algae bloom, then rot and use up the oxygen, and fish die |

```fig Eutrophication, one step at a time
view(0,12,0,3.6,500)
flow(.3,1.5,["fertilizer|washes in","algae bloom|at the top","algae die|and rot","oxygen is|used up","fish die"],1.95,1.2,.4,"acc",13,("c4","c5","c2","acc","bad"))
rect(.3,.3,11.35,.5,"c5",solid=False); label(6,.55,"the cause is on the land, and the harm is in the lake",b=True,s=13)
```

Take eutrophication one step at a time, because the last step surprises people:

1. Rain washes fertilizer into a lake.
2. Fertilizer feeds algae just as it feeds crops, so the algae grow thickly.
3. They block the light, and plants below them die.
4. Bacteria break down the dead plants and algae, and **use oxygen** as they do.
5. Fish suffocate.

The fertilizer didn't poison the fish. They died because the oxygen was used up.

Acid rain has a similar chain. Burning coal and gasoline gives off gases. They rise, react with water in the clouds, and come down as weak acid, often hundreds of miles from the chimney. So the place that suffers may not be the place that caused it.

Sea level rises for two reasons: water expands as it warms, and ice on **land** melts. Floating sea ice barely changes the level when it melts, just as ice cubes don't make a full glass overflow.

```fig The greenhouse effect: sunlight gets in, but some of the heat leaving is caught and sent back
view(0,10,0,5.2)
disc(.9,4.4,.65,"c4"); rect(0,2.85,10,.7,"acc",False,0); label(9.8,3.85,"carbon dioxide, methane",a="end",b=True,s=13)
blob([(-.1,0),(-.1,1),(3,1.25),(6,1.15),(10,1),(10.1,0),(5,-.05)],"c5",True); label(5,.5,"Earth's surface",c="on",b=True)
arrow(1.5,4,3.1,1.35,"c4",5); label(2.95,2.3,"sunlight",b=True,a="start")
curve([(5.2,1.3),(5.4,2),(5.1,2.7),(5.35,3.7),(5.2,4.9)],"c2",3,head=True); label(5.5,4.6,"some heat escapes",c="c2",b=True,a="start",s=13)
curve([(6.6,1.3),(7.2,2.9),(7.9,2.9),(8.4,1.35)],"c2",3,head=True); label(7.55,2,"some is",c="c2",b=True,s=13) ; label(7.55,1.6,"sent back",c="c2",b=True,s=13)
```

```fig Ice that is already floating has pushed its water aside. Ice on land adds new water.
view(0,12,0,4.6,500)
for X,t,c in ((.4,"floating ice melts","c5"),(6.5,"land ice melts","bad")):
    rect(X,.9,5.1,1.4,"acc",solid=False,rx=0); seg(X,2.3,X+5.1,2.3,"acc",w=3); label(X+2.55,.4,t,b=True,s=15)
solid([(2,1.2),(3.5,1.1),(3.9,2.3),(3.3,2.75),(2.3,2.6),(1.7,2.3)],"acc"); label(2.9,3.4,"level stays the same","c5",b=True)
solid([(9.4,.9),(11.6,.9),(11.6,3.3),(10.2,2.7)],"muted"); blob([(10.2,2.75),(10.6,3.6),(11.3,3.8),(11.65,3.3),(10.9,3)],"acc",True); curve([(10.1,3),(9.6,2.9),(9.3,2.45)],"acc",3,head=True); seg(6.5,2.75,9.7,2.75,"bad",True); arrow(7.3,2.3,7.3,2.75,"bad",3); label(7.9,3.2,"level rises","bad",b=True)
```

How does the greenhouse effect work? Sunlight is mostly visible light, which passes through the air and warms the ground. The warm ground gives off *infrared*, and gases such as carbon dioxide absorb infrared. They send part of it back down. So the energy gets in more easily than it gets out. More carbon dioxide makes the "blanket" thicker.

### Living things

The largest threat to biodiversity is **habitat loss**. Others are overfishing and overhunting, pollution, climate change, and **invasive species**, which have no natural enemies in their new home.

Why are invasive species so harmful? At home, every species has something that eats it or makes it ill. Carry it to a new place and those checks stay behind, so its numbers can explode. Native species have had no time to adapt to it. Bringing in a predator to control it has often gone wrong, because the predator finds something easier to eat.

Habitat loss does harm even when some land is left. A road that cuts a forest in two leaves two small populations. Each is easier to wipe out, and has fewer mates to choose from.

**Conservation** ranks its methods: reduce, then reuse, then recycle, because recycling still takes energy.

!!! trap "Greenhouse effect and ozone hole"
    They are different problems with different gases. The natural greenhouse effect is necessary, because without it Earth's average temperature would be below freezing. The problem is that it is getting stronger.
---quiz
Q: Fertilizer from farms washes into a lake. Later, many fish die. What is the most direct cause of the deaths?
* The fertilizer poisons the fish
*= Bacteria that break down dead algae use up the oxygen
* The water becomes too acidic
* Algae eat the fish
E: Fertilizer feeds an algae bloom. When the algae die, decomposers take the oxygen from the water.
Q: Which is a renewable resource?
* Natural gas
* Uranium
*= Wind
* Coal
E: Wind isn't used up. Uranium is mined and limited, even though nuclear power gives off little carbon dioxide.
Q: Which gases are the main cause of acid rain?
* Carbon dioxide and methane
*= Sulfur dioxide and nitrogen oxides
* CFCs
* Oxygen and ozone
E: They form sulfuric and nitric acids in the clouds. Carbon dioxide and methane are greenhouse gases, and CFCs harm the ozone layer.
Q: Which would raise sea level the most?
* Melting of floating sea ice
*= Melting of ice sheets on Greenland and Antarctica
* Evaporation from the oceans
* The tides
E: Land ice adds water to the ocean. Floating ice already pushes aside its own weight in water.
Q: Why do invasive species often spread quickly?
* They are always larger than native species
* They can't reproduce in a new place
*= They often have few predators or diseases in the new area
* They eat only other invasive species
E: Without the things that limited them at home, their numbers rise and native species lose out.
Q: What is a drawback of hydroelectric dams?
* They burn fossil fuels
* They work only at night
*= They flood land and block the movement of fish
* They produce radioactive waste
E: The electricity itself releases little pollution, but the river ecosystem is changed.
