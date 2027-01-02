=== stars-and-universe | Stars, galaxies, and the big bang
tests: 5442:IV
sum: Gravity pulls a star in and fusion pushes out. A star's mass decides how it lives and how it ends.

A star is a balance between two opposite pushes. Gravity pulls everything inward, and the heat from fusion pushes outward. As long as there's fuel, they're equal and the star stays the same size. When the fuel runs low, the balance is lost, and everything in a star's later life follows from that.

### Life of a star

All stars begin in a **nebula**, a cloud of gas and dust that gravity pulls together. When the core is hot enough, **nuclear fusion** starts: hydrogen joins to make helium, which gives off light and heat.

```fig What happens next depends on mass (*or a neutron star)
view(0,12,0,4.6,500)
box(0,1.8,1.9,1,"Nebula","muted",s=12); box(2.4,1.8,2.1,1,"Main seq.","acc",s=12)
arrow(1.9,2.3,2.4,2.3,"ink"); arrow(4.5,2.5,5.2,3.6,"ink"); arrow(4.5,2.1,5.2,1,"ink")
box(5.2,3.1,1.9,1,"Red giant","c3",s=12); arrow(7.1,3.6,7.6,3.6,"ink"); box(7.6,3.1,2.4,1,"White dwarf","c3",s=12)
box(5.2,.5,1.9,1,"Supergiant","c2",s=12); arrow(7.1,1,7.6,1,"ink"); box(7.6,.5,1.9,1,"Supernova","c2",s=12); arrow(9.5,1,10,1,"ink"); box(10,.5,2,1,"Black hole*","c2",s=12)
label(8,4.35,"like the Sun",c="c3",s=12); label(8,.15,"much more massive",c="c2",s=12)
```

Massive stars burn their fuel much faster, so they live **shorter** lives. Elements heavier than iron form mostly in extreme events such as supernovas and colliding neutron stars. The iron in your blood was made in stars.

Why does a star with *more* fuel die sooner? More mass means stronger gravity, which squeezes the core harder and makes it hotter, and fusion runs enormously faster. It's like a truck with a tank ten times as large that burns fuel a thousand times as fast. The Sun will last about 10 billion years in all. A star 20 times as massive lasts only around 10 million.

**Color shows temperature:** blue is hottest, then white, yellow, and red is coolest.

```fig Like metal in a fire: dull red is the coolest, and blue-white is the hottest
view(0,12,0,3.8,500)
for x,t,u,c in ((1.5,"red","3,000°C","#d0412b"),(4.5,"yellow","5,500°C","#f2c230"),(7.5,"white","9,000°C","#ffffff"),(10.5,"blue","25,000°C","#5b93f0")): raw(f'<circle cx="{x*41.667:.0f}" cy="{(3.8-2.5)*41.667:.0f}" r="34" fill="{c}" stroke="#8a8f98" stroke-width="1.5"/>'); label(x,1.25,t,b=True,s=15); label(x,.75,u,s=13)
label(4.5,3.55,"the Sun",b=True,s=12); arrow(1,.25,11,.25,"ink",2.5)
```

The colors seem backwards if you think of taps, where red is hot. Think of metal in a fire: it glows red first, then orange, then yellow-white as it gets hotter. Hotter things give off shorter wavelengths, and blue is shorter than red.

How bright a star *looks* depends on two things: how much light it gives off and how far away it is. A faint star nearby can look brighter than a giant far away, just as a flashlight in your hand outshines a distant lighthouse.

### Distance

A **light-year** is the *distance* light travels in a year, about 9.5 trillion km. When you see a star 100 light-years away, you see it as it was 100 years ago.

moon → planet → solar system → galaxy (the Milky Way, over 100 billion stars) → universe

!!! ex "Looking into the past"
    Light from the Sun takes about 8 minutes to reach us. If the Sun went out now, you would see it shining for another 8 minutes. A galaxy 2 million light-years away is seen as it was 2 million years ago, before there were modern humans. So telescopes are a kind of time machine: the farther out you look, the further back you see.

    A light-year has "year" in its name, and many people think it's a time. But "the star is 4 light-years old" is as wrong as "I am 3 miles old".

### The big bang

The universe began about 13.8 billion years ago in a very hot, dense state and has been expanding ever since. The evidence:

1. **Redshift:** light from nearly all distant galaxies is stretched toward red, so they're moving away, and the farther ones are moving faster.
2. **Cosmic background radiation:** faint microwaves from every direction, left over from the early heat.
3. **The amounts of hydrogen and helium** match the prediction.

It was an expansion *of* space, not an explosion *in* it.

```fig Space stretches, and every gap doubles. From any galaxy, the farther ones move away faster.
view(0,12,0,4.6,500)
for y,g,t in ((3.3,1,"before"),(1.3,2,"after")):
    label(1.4,y,t,a="end",b=True,s=15); seg(1.8,y,1.8+4.6*g+.3,y,"muted",True,1.5)
    for i,l in enumerate("ABCD"): x=2.2+1.4*g*i; disc(x,y,.3,("acc","c2","c5","c3")[i]); label(x,y,l,"on",b=True,s=14)
    label(2.2+.7*g,y+.5,g,"c2",b=True,s=14); seg(2.5,y-.5,2.2+4.2*g,y-.5,"c3",w=2); label(2.2+2.1*g,y-.85,f"A to D: {3*g}","c3",b=True,s=13)
label(7.6,3.3,"B moved away by 1, D by 3",a="start",b=True,s=12)
```

Imagine raisin bread rising in the oven. Every raisin sees all the others moving away, and the farthest move fastest, because there's more dough stretching in between. No raisin is the center. In the same way, galaxies moving away from us doesn't mean that we're in the middle.

Now run the film backwards. If everything is moving apart, it used to be closer together, and squeezed things are hot. That is where the idea comes from, and the background radiation is the leftover glow it predicts.

!!! trap "The Sun won't explode"
    It doesn't have enough mass for a supernova. In about 5 billion years it will become a red giant and then a white dwarf.
---quiz
Q: What process makes the Sun shine?
* Burning of gases with oxygen
* Nuclear fission of uranium
*= Nuclear fusion of hydrogen into helium
* Reflection of light from other stars
E: There's no fire in the usual sense. A little mass becomes a great deal of energy.
Q: Light from most distant galaxies is redshifted. What does this show?
* The galaxies are very hot
*= The galaxies are moving away from us
* The galaxies are made of iron
* The galaxies are moving toward us
E: Stretched waves mean that the distance is growing, which supports an expanding universe.
Q: Which will the Sun most likely become at the end of its life?
* A black hole
* A neutron star
*= A white dwarf
* A supernova
E: Only much more massive stars end in the other ways.
Q: Which star has the hottest surface?
*= Blue
* White
* Yellow
* Red
E: Hotter objects give off light with shorter wavelengths.
Q: A light-year is a unit of
* time
*= distance
* speed
* brightness
E: It's how far light goes in one year.
Q: How does a very massive star's life compare with the Sun's?
* It lasts longer because it has more fuel
*= It is shorter because the star uses its fuel much faster
* It is the same length
* It never ends
E: More mass means higher pressure and much faster fusion.

=== solar-system | Earth, Moon, and Sun
tests: 5442:IV
sum: Tilt causes the seasons, the angle of sunlight causes the Moon's phases, and shadows cause eclipses.

### Seasons

Earth's axis is tilted 23.5°. In June the Northern Hemisphere leans *toward* the Sun. Its light is more **direct** and the days are **longer**, so it's summer there and winter in the south. In December it's the reverse.

```fig In June the north leans toward the Sun. In December it leans away.
view(0,12,0,4.6,480)
circ(6,2.3,.8,"c2",True); label(6,2.3,"Sun",b=True)
for x,t in ((1.7,"June"),(10.3,"December")): circ(x,2.3,.9,"acc",True); seg(x-.55,2.3-1.27,x+.55,2.3+1.27,"ink",w=2); label(x+.75,3.75,"N",b=True); label(x,.45,t)
arrow(5,2.3,2.9,2.3,"c2"); arrow(7,2.3,9.1,2.3,"c2")
```

