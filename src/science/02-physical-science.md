=== atoms-and-periodic-table | Atoms and the periodic table
tests: 5442:II
sum: The number of protons says which element it is. The outer electrons say how it behaves.

| Particle | Charge | Where | Mass |
|---|---|---|---|
| Proton | + | nucleus | about 1 |
| Neutron | 0 | nucleus | about 1 |
| Electron | − | cloud around it | almost 0 |

- **Atomic number** = protons. Change it and you have a different element.
- **Mass number** = protons + neutrons.
- A neutral atom has as many electrons as protons. An **ion** has gained electrons (negative) or lost them (positive).
- **Isotopes** are atoms of the same element with different numbers of neutrons. Carbon-12 has 6 neutrons and carbon-14 has 8.

```fig Two isotopes of carbon. Six blue protons make both of them carbon.
view(0,12,0,4.4,500)
Q=[(0,0),(.5,0),(-.5,0),(.25,.43),(-.25,.43),(.25,-.43),(-.25,-.43),(.75,.43),(-.75,.43),(.75,-.43),(-.75,-.43),(0,.86),(0,-.86),(.5,.86)]
for X,n,t in ((3,6,"carbon-12"),(8.8,8,"carbon-14")):
    L=[1,0,1,0,1,0,1,0,1,0,1,0]+[0,0]
    for (x,y),p in zip(Q[:6+n],L): disc(X+x,2.6+y,.25,"acc" if p else "c2","bg")
    label(X,1.05,t,b=True,s=16); label(X,.5,f"6 protons + {n} neutrons",s=13)
disc(5.5,3.1,.18,"acc"); label(5.8,3.1,"proton","acc",a="start",b=True,s=13); disc(5.5,2.4,.18,"c2"); label(5.8,2.4,"neutron","c2",a="start",b=True,s=13)
```

Why does the number of protons decide the element? The protons set how many electrons a neutral atom has, and the electrons do all the reacting. Add a neutron and the atom gets heavier but reacts in the same way, so it's the same element. Add a proton and everything changes: a nitrogen atom is a carbon atom's neighbor with one more proton, and it behaves nothing like carbon.

To keep them straight, ask which particle changed:

| Changed | You get |
|---|---|
| protons | a different element |
| neutrons | a different isotope |
| electrons | an ion |

!!! ex "Count the particles"
    Sodium-23 has atomic number 11. So it has 11 protons and $23-11=12$ neutrons. The ion Na⁺ has lost one electron and has 10.

```fig Carbon-12: 6 protons, 6 neutrons, and 6 electrons, with 4 in the outer shell. Not to scale.
view(0,10,0,5.2)
circ(3.2,2.6,1.25,"muted"); circ(3.2,2.6,2.3,"muted")
for i,(x,y) in enumerate(((0,.5),(.35,.38),(.5,0),(.38,-.35),(0,-.5),(-.38,-.35),(-.5,0),(-.35,.38),(.17,.17),(-.17,.17),(-.17,-.17),(.17,-.17))): disc(3.2+x,2.6+y,.2,("bad","muted")[(i+(i>7)*(i//10))%2],"bg")
for r,ang in ((1.25,(60,240)),(2.3,(0,90,180,270))):
    for a in ang: disc(3.2+r*cos(radians(a)),2.6+r*sin(radians(a)),.17,"acc","bg")
for y,c,t in ((4.2,"bad","proton: +"),(3.3,"muted","neutron: 0"),(2.4,"acc","electron: −")): disc(6.5,y,.22,c); label(6.95,y,t,a="start",b=True)
lines(6.3,1.1,["protons decide the element,","outer electrons the behavior"],"muted","start",s=13)
```

Losing an electron makes an ion *positive*, and that feels backwards. Count the charges: 11 positive protons and 10 negative electrons leave $11-10=+1$. You took away a negative, so what's left is more positive.

Atoms are mostly empty space. Rutherford fired particles at gold foil: most went straight through, but a few bounced back, so there had to be a tiny, dense nucleus.

```fig The gold foil test: nearly all go through, and a few bounce off something tiny and dense
view(0,12,0,4.8,500)
for i in range(4):
    for j in range(3): circ(5.3+1.2*j,.9+1.0*i,.5,"c4",fill=True); disc(5.3+1.2*j,.9+1.0*i,.09,"ink")
for y in (.45,1.35,2.35,3.3,4.35): arrow(1.6,y,11,y,"acc",2)
arrow(1.6,2.95,5.05,2.95,"bad",2.5); arrow(5.05,2.95,2.9,4.4,"bad",2.5); label(1.3,2.4,"particles","acc",a="end",b=True,s=13) ; label(2.7,4.6,"bounced back","bad",b=True,s=13)
```

How empty? If the nucleus were a pea in the middle of a football stadium, the electrons would be somewhere out in the stands. Scientists had expected the positive charge to be spread thinly through the atom, like the dough in a raisin bun. Then nothing could have bounced back. Rutherford compared it to firing a cannon shell at tissue paper and having it come back. The old model couldn't explain the result, so the model changed.

### Reading the table

- **Columns (groups):** the same number of outer (**valence**) electrons, so similar behavior.
- **Rows (periods):** the same number of electron shells.
- **Metals** are on the left and center: shiny, bendable, good conductors, and tend to lose electrons. **Nonmetals** are at the upper right: dull, brittle, poor conductors. **Metalloids**, such as silicon, lie between.

| Group | Name | Behavior |
|---|---|---|
| 1 | alkali metals | 1 outer electron, react violently with water |
| 2 | alkaline earth metals | 2 outer electrons, reactive |
| 17 | halogens | 7 outer electrons, very reactive |
| 18 | noble gases | full outer shell, hardly react |

Why do valence electrons matter so much? Atoms are most stable with a full outer shell, which usually means 8 electrons. Sodium has 1 in its outer shell, and losing it is easier than gaining 7. Chlorine has 7, and gaining 1 is easier than losing 7. So sodium gives and chlorine takes, and together they make table salt. Noble gases are already full, so they have nothing to gain.

!!! ex "Predict from the position"
    Calcium is in group 2. It has 2 outer electrons, so it loses both and forms Ca²⁺. Chlorine is in group 17 and forms Cl⁻. To balance a +2 you need two −1s, so the compound is CaCl₂. You found the formula from the table, with no memorizing.

Atoms get **smaller** across a row, because more protons pull the same shells in. They get **larger** down a column, because there are more shells.

```fig The first 20 elements, drawn to show relative size: smaller across a row, larger down a column
view(0,12,0,5.4,500)
R=(("H",53,0,0),("He",31,7,0),("Li",167,0,1),("Be",112,1,1),("B",87,2,1),("C",67,3,1),("N",56,4,1),("O",48,5,1),("F",42,6,1),("Ne",38,7,1),("Na",190,0,2),("Mg",145,1,2),("Al",118,2,2),("Si",111,3,2),("P",98,4,2),("S",88,5,2),("Cl",79,6,2),("Ar",71,7,2),("K",243,0,3),("Ca",194,1,3))
for s,r,c,w in R: x=1.5+1.35*c; y=4.3-1.15*w; k="c3" if s in ("B","Si") else "c5" if s in ("H","He","C","N","O","F","Ne","P","S","Cl","Ar") else "acc"; disc(x,y,.06+.0021*r,k); label(x+(0 if r>80 else .3+.0021*r),y,s,"on" if r>80 else "ink",b=True,s=12)
arrow(3,5.1,9.5,5.1,"ink",2.5); label(6.2,4.75,"more protons pull harder",s=12); label(5.6,.85,"metals","acc",b=True,s=13); label(7.5,.85,"metalloids","c3",b=True,s=13); label(9.5,.85,"nonmetals","c5",b=True,s=13)
```

This explains reactivity as well. Going *down* group 1, the outer electron is farther from the nucleus and easier to lose, so potassium reacts more violently than sodium. Group 17 goes the other way. Those atoms want to *pull in* an electron, and a small atom pulls harder, so fluorine at the top is the most reactive.

