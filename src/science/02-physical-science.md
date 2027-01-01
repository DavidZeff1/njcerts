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

Atoms are mostly empty space. Rutherford fired particles at gold foil: most went straight through, but a few bounced back, so there had to be a tiny, dense nucleus.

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

Atoms get **smaller** across a row, because more protons pull the same shells in. They get **larger** down a column, because there are more shells.

!!! trap "Mass number isn't on the table"
    The table shows *average atomic mass*, such as 35.45 for chlorine. That's a weighted average of its isotopes, which is why it isn't a whole number.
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

Evaporation happens at the surface at any temperature. Boiling happens throughout the liquid at the boiling point. **Sublimation** goes straight from solid to gas, like dry ice.

```fig Solid: fixed in place. Liquid: touching, but sliding past each other. Gas: far apart and fast.
view(0,10,0,3.8)
for X,t in ((.1,"Solid"),(3.55,"Liquid"),(7,"Gas")): rect(X,.7,2.9,2.9,"soft",rx=8,line="muted"); label(X+1.45,.3,t,b=True,s=15)
for i in range(20): disc(.55+.5*(i%5),1+.5*(i//5),.235,"acc")
for x,y in ((.3,.3),(.85,.28),(1.4,.36),(1.95,.29),(2.5,.33),(.45,.85),(1.05,.82),(1.65,.9),(2.25,.84),(.35,1.42),(.9,1.36),(1.5,1.45),(2.05,1.4),(2.58,1.3)): disc(3.58+x*.97,.72+y,.235,"c5")
for x,y,a,b in ((.5,.6,.5,.3),(1.9,.5,.45,-.1),(1.1,1.4,-.5,.25),(2.2,1.7,.25,.5),(.6,2.4,.5,-.1)): arrow(7+x,.7+y,7+x+a*1.3,.7+y+b*1.3,"muted",2); disc(7+x,.7+y,.235,"c2")
```

### Gases

Squeeze a gas to a smaller volume and the pressure rises. Heat it in a rigid container and the pressure rises. Heat it at constant pressure and it expands.

### Pure or mixed

- **Element:** one kind of atom. **Compound:** elements chemically joined in a fixed ratio, such as water.
- **Mixture:** not joined, any ratio, and can be separated physically: by filtering, magnets, evaporation, or distillation.
- **Homogeneous** mixtures look the same throughout (salt water, air). **Heterogeneous** ones don't (salad, sand and water).
- In a solution, the **solute** dissolves in the **solvent**. Heat, stirring, and small pieces make a solid dissolve faster. A **saturated** solution can't dissolve any more at that temperature.

**Density** $=\frac{\text{mass}}{\text{volume}}$. It doesn't depend on the size of the sample. Objects less dense than water (1 g/cm³) float in it.

### Bonds

| Bond | What happens | Between | Typical properties |
|---|---|---|---|
| Ionic | electrons are **transferred** | metal and nonmetal | crystals, high melting point, conducts when dissolved |
| Covalent | electrons are **shared** | nonmetals | low melting point, usually doesn't conduct |
| Metallic | electrons move freely among all atoms | metals | conducts, bends |

A water molecule has slightly charged ends, so the molecules attract each other through **hydrogen bonds**. These cause surface tension and a high boiling point, and make ice less dense than water.

!!! trap "Bubbles in boiling water"
    They're water vapor, not air and not hydrogen and oxygen. Boiling doesn't break up the molecules.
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

### Conservation of mass

In a closed container the mass before equals the mass after. When a log burns, the ash weighs less because gases escaped. When iron rusts it gets heavier because oxygen joined it.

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

### Energy

**Exothermic** reactions give off heat (burning, hand warmers). **Endothermic** ones take it in and feel cold (instant ice packs, photosynthesis).

### Speed

Particles must collide with enough energy. So reactions go faster with higher temperature, higher concentration, more surface area (powder rather than lumps), or a **catalyst**. A catalyst lowers the energy needed and isn't used up. **Enzymes** are the catalysts in living things.

### Acids and bases

| | Acid | Base |
|---|---|---|
| pH | below 7 | above 7 |
| Examples | vinegar, lemon juice | soap, bleach, baking soda |
| Litmus | turns red | turns blue |

Each step on the pH scale is a factor of 10, so pH 3 is 100 times as acidic as pH 5. An acid and a base **neutralize** each other to give water and a salt.

!!! trap "Dissolving isn't disappearing"
    If you dissolve 5 g of sugar in 100 g of water, the solution has a mass of 105 g.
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

### Newton's laws

1. **Inertia.** An object stays at rest or keeps moving in a straight line at a constant speed unless an unbalanced force acts. When a car stops suddenly, your body keeps going.
2. $F=ma$. A bigger force gives more acceleration, and more mass gives less. A 10 N force on 2 kg gives 5 m/s².
3. **Action and reaction.** If A pushes on B, B pushes back on A equally hard in the opposite direction. A rocket pushes gas down, and the gas pushes the rocket up.

Action and reaction act on **different objects**, so they don't cancel. If a truck hits a bicycle, the forces on each are equal. The bicycle is thrown farther because its mass is smaller.

### Forces to know

- **Gravity** pulls all masses together. It is stronger with more mass and weaker with more distance. Double the distance and it falls to a quarter.
- **Mass** is the amount of matter (kg) and is the same everywhere. **Weight** is the pull of gravity (N). On the Moon your weight is about a sixth, and your mass is unchanged.
- **Friction** opposes sliding.
- **Buoyancy:** a fluid pushes up with a force equal to the weight of the fluid pushed aside (Archimedes). A steel ship floats because its shape pushes aside a lot of water.