Why does direct light warm more? Shine a flashlight straight down and you get a small, bright circle. Tilt it, and the same light spreads over a larger oval, so each spot gets less. In winter, sunlight arrives at a slant, is spread out, and lasts for fewer hours.

The axis doesn't tip back and forth. It points the same way all year, toward the North Star. What changes is which side of the Sun we're on. In June that direction happens to lean toward the Sun, and in December it leans away. In March and September it leans neither way, and day and night are about equal everywhere.

**It isn't distance.** Earth is actually closest to the Sun in early January. If distance were the cause, both hemispheres would have summer together.

!!! ex "What if the axis weren't tilted?"
    Every place would have 12 hours of day and 12 of night all year, and there would be no seasons. New Jersey would always have something like its March weather. If the tilt were larger, summers would be hotter and winters colder. Thinking through "what if" like this shows whether you understand the cause or have only learned the sentence.

### Phases of the Moon

Half of the Moon is always lit. As it goes around Earth in about 29.5 days, we see different amounts of the lit half.

new → waxing crescent → first quarter → waxing gibbous → **full** → waning gibbous → last quarter → waning crescent

*Waxing* means growing. In the Northern Hemisphere the right side is lit while it grows. **Phases aren't caused by Earth's shadow.** That's an eclipse.

To see it for yourself, hold a ball at arm's length in a dark room with one lamp. When the ball is between you and the lamp, its bright side faces away from you: a new moon. Turn halfway around with your back to the lamp, holding the ball above your head, and you see the whole bright side: a full moon. At a quarter turn, you see half of it. The lamp never stopped lighting half of the ball.

It's called a *quarter* because the Moon is a quarter of the way around, although it looks half lit.

We always see the same side because the Moon turns once for each trip around Earth.

```fig The Moon's phases as seen from the Northern Hemisphere. The bright part grows from the right.
view(0,12,0,2.6,520)
for i,t in enumerate(("new","crescent","first\nquarter","gibbous","full","gibbous","last\nquarter","crescent")):
    x=.75+1.5*i; a,b=x*520/12,(2.6-1.75)*520/12; R=.58*520/12; disc(x,1.75,.58,"night")
    k=-cos(pi*i/4); s=1 if i<=4 else 0
    if i: raw(f'<path d="M{a:.1f} {b-R:.1f}A{R:.1f} {R:.1f} 0 0 {s} {a:.1f} {b+R:.1f}A{max(abs(k)*R,.1):.1f} {R:.1f} 0 0 {(1 if k>0 else 0) if s else (0 if k>0 else 1)} {a:.1f} {b-R:.1f}Z" class="solid-c4"/>')
    lines(x,.6,t.split("\n"),b=i in (0,2,4,6),s=12)
```

### Eclipses

| | In the middle | Phase | Who sees it |
|---|---|---|---|
| Solar | Moon | new | a narrow path on Earth |
| Lunar | Earth | full | everyone on the night side |

Use the order of the three bodies. For a **solar** eclipse the Moon blocks the Sun, so it's between us and the Sun, and that's the new moon position. For a **lunar** eclipse Earth's shadow falls on the Moon, so the Moon is on the far side, and that's full moon. The Moon's shadow is small, so few people see a solar eclipse. Earth's shadow is large enough to cover the whole Moon, so half the world can watch.

They don't happen every month because the Moon's orbit is tilted by about 5°.

```fig Whoever is in the middle casts the shadow. Not to scale.
view(0,12,0,5.4,500)
for y,t,m,e in ((4,"solar eclipse",7.2,10),(1.4,"lunar eclipse",10.3,7.2)):
    disc(1.5,y,.95,"c4"); label(1.5,y,"Sun","on4",b=True,s=14); a,b,ra,rb=(m,e,.25,.6) if m<e else (e,m,.6,.25)
    solid([(a,y+ra),(a,y-ra),(b,y-(.06 if m<e else .42)),(b,y+(.06 if m<e else .42))],"muted"); [seg(1.5,y+.95*s,a,y+ra*s,"c4",w=1.5) for s in (1,-1)]
    disc(e,y,.6,"acc"); disc(m,y,.25,"bad" if m>e else "muted"); label(e,y-.9,"Earth","acc",b=True,s=13); label(m,y-.6 if m<e else y-.75,"Moon",b=True,s=13); label(4.5,y+1.15,t,b=True,s=16)
```

### Tides

The Moon's gravity (and the Sun's, less) makes two bulges of water, so most coasts have two high tides a day. When the Sun, Moon, and Earth line up, at new and full moon, the range is largest (**spring tides**).

```fig Water bulges on both sides, and Earth turns through both, so there are two high tides a day
view(0,12,0,5.6,500)
ell(4,2.7,2.7,1.7,"acc",fill=True); disc(4,2.7,1.45,"c5"); label(4,2.9,"Earth","on",b=True,s=15); label(4,2.45,"turns","on",s=12); disc(10.3,2.7,.45,"muted"); label(10.3,1.9,"Moon",b=True); arrow(9.7,2.7,7.1,2.7,"c3",3); label(8.4,3.1,"gravity","c3",b=True,s=13)
label(.7,4.6,"high","acc",b=True); arrow(.8,4.3,1.6,3.3,"acc",2); label(7.3,4.6,"high","acc",b=True); arrow(7.1,4.3,6.4,3.4,"acc",2); label(4,4.85,"low","c2",b=True); label(4,.55,"low","c2",b=True)
```

Why two bulges and not one? The Moon pulls hardest on the water nearest to it, a little less on the solid Earth, and least on the water on the far side. So near water is pulled away from Earth, and Earth is pulled away from the far water. Both sides bulge. Earth turns under them, and each coast passes through both in a day.

The smallest range comes at the quarter moons, when the Sun and Moon pull at right angles (**neap tides**). "Spring" tide has nothing to do with the season. It comes from the idea of springing up.

### The planets

**Inner:** Mercury, Venus, Earth, Mars. Small and rocky. **Outer:** Jupiter, Saturn, Uranus, Neptune. Huge, mostly gas or ice, with many moons. Venus is the hottest, hotter than Mercury, because its thick carbon dioxide atmosphere traps heat. All of them formed about 4.6 billion years ago from the same spinning disk, which is why they go around in the same direction.

Why are the inner planets rocky and the outer ones huge? Near the young Sun it was too hot for ice, so only rock and metal could stay solid, and there wasn't much of those. Farther out, water and other ices froze as well. There was more solid material, so bigger cores formed, and their gravity could hold on to gas.

!!! trap "Rotation and revolution"
    Rotation is spinning (day and night, 24 hours). Revolution is going around the Sun (a year).
---quiz
Q: What causes the seasons on Earth?
* The changing distance between Earth and the Sun
*= The tilt of Earth's axis as it goes around the Sun
* The Moon's gravity
* Changes in the Sun's brightness
E: The tilt changes the angle of the light and the length of the day.
Q: During which phase can a solar eclipse happen?
*= New moon
* First quarter
* Full moon
* Last quarter
E: The Moon must be between the Sun and Earth.
Q: A student says that the Moon's phases are caused by Earth's shadow. Which activity would best challenge this idea?
* Reading a list of the phases
*= Holding a ball at arm's length near a lamp and turning slowly to watch the lit part change
* Measuring the diameter of the Moon
* Looking at a photo of a full moon
E: The student sees every phase on the ball without its passing through the shadow of the head (Earth), except in the full position.
Q: Why is Venus hotter than Mercury?
* It is closer to the Sun
* It is larger
*= Its thick atmosphere traps heat
* It has active volcanoes
E: Mercury is closer but has almost no atmosphere to hold heat.
Q: When it is summer in New Jersey, what season is it in Argentina?
* Summer
*= Winter
* Spring
* Autumn
E: The two hemispheres lean opposite ways.
Q: Why do we always see the same side of the Moon?
* The Moon doesn't rotate
*= The Moon rotates once in the time it takes to go around Earth
* The other side is never lit by the Sun
* Earth's shadow hides the other side
E: If it didn't rotate, we'd see all its sides over a month. The far side gets as much sunlight as the near one.

