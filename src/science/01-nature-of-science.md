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

### Words that mean something special

| Word | In science |
|---|---|
| Hypothesis | a testable explanation or prediction |
| Theory | a broad explanation supported by a great deal of evidence, such as cell theory |
| Law | a description of a pattern, often an equation, such as the law of gravity |
| Model | a simplified version used to explain or predict |

A theory doesn't grow up to become a law. A law says **what** happens and a theory says **why**.

### Accuracy and precision

**Accurate** means close to the true value. **Precise** means that repeated measurements are close to each other. A scale that always reads 2 grams too high is precise but not accurate. That is a **systematic error**, and repeating the measurement won't remove it. **Random errors** scatter both ways, and averaging many trials reduces them.

```fig Accuracy is about the bull's-eye. Precision is about the grouping.
view(0,12,0,4,480)
for X,a,b,pts in ((1.5,"accurate","and precise",((-.1,.12),(.14,.05),(-.02,-.14),(.1,-.1))),(4.5,"precise,","not accurate",((.72,.72),(.9,.62),(.8,.9),(.95,.82))),(7.5,"accurate on average,","not precise",((-.7,.5),(.75,.35),(.05,-.95),(-.1,.1))),(10.5,"neither","",((-.9,-.3),(.1,-.95),(-.5,-.85),(.6,-.3)))):
    for r,c in ((1.3,"acc"),(.87,"bg"),(.43,"bad")): disc(X,2.5,r,c)
    for p in pts: disc(X+p[0],2.5+p[1],.13,"c4","ink")
    lines(X,.55,[a,b] if b else [a],b=True,s=12)
```

Scientists publish their methods so that others can repeat the work (**replication**) and experts can check it (**peer review**). Ideas change when better evidence appears. That's a strength.

!!! trap "Only a theory"
    Students use "theory" to mean a guess. In science it's the strongest kind of explanation.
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

!!! ex "Criteria or constraint?"
    An insulated lunch box must keep food below 5°C for 4 hours (criterion), cost under \$10, and fit in a backpack (constraints).

### Lab safety

- Wear goggles with chemicals, glass, or heat. Tie back hair and loose sleeves.
- **Add acid to water,** never water to acid. Mixing gives off heat, and a little water on strong acid can boil and spray.
- Smell by **wafting** with your hand. Never taste.
- Point a heated test tube away from people.
- Never put unused chemicals back in the bottle. It could contaminate all of it.
- Wash chemicals off skin with plenty of water, and use the eyewash for 15 minutes.
- Put broken glass in its own container, not the trash.
- Know where the extinguisher, fire blanket, eyewash, and exits are. A **safety data sheet (SDS)** lists each chemical's dangers.

### Choosing equipment

| To measure | Use |
|---|---|
| a liquid's volume accurately | graduated cylinder, read at the bottom of the curve (meniscus) |
| mass | balance |
| force or weight | spring scale |
| temperature | thermometer |
| tiny objects | microscope |
| current, voltage | ammeter, voltmeter |

A beaker is for holding and mixing. Its marks are only rough.

To find the volume of an odd-shaped solid, drop it in water and see how far the level rises (**displacement**).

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

### Environmental problems and their causes

Keep these four apart. Questions mix them on purpose.

| Problem | Main cause | Effect |
|---|---|---|
| **Climate change** | carbon dioxide, methane | traps heat: warming, rising seas |
| **Ozone depletion** | CFCs from old refrigerators and sprays | more ultraviolet light reaches the ground |
| **Acid rain** | sulfur dioxide and nitrogen oxides from burning fuels | damages lakes, forests, stone |
| **Eutrophication** | fertilizer washing into water | algae bloom, then rot and use up the oxygen, and fish die |

Sea level rises for two reasons: water expands as it warms, and ice on **land** melts. Floating sea ice barely changes the level when it melts, just as ice cubes don't make a full glass overflow.

```fig The greenhouse effect: sunlight gets in, but some of the heat leaving is caught and sent back
view(0,10,0,5.2)
disc(.9,4.4,.65,"c4"); rect(0,2.85,10,.7,"acc",False,0); label(9.8,3.85,"carbon dioxide, methane",a="end",b=True,s=13)
blob([(-.1,0),(-.1,1),(3,1.25),(6,1.15),(10,1),(10.1,0),(5,-.05)],"c5",True); label(5,.5,"Earth's surface",c="on",b=True)
arrow(1.5,4,3.1,1.35,"c4",5); label(2.95,2.3,"sunlight",b=True,a="start")
curve([(5.2,1.3),(5.4,2),(5.1,2.7),(5.35,3.7),(5.2,4.9)],"c2",3,head=True); label(5.5,4.6,"some heat escapes",c="c2",b=True,a="start",s=13)
curve([(6.6,1.3),(7.2,2.9),(7.9,2.9),(8.4,1.35)],"c2",3,head=True); label(7.55,2,"some is",c="c2",b=True,s=13) ; label(7.55,1.6,"sent back",c="c2",b=True,s=13)
```

### Living things

The largest threat to biodiversity is **habitat loss**. Others are overfishing and overhunting, pollution, climate change, and **invasive species**, which have no natural enemies in their new home.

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