Without air, a feather and a hammer fall together. The hammer is pulled harder but also has more mass to move, and the two effects cancel.

**Net force:** add the forces with their directions. If they balance, the motion doesn't change, which can mean at rest **or** moving at constant velocity.

```fig Up and down cancel. Sideways, 30 N beats 10 N, so the box speeds up to the right.
view(0,10,0,5)
rect(0,.5,10,.5,"soft",rx=0); seg(0,1,10,1,"ink",w=3); rect(3.9,1,2.2,1.7,"c4",rx=3,line="ink"); label(5,1.85,"box",c="on4",b=True,s=15)
arrow(6.1,2.2,8.95,2.2,"acc",6); label(7.5,2.65,"push 30 N",c="acc",b=True); arrow(3.9,1.4,2.95,1.4,"c2",6); label(2.7,1.45,"friction 10 N",c="c2",b=True,a="end")
arrow(5,2.7,5,4.2,"c5",5); label(5.25,3.8,"ground pushes up",c="c5",b=True,a="start"); arrow(5,1.5,5,0,"c3",5); label(5.3,.25,"gravity",c="c3",b=True,a="start")
```

### Simple machines

Levers, pulleys, ramps, screws, wedges, and wheels let you use a smaller force **over a longer distance**. They don't reduce the work.

!!! trap "Moving means a force is acting"
    This is the most common misconception. A puck sliding on perfect ice needs no force to keep going. Things on Earth stop because friction is a force.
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

**Conductors** (metals, salt water) let charge move easily. **Insulators** (rubber, plastic, glass) don't.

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

A **short circuit** is a path with almost no resistance, so a dangerous current flows. A **fuse** or circuit breaker stops the current.

### Magnetism

Every magnet has a north and a south pole. Cut it in half and you get two whole magnets. Only a few metals are strongly attracted: iron, nickel, and cobalt. Aluminum and copper aren't.

Earth acts like a giant magnet, because of moving liquid iron in its outer core.

### They are linked

- A **current** makes a magnetic field. Wrap wire around iron and you have an **electromagnet**. More turns or more current make it stronger, and you can switch it off.
- A **changing** magnetic field makes a current (**induction**).

| Device | Changes | Into |
|---|---|---|
| Motor | electrical energy | motion |
| Generator | motion | electrical energy |

Most power stations, whether coal, nuclear, wind, or hydro, spin a generator.

!!! trap "Current isn't used up"
    In a series circuit, the current is the same before and after a bulb. What the bulb changes is energy, not charge.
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

**Conservation of energy:** the total stays the same. A real swing slows down because friction and air turn its energy into heat.

A flashlight changes chemical → electrical → light and heat. A plant changes light → chemical. **Efficiency** is useful output ÷ input, and is always less than 100%.

### Heat and temperature

- **Temperature:** the *average* kinetic energy of the particles.
- **Heat:** energy moving because of a temperature difference, always from hotter to colder on its own.
- A bathtub of warm water has more thermal energy than a cup of boiling water, because it has far more particles, though its temperature is lower.

**Specific heat** is how much energy it takes to warm a substance. Water's is high, so it warms and cools slowly. That's why coasts have milder weather than inland areas.

### Three ways heat moves

| Way | How | Example |
|---|---|---|
| Conduction | particle to particle, by contact | a spoon in hot soup |
| Convection | a warm fluid rises and a cool one sinks | boiling water, sea breezes, Earth's mantle |
| Radiation | waves, no matter needed | sunlight, heat from a fire |

**Insulators** such as wool and foam slow the movement of heat, mostly by trapping air.

!!! trap "Cold doesn't flow"
    A coat doesn't make heat. It slows the loss of yours. And metal feels colder than wood at the same temperature because it carries heat away from your hand faster.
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

| | Transverse | Longitudinal |
|---|---|---|
| Vibrates | across the direction of travel | along the direction of travel |
| Example | light, a shaken rope | sound |

### Sound

A vibration that travels through matter. It can't cross a vacuum. It is fastest in solids, then liquids, and slowest in gases, because closer particles pass it on faster.

- **Pitch** comes from frequency. **Loudness** comes from amplitude.
- **Doppler effect:** a siren sounds higher as it comes toward you, because the waves are pushed together, and lower as it moves away.

### Light and the electromagnetic spectrum

Light needs no matter and travels at 300,000 km per second in space. From longest wavelength to shortest:

**radio, microwave, infrared, visible (red to violet), ultraviolet, X-ray, gamma**

Shorter wavelength means higher frequency and more energy. That's why ultraviolet, X-rays, and gamma rays can damage cells.

### What waves do

- **Reflection:** bounce. The angle in equals the angle out.
- **Refraction:** bend, because they change speed on entering a new material. A straw looks broken in water, and lenses work this way.
- **Diffraction:** spread around corners. You hear someone in the next room.
- **Interference:** two waves combine, and add or cancel.
- **Absorption:** the energy is taken in. A **red** shirt reflects red and absorbs other colors. White reflects all of them and black absorbs them.

**Digital** signals send information as separate values (0 and 1). They resist noise better than **analog** signals, because small distortions can be corrected.

!!! trap "What travels in a wave"
    A cork on a pond bobs up and down as waves pass, and hardly moves forward. The energy travels, not the water.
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