=== earth-history | Earth's history
tests: 5442:IV
sum: Layers give the order of events, and radioactive elements give the dates.

Earth is about **4.6 billion years** old.

### Relative dating: what came first?

- **Superposition:** in undisturbed layers, the oldest is at the bottom.
- **Original horizontality:** layers form flat, so tilted ones were moved later.
- **Cross-cutting:** a crack or a body of magma is *younger* than the rocks it cuts through.
- **Unconformity:** a gap where layers were worn away.
- **Index fossils:** species that lived in many places for a *short* time. If two layers have the same one, they're about the same age.

```fig Oldest to youngest: A, B, C, then the dike D, then layer E on top
view(0,10,0,5,400)
for i,(t,c) in enumerate((("A","muted"),("B","acc"),("C","c3"))): poly([(0,.2+1.1*i),(10,.2+1.1*i),(10,1.3+1.1*i),(0,1.3+1.1*i)],c); label(1,.75+1.1*i,t,b=True)
poly([(5.6,.2),(6.5,.2),(7.1,3.5),(6.2,3.5)],"c2"); label(6.35,1.85,"D",b=True); poly([(0,3.5),(10,3.5),(10,4.6),(0,4.6)],"ink"); label(1,4.05,"E",b=True)
```

Each principle is common sense once you picture it. Papers pile up on a desk, and the oldest is at the bottom. You can't cut a cake before it's baked, so a cut is younger than what it cuts. Mud settles flat in water, so a tilted layer must have been tilted later.

!!! ex "Put the events in order"
    A cliff shows sandstone at the bottom, then shale, then limestone. A fault cuts through the sandstone and shale but not the limestone.

    1. Sandstone, the lowest, came first.
    2. Shale came next.
    3. The fault cuts both, so it's younger than both.
    4. The limestone isn't cut, so it came after the fault.

    Order: sandstone, shale, fault, limestone. Ask of each crack, "What does it cut, and what covers it?"

Why must an index fossil have lived for only a *short* time? If a species lived for 300 million years, finding it tells you almost nothing about the date. It's the difference between "this photo shows a telephone" and "this photo shows a phone model that was sold for one year".

### Absolute dating: how old?

Radioactive isotopes decay at a steady rate. The **half-life** is the time for half of the atoms to change.

!!! ex "Count half-lives"
    A sample has $\frac18$ of its original isotope, and the half-life is 5,700 years. $1\to\frac12\to\frac14\to\frac18$ is three half-lives: 17,100 years.

```fig Half of what's left goes each time, so it never drops by the same amount twice
view(0,12,0,5,500)
for k,(f,t) in enumerate(((1,"start"),(.5,"5,700 yr"),(.25,"11,400 yr"),(.125,"17,100 yr"))):
    X=.5+2.95*k; n=round(64*f); [disc(X+.3*(i%8),4.4-.3*(i//8),.12,"c2" if i<n else "muted") for i in range(64)]; label(X+1.05,1.65,("all","½","¼","⅛")[k],"c2",b=True,s=19); label(X+1.05,1.05,t,b=True,s=13); (arrow(X+2.35,3.3,X+2.8,3.3,"ink",2) if k<3 else None)
label(6,.35,"orange: original atoms, gray: changed",s=13)
```

Be careful: after two half-lives there's a *quarter* left, not zero. Each half-life takes half of what remains. It's like eating half of the cake that's left each day. The pieces get tiny, but there's always some.

!!! ex "From a percent"
    25% of the isotope is left, and the half-life is 1.3 billion years. $100\to50\to25$ is two steps, so the age is 2.6 billion years. In a closed rock, the other 75% has turned into the daughter element. That's how the original amount is known: add the two together.

**Carbon-14** works only for once-living things up to about 50,000 years old. For rocks, use isotopes with long half-lives, such as uranium-238 (4.5 billion years).

Why does carbon-14 need something that was once alive? Living things keep taking in carbon, from the air or from food, so their share of carbon-14 stays steady. At death the intake stops and the clock starts. A rock never took any in. And after about 50,000 years, nearly nine half-lives, less than 0.3% is left, too little to measure well. A dinosaur bone has none.

Sedimentary rock is hard to date directly, because its grains are older than the rock itself. So scientists date layers of volcanic ash above and below it, and the age must be in between.

### A very short history

| When (years ago) | What |
|---|---|
| 4.6 billion | Earth forms |
| about 3.5 billion or earlier | first life: single cells |
| about 2.4 billion | oxygen from photosynthesis builds up in the air |
| 540 million | Cambrian explosion: many animal groups appear |
| 252 million | the largest mass extinction |
| 230 to 66 million | dinosaurs |
| 66 million | asteroid impact, dinosaurs die out, mammals spread |
| about 300,000 | modern humans |

If all of that were one 24-hour day, modern humans would arrive in the last 6 seconds.

```fig Earth's history as one day, starting at midnight
view(0,12,0,5.9,500)
circ(4.2,2.7,2.1,"muted",fill=True)
def q(h,r): a=radians(90-h*15); return 4.2+r*cos(a),2.7+r*sin(a)
for h in range(24): seg(*q(h,2.1),*q(h,1.95 if h%6 else 1.8),"ink",w=1.5)
for h in (0,6,12,18): x,y=q(h,1.5); label(x,y,{0:"midnight",6:"6 am",12:"noon",18:"6 pm"}[h],s=12)
for h,t,c,y in ((5.7,"5:45 am  first life","c5",2.55),(11.5,"11:30 am  oxygen builds up","acc",.9),(21.2,"9:10 pm  many animal groups","c3",4.2),(22.8,"10:48 pm  dinosaurs","c2",4.7),(23.66,"11:40 pm  dinosaurs die out","bad",5.15)):
    x,v=q(h,2.1); disc(x,v,.15,c); label(7,y,t,c,a="start",b=True,s=13)
label(7,5.6,"last 6 seconds: us",a="start",b=True,s=13)
seg(4.2,2.7,*q(23.99,1.15),"bad",w=3)
```

Notice how one event leads to another. Early photosynthesis added oxygen to the air. Oxygen made the ozone layer possible, which blocked ultraviolet light, and then life could move onto land. Mass extinctions work like this too. When the dinosaurs disappeared, mammals had room to spread into the places they left.

To feel the scale, stretch your arms out wide and let that be Earth's history. Animals with shells begin near the wrist of your far hand. One stroke of a nail file on your longest finger would wipe out all of human history.

!!! trap "People and dinosaurs"
    They missed each other by about 66 million years.
---quiz
Q: In an undisturbed cliff, a layer with fossil ferns lies below a layer with fossil horses. Which is correct?
*= The ferns are older
* The horses are older
* They are the same age
* Nothing can be said without carbon dating
E: The lower layer formed first.
Q: A sample contains one quarter of its original amount of an isotope with a half-life of 10 million years. How old is it, in millions of years?
N: 20
E: Two half-lives have passed.
V: 2*10==20
Q: A dike of igneous rock cuts through three layers of sedimentary rock. When did the dike form?
* Before all three layers
* At the same time as the middle layer
*= After all three layers
* It can't be known
E: It couldn't cut through rock that wasn't there yet.
Q: Why isn't carbon-14 used to date dinosaur bones?
* Dinosaurs had no carbon
*= Nearly all of it decays within about 50,000 years, and the bones are far older
* It works only on rocks
* Its half-life is too long
E: Volcanic layers above and below the bones are dated with other isotopes.
Q: What makes a good index fossil?
* It lived for a very long time in one place
*= It lived for a short time over a wide area
* It is very large
* It is still alive today
E: A short existence narrows the date, and a wide range lets you match layers far apart.
Q: What first added large amounts of oxygen to Earth's atmosphere?
* Volcanoes
* Animals
*= Photosynthesis by microscopic organisms
* An asteroid
E: Cyanobacteria released it over hundreds of millions of years, long before there were land plants.