!!! trap "Mass number isn't on the table"
    The table shows *average atomic mass*, such as 35.45 for chlorine. That's a weighted average of its isotopes, which is why it isn't a whole number.

For chlorine, about three atoms in four have mass 35 and one in four has mass 37. The average is $0.75(35)+0.25(37)=35.5$. It's close to 35 because there are more of those. No single chlorine atom has a mass of 35.5.

---quiz
Q: An atom has 17 protons, 18 neutrons, and 18 electrons. What is it?
* A neutral atom of argon
*= A negative ion of chlorine
* A positive ion of chlorine
* An isotope of argon
E: 17 protons makes it chlorine. One more electron than protons gives a charge of −1.
Q: How many neutrons are in an atom of iron-56? (Iron's atomic number is 26.)
N: 30
E: $56-26=30$.
V: 56-26==30
Q: Which two elements have the most similar chemical properties?
* Sodium and magnesium
*= Sodium and potassium
* Carbon and nitrogen
* Oxygen and neon
E: They are in the same group, so each has one outer electron.
Q: Why are the noble gases so unreactive?
* They have no electrons
*= Their outer electron shell is full
* They are the lightest elements
* They have no neutrons
E: Atoms react to reach a full outer shell, and these already have one.
Q: Two atoms have the same number of protons but different numbers of neutrons. What are they?
* Ions
*= Isotopes
* Molecules
* Different elements
E: They are the same element, with different masses.
Q: What did Rutherford conclude from the few particles that bounced back from gold foil?
* Atoms are solid all the way through
* Electrons are heavy
*= An atom's positive charge and most of its mass are in a tiny nucleus
* Gold has no neutrons
E: Only something small, dense, and positive could turn a fast positive particle around.

=== matter-and-bonding | States of matter, mixtures, and bonding
tests: 5442:II
sum: Heat makes particles move faster, and bonds decide how much heat it takes to pull them apart.

| State | Shape | Volume | Particles |
|---|---|---|---|
| Solid | fixed | fixed | vibrate in place |
| Liquid | takes the container's | fixed | slide past each other |
| Gas | fills the container | fills the container | far apart, fast |
| Plasma | fills the container | fills the container | so hot that electrons leave the atoms |

**During** a change of state the temperature stays the same. The energy goes into separating the particles and not into speeding them up. That's why ice water stays at 0°C until the ice is gone.

```fig Heating ice: the flat parts are melting and boiling
view(0,10,-40,140,460,230)
axes(20,50,nums=False,xl="energy added",yl="temperature")
for a in ((0,-30,1.2,0),(2.6,0,4.8,100),(8.4,100,9.6,130)): seg(*a,"acc",w=3)
seg(1.2,0,2.6,0,"c2",w=3); seg(4.8,100,8.4,100,"c2",w=3)
label(1.9,14,"melting",s=12); label(6.6,114,"boiling",s=12); label(1,-22,"ice",a="start",s=12); label(4,45,"water",a="start",s=12); label(9,106,"steam",a="start",s=12)
```

Follow the graph from left to right. On a *slope*, the heat makes particles move faster, so the temperature rises. On a *flat* part, the heat is being spent on pulling particles apart, so nothing speeds up. The boiling part is much longer than the melting part. Melting only loosens the particles, but boiling has to separate them completely.

It works in reverse, too. When steam turns back into water it gives out all that energy again. That's why a steam burn is worse than a burn from water at the same temperature.

Evaporation happens at the surface at any temperature. Boiling happens throughout the liquid at the boiling point. **Sublimation** goes straight from solid to gas, like dry ice.

```fig Solid: fixed in place. Liquid: touching, but sliding past each other. Gas: far apart and fast.
view(0,10,0,3.8)
for X,t in ((.1,"Solid"),(3.55,"Liquid"),(7,"Gas")): rect(X,.7,2.9,2.9,"soft",rx=8,line="muted"); label(X+1.45,.3,t,b=True,s=15)
for i in range(20): disc(.55+.5*(i%5),1+.5*(i//5),.235,"acc")
for x,y in ((.3,.3),(.85,.28),(1.4,.36),(1.95,.29),(2.5,.33),(.45,.85),(1.05,.82),(1.65,.9),(2.25,.84),(.35,1.42),(.9,1.36),(1.5,1.45),(2.05,1.4),(2.58,1.3)): disc(3.58+x*.97,.72+y,.235,"c5")
for x,y,a,b in ((.5,.6,.5,.3),(1.9,.5,.45,-.1),(1.1,1.4,-.5,.25),(2.2,1.7,.25,.5),(.6,2.4,.5,-.1)): arrow(7+x,.7+y,7+x+a*1.3,.7+y+b*1.3,"muted",2); disc(7+x,.7+y,.235,"c2")
```

Why does sweating cool you? The particles in a liquid don't all move at the same speed. The fastest ones escape first. Those left behind are slower on average, and a lower average speed means a lower temperature.

### Gases

Squeeze a gas to a smaller volume and the pressure rises. Heat it in a rigid container and the pressure rises. Heat it at constant pressure and it expands.

```fig Same gas, less room: the particles hit the walls more often, so the pressure goes up
view(0,12,0,4.8,500)
pts=[(.4,.5),(1.3,.3),(2.2,.7),(.7,1.1),(1.7,1.2),(2.4,1.4),(.3,1.7),(1.2,1.9),(2,2),(2.5,.2)]
for X,s,t,n in ((1.5,1,"1 L","1 atm"),(7.5,.5,"½ L","2 atm")):
    rect(X,.9,2.9,2.3*s+.1,"acc",solid=False,rx=0); [disc(X+.05+x*1,1+y*s,.1,"acc") for x,y in pts]; seg(X,.9,X,4.2); seg(X+2.9,.9,X+2.9,4.2); seg(X,.9,X+2.9,.9,w=4); rect(X+.03,.9+2.3*s+.1,2.84,.25,"ink",rx=0); arrow(X+1.45,4.5,X+1.45,1.4+2.3*s,"c2",3); label(X+1.45,.4,t,b=True,s=15); label(X+3.1,2,n,"c2",a="start",b=True,s=15)
```

All three come from one picture. Gas particles fly around and hit the walls, and **pressure** is the total push of those hits. In a smaller space they reach the walls more often. When they are hotter, they hit harder and more often. That's why a can thrown into a fire may burst, and why car tires show a lower pressure on a cold morning.

### Pure or mixed

- **Element:** one kind of atom. **Compound:** elements chemically joined in a fixed ratio, such as water.
- **Mixture:** not joined, any ratio, and can be separated physically: by filtering, magnets, evaporation, or distillation.
- **Homogeneous** mixtures look the same throughout (salt water, air). **Heterogeneous** ones don't (salad, sand and water).
- In a solution, the **solute** dissolves in the **solvent**. Heat, stirring, and small pieces make a solid dissolve faster. A **saturated** solution can't dissolve any more at that temperature.

**Density** $=\frac{\text{mass}}{\text{volume}}$. It doesn't depend on the size of the sample. Objects less dense than water (1 g/cm³) float in it.

!!! ex "Separate a mixture"
    You have sand, salt, and iron filings. Use what's *different* about each one.

    1. A magnet pulls out the iron, because only iron is magnetic.
    2. Add water. The salt dissolves, and the sand doesn't.
    3. Filter. The sand stays in the paper.
    4. Let the water evaporate. The salt is left.

    No new substance was made at any step, so these are all physical changes.

!!! ex "Will it float?"
    A block has a mass of 120 g and a volume of 150 cm³. Its density is $120\div150=0.8$ g/cm³. That's less than 1, so it floats, with about 80% of it under the water. Cut it in half and each piece has half the mass *and* half the volume, so the density is still 0.8.

### Bonds

| Bond | What happens | Between | Typical properties |
|---|---|---|---|
| Ionic | electrons are **transferred** | metal and nonmetal | crystals, high melting point, conducts when dissolved |
| Covalent | electrons are **shared** | nonmetals | low melting point, usually doesn't conduct |
| Metallic | electrons move freely among all atoms | metals | conducts, bends |

```fig Transferred, shared, or free to roam
view(0,12,0,4.8,500)
circ(1,2.9,.75,"acc",fill=True); circ(3,2.9,.75,"c5",fill=True); label(1,2.9,"Na⁺",b=True,s=16); label(3,2.9,"Cl⁻",b=True,s=16); curve([(1.2,3.75),(2,4.3),(2.8,3.75)],"c2",2.5,head=True); disc(2,4.28,.13,"c2"); label(2,1.5,"ionic",b=True,s=16); label(2,.95,"electron handed over",s=12)
circ(5.5,2.9,.8,"c5",fill=True); circ(6.6,2.9,.8,"c5",fill=True); label(5.2,2.9,"Cl",b=True,s=16); label(6.9,2.9,"Cl",b=True,s=16); disc(6.05,3.1,.12,"c2"); disc(6.05,2.7,.12,"c2"); label(6.05,1.5,"covalent",b=True,s=16); label(6.05,.95,"pair shared",s=12)
for i in range(3):
    for j in range(3): circ(8.9+.95*i,4.15-.9*j,.33,"acc",fill=True); label(8.9+.95*i,4.15-.9*j,"+",b=True,s=14)
for x,y in ((9.4,3.65),(10.3,3.8),(9.35,2.75),(10.35,2.85),(11.25,3.65),(8.5,2.85)): disc(x,y,.1,"c2")
label(9.85,1.5,"metallic",b=True,s=16,c="ink"); label(9.85,.95,"electrons wander",s=12)
```

The properties follow from the bonds. In an ionic crystal, every ion is held on all sides by opposite charges, so it takes a lot of heat to loosen them. In the solid, the ions can't move, so it doesn't conduct. Dissolve it and the charged ions are free to move, so now it does. In a metal, the free electrons carry a current, and they let the layers slide without breaking apart. That's why metals bend and salt crystals shatter.

A water molecule has slightly charged ends, so the molecules attract each other through **hydrogen bonds**. These cause surface tension and a high boiling point, and make ice less dense than water.

!!! trap "Bubbles in boiling water"
    They're water vapor, not air and not hydrogen and oxygen. Boiling doesn't break up the molecules.

Ice floating is a strange fact that matters a great deal. Most solids sink in their own liquid. In ice, hydrogen bonds hold the molecules in an open pattern with more space between them. So lakes freeze from the top down, and the ice shelters the water and the fish below it.

---quiz
Q: A solid is heated steadily. While it melts, its temperature stays the same. Why?
* The heater turns off
*= The energy goes into overcoming the attractions between particles
* The particles stop moving
* The mass decreases
E: The average speed of the particles, which is the temperature, doesn't rise until melting is finished.
Q: A block has a mass of 60 g and a volume of 80 cubic cm. Will it float in water?
*= Yes, because its density is 0.75 g per cubic cm
* No, because its density is 1.33 g per cubic cm
* Yes, because it's light
* No, because its mass is more than 1 g
E: $60\div80=0.75$, which is less than water's 1.0.
V: R(60,80)==R(3,4)
Q: Which method would separate salt from salt water?
* Filtering through paper
* Using a magnet
*= Evaporating the water
* Letting it stand
E: Dissolved salt passes through a filter. When the water evaporates, the salt is left.
Q: What kind of bond joins sodium and chlorine in table salt?
*= Ionic
* Covalent
* Metallic
* Hydrogen
E: Sodium gives an electron to chlorine, and the opposite charges attract.
Q: A sealed, rigid can is heated. What happens to the gas inside?
* Its volume increases
*= Its pressure increases
* Its mass increases
* Its particles become larger
E: The particles hit the walls faster and more often. The volume can't change, and the particles themselves don't grow.
Q: What are the bubbles in a pot of boiling water made of?
* Air
* Hydrogen and oxygen
*= Water vapor
* Heat
E: Boiling is a physical change. The water molecules stay whole and only move apart.
Q: Which is a compound?
* Air
* Oxygen gas
*= Carbon dioxide
* Salt water
E: It has two elements joined in a fixed ratio. Oxygen gas is an element, and the other two are mixtures.

=== chemical-reactions | Chemical reactions
tests: 5442:II
sum: Atoms are rearranged, never made or destroyed, so the same atoms must be on both sides.

### Physical or chemical change

A **chemical** change makes a new substance. Signs are a gas, a solid forming from solutions (**precipitate**), a color change, light, or a temperature change. No single sign is proof. A **physical** change alters only the form: cutting, melting, dissolving.

Burning, rusting, cooking an egg, and digesting are chemical. Boiling and breaking are physical.

A good test is to ask, "Is it still the same substance?" Melted ice is water, and steam is water too. Ash isn't wood, and you can't turn it back. But "can it be reversed?" isn't a perfect test. Tearing paper can't be undone, and it's physical. Charging a battery reverses a chemical change.

Dissolving salt is usually called physical, because evaporating the water gives you the same salt back.

### Conservation of mass

In a closed container the mass before equals the mass after. When a log burns, the ash weighs less because gases escaped. When iron rusts it gets heavier because oxygen joined it.

Why must it balance? A reaction only *rearranges* atoms. None are made and none disappear. So if 4 hydrogen atoms go in, 4 must come out somewhere.

!!! ex "Balance methane burning"
    $\text{CH}_4+\text{O}_2\rightarrow\text{CO}_2+\text{H}_2\text{O}$

    1. Carbon: 1 on each side ✓.
    2. Hydrogen: 4 on the left and 2 on the right. Put a 2 in front of $\text{H}_2\text{O}$.
    3. Oxygen: the right side now has $2+2=4$. The left has 2. Put a 2 in front of $\text{O}_2$.
    4. Result: $\text{CH}_4+2\text{O}_2\rightarrow\text{CO}_2+2\text{H}_2\text{O}$.

    Leave oxygen until last, because it appears in two products. Writing $\text{H}_4\text{O}$ would also give 4 hydrogens, but no such substance is being made.

To balance an equation, change only the big numbers in front, never the small ones, because changing a small number changes the substance.

$$2\text{H}_2+\text{O}_2\rightarrow2\text{H}_2\text{O}$$

```fig The same six atoms, before and after
view(0,11,0,3.4,480)
def H(x,y): disc(x,y,.33,"c4","ink"); label(x,y,"H",c="on4",b=True,s=13)
def O(x,y): disc(x,y,.5,"bad","ink"); label(x,y,"O",c="on",b=True,s=15)
for y in (2.6,1.5): H(.6,y); H(1.2,y)
label(2,2.05,"+",b=True,s=22); O(2.9,2.05); O(3.8,2.05); arrow(4.8,2.05,6.3,2.05,"ink",3)
for x in (7.6,9.8): H(x-.55,1.65); H(x+.55,1.65); O(x,2.1)
label(.9,.45,"2 H₂",b=True,s=16); label(3.35,.45,"O₂",b=True,s=16); label(8.7,.45,"2 H₂O",b=True,s=16)
```

4 hydrogen and 2 oxygen atoms on each side.

### Types

| Type | Pattern | Example |
|---|---|---|
| Synthesis | A + B → AB | iron rusting |
| Decomposition | AB → A + B | splitting water with electricity |
| Single replacement | A + BC → AC + B | zinc in acid |
| Double replacement | AB + CD → AD + CB | acid with base |
| Combustion | fuel + oxygen → carbon dioxide + water | burning methane |

To recognize the type, count the substances. Two into one is synthesis. One into two is decomposition. An element together with a compound is single replacement, and two compounds trading partners is double. If oxygen goes in and carbon dioxide and water come out, it's combustion.

### Energy

**Exothermic** reactions give off heat (burning, hand warmers). **Endothermic** ones take it in and feel cold (instant ice packs, photosynthesis).

Where does the heat come from? Breaking a bond *always takes* energy, and forming one *always gives* energy. When methane burns, the new bonds in carbon dioxide and water give out more than it took to break the old ones, and you feel the difference as heat. In a cold pack it's the other way around: more goes in than comes out, and the extra is taken from your hand.

That also explains why a match is needed. The first bonds have to be broken before the reaction can pay for itself. This starting cost is the **activation energy**.

### Speed

Particles must collide with enough energy. So reactions go faster with higher temperature, higher concentration, more surface area (powder rather than lumps), or a **catalyst**. A catalyst lowers the energy needed and isn't used up. **Enzymes** are the catalysts in living things.

```fig A catalyst lowers the hill. The start, the finish, and the energy released don't change.
view(0,12,0,5,500)
seg(1,.6,11,.6); seg(1,.6,1,4.8); g=lambda h:(lambda x:2.3-1.1/(1+exp(-(x-6.6)*2))+h*exp(-(x-5.2)**2/1.6))
fn(g(2.2),1.4,10.6,"c2",w=3.5); fn(g(1),1.4,10.6,"c5",w=3.5); label(2.2,1.9,"reactants",b=True,s=13); label(9.8,.9,"products",b=True,s=13); label(6.5,4.3,"without","c2",a="start",b=True); label(5,2.5,"with catalyst","c5",b=True,s=13); label(1.15,4.65,"energy",a="start",s=12); seg(7.5,2.3,9.5,2.3,"muted",True,1.5); arrow(9.1,2.3,9.1,1.25,"bad",3); label(9.35,1.9,"heat given off","bad",a="start",b=True,s=12); label(6,.25,"time",s=12)
```

Connect each change to collisions:

- **Hotter:** particles move faster, so they collide more often *and* harder. Food keeps longer in a refrigerator because the reactions that spoil it slow down.
- **More concentrated:** more particles in the same space, so more collisions.
- **Powder:** only particles at the surface can react. Grinding exposes the ones that were inside. Flour dust in the air can explode, and a bag of flour can't.
- **Catalyst:** an easier path, like a tunnel through a mountain. It changes the speed, but not the amount of product you end up with.

### Acids and bases

| | Acid | Base |
|---|---|---|
| pH | below 7 | above 7 |
| Examples | vinegar, lemon juice | soap, bleach, baking soda |
| Litmus | turns red | turns blue |

Each step on the pH scale is a factor of 10, so pH 3 is 100 times as acidic as pH 5. An acid and a base **neutralize** each other to give water and a salt.

```fig Each step is ten times. Going from pH 5 to pH 3 is two steps, so 10 × 10 = 100.
view(-1,15,-1.6,3.4,500,170)
for i in range(15): rect(i-.5,.3,1,1,"bad" if i<7 else "c5" if i==7 else "acc",solid=i in(0,1,2,7,12,13,14),rx=0); label(i,.8,i,"on" if i in(0,1,2,7,12,13,14) else "ink",b=True,s=14)
for x,t in ((2.2,"lemon"),(7,"pure water"),(8.6,""),(10,"soap"),(13,"bleach")): label(x,-.2,t,s=12)
curve([(5,1.4),(4.5,2.1),(4.05,1.45)],"ink",2,head=True); curve([(4,1.4),(3.5,2.1),(3.05,1.45)],"ink",2,head=True); label(4.5,2.5,"×10",b=True,s=13); label(3.4,2.5,"×10",b=True,s=13); label(1,-1.1,"acid","bad",b=True,s=15); label(7,-1.1,"neutral","c5",b=True,s=15); label(13,-1.1,"base","acc",b=True,s=15)
```

Be careful with the scale. From pH 5 to pH 3 is two steps, and each step multiplies by 10, so it's $10\times10=100$ and not 20. Lower numbers mean *more* acidic. Adding pure water to an acid moves its pH up toward 7 but never past it, because water isn't a base.

!!! trap "Dissolving isn't disappearing"
    If you dissolve 5 g of sugar in 100 g of water, the solution has a mass of 105 g.

The sugar is still there, as single molecules too small to see. You can taste it, and if the water evaporates, it comes back. To show this to a class, weigh the water and sugar before mixing and again after.

---quiz
Q: Which is a chemical change?
* Ice melting
* Sugar dissolving in tea
*= A nail rusting
* Paper being torn
E: Rust is a new substance, iron oxide. In the others, the substance is the same.
Q: When $\text{CH}_4+x\,\text{O}_2\rightarrow\text{CO}_2+2\,\text{H}_2\text{O}$ is balanced, what is $x$?
N: 2
E: The right side has $2+2=4$ oxygen atoms, so two O₂ molecules are needed.
Q: A solution of pH 4 is compared with one of pH 7. How many times as acidic is it?
* 3
* 30
*= 1000
* 4
E: Three steps on the scale is $10^3$.
Q: A tablet dissolves faster when it is crushed. Why?
* Crushing raises its temperature
*= Crushing increases the surface area touching the water
* Crushing adds a catalyst
* Crushing changes the substance
E: More particles are exposed at once.
Q: In a sealed jar, a candle burns until it goes out. How does the total mass of the jar and its contents change?
* It decreases, because wax is used up
* It increases, because smoke is made
*= It doesn't change
* It depends on the kind of wax
E: Nothing enters or leaves, so the atoms are all still there, partly as gases.
Q: What does a catalyst do?
* Adds energy to the products
*= Lowers the energy needed to start the reaction and isn't used up
* Changes the products of the reaction
* Stops the reaction
E: It gives the reaction an easier path, so more collisions succeed.

=== forces-and-motion | Forces and motion
tests: 5442:II
sum: Forces don't keep things moving. They change motion.

### Describing motion

**Speed** is distance ÷ time. **Velocity** is speed with a direction. **Acceleration** is how quickly velocity changes: speeding up, slowing down, or **turning**. A car going around a bend at a steady 30 mph is accelerating.

On a distance–time graph the slope is speed. On a speed–time graph the slope is acceleration.

```fig The same trip on two graphs: walk, wait, then run back
view(0,12,0,5,500)
for X,t in ((.9,"distance from home"),(7.1,"speed")): arrow(X,1.1,X+4.6,1.1,"ink"); arrow(X,1.1,X,4.3,"ink"); label(X-.1,4.65,t,a="start",b=True,s=13); label(X+2.2,.6,"time",s=12)
for a,b,c in (((.9,1.1),(2.9,3.3),"acc"),((2.9,3.3),(4.1,3.3),"c2"),((4.1,3.3),(5,1.1),"c5")): seg(*a,*b,c,w=4)
seg(7.1,2,9.1,2,"acc",w=4); seg(9.1,1.13,10.3,1.13,"c2",w=4); seg(10.3,3.1,11.2,3.1,"c5",w=4); [seg(x,1.1,x,3.1,"muted",True,1.2) for x in (9.1,10.3)]
label(1.6,2.8,"walk","acc",b=True,s=13); label(3.5,3.65,"wait","c2",b=True,s=13); label(5.1,2.5,"run","c5",b=True,s=13); label(8.1,2.35,"walk","acc",b=True,s=13); label(9.7,1.5,"wait","c2",b=True,s=13); label(10.75,3.5,"run","c5",b=True,s=13)
```

!!! ex "Speed and acceleration"
    A cyclist covers 60 m in 12 s. The average speed is $60\div12=5$ m/s. Then she goes from 5 m/s to 11 m/s in 3 s. The acceleration is $\frac{11-5}{3}=2$ m/s², which means that her speed rises by 2 m/s *every second*.

How do you read the graphs? On a distance–time graph, a flat line means standing still. On a speed–time graph, a flat line means a *steady speed*, and not stopped. Before you answer anything, look at the label on the vertical axis.

### Newton's laws

1. **Inertia.** An object stays at rest or keeps moving in a straight line at a constant speed unless an unbalanced force acts. When a car stops suddenly, your body keeps going.
2. $F=ma$. A bigger force gives more acceleration, and more mass gives less. A 10 N force on 2 kg gives 5 m/s².
3. **Action and reaction.** If A pushes on B, B pushes back on A equally hard in the opposite direction. A rocket pushes gas down, and the gas pushes the rocket up.

Inertia isn't a force. It's the *tendency* of things to go on doing what they're doing. When the car stops, no force throws you forward. The car stops, and you simply haven't stopped yet. The seat belt supplies the force that slows you down.

!!! ex "Using F = ma"
    Two people push a 50 kg crate to the right with 80 N and 60 N. Friction pushes back with 40 N.

    1. Net force: $80+60-40=100$ N to the right.
    2. $a=\frac Fm=\frac{100}{50}=2$ m/s².

    The $F$ in $F=ma$ is always the *net* force. Using 140 N leaves out the friction.

Action and reaction act on **different objects**, so they don't cancel. If a truck hits a bicycle, the forces on each are equal. The bicycle is thrown farther because its mass is smaller.

```fig Equal forces, unequal masses: the bicycle's motion changes far more
view(0,12,0,4.6,500)
rect(.5,1.6,3,1.8,"acc"); rect(3.6,1.6,1.1,1.2,"acc"); [disc(x,1.45,.32,"ink") for x in (1.2,2.6,4.2)]; label(2,2.5,"10,000 kg","on",b=True)
circ(7.5,1.65,.5,"c2"); circ(9.2,1.65,.5,"c2"); [seg(*a,"c2",w=3) for a in ((7.5,1.65,8,2.45),(8,2.45,9,2.45),(9,2.45,9.2,1.65),(8,2.45,8.3,1.65),(8.3,1.65,9,2.45),(7.5,1.65,8.3,1.65),(9,2.45,8.95,2.75))]; label(8.4,.8,"100 kg with rider",b=True,s=13)
arrow(7,3.1,9.4,3.1,"c5",4); arrow(6.8,3.9,4.4,3.9,"bad",4); label(8.4,3.5,"truck on bike: 5,000 N","c5",b=True,s=13); label(5.6,4.3,"bike on truck: 5,000 N","bad",b=True,s=13); label(2.5,.75,"slows by 0.5 m/s²","acc",b=True,s=13); label(8.4,.3,"speeds up by 50 m/s²","c2",b=True,s=13)
```

If action and reaction are equal, how does anything ever move? Think of a horse and a cart. The horse pulls the cart forward, and the cart pulls the horse back. But whether the *cart* moves depends only on the forces *on the cart*: the horse's pull against friction. The force on the horse belongs to a different list. So draw one object at a time, and include only the forces that act on it.

To find a pair, swap the names: "the foot pushes the ball" goes with "the ball pushes the foot". A book's weight and the table's push on it *aren't* an action–reaction pair, because both act on the book.

### Forces to know

- **Gravity** pulls all masses together. It is stronger with more mass and weaker with more distance. Double the distance and it falls to a quarter.
- **Mass** is the amount of matter (kg) and is the same everywhere. **Weight** is the pull of gravity (N). On the Moon your weight is about a sixth, and your mass is unchanged.
- **Friction** opposes sliding.
- **Buoyancy:** a fluid pushes up with a force equal to the weight of the fluid pushed aside (Archimedes). A steel ship floats because its shape pushes aside a lot of water.

Without air, a feather and a hammer fall together. The hammer is pulled harder but also has more mass to move, and the two effects cancel.

Work it out for the feather and hammer. A 1 kg object weighs about 10 N, so $a=\frac{10}{1}=10$ m/s². A 5 kg object weighs about 50 N, so $a=\frac{50}{5}=10$ m/s². Five times the pull acts on five times the mass. In air, the feather falls slowly only because air resistance is large compared with its tiny weight.

**Net force:** add the forces with their directions. If they balance, the motion doesn't change, which can mean at rest **or** moving at constant velocity.

```fig Up and down cancel. Sideways, 30 N beats 10 N, so the box speeds up to the right.
view(0,10,0,5)
rect(0,.5,10,.5,"soft",rx=0); seg(0,1,10,1,"ink",w=3); rect(3.9,1,2.2,1.7,"c4",rx=3,line="ink"); label(5,1.85,"box",c="on4",b=True,s=15)
arrow(6.1,2.2,8.95,2.2,"acc",6); label(7.5,2.65,"push 30 N",c="acc",b=True); arrow(3.9,1.4,2.95,1.4,"c2",6); label(2.7,1.45,"friction 10 N",c="c2",b=True,a="end")
arrow(5,2.7,5,4.2,"c5",5); label(5.25,3.8,"ground pushes up",c="c5",b=True,a="start"); arrow(5,1.5,5,0,"c3",5); label(5.3,.25,"gravity",c="c3",b=True,a="start")
```

### Simple machines

Levers, pulleys, ramps, screws, wedges, and wheels let you use a smaller force **over a longer distance**. They don't reduce the work.

```fig Half the force for twice the distance. Lifting or pushing, the work is 600 J either way.
view(0,12,0,4.6,500)
poly([(5,.6),(10.9,.6),(10.9,4)],"muted"); raw('<g transform="rotate(-30 %.1f %.1f)">'%(8.12*41.667,2.2*41.667)); rect(7.52,2.4,1.2,.85,"c2"); label(8.12,2.8,"box","on",b=True,s=13); raw('</g>'); arrow(5.83,1.56,7.34,2.44,"c2",4); label(5.9,2.4,"150 N","c2",b=True,s=15); label(8.9,1,"along the ramp: 4 m",b=True,s=13)
arrow(11.3,.6,11.3,4,"acc",4); label(10.6,4.35,"300 N, 2 m up","acc",b=True,s=14); label(2,3.6,"300 × 2 = 600","acc",b=True,s=14); label(2,3.05,"150 × 4 = 600","c2",b=True,s=14)
```

!!! ex "What a ramp does"
    You need to raise a 200 N box by 1 m. Lifting it straight up takes 200 N over 1 m: $200\times1=200$ joules of work. Push it up a smooth ramp 4 m long and you need only 50 N: $50\times4=200$ joules. The same work, with a quarter of the force over four times the distance.

    With real friction you do a little *more* work on the ramp. You use it because 50 N is a push you can manage.

!!! trap "Moving means a force is acting"
    This is the most common misconception. A puck sliding on perfect ice needs no force to keep going. Things on Earth stop because friction is a force.

It's a natural mistake, because in daily life things do stop when you stop pushing. Ask students to imagine the same push on carpet, then on wood, then on ice. The smoother the surface, the farther it slides. With no friction at all, there's nothing left to stop it.

---quiz
Q: A net force of 24 N acts on a 6 kg object. What is its acceleration, in m/s²?
N: 4
E: $a=\frac Fm=\frac{24}6=4$.
V: 24/6==4
Q: A car moves in a straight line at a constant 25 m/s. What is the net force on it?
*= Zero
* Forward, equal to its weight
* Forward, more than friction
* Backward
E: Constant velocity means that the forces balance. The engine's push equals friction and air resistance.
Q: A large truck collides with a small car. How do the forces compare?
* The truck exerts a greater force on the car
* The car exerts a greater force on the truck
*= They exert equal forces on each other
* Only the truck exerts a force
E: This is Newton's third law. The car's motion changes more because its mass is smaller.
Q: An astronaut has a mass of 70 kg on Earth. What is true on the Moon?
* Mass and weight are both less
*= Mass is the same and weight is less
* Mass is less and weight is the same
* Both are the same
E: The amount of matter doesn't change, but the Moon's gravity is weaker.
Q: Which object is accelerating?
* A book resting on a table
* A train moving at a steady speed on a straight track
*= A car rounding a curve at a steady speed
* A parachutist falling at a constant speed
E: The car's direction changes, so its velocity changes.
Q: A ramp lets a mover raise a box with less force. What is the trade-off?
* The box becomes heavier
*= The force must act over a greater distance
* Gravity becomes stronger
* The total work is much less
E: Work is force × distance. With less force, you need more distance.
Q: A student says that a ball rolling on a level floor stops "because it runs out of force." What is the best response?
* The student is right
* The ball stops because gravity pulls it backward
*= The ball stops because friction acts on it, and with less friction it would roll farther
* The ball stops because its mass decreases
E: Force isn't something that a moving object holds. Comparing carpet with ice is a good test of the idea.

=== electricity-and-magnetism | Electricity and magnetism
tests: 5442:II
sum: Voltage pushes, resistance opposes, and current is what flows.

### Static electricity

Like charges repel and opposite charges attract. Rubbing moves **electrons** from one thing to another. A charged balloon sticks to a neutral wall because it pushes the wall's electrons slightly away, which leaves the surface with the opposite charge.

```fig The wall stays neutral overall. Its electrons just shift away, and the + side faces the balloon.
view(0,12,0,4.6,500)
ell(3.2,2.5,1.5,1.8,"c2",fill=True); [label(x,y,"−",b=True,s=20) for x,y in ((2.5,3.3),(3.4,3.5),(4.1,2.9),(4.2,2.1),(3.5,1.5),(2.6,1.6),(3.2,2.5),(2.3,2.4))]; rect(5.6,.5,3,3.9,"muted",solid=False,rx=0)
for y in (1,1.8,2.6,3.4): label(5.95,y+.2,"+","bad",b=True,s=18); arrow(6.4,y+.2,7.4,y+.2,"acc",2); label(7.8,y+.2,"−","acc",b=True,s=20)
arrow(4.75,2.5,5.5,2.5,"c5",3.5); label(3.2,.3,"charged balloon","c2",b=True,s=13); label(10.3,2.8,"neutral wall",b=True,s=13); label(10.3,2.2,"4 plus, 4 minus",s=12)
```

**Conductors** (metals, salt water) let charge move easily. **Insulators** (rubber, plastic, glass) don't.

Why do only electrons move? Protons are locked inside the nucleus. So something becomes *positive* by losing electrons and never by gaining protons. When you rub a balloon on your hair, electrons move to the balloon. It is now negative, and your hair is equally positive. No charge was made. It was only moved.

### Circuits

Current needs a complete loop.

$$V=IR$$

Voltage (volts) = current (amps) × resistance (ohms). A 12 V battery across 4 Ω gives 3 A. Power (watts) is $P=IV$.

| | Series | Parallel |
|---|---|---|
| Paths | one | more than one |
| If one bulb fails | all go out | the others stay lit |
| Adding bulbs | each gets dimmer | each stays as bright |
| Current | the same everywhere | splits among the branches |
| Used in | old holiday lights | house wiring |

```fig One loop, or a loop for each bulb
view(0,10,-.3,4.8)
def bulb(x,y): disc(x,y,.36,"c4","ink"); k=.25; seg(x-k,y-k,x+k,y+k,"ink",w=1.5); seg(x-k,y+k,x+k,y-k,"ink",w=1.5)
def bat(x,y): rect(x-.45,y-.3,.9,.6,"bg",rx=0); seg(x-.14,y-.4,x-.14,y+.4,"ink",w=2); seg(x+.14,y-.22,x+.14,y+.22,"ink",w=5)
for s in ((.4,1,4.4,1),(4.4,1,4.4,3.8),(4.4,3.8,.4,3.8),(.4,3.8,.4,1)): seg(*s,"acc",w=3)
bulb(1.6,3.8); bulb(3.2,3.8); bat(2.4,1); lines(2.4,.15,["Series: one path"],b=True)
for s in ((5.6,1,9.6,1),(9.6,1,9.6,4.2),(9.6,4.2,5.6,4.2),(5.6,4.2,5.6,1),(5.6,2.7,9.6,2.7)): seg(*s,"acc",w=3)
bulb(7.6,4.2); bulb(7.6,2.7); bat(7.6,1); lines(7.6,.15,["Parallel: two paths"],b=True)
```

Water in pipes is a helpful picture. Voltage is the pressure from the pump, current is how much water flows past each second, and resistance is a narrow pipe. More pressure means more flow. A narrower pipe means less.

!!! ex "Work out both circuits"
    A 12 V battery and two 6 Ω bulbs.

    - **Series:** the resistances add: $6+6=12$ Ω. The current is $12\div12=1$ A through both. Each bulb gets 6 V and uses $1\times6=6$ W.
    - **Parallel:** each bulb is connected straight to the battery, so each gets the full 12 V. The current in each is $12\div6=2$ A, and each uses $2\times12=24$ W. The battery supplies 4 A in all.

    The parallel bulbs are brighter, but they drain the battery faster.

A **short circuit** is a path with almost no resistance, so a dangerous current flows. A **fuse** or circuit breaker stops the current.

Adding bulbs in parallel *lowers* the total resistance. That seems wrong until you think of checkout lines in a store: open a second one and more people get through, even though each line is as slow as before. It's also why plugging too many things into one outlet is dangerous. Each adds a path, the total current rises, and the wire gets hot.

### Magnetism

Every magnet has a north and a south pole. Cut it in half and you get two whole magnets. Only a few metals are strongly attracted: iron, nickel, and cobalt. Aluminum and copper aren't.

```fig There is no such thing as half a magnet: every cut makes a new pair of poles
view(0,12,0,4.4,500)
def mg(x,y,w): rect(x,y,w/2,.8,"bad",rx=0); rect(x+w/2,y,w/2,.8,"acc",rx=0); label(x+w/4,y+.4,"N","on",b=True,s=15); label(x+.75*w,y+.4,"S","on",b=True,s=15)
mg(3,3.3,6); mg(2.6,1.9,3); mg(6.4,1.9,3); [mg(1.9+2.15*i,.5,1.6) for i in range(4)]; seg(6,1.8,6,4.3,"ink",True)
```

Earth acts like a giant magnet, because of moving liquid iron in its outer core.

Why can't you get a single pole by cutting? A magnet isn't a north half glued to a south half. Each tiny region of the iron is a magnet itself, and in a magnet these regions point the same way. Cut anywhere, and each piece still has regions that all point in one direction. Heating or dropping a magnet can weaken it, because that mixes up the directions.

### They are linked

- A **current** makes a magnetic field. Wrap wire around iron and you have an **electromagnet**. More turns or more current make it stronger, and you can switch it off.
- A **changing** magnetic field makes a current (**induction**).

| Device | Changes | Into |
|---|---|---|
| Motor | electrical energy | motion |
| Generator | motion | electrical energy |

Most power stations, whether coal, nuclear, wind, or hydro, spin a generator.

Notice the word *changing*. A magnet lying still in a coil makes no current, however strong it is. Move it in or out and a current flows, but only while it's moving. So a generator has to keep spinning, and that's why every power station needs something to turn it: steam, falling water, or wind.

A motor and a generator are almost the same machine. Put electricity in and it turns. Turn it and electricity comes out. Electric cars use this to charge the battery when they brake.

!!! trap "Current isn't used up"
    In a series circuit, the current is the same before and after a bulb. What the bulb changes is energy, not charge.

Students often picture the first bulb taking some of the current and leaving less for the second. But charge can't vanish or pile up in the wire, so what flows in must flow out. Think of a bicycle chain: every link passes every gear, and what is delivered is energy. In a simple series circuit, two identical bulbs are equally bright, which shows it.

---quiz
Q: A 9 V battery is connected to a 3 Ω resistor. What is the current, in amps?
N: 3
E: $I=\frac VR=\frac93=3$.
V: 9/3==3
Q: Three bulbs are in series, and one burns out. What happens?
* The other two get brighter
* The other two stay the same
*= All three go out
* The battery is recharged
E: There's only one path, and it's broken.
Q: How can an electromagnet be made stronger?
*= Add more turns of wire
*= Increase the current
* Replace the iron core with wood
* Use a thicker layer of insulation
E: Both increase the magnetic field. Iron strengthens the field, and wood doesn't.
Q: What does an electric generator do?
* Turns electrical energy into motion
*= Turns motion into electrical energy
* Stores electric charge
* Creates energy from magnets
E: A coil turning in a magnetic field has a current induced in it. The motor does the opposite.
Q: A bar magnet is cut in half across the middle. What is the result?
* One north pole and one south pole, separated
*= Two magnets, each with a north and a south pole
* Two pieces that aren't magnetic
* Two north poles
E: Poles always come in pairs.
Q: Why does a charged balloon stick to a neutral wall?
* The wall has a permanent charge
* The balloon is magnetic
*= The balloon shifts charges in the wall, so the nearest ones are opposite and attract it
* Air pressure increases
E: This is charge by induction (polarization). The wall as a whole stays neutral.

=== energy-and-heat | Energy and heat
tests: 5442:II
sum: Energy is never lost. It changes form, and some always ends up as spread-out heat.

### Two main kinds

- **Kinetic:** energy of motion, $\frac12mv^2$. Double the speed and you have **four** times the energy, which is why fast crashes are so much worse.
- **Potential:** stored. Gravitational ($mgh$, more when higher), elastic (a stretched band), chemical (food, fuel, batteries), nuclear.

```fig Energy on a swing changes back and forth between the two kinds
view(0,10,0,5,400)
arc(5,7.2,6,222,318,"muted",1.5); pt(.54,3.19,"all potential",dx=36); pt(9.46,3.19,"all potential",dx=-36); pt(5,1.2,"all kinetic",c="c2")
```

```fig Going twice as fast takes four times the energy, and about four times the distance to stop
view(0,12,0,4.6,500)
for y,v,w,c in ((3.1,"30 mph",1.9,"acc"),(1.1,"60 mph",7.6,"c2")): label(1.9,y+.4,v,a="end",b=True,s=15); rect(2.3,y,w,.8,c,rx=0); [seg(2.3+1.9*i,y,2.3+1.9*i,y+.8,"bg",w=2) for i in range(1,4) if 1.9*i<w]; label(2.5+w,y+.4,"1×" if w<2 else "4×",c,a="start",b=True,s=18)
label(6.1,.5,"each block is the same amount of energy",s=13)
```

!!! ex "How fast at the bottom?"
    A 2 kg ball is dropped from 5 m. Use $g=10$ m/s².

    1. At the top: potential energy is $mgh=2\times10\times5=100$ J, and kinetic energy is 0.
    2. At the bottom: all 100 J have become kinetic energy, so $\frac12(2)v^2=100$.
    3. $v^2=100$, and $v=10$ m/s.

    Halfway down it has 50 J of each. Mass doesn't matter for the final speed, because $m$ is on both sides and cancels.

Why does speed count twice? At 60 mph you have four times the energy you had at 30, so the brakes need about four times the *distance* to stop you, not two.

**Conservation of energy:** the total stays the same. A real swing slows down because friction and air turn its energy into heat.

A flashlight changes chemical → electrical → light and heat. A plant changes light → chemical. **Efficiency** is useful output ÷ input, and is always less than 100%.

If energy is never lost, why do we say that it's wasted? It's still there, but spread out as heat in the air, where we can't use it. A light bulb that turns 100 J of electricity into 10 J of light and 90 J of heat is 10% efficient. An LED giving 40 J of light from the same 100 J is four times as good.

### Heat and temperature

- **Temperature:** the *average* kinetic energy of the particles.
- **Heat:** energy moving because of a temperature difference, always from hotter to colder on its own.
- A bathtub of warm water has more thermal energy than a cup of boiling water, because it has far more particles, though its temperature is lower.

**Specific heat** is how much energy it takes to warm a substance. Water's is high, so it warms and cools slowly. That's why coasts have milder weather than inland areas.

Compare water and sand on a sunny beach. They get the same sunshine, but the sand burns your feet and the sea is cool. Water needs about five times as much energy for each degree. At night, the sand gives up its little store quickly and turns cold, while the sea hardly changes.

!!! ex "Mixing hot and cold"
    Mix 100 g of water at 80°C with 100 g at 20°C. The hot water loses as much as the cold water gains. With equal amounts, they meet in the middle at 50°C. With 300 g of cold water instead, the final temperature is $\frac{100(80)+300(20)}{400}=35$°C. You can't just average 80 and 20, because there is more of the cold.

### Three ways heat moves

| Way | How | Example |
|---|---|---|
| Conduction | particle to particle, by contact | a spoon in hot soup |
| Convection | a warm fluid rises and a cool one sinks | boiling water, sea breezes, Earth's mantle |
| Radiation | waves, no matter needed | sunlight, heat from a fire |

```fig All three at one stove
view(0,12,0,5.2,500)
rect(3.6,1.6,3.4,2.1,"acc",solid=False,rx=2); seg(3.6,1.6,3.6,4); seg(7,1.6,7,4); seg(3.6,1.6,7,1.6,w=5); seg(7,3.5,9.2,3.5,w=6); [curve([(x+.15*sin(k*1.4),.95+.14*k) for k in range(5)],"bad",3) for x in (4,4.7,5.4,6.1,6.7)]; seg(3.4,.8,7.2,.8,w=3)
for a in (1,-1): curve([(5.3+.15*a,1.95),(5.3+.15*a,3.2),(5.3+.8*a,3.35),(5.3+1.3*a,3),(5.3+1.3*a,2.1),(5.3+.7*a,1.9)],"c2",2.5,head=True)
arrow(7.2,3.95,9,3.95,"bad",3); label(9.4,3.9,"conduction","bad",a="start",b=True); label(9.4,3.4,"along the handle",a="start",s=12); label(5.3,4.5,"convection","c2",b=True); [arrow(3.3,y,2.3,y+(y-1.4)*.4,"c3",2.5) for y in (.9,1.4,1.9)]; label(2,1.6,"radiation","c3",a="end",b=True); label(2,1.1,"felt at a distance",a="end",s=12)
```

One campfire shows all three. Your face is warm because of **radiation**. Smoke and sparks go up because of **convection**. The poker gets hot at your end because of **conduction**.

Why does warm air rise? Warming makes it expand, so each liter has less mass, and the cooler, denser air around it sinks and pushes it up. It's the *fluid* that rises and not "heat". Heat itself goes in every direction. Solids can't have convection, because their particles can't flow.

**Insulators** such as wool and foam slow the movement of heat, mostly by trapping air.

!!! trap "Cold doesn't flow"
    A coat doesn't make heat. It slows the loss of yours. And metal feels colder than wood at the same temperature because it carries heat away from your hand faster.

This is why a blanket keeps ice cream cold as well as it keeps you warm. It slows heat in both directions. Ask students to wrap one ice cube in wool and leave another bare. Many expect the wool to melt it, since "wool is warm", but the wrapped one lasts longer.

---quiz
Q: A car's speed doubles from 30 to 60 mph. What happens to its kinetic energy?
* It doubles
* It triples
*= It becomes four times as great
* It stays the same
E: The speed is squared in $\frac12mv^2$.
Q: Which is an example of convection?
* A pan handle becoming hot
* Sunlight warming your face
*= Warm air rising from a heater and circulating around a room
* Ice melting in your hand
E: Convection moves heat by the movement of a fluid. The handle and the ice are conduction, and the sunlight is radiation.
Q: A metal chair and a wooden chair have been in the same room all night. Why does the metal feel colder?
* Metal is at a lower temperature
*= Metal conducts heat away from the hand faster
* Wood produces heat
* Metal contains more cold
E: They're at the same temperature. Your skin senses how fast it loses heat.
Q: At which point does a falling ball have the most kinetic energy, ignoring air resistance?
* At the moment it's released
* Halfway down
*= Just before it hits the ground
* It is the same throughout
E: Its potential energy has all become kinetic by then. The *total* is the same throughout.
Q: How does heat from the Sun reach Earth?
* Conduction
* Convection
*= Radiation
* Induction
E: Space is nearly empty, and only radiation can cross it without matter.
Q: Why do places near the ocean have smaller temperature changes than places inland?
* Oceans reflect all sunlight
*= Water needs a lot of energy to warm up and releases it slowly
* Salt stops the air from cooling
* Coasts are closer to the Sun
E: This is water's high specific heat.

=== waves-and-light | Waves, sound, and light
tests: 5442:II
sum: A wave carries energy from place to place, but not matter.

```fig Parts of a wave
view(0,10,-1.9,2.1,460,200)
seg(0,0,10,0,"axis",w=1); fn(lambda x:1.2*sin(pi*x/2.5+0)); arrow(1.25,1.55,6.25,1.55,"c2"); label(3.75,1.8,"wavelength",c="c2"); arrow(6.25,0,6.25,1.2,"c3"); label(6.25,-.28,"amplitude",c="c3"); label(1.25,.85,"crest",s=12); label(3.75,-1.5,"trough",s=12)
```

$$\text{speed}=\text{frequency}\times\text{wavelength}$$

**Frequency** (hertz) is waves per second. If the speed stays the same, a higher frequency means a shorter wavelength.

!!! ex "Using the equation"
    Sound travels at about 340 m/s in air. What is the wavelength of a 170 Hz note? $340\div170=2$ meters. An octave higher, at 340 Hz, it's 1 meter.

    If 170 waves pass each second and each is 2 m long, then $170\times2=340$ m of wave goes by each second, and that *is* the speed. The formula only says what the words mean.

Once a wave has left its source, its frequency doesn't change. When light goes from air into water it slows down, so its *wavelength* gets shorter.

| | Transverse | Longitudinal |
|---|---|---|
| Vibrates | across the direction of travel | along the direction of travel |
| Example | light, a shaken rope | sound |

```fig Both waves travel right. The rope moves across, and the air moves back and forth.
view(0,12,0,5,500)
fn(lambda x:3.9+.6*sin(x*pi/1.5),1,10,"acc",w=3.5); arrow(10.3,3.9,11.6,3.9,"ink",3); arrow(1.75,3.9,1.75,4.95-.1,"c2",3); arrow(1.75,3.9,1.75,2.95,"c2",3); label(5.5,2.75,"transverse: rope, light",b=True)
for i in range(34): x=1+9*i/33; d=x+.28*sin(x*2*pi/2.25); seg(d,1.1,d,2.1,"acc",w=2)
arrow(10.3,1.6,11.6,1.6,"ink",3); arrow(4.4,.75,5.1,.75,"c2",3); arrow(4.4,.75,3.7,.75,"c2",3); label(6.5,.3,"longitudinal: sound",b=True)
```

### Sound

A vibration that travels through matter. It can't cross a vacuum. It is fastest in solids, then liquids, and slowest in gases, because closer particles pass it on faster.

- **Pitch** comes from frequency. **Loudness** comes from amplitude.
- **Doppler effect:** a siren sounds higher as it comes toward you, because the waves are pushed together, and lower as it moves away.

Why is sound faster in solids, if solids are heavier? What counts is how strongly each particle is tied to the next. In steel, the bonds act like stiff springs, so a push passes along at once. In air, a particle has to fly across a gap before it hits another. People used to put an ear to the rail to hear a train, because the sound in the steel arrives about 15 times sooner.

Explosions in space films should be silent. With nothing to vibrate, no sound can travel.

### Light and the electromagnetic spectrum

Light needs no matter and travels at 300,000 km per second in space. From longest wavelength to shortest:

**radio, microwave, infrared, visible (red to violet), ultraviolet, X-ray, gamma**

Shorter wavelength means higher frequency and more energy. That's why ultraviolet, X-rays, and gamma rays can damage cells.

```fig Shorter waves carry more energy. What we can see is one thin slice.
view(0,12,0,4.6,500)
pts=[]; u=.4; ph=0
for i in range(561): x=.4+.02*i; k=.9*exp(.235*(x-.4)); ph+=k*.02*2.2; pts.append((x,3.4+.6*sin(ph)))
curve(pts,"acc",2.2)
for i,(t,c) in enumerate((("radio","muted"),("micro","muted"),("infrared","bad"),("visible","c5"),("ultra|violet","c3"),("X-ray","muted"),("gamma","muted"))): rect(.4+1.6*i,1.3,1.55,1,c,solid=t=="visible"); lines(1.17+1.6*i,1.8,t.split("|"),"on" if t=="visible" else "ink",b=True,s=13)
arrow(1,.6,11.4,.6,"ink",2.5); label(1.2,.95,"long waves, low energy",a="start",s=12); label(11.2,.95,"short waves, high energy",a="end",s=12)
```

A mnemonic for the order is *Roman Men Invented Very Unusual X-ray Guns*. All of these are the same kind of wave and travel at the same speed in space. They differ only in wavelength, in the same way that high and low notes are all sound.

Don't think that microwaves are dangerous because they "contain radiation". Visible light is radiation too. What matters is the energy in each bit of it. From ultraviolet on, one bit has enough to damage a molecule in your cells. Microwaves only make molecules move, which heats them.

### What waves do

- **Reflection:** bounce. The angle in equals the angle out.
- **Refraction:** bend, because they change speed on entering a new material. A straw looks broken in water, and lenses work this way.
- **Diffraction:** spread around corners. You hear someone in the next room.
- **Interference:** two waves combine, and add or cancel.
- **Absorption:** the energy is taken in. A **red** shirt reflects red and absorbs other colors. White reflects all of them and black absorbs them.

```fig A mirror sends light back at the same angle. Water slows light, so it bends toward the dashed line.
view(0,12,0,5,500)
seg(.5,1.3,5.5,1.3,w=5); seg(3,1.3,3,4.5,"muted",True); arrow(1,4,2.95,1.4,"c2",3.5); arrow(3.05,1.4,5,4,"c2",3.5); wedge(3,1.35,1.4,90,126.9,"acc"); wedge(3,1.35,1.4,53.1,90,"acc"); label(3,.7,"reflection",b=True,s=16)
rect(6.5,1.3-.2,5,1.5,"acc",solid=False,rx=0); seg(6.5,2.6,11.5,2.6,"acc",w=3); seg(9,1.1,9,4.5,"muted",True); arrow(7.1,4.5,8.95,2.65,"c2",3.5); arrow(9,2.6,9.94,1.15,"c2",3.5); label(7,1.4,"water","acc",b=True,s=13); label(7,2.9,"air",b=True,s=13); label(9,.7,"refraction",b=True,s=16)
```

Why does a change of speed bend light? Picture a shopping cart rolling at an angle from a smooth floor onto carpet. One front wheel reaches the carpet first and slows down while the other is still going fast, so the cart turns. Go straight in, and both wheels slow together, so it doesn't turn. Light does the same. Blue slows a little more than red, and that's how a raindrop spreads white light into a rainbow.

!!! ex "Color under colored light"
    What color is a red shirt in pure green light? The shirt reflects only red, and there's no red in the light. The green is absorbed. Nothing comes back, so it looks **black**. Color isn't simply in the object. It depends on which light arrives and which part is sent back.

**Digital** signals send information as separate values (0 and 1). They resist noise better than **analog** signals, because small distortions can be corrected.

!!! trap "What travels in a wave"
    A cork on a pond bobs up and down as waves pass, and hardly moves forward. The energy travels, not the water.

A stadium wave shows the same thing. Each person only stands up and sits down, and yet the wave runs all the way around the stadium. Nobody changed seats. Ask students to follow one person and then to follow the wave.

---quiz
Q: A wave has a frequency of 5 Hz and a wavelength of 3 m. What is its speed, in m/s?
N: 15
E: $5\times3=15$.
V: 5*3==15
Q: Why can't astronauts on the Moon hear each other without radios?
* The Moon is too cold
*= Sound needs matter to travel through, and there's almost no air
* Sound is slower in low gravity
* The Moon absorbs sound
E: Radio waves are electromagnetic and can cross empty space.
Q: A pencil in a glass of water looks bent. Which property explains it?
* Reflection
*= Refraction
* Diffraction
* Interference
E: Light changes speed and direction as it goes from water to air.
Q: Which has the most energy?
* Radio waves
* Infrared light
* Visible light
*= X-rays
E: They have the shortest wavelength and highest frequency of the four.
Q: A guitar string is plucked harder, but nothing else changes. What happens to the sound?
* The pitch becomes higher
* The pitch becomes lower
*= It becomes louder
* It travels faster
E: Plucking harder increases the amplitude. Pitch depends on frequency, which changes when you shorten or tighten the string.
Q: A leaf looks green in sunlight. Why?
* It absorbs green light
*= It reflects green light and absorbs most other colors
* It gives off green light
* It bends green light
E: The color that you see is the light that comes back to your eyes.