=== rocks-and-minerals | Rocks, minerals, weathering, and erosion
tests: 5442:IV
sum: Rocks are named for how they formed, and any type can become any other.

| Type | Forms from | Clues | Examples |
|---|---|---|---|
| **Igneous** | cooled magma or lava | crystals, or glassy | granite, basalt |
| **Sedimentary** | pressed and cemented bits | layers, fossils | sandstone, limestone, shale |
| **Metamorphic** | heat and pressure, without melting | bands, squashed crystals | marble, slate, gneiss |

**Crystal size shows cooling speed.** Granite cooled slowly underground and has large crystals. Basalt cooled quickly at the surface and has tiny ones.

```fig The longer the magma takes to cool, the larger the crystals have time to grow
view(0,12,0,5,500)
solid([(0.3,.4),(11.7,.4),(11.7,3),(7.2,3),(6.3,4.4),(5.7,4.4),(4.8,3),(.3,3)],"muted") ; solid([(5.85,1.1),(6.15,1.1),(6.15,4.4),(5.85,4.4)],"bad"); blob([(4,1.1),(6,1.75),(8,1.1),(6,.55)],"bad",True); curve([(6.2,4.4),(7,3.5),(7.8,3.1),(9,3.1)],"bad",5)
raw('<circle cx="425" cy="45.8" r="39" fill="#24272c" stroke="#7a828c" stroke-width="2"/>'); [raw('<circle cx="%.1f" cy="%.1f" r="1.9" fill="#fff"/>'%(425+31*cos(i*2.4)*sqrt(i/60),45.8+32*sin(i*2.4)*sqrt(i/60))) for i in range(60)]
disc(1.8,1.7,1.05,"bg","ink"); [solid([(1.8+x,1.7+y) for x,y in p],c) for p,c in (([(-.8,.1),(-.3,.75),(.05,.2),(-.35,-.15)],"c2"),([(.15,.3),(.3,.85),(.8,.35),(.55,-.05)],"muted"),([(-.6,-.3),(-.2,-.25),(.1,-.8),(-.35,-.8)],"ink"),([(.1,.05),(.5,-.15),(.75,-.5),(.3,-.75),(.05,-.3)],"c2"))]
label(8.9,4.6,"basalt",a="end",b=True,s=15); label(8.9,4.1,"fast, tiny",a="end",s=13); label(3.1,2.5,"granite","on",a="start",b=True,s=15); label(3.1,2,"slow, large","on",a="start",s=13)
```

Why does slow cooling make big crystals? Particles in a melt need time to find their places in a crystal. With thousands of years underground, a few crystals grow large. At the surface, the lava hardens in days, and many tiny ones form at once. Obsidian cools so fast that no crystals form at all, and it's a natural glass.

!!! ex "Identify the rock"
    - Visible grains of sand and a shell: **sedimentary**. Melting or heavy pressure would have destroyed the shell.
    - Interlocking crystals of pink, white, and black, with no layers: **igneous**, cooled slowly.
    - Wavy light and dark bands: **metamorphic**. Pressure lined up the minerals.

    Bands and layers look alike at first. Layers are made of *grains* that could be rubbed off. Bands are made of *crystals*.

### The rock cycle

melting → cooling → igneous. Weathering, erosion, pressing → sedimentary. Heat and pressure → metamorphic. There's no fixed order: a sedimentary rock can be weathered again and become new sedimentary rock. The energy comes from Earth's inside (melting, uplift) and from the Sun (weather).

```fig The rock cycle has shortcuts in every direction
view(0,10,0,5.8)
blob([(3.6,4.9),(4.4,5.6),(5.8,5.5),(6.5,4.7),(5.5,4.2),(4.2,4.2)],"c2",True); label(5,4.9,"Igneous",c="on",b=True,s=15)
blob([(6.8,1.2),(7.4,2),(9,2),(9.8,1.2),(8.8,.5),(7.4,.5)],"c4",True); label(8.3,1.25,"Sedimentary",c="on4",b=True); blob([(.2,1.2),(1,2),(2.6,2),(3.3,1.2),(2.4,.5),(.9,.5)],"c3",True); label(1.75,1.25,"Metamorphic",c="on",b=True)
curve([(6.6,4.5),(8,3.5),(8.4,2.2)],"ink",2.5,head=True); lines(8.25,3.75,["weather, move,","press together"],a="start",s=12)
arrow(6.7,1.2,3.5,1.2,"ink",2.5); label(5.05,.8,"heat and pressure",s=12); curve([(1.7,2.2),(2.1,3.5),(3.5,4.6)],"ink",2.5,head=True); lines(1.75,3.75,["melt, then","cool"],a="end",s=12)
curve([(4.5,4.05),(4.1,3),(2.9,2.15)],"muted",2,True,True); curve([(3.3,1.8),(5,2.3),(6.7,1.75)],"muted",2,True,True)
```

Limestone becomes marble, shale becomes slate, and sandstone becomes quartzite.

The line between metamorphic and igneous is *melting*. Baking clay makes a brick, and it changes without becoming liquid. If the rock melts completely, it has become magma, and when that hardens, the rock is igneous. The heat comes from being buried deeply or from magma nearby.

### Minerals

Natural, inorganic, solid, with a definite composition and crystal structure. Coal isn't one, because it comes from plants. Identify minerals by:

- **Hardness** (Mohs scale, 1 talc to 10 diamond). A harder one scratches a softer one.
- **Streak**, the color of its powder. More reliable than its surface color, which can vary.
- **Luster**, **cleavage** (breaks along flat planes), and special tests: calcite fizzes in acid, and magnetite is magnetic.

!!! ex "Use hardness as a ruler"
    A mystery mineral scratches a copper penny (about 3.5) but not glass (about 5.5). So its hardness is between 3.5 and 5.5. Fluorite, at 4, would fit. Quartz, at 7, would have scratched the glass.

    Why not go by color? Quartz can be clear, pink, purple, or brown, depending on tiny impurities. Its hardness is always 7. Fool's gold looks like gold, but it leaves a greenish-black streak, while real gold leaves a yellow one.

### Breaking and moving

- **Weathering** breaks rock *in place*. **Physical:** ice wedging, roots. **Chemical:** acid rain dissolving limestone, iron rusting.
- **Erosion** *carries it away*: water, wind, ice, gravity.
- **Deposition** drops it, where water or wind slows down. The heaviest pieces fall first.

```fig Break, carry, drop. Where the river slows, the heaviest pieces settle first.
view(0,12,0,5,500)
solid([(.3,.4),(.3,4.3),(1.4,4.6),(2.4,4),(3.3,2.7),(7.2,1.7),(8,1),(11.7,.7),(11.7,.4)],"muted"); solid([(3.3,2.72),(7.2,1.72),(8,1.02),(11.7,.72),(11.7,1.72),(7.2,1.95),(3.3,2.95)],"acc")
[seg(*a,"ink",w=2.5) for a in ((1,4.35,1.3,3.6),(1.3,3.6,1,3.1),(1.9,4.2,1.9,3.5))]; [disc(x,y,r,"c2") for x,y,r in ((3.9,2.75,.1),(5,2.5,.12),(6.1,2.2,.1),(7.9,1.27,.2),(8.35,1.17,.19),(9,1.06,.12),(9.35,1.02,.11),(9.9,.93,.06),(10.2,.91,.06),(10.6,.88,.05),(11,.86,.05))]
label(2.3,4.65,"weathering breaks it",a="start",b=True,s=14); arrow(4.3,3.35,6.5,2.75,"c2",3); label(5.7,3.45,"erosion carries it","c2",a="start",b=True,s=14); label(9.8,2.2,"deposition drops it","acc",b=True,s=14)
```

Water is unusual in that it expands when it freezes, by about 9%. In a crack, that pushes the sides apart. It melts, runs deeper, and freezes again. This works best where the temperature crosses the freezing point again and again, and not where it's always cold.

Breaking a rock also speeds up chemical weathering, because there's more surface for water and acid to reach. Moving water carries what it can. Fast water moves boulders, and slow water only mud. So when a river slows down, it drops gravel first, then sand, and then clay, and sorts them as it goes.

Rivers cut V-shaped valleys and glaciers carve U-shaped ones. **Soil** is weathered rock plus decayed living things (**humus**). Plant roots hold it, so clearing the plants leads to erosion.

!!! trap "Weathering or erosion?"
    Did the material move? If not, it's weathering.

Most scenes have both, one after the other. Ice cracks a boulder (weathering), a stream carries the pieces away (erosion), and they settle in a lake (deposition). In a question, underline the verb: *cracks, dissolves, rusts* or *carries, blows, washes away*.

---quiz
Q: A rock has large, interlocking crystals. How did it most likely form?
* Lava cooled quickly at the surface
*= Magma cooled slowly underground
* Sand was pressed together
* Shells collected on the sea floor
E: Slow cooling gives crystals time to grow.
Q: Water freezes in a crack and splits a boulder. What is this?
*= Physical weathering
* Chemical weathering
* Erosion
* Deposition
E: The rock breaks but its composition doesn't change, and nothing is carried away.
Q: In which type of rock are fossils most often found?
* Igneous
*= Sedimentary
* Metamorphic
* They are equally common in all three
E: Heat destroys fossils in the other types. Sediment can bury and preserve remains.
Q: A mineral scratches glass and is scratched by quartz. Glass has a hardness of about 5.5 and quartz 7. What could its hardness be?
* 4
* 5
*= 6
* 8
E: It must be between 5.5 and 7.
Q: Limestone is buried deeply and changed by heat and pressure without melting. What does it become?
* Granite
*= Marble
* Sandstone
* Basalt
E: Change without melting is metamorphic. If it melted and cooled, it would be igneous.
Q: Where does a river usually drop the most sediment?
* Where it flows down a steep mountain
*= Where it enters a lake or the sea and slows down
* At a waterfall
* Where the channel is narrowest
E: Slower water can't carry as much. That is how deltas form.

=== plate-tectonics | Plate tectonics
tests: 5442:IV
sum: Earth's outer shell is broken into plates that move a few centimeters a year, and most of the action is at their edges.

### Layers

| Layer | State |
|---|---|
| Crust | solid. Oceanic is thin and dense, continental is thick and light |
| Mantle | solid, but flows very slowly |
| Outer core | **liquid** iron and nickel, makes the magnetic field |
| Inner core | **solid**, because of enormous pressure |

The **lithosphere** (crust and top of the mantle) forms the plates. They ride on the softer **asthenosphere**. Heat from inside drives convection, and the sinking edges of old plates pull the rest along.

We know about the inside mainly from **earthquake waves**. P waves go through solids and liquids. S waves go only through solids and don't cross the outer core, which shows that it's liquid.

```fig S waves stop at the liquid outer core. P waves bend and pass through.
view(0,12,0,5.8,500)
X,Y=4.6,2.9; circ(X,Y,2.7,"c2",fill=True); disc(X,Y,1.5,"c4"); disc(X,Y,.6,"bad"); circ(X,Y,2.7,"ink"); disc(X,Y+2.7,.17,"bad"); label(X+1.1,5.62,"earthquake","bad",a="start",b=True,s=13)
for s in (1,-1): curve([(X+.05*s,Y+2.6),(X+.45*s,Y+1.5),(X+.55*s,Y),(X+.5*s,Y-1.4),(X+.25*s,Y-2.65)],"acc",2.5,head=True)
for s in (1,-1): curve([(X+.1*s,Y+2.6),(X+1.45*s,Y+1.5),(X+1.95*s,Y+.2),(X+2.55*s,Y-.8)],"c3",2.5,head=True); arrow(X+.15*s,Y+2.55,X+.95*s,Y+1.25,"c3",2); no(X+1.0*s,Y+1.1)
for y,t,x in ((4.6,"crust: thin, solid",6.75),(3.6,"mantle: solid, flows slowly",6.9),(2.6,"outer core: liquid",6),(1.6,"inner core: solid",5.05)): seg(x,y-(.1 if y>4 else .2 if y>3 else .1 if y>2 else -1),8,y,"muted",w=1.5); label(8.1,y,t,a="start",b=True,s=12)
label(8.1,.7,"blue: P waves","acc",a="start",b=True,s=13); label(8.1,.2,"purple: S waves","c3",a="start",b=True,s=13)
```

Why is the hottest part solid? Pressure holds particles so tightly that they can't flow, even at the temperature of the Sun's surface. Heat and pressure compete. In the outer core, heat wins. Deeper in, pressure wins.

"Solid, but flows" sounds impossible. Think of a glacier: you can stand on the ice, and yet it moves downhill a few centimeters or meters a day. The mantle is like that, only far slower. Plates move at about the speed your fingernails grow.

The S-wave evidence is good detective work. Nobody has ever been there. But on the far side of Earth from an earthquake, the S waves are missing. Something in the middle stops them, and a liquid would do exactly that.

### Three kinds of boundary

| Boundary | Motion | Makes | Example |
|---|---|---|---|
| Divergent | apart | ridges, rift valleys, new crust | Mid-Atlantic Ridge |
| Convergent, ocean + continent | together, the ocean plate sinks | trench, volcanoes | Andes |
| Convergent, continent + continent | together, neither sinks | high mountains | Himalayas |
| Transform | sideways | earthquakes, few volcanoes | San Andreas Fault |

```fig Apart, together, and past each other
view(0,12,0,4.4,500)
for i,t in enumerate(("Divergent","Convergent","Transform")): label(2+4*i,4.1,t,b=True,s=15)
for i in range(2): rect(.1+4*i,.7,3.8,.7,"c2",rx=0)
solid([(.1,1.4),(1.75,1.4),(1.95,2.1),(.1,2.3)],"acc"); solid([(3.9,1.4),(2.25,1.4),(2.05,2.1),(3.9,2.3)],"acc"); solid([(1.75,1.4),(2.25,1.4),(2.05,2.15),(1.95,2.15)],"c2"); arrow(1.5,2.9,.5,2.9,"ink",3); arrow(2.5,2.9,3.5,2.9,"ink",3); label(2,.3,"ridge, new crust",s=13)
solid([(4.1,1.5),(5.6,1.5),(7.1,.7),(6.5,.7),(5.5,1.1),(4.1,1.1)],"acc"); solid([(5.75,1.55),(6.5,1.2),(7.9,1.2),(7.9,2.1),(7.2,2.1),(6.85,2.75),(6.5,2.1)],"c5"); arrow(4.2,3.2,5.4,3.2,"ink",3); arrow(7.8,3.2,7,3.2,"ink",3); label(6,.3,"trench, volcanoes",s=13)
solid([(8.3,.9),(11.1,.9),(11.7,1.75),(8.9,1.75)],"acc"); solid([(8.9,1.85),(11.7,1.85),(12,2.7),(9.5,2.7)],"c5"); arrow(9.3,1.3,10.9,1.3,"on",3); arrow(11.3,2.25,9.7,2.25,"on",3); label(10,.3,"earthquakes",s=13)
```

!!! ex "Predict what you'd find"
    An ocean plate meets a continent, and they push together.

    1. The ocean plate is denser, so it sinks.
    2. Where it bends down there's a deep trench.
    3. Deeper, water from the sinking plate lowers the melting point of the mantle above, so magma forms.
    4. The magma rises and builds volcanoes *on the continent*, some distance from the coast.
    5. The plates stick and slip, so there are strong earthquakes.

    When two continents meet, both are too light to sink. So there is no melting of that kind and few volcanoes, only crust that crumples upward. That's why the Himalayas are high but not volcanic.

When a plate sinks under another it's called **subduction**. The denser one goes down.

**Hot spots** make volcanoes in the *middle* of a plate. As the plate moves over one, a chain forms, such as Hawaii. The oldest island is the farthest from the hot spot.

```fig The hot spot stays put and the plate carries each island away, so the far one is oldest
view(0,12,0,4.8,500)
rect(.3,1.7,11.4,.8,"muted",solid=False,rx=0); rect(.3,2.5,11.4,.9,"acc",solid=False,rx=0)
for x,h,t,c in ((2.2,1,"5 million yr","muted"),(4.7,1.25,"3 million","muted"),(7,1.5,"1 million","muted"),(9.4,1.75,"new","bad")): solid([(x-h*.75,2.5),(x+h*.75,2.5),(x+.12,2.5+h),(x-.12,2.5+h)],c); label(x,4.55,t,c if c=="bad" else "ink",b=True,s=13)
solid([(9.15,.3),(9.65,.3),(9.5,2.5),(9.3,2.5)],"bad"); label(8.9,.8,"hot spot","bad",a="end",b=True); arrow(6.6,2.1,3.8,2.1,"ink",3.5); label(8,2.1,"plate moves",b=True,s=13)
```

Picture moving a sheet of paper slowly over a candle. The candle stays where it is, and you get a row of burn marks. The newest is right above the flame. The Hawaiian islands show this: the big island is still erupting, and the islands to the northwest get older and more worn down as you go. The direction of the row tells you which way the plate has been moving.

### Evidence

- Continents fit together, like South America and Africa.
- The same fossils and rock layers appear on both sides of an ocean.
- Signs of glaciers in places that are now hot.
- **Sea-floor spreading:** rock is youngest at the ridge and older on both sides, with matching magnetic stripes.
- Earthquakes and volcanoes lie along the plate edges.

```fig New rock forms at the ridge and is pushed out both ways, leaving matching stripes
view(0,12,0,4.4,500)
W=(.9,.6,1,.5,1.1,1); x=0
for i,w in enumerate(W): c="c2" if i%2==0 else "muted"; [rect(6+(x if s>0 else -x-w),1.4,w,1.4,c,solid=i%2==0,rx=0) for s in (1,-1)]; x+=w
solid([(5.8,.3),(6.2,.3),(6.06,2.8),(5.94,2.8)],"bad"); arrow(6.8,3.2,9.5,3.2,"ink",3); arrow(5.2,3.2,2.5,3.2,"ink",3); label(6,3.7,"ridge: youngest","bad",b=True,s=14); label(1.6,3.7,"older",b=True,s=14); label(10.4,3.7,"older",b=True,s=14); label(3.3,.8,"orange: north as it is now",b=True,s=12); label(8.8,.8,"gray: north was flipped",b=True,s=12)
```

Wegener proposed continental drift in 1912, but couldn't explain what moved the continents, so few accepted it. The sea-floor evidence came in the 1960s. It's a good example of how science changes with evidence.

Why are the magnetic stripes so convincing? Earth's magnetic field has flipped many times, and lava records its direction as it hardens. If new rock forms at the ridge and moves out *both* ways, each side should have the same pattern, like a mirror image. That's just what ships found. Ocean floor is also nowhere older than about 200 million years, while parts of the continents are 4 billion. The old floor has been recycled at the trenches.

Wegener was right about the movement and wrong about the cause. Scientists weren't being stubborn. A claim that large needs a way for it to happen, and he didn't have one.

### Earthquakes

The **focus** is where the rock breaks, and the **epicenter** is the point on the surface above it. Three stations are needed to locate it. **Magnitude** measures the energy (one value), and **intensity** measures the effects (it varies by place). Large undersea earthquakes can cause **tsunamis**.

!!! ex "Why three stations?"
    P waves are faster than S waves, so the gap between them grows with distance, just as the gap between lightning and thunder does. Each station can work out *how far* away the earthquake was but not in which direction. So you draw a circle around it. Two circles cross at two points. A third picks out which one is right.

Each step in magnitude is 10 times the ground motion and about 32 times the energy. So a magnitude 7 releases about $32\times32\approx1{,}000$ times the energy of a magnitude 5. Yet a 6 under a city can do more damage than an 8 in an empty desert, and that's the difference between magnitude and intensity.

!!! trap "Plates and continents"
    A plate usually carries both land and ocean floor. The coast isn't the edge of the plate: the east coast of the United States is in the middle of one.
---quiz
Q: What is found where an oceanic plate sinks beneath a continental plate?
* A mid-ocean ridge
*= A deep trench and a line of volcanoes
* Only a wide valley
* Nothing, since plates don't interact
E: The sinking plate leads to melting, and the magma rises to form volcanoes such as the Andes.
Q: Rocks on the ocean floor get older as you move away from a mid-ocean ridge. What does this support?
* The ocean is getting deeper everywhere
*= New crust forms at the ridge and spreads outward
* The Moon pulls on the crust
* Old rocks float upward
E: This is sea-floor spreading.
Q: S waves don't pass through Earth's outer core. What does this show?
* The outer core is empty
*= The outer core is liquid
* The outer core is solid iron
* The outer core is very cold
E: S waves can't travel through a liquid.
Q: Which formed the Himalayas?
* Two plates moving apart
* A hot spot
*= Two continental plates colliding
* Two plates sliding past each other
E: Neither plate is dense enough to sink, so the crust crumples upward.
Q: Why was Wegener's idea of continental drift rejected at first?
* The continents don't fit together
*= He couldn't explain what force moved the continents
* He had no fossil evidence
* Others had already proved it
E: He had good evidence that they had moved, but no convincing mechanism.
Q: The Hawaiian Islands are older toward the northwest. What explains this?
* The islands are sinking
*= The Pacific Plate is moving northwest over a hot spot
* Waves wear down the southeastern islands
* The islands are at a transform boundary
E: Each island formed over the hot spot and was then carried away.

=== water-and-oceans | Water and the oceans
tests: 5442:IV
sum: The Sun drives the water cycle, and almost all of Earth's water is too salty to drink.

### Where the water is

About 97% is salt water. Of the 3% that is fresh, roughly two-thirds is frozen in glaciers and ice sheets, and most of the rest is underground. Lakes and rivers hold a tiny part.

```fig If all of Earth's water were 100 squares: 97 salty, 2 frozen, and 1 for almost everything else
view(0,12,0,4.8,500)
for i in range(100): rect(.7+.42*(i%10),4.2-.42*(i//10),.38,.38,"acc" if i<97 else "c3" if i<99 else "c5",rx=2)
for y,t,c,u in ((3.9,"salt water",'acc',"97"),(2.9,"ice","c3","about 2"),(1.9,"liquid fresh water","c5","about 1")): rect(5.8,y-.2,.4,.4,c,rx=2); label(6.5,y,u+"  "+t,c,a="start",b=True,s=15)
label(5.8,1.1,"nearly all of that 1 is underground",a="start",s=13)
```

Small numbers are easier to picture. If all the water on Earth filled a 100-liter tub, about 3 liters would be fresh. Two of those would be ice, and nearly all of the third would be underground. The lakes and rivers we think of as "the water supply" would fit in a couple of spoons. That's why keeping them clean matters so much.

### The water cycle

**Evaporation** (mostly from oceans) and **transpiration** (from plants) → **condensation** into clouds → **precipitation** → **runoff** to rivers, or **infiltration** into the ground → back to the sea. The Sun supplies the energy, and gravity brings the water down.

```fig The water cycle. The Sun lifts the water, and gravity brings it back.
view(0,10,0,5.8,480)
disc(.9,5,.55,"c4"); solid([(4.6,0),(10,0),(10,3),(8.7,4.1),(7.2,2.4),(6,1.4),(4.6,1)],"c5"); solid([(0,0),(5,0),(4.6,1),(0,1)],"acc"); rect(4.6,0,5.4,.4,"blue1",rx=0); label(7.6,.2,"groundwater",s=12,b=True); label(2.1,.5,"ocean",c="on",b=True)
for x,y in ((5.9,4.9),(6.6,5.1),(7.3,4.9)): disc(x,y,.45,"muted")
for x in (6.2,6.7,7.2): seg(x,4.2,x-.2,3.4,"acc",w=3)
curve([(2,1.15),(2.2,2.5),(3.1,3.8)],"c2",3,True,True); label(2,2.6,"evaporation",b=True,a="end",s=13); curve([(3.3,4.2),(4,4.8),(5.2,5)],"c2",3,True,True); label(3.9,5.25,"condensation",b=True,s=13); label(5.85,3.75,"precipitation",b=True,a="end",s=13)
curve([(7.3,2.2),(6,1.3),(4.9,.95)],"on",3,head=True); label(7.4,1.5,"runoff",c="on",b=True,a="start",s=13); arrow(8.7,2.6,8.7,.6,"on",2.5); label(8.9,2.2,"soaks in",c="on",b=True,a="start",s=13)
```

Why is rain fresh if most of it comes from the sea? Only the water evaporates, and the salt stays behind. And why do clouds form high up? Rising air expands and cools, and cool air can hold less water vapor, so the extra condenses. It needs something to condense *on*, such as a speck of dust or sea salt. You see the same thing on a cold glass in summer. The water on the outside came from the air and not through the glass.

**Groundwater** fills the spaces in rock and soil. An **aquifer** is rock that holds and passes water. The **water table** is the top of the filled part. Pumping faster than rain refills it lowers the table. Pollution spilled on the ground can end up in it.

```fig A well works only while it reaches below the water table. Heavy pumping pulls the table down.
view(0,12,0,5,500)
rect(.3,.4,11.4,3.3,"c2",solid=False,rx=0); solid([(.3,.9),(11.7,.9),(11.7,2.6),(9.2,2.5),(8,1.7),(6.8,2.5),(.3,2.6)],"acc"); rect(.3,.4,11.4,.5,"muted",rx=0); seg(.3,3.7,11.7,3.7,"c5",w=5); seg(.3,2.6,11.7,2.6,"ink",True,2)
for x,d in ((2.6,1.6),(8,1.3)): rect(x-.14,d,.28,4.2-d,"bg",line="ink",rx=0)
rect(5-.14,2.85,.28,1.35,"bg",line="ink",rx=0); label(5,4.55,"dry","bad",b=True); label(2.6,4.55,"works","c5",b=True); label(8,4.55,"heavy pumping","c2",b=True); label(.6,2.9,"water table",a="start",b=True,s=12); label(4.6,1.5,"aquifer","on",b=True,s=15); label(6,.64,"rock that water can't pass","on",b=True,s=12)
```

A **watershed** is all the land that drains to one river. What happens on a farm upstream affects the water downstream. Paving over soil increases runoff, so **floods** are larger and faster. Flood plains and wetlands soak up water and reduce them.

!!! ex "Follow a raindrop in two places"
    *In a forest,* leaves break its fall, the soil soaks it up, and it reaches the stream days later through the ground.

    *In a parking lot,* it can't soak in. It runs over the asphalt in minutes, picks up oil, and reaches the stream along with every other drop. The stream rises fast, and less water goes into the ground, so wells get less too.

    One change, paving, causes three problems: more flooding, dirtier streams, and less groundwater.

Good aquifers are made of sand or sandstone, with connected spaces. Clay has spaces as well, but they're so tiny that water hardly moves. Two words describe this: **porosity** is how much space there is, and **permeability** is how easily water gets through.

### Oceans

- **Surface currents** are driven by wind and turned by Earth's rotation (the **Coriolis effect**). They carry warm water toward the poles. The Gulf Stream gives Britain milder winters than places in Canada at the same latitude.
- **Deep currents** are driven by **density**: cold, salty water sinks near the poles and moves slowly around the world.
- **Upwelling** brings cold water with nutrients to the surface, so fishing is good there.
- **Salinity** averages about 35 grams per kilogram. It's higher where evaporation is strong and lower near rivers.

Two things make water denser: cold and salt. Near the poles there is both. When seawater freezes, the ice leaves most of its salt behind, so the water around it becomes saltier and heavier and sinks. Near the equator the water is warm and light and stays on top. One trip around the world takes about a thousand years.

Fish need the upwelling because of a mismatch. Light is at the top, and nutrients sink to the bottom with everything that dies. Where deep water rises, the two come together, algae grow, and the whole food chain benefits.

Oceans also take in heat and carbon dioxide. More carbon dioxide makes the water more acidic, which harms corals and shellfish.

### How water shapes land

Rivers cut valleys and build **deltas**. Slightly acidic groundwater dissolves limestone to make **caves** and **sinkholes**. Waves wear away headlands and build beaches.

Why does a river build land where it meets the sea? It slows down suddenly, and slow water can't carry its load. The mud and sand settle, year after year. Dams upstream hold that mud back, so many deltas are now shrinking.

!!! trap "Clouds aren't water vapor"
    Water vapor is invisible. Clouds are tiny drops or ice crystals.

Look closely at a boiling kettle. Just above the spout there's a clear gap, and then white mist. The clear part is the water vapor. The white part is tiny drops that formed as it cooled. Your breath on a cold day shows the same thing.

---quiz
Q: Where is most of Earth's fresh water?
* In rivers
* In lakes
*= In glaciers and ice sheets
* In clouds
E: About two-thirds is frozen, which is why usable fresh water is limited.
Q: What drives deep ocean currents?
* The wind
*= Differences in density caused by temperature and salt
* The Moon's gravity alone
* Fish migration
E: Cold, salty water is denser and sinks. Wind drives the surface currents.
Q: A town replaces a large field with a parking lot. What is the most likely effect after heavy rain?
* More water soaks into the ground
*= More water runs off, and streams rise faster
* Less water reaches the streams
* The water table rises
E: Pavement blocks infiltration.
Q: Which part of the water cycle involves plants releasing water vapor?
* Infiltration
* Condensation
*= Transpiration
* Runoff
E: Water leaves through small openings in the leaves.
Q: What supplies most of the energy for the water cycle?
*= The Sun
* Earth's core
* The Moon
* Ocean waves
E: It evaporates the water. Gravity then brings it back down.

=== weather-and-climate | Weather and climate
tests: 5442:IV
sum: Weather is what happens today. Climate is what you expect over decades. Uneven heating by the Sun drives both.

### The atmosphere

From the ground up: **troposphere** (weather), **stratosphere** (ozone layer), mesosphere, thermosphere. It is about 78% nitrogen and 21% oxygen.

Air is heavy, and all of it is pressing down on you. The pressure drops as you climb, because there's less air above you. Why is it *colder* on a mountain if you're closer to the Sun? A few kilometers are nothing out of 150 million. The air is warmed mostly from below, by the ground, and rising air expands, which cools it.

### Air pressure and wind

Warm air rises and leaves **low** pressure. Cool air sinks and makes **high** pressure. Wind blows from high to low.

- **Low:** rising air cools, water condenses, clouds and rain.
- **High:** sinking air warms, clear skies.

**Sea breeze:** by day the land warms faster than the water, air rises over the land, and a breeze comes in from the sea. At night it reverses.

```fig Land heats and cools faster than water, so the breeze turns around
view(0,12,0,5,500)
for X,t,d in ((.3,"day: breeze from the sea",1),(6.3,"night: breeze from the land",0)):
    rect(X,.9,2.7,.9,"acc",rx=0); rect(X+2.7,.9,2.7,.9,"c2" if d else "muted",rx=0); label(X+1.35,1.35,"cool sea" if d else "warm sea","on",b=True,s=13); label(X+4.05,1.35,"hot land" if d else "cool land","on",b=True,s=13); label(X+2.7,.4,t,b=True,s=13)
    L=[(X+1.4,2.2),(X+4,2.2),(X+4,4.1),(X+1.4,4.1)]; L=L if d else [L[1],L[0],L[3],L[2]]
    u=1 if d else -1; arrow(L[0][0]+.3*u,2.2,L[1][0]-.3*u,2.2,"acc",4); arrow(L[1][0],2.5,L[2][0],3.8,"bad",3); arrow(L[2][0]-.3*u,4.1,L[3][0]+.3*u,4.1,"muted",2.5); arrow(L[3][0],3.8,L[0][0],2.5,"acc",3)
```

"Warm air rises" is the start of nearly everything here. Warm air is less dense, so it floats up, and there's less air left pressing on the ground: low pressure. Air moves in from the sides to replace it, and that's wind. Earth's rotation turns the moving air, so instead of going straight in, it spirals. In the Northern Hemisphere, it goes counterclockwise around a low.

!!! ex "Sea breeze, step by step"
    1. The Sun shines equally on land and sea.
    2. Land has a low specific heat, so it warms faster.
    3. The air over it warms, rises, and leaves low pressure.
    4. Cooler air from over the sea moves in.
    5. At night the land cools faster, so the sea is now the warmer one, and everything runs in reverse.

    Winds are named for where they come *from*. A sea breeze comes from the sea, and a north wind blows toward the south.

### Fronts

| Front | What happens | Weather |
|---|---|---|
| Cold | cold air pushes under warm air | short, heavy storms, then cooler |
| Warm | warm air slides up over cold air | long, light rain, then warmer |
| Stationary | neither moves | days of clouds and rain |

```fig A cold front is steep, so the storm is short and heavy. A warm front slopes gently, so the rain is light and long.
view(0,12,0,4.6,500)
for X in (0,6.2): rect(X,.7,5.8,3.1,"soft",rx=0); seg(X,.7,X+5.8,.7,"ink",w=2)
solid([(0,.7)]+[(3.3*k/40,.7+1.9*(1-(k/40)**3)**.6) for k in range(41)],"acc"); label(1.4,1.4,"cold air",c="on",b=True); label(4.5,1.2,"warm air",c="c2",b=True); curve([(3.9,1.6),(3.6,2.4),(3,3.1)],"c2",3.5,head=True)
for x in (3.5,4,4.5): disc(x,3.3,.36,"muted")
label(2.9,4.2,"Cold front",b=True,s=15)
solid([(8,.72),(12,2.4),(12,.72)],"acc"); label(10.9,1.15,"cold air",c="on",b=True); label(7.2,1.3,"warm air",c="c2",b=True); arrow(8.15,1.35,10.3,2.25,"c2",3.5)
for x,y in ((9.6,2.9),(10.3,3.1),(11,3.25),(11.5,3.4)): disc(x,y,.26,"muted")
label(9.1,4.2,"Warm front",b=True,s=15)
for X in (2.2,8.4): arrow(X,.32,X+1.5,.32,"ink",2)
```

Why does the kind of front decide the kind of rain? Cold air is dense and pushes in low, like a shovel, and throws the warm air up steeply. Fast rising makes tall clouds and sudden downpours over a narrow strip. Warm air can't push cold air away. It slides up over it on a long, gentle slope, so the clouds are flat and wide, and the rain is light and lasts for hours.

An **air mass** takes on the character of where it formed: *maritime* is wet, *continental* dry, *tropical* warm, *polar* cold.

**Dew point:** the temperature at which the air is full of water and drops begin to form. The closer the temperature is to it, the more likely fog or rain is.

**Relative humidity** compares how much water vapor is in the air with how much there could be at that temperature. Warm air can hold more. So if air cools overnight and no water is added, its relative humidity *rises*. At the dew point it reaches 100%, and drops form on the grass. That's why mornings are often foggy and the fog disappears as the Sun warms the air.

### Severe weather

- **Thunderstorm:** warm, moist air rises quickly.
- **Tornado:** from strong thunderstorms, small, short, and violent.
- **Hurricane:** needs warm ocean water (about 27°C). It is hundreds of kilometers wide and weakens over land, because it loses its supply of warm water.

### Instruments

Barometer: pressure. Anemometer: wind speed. Hygrometer: humidity. A **falling** barometer means that a storm may be coming.

### What controls climate

Latitude (the angle of sunlight), altitude (higher is colder), distance from water, ocean currents, and mountains. Moist air rises over a mountain and drops its rain on the windward side. The other side is dry: a **rain shadow**.

```fig Air loses its water on the way up, so nothing is left for the far side
view(0,12,0,5,500)
solid([(2.3,.6),(6,3.8),(9.3,.6)],"muted"); rect(.3,.35,2.2,.35,"acc",rx=0); rect(9.1,.35,2.6,.35,"c4",rx=0); curve([(.5,1.3),(2.2,1.6),(4.1,3.2),(6,4.4),(7.9,3.1),(9.7,1.6),(11.3,1.3)],"acc",3.5,head=True)
cloud(3.1,4,2.2,1.1,"muted"); [seg(x,y,x-.1,y-.3,"acc",w=2.5) for x,y in ((2.3,3.3),(2.8,3.1),(3.3,3.2),(2.5,2.8),(3,2.7))]; [(seg(x,y,x,y+.45,"c5",w=3),disc(x,y+.55,.2,"c5")) for x,y in ((3.2,1.3),(3.9,1.9),(4.6,2.5))]
label(1.4,2.3,"wet side","acc",b=True,s=15); label(10.3,2.5,"rain shadow","c2",b=True,s=15); label(10.3,2,"dry",s=13); label(6,1.3,"mountain","on",b=True,s=14)
```

!!! ex "Two cities at the same latitude"
    San Francisco and Kansas City are at about the same distance from the equator, so they get similar sunlight. Yet San Francisco stays mild all year, and Kansas City has hot summers and cold winters. The difference is the ocean. Water warms and cools slowly, and the wind usually blows from the sea toward San Francisco. Kansas City is far from any ocean.

    When two places differ, go down the list: latitude, altitude, water, currents, mountains. Cross out what's the same, and what is left is your cause.

A rain shadow is two steps. Air forced up the mountain cools, and its water falls as rain. On the far side, the same air, now dry, sinks and warms. So one slope can have a forest and the other a desert.

### Climate change

Average temperatures have risen by about 1.1°C or more since the late 1800s, along with carbon dioxide from burning fossil fuels. Ice cores show that carbon dioxide is higher now than at any time in at least 800,000 years. Effects include melting ice, rising seas, and more intense heat waves and heavy rain. Scientists have ruled out the Sun as the cause of the recent change: its output hasn't risen, and the upper atmosphere has *cooled* while the lower part warmed.

!!! trap "A cold day doesn't disprove it"
    One cold week is weather. Climate is the average over about 30 years.

Climate is what you expect, and weather is what you get. Your climate tells you what clothes to own, and the weather tells you which to put on today. A rising average still allows cold days. It makes them rarer and makes hot ones more common, just as a die that is slightly loaded toward six still rolls a one now and then.

---quiz
Q: Which statement describes climate and not weather?
* It is raining in Trenton this afternoon
* A cold front will pass tonight
*= Summers in Arizona are usually hot and dry
* Yesterday's high was 74°F
E: It describes the typical pattern over many years.
Q: A cold front moves into an area of warm, moist air. What weather is most likely?
* Clear skies for several days
*= A short period of heavy rain or thunderstorms
* A long period of light drizzle
* No change
E: The dense, cold air lifts the warm air quickly. Slow, steady rain goes with a warm front.
Q: Why do hurricanes weaken when they move over land?
* The land is too high
*= They lose the warm, moist air from the ocean that supplies their energy
* The land is always colder than the sea
* Wind can't blow over land
E: Condensing water vapor releases the heat that drives the storm. Friction also slows it a little.
Q: On a sunny afternoon at the beach, the wind usually blows from the sea to the land. Why?
* The Moon pulls the air
* The sea warms faster than the land
*= The land warms faster, so air rises over it and cooler sea air moves in
* Waves push the air
E: Water has a high specific heat and warms slowly.
Q: One side of a mountain range has forests, and the other is a desert. What is the best explanation?
* The desert side is closer to the equator
*= Moist air loses its water as it rises over the windward side
* The desert side gets no sunlight
* The soil can't hold water
E: This is a rain shadow.
Q: A barometer reading falls quickly. What should you expect?
* Clear, calm weather
*= Stormy weather
* A rise in temperature only
* No change
E: Falling pressure means rising air, which brings clouds and rain.
Q: Which evidence best supports the conclusion that human activity is causing recent warming?
* One very hot summer
*= Carbon dioxide has risen with the use of fossil fuels, while the Sun's output hasn't increased
* Weather forecasts have improved
* Some glaciers formed during the ice age
E: It links the cause to the effect and rules out the main alternative.
