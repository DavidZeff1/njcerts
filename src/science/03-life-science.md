=== cells | Cells
tests: 5442:III
sum: All living things are made of cells, all cells come from other cells, and each part of a cell has a job.

| Part | Job | Found in |
|---|---|---|
| Cell membrane | controls what goes in and out | all cells |
| Cytoplasm | jelly where reactions happen | all cells |
| DNA | instructions | all cells |
| Ribosome | builds proteins | all cells |
| Nucleus | holds the DNA | plants, animals, fungi |
| Mitochondrion | releases energy from food | plants, animals, fungi |
| Golgi body | packs and ships proteins | plants, animals, fungi |
| Cell wall | stiff support | plants, fungi, most bacteria |
| Chloroplast | photosynthesis | plants, algae |
| Large vacuole | stores water, keeps the cell firm | plants |

```fig A plant cell. An animal cell has no wall, no chloroplasts, and no large vacuole.
view(0,10,0,6,480)
rect(2.3,.4,5.4,5.2,"c5",rx=26); rect(2.5,.58,5,4.84,"bg",rx=22); rect(2.5,.58,5,4.84,"c5",False,22)
blob([(4.2,1.3),(6,1.1),(6.5,2),(6.2,3),(4.6,3),(3.8,2.2)],"acc",True); lines(5.15,2.1,["large","vacuole"],"on",b=True,s=13)
disc(4,4.25,.75,"c3"); disc(4.1,4.3,.28,"ink")
for x,y in ((5.7,4.7),(6.7,3.6),(3.2,1.5)): blob([(x-.48,y),(x,y+.25),(x+.48,y),(x,y-.25)],"c5",True)
for x,y in ((5.6,3.7),(6.75,4.4)): blob([(x-.4,y),(x,y+.2),(x+.4,y),(x,y-.2)],"c2",True)
for a,b,t,an in (((2.1,5.2),(2.4,5),"Cell wall","end"),((2.1,3.3),(2.52,3.3),"Membrane","end"),((2.1,4.25),(3.3,4.25),"Nucleus","end"),((2.1,1.5),(2.8,1.5),"Chloroplast","end"),((7.9,4.4),(7.1,4.4),"Mitochondrion","start"),((7.9,2.2),(6.9,2.2),"Cytoplasm","start")): seg(*a,*b,"ink",w=1.5); label(a[0]+(-.1 if an=="end" else .1),a[1],t,a=an,b=True,s=13)
```

It helps to think of a cell as a small factory. The nucleus is the office with the plans. Ribosomes are the workers that build the products, which are proteins. The Golgi body packs them and puts on the address labels. Mitochondria are the power station, and the membrane is the gate with a guard.

The numbers of each part fit the cell's job. A muscle cell works hard, so it has thousands of mitochondria. A root cell is underground in the dark, so it has no chloroplasts, even though it's a plant cell.

**Prokaryotes** (bacteria) have no nucleus and are small and simple. **Eukaryotes** (plants, animals, fungi, protists) have a nucleus.

**Plant cells have mitochondria too.** They make sugar in chloroplasts and then use it in mitochondria.

Why would a plant need both? Chloroplasts make sugar, but a cell can't spend sugar directly, any more than you can run a car on crude oil. Mitochondria turn the sugar into ATP, which every cell process uses. And at night the chloroplasts stop, while the cell still needs energy.

### Getting through the membrane

- **Diffusion:** particles spread from where there are more to where there are fewer. No energy needed.
- **Osmosis:** diffusion of *water* through a membrane, toward the side with more dissolved material.
- **Active transport:** moves things the other way, from low to high. Needs energy.

Why does diffusion need no energy? Particles are always moving at random. If there are 100 on the left and 10 on the right, more will happen to cross to the right than to the left, simply because there are more there to cross. Nothing pushes them. It goes on until both sides are equal. After that they still move, but equally in both directions.

Active transport is like pumping water uphill. Roots use it to take in minerals from soil that has *less* of them than the root does.

!!! ex "Cells in salt water"
    There is more dissolved salt outside than inside, so water moves *out* and the cell shrinks. In pure water, water moves *in*. An animal cell may burst, and a plant cell just becomes firm, because its wall holds it.

```fig Blue arrows show water moving toward the saltier side
view(0,12,0,4.8,500)
for X,t,u,r,d in ((2,"salt water outside","shrinks",.75,1),(6,"equal","stays the same",1.05,0),(10,"pure water outside","swells",1.35,-1)):
    circ(X,2.9,r,"c5",fill=True); label(X,.9,t,b=True,s=13); label(X,.4,u,"c2" if d else "muted",b=True,s=14)
    for a in (45,135,225,315):
        u_=(cos(radians(a)),sin(radians(a))); p,q=r*.55,r+.55
        if d==0: p,q=q-.2,r*.6; arrow(X+u_[0]*(r+.5),2.9+u_[1]*(r+.5),X+u_[0]*r*.5,2.9+u_[1]*r*.5,"acc",2); arrow(X+u_[1]*r*.5,2.9-u_[0]*r*.5+0,X+u_[1]*(r+.5),2.9-u_[0]*(r+.5),"acc",2) if a in(45,225) else None; continue
        if d<0: p,q=q-.0,r*.5
        arrow(X+u_[0]*p,2.9+u_[1]*p,X+u_[0]*q,2.9+u_[1]*q,"acc",2.5)
```

### Why cells are small

As a cell grows, its volume grows faster than its surface. A cube with side 1 has 6 units of surface for each unit of volume. With side 3 it has only 2. A cell that's too large can't bring in enough food or get rid of its waste.

```fig Three times as wide: the volume is 27 times as big, but the surface is only 9 times
view(0,12,0,5,500)
def cube(X,Y,n,s,c):
    w=n*s; k=.4; poly([(X,Y),(X+w,Y),(X+w,Y+w),(X,Y+w)],c); poly([(X,Y+w),(X+w,Y+w),(X+w+k*w,Y+w+k*w),(X+k*w,Y+w+k*w)],c); poly([(X+w,Y),(X+w+k*w,Y+k*w),(X+w+k*w,Y+w+k*w),(X+w,Y+w)],c)
    for i in range(1,n): o=i*s; seg(X+o,Y,X+o,Y+w,c,w=1); seg(X,Y+o,X+w,Y+o,c,w=1); seg(X+o,Y+w,X+o+k*w,Y+w+k*w,c,w=1); seg(X+w,Y+o,X+w+k*w,Y+o+k*w,c,w=1); seg(X+k*o,Y+w+k*o,X+w+k*o,Y+w+k*o,c,w=1); seg(X+w+k*o,Y+k*o,X+w+k*o,Y+w+k*o,c,w=1)
cube(1.2,1.5,1,.75,"acc"); cube(6.3,1.5,3,.75,"c2")
label(1.9,1,"surface 6, volume 1",b=True,s=13); label(1.9,.45,"6 for each unit","acc",b=True,s=15); label(7.9,1,"surface 54, volume 27",b=True,s=13); label(7.9,.45,"2 for each unit","c2",b=True,s=15)
```

!!! ex "Check the cube numbers"
    | Side | Surface ($6s^2$) | Volume ($s^3$) | Surface ÷ volume |
    |---|---|---|---|
    | 1 | 6 | 1 | 6 |
    | 2 | 24 | 8 | 3 |
    | 3 | 54 | 27 | 2 |

    Everything a cell needs comes in through its surface, but it's used throughout the volume. So a big cell is like a stadium with only one door. An elephant isn't made of bigger cells than a mouse. It has *more* of them.

    Where the body needs a lot to cross, it folds the surface. The small intestine and the lungs are both made this way.

### Viruses

A virus is DNA or RNA in a protein coat. It has no cells, doesn't use energy, and can reproduce only inside a living cell. **Antibiotics kill bacteria and don't work on viruses.**

Why don't antibiotics work on viruses? They attack things that bacteria have and our cells don't, such as a bacterial cell wall. A virus has no wall, no ribosomes, and no reactions of its own, so there's nothing for the drug to attack. Taking antibiotics for a cold doesn't help, and it gives resistant bacteria a chance to spread.

### Levels

cell → tissue → organ → organ system → organism

!!! trap "Specialized cells"
    A nerve cell and a muscle cell in the same person have the **same DNA**. They differ because different genes are switched on.
---quiz
Q: Which structure is in plant cells but not in animal cells?
* Mitochondrion
* Nucleus
*= Chloroplast
* Ribosome
E: Plant cells have mitochondria as well as chloroplasts.
Q: A red blood cell is put in very salty water. What happens?
* Water enters and it swells
*= Water leaves and it shrinks
* Salt leaves and it swells
* Nothing changes
E: Water moves toward the side with more dissolved material, which is outside.
Q: Why aren't antibiotics given for the common cold?
* Colds aren't caused by germs
*= Colds are caused by viruses, which antibiotics don't affect
* Antibiotics work only on fungi
* Colds are inherited
E: Antibiotics attack structures that bacteria have and viruses don't.
Q: Muscle cells contain many more mitochondria than skin cells do. What is the best explanation?
* Muscle cells are older
*= Muscle cells need more energy
* Muscle cells make more DNA
* Skin cells have no nucleus
E: Structure fits function. Mitochondria release the energy for contraction.
Q: Which lists the levels from smallest to largest?
* Tissue, cell, organ, organ system
*= Cell, tissue, organ, organ system
* Cell, organ, tissue, organ system
* Organ, tissue, cell, organ system
E: Similar cells form a tissue, tissues form an organ, and organs form a system.
Q: Which process needs the cell to use energy?
* Osmosis
* Diffusion of oxygen
*= Moving minerals into a root that already holds more of them than the soil does
* Movement of water into a dry raisin
E: Moving from low to high concentration is active transport.

=== body-systems | Body systems and the senses
tests: 5442:III
sum: Systems work together to keep conditions inside the body steady, which is called homeostasis.

| System | Main job | Works with |
|---|---|---|
| Circulatory | carries oxygen, food, wastes | every system |
| Respiratory | takes in oxygen, gives off carbon dioxide | circulatory, in the air sacs of the lungs |
| Digestive | breaks food into small molecules | circulatory, in the small intestine |
| Nervous | fast electrical signals | muscles, senses |
| Endocrine | slow chemical signals (hormones) | carried by blood |
| Muscular, skeletal | movement, support, protection | each other |
| Excretory | kidneys filter the blood | circulatory |
| Immune | fights infection | lymph, blood |

To remember the systems, follow what the body must do: get oxygen and food in, carry them around, get waste out, control it all, and defend it. Hardly any question is about one system alone.

!!! ex "Running for a bus"
    1. Your eyes see the bus. The **nervous** system sends signals to the legs.
    2. **Muscles** pull on **bones**.
    3. The muscles need more oxygen, so you breathe faster (**respiratory**) and your heart beats faster (**circulatory**).
    4. The **endocrine** system releases adrenaline, which keeps the heart rate up.
    5. You get hot, so the skin sweats.

    That's six systems in ten seconds.

### Homeostasis

The body measures something, compares it with a target, and corrects it. When you're too hot you sweat, and the evaporation cools you. When you're cold you shiver. This is **negative feedback**: the response *reverses* the change, like a thermostat.

"Negative" doesn't mean bad. It means that the response goes *against* the change. If you're too hot, it cools you. If you're too cold, it warms you. So you stay near one value. **Positive** feedback goes *with* the change and makes it larger, as in childbirth, where each contraction causes stronger ones until the baby is born. It's rare, because it has to have an end.

**Blood sugar:** after a meal it rises, and the pancreas releases **insulin**, which tells cells to take in sugar. When it's low, **glucagon** tells the liver to release some.

```fig Blood sugar is pushed back toward its normal level from either side
view(0,12,0,5,500)
rect(3.4,2,8.2,1,"c5",solid=False,rx=0); label(3.2,2.5,"normal","c5",a="end",b=True,s=15); curve([(3.4,2.4),(4,2.5),(4.9,4.2),(5.7,3.9),(6.7,2.6),(7.6,2.4),(8.8,1),(9.7,1.1),(10.5,2.3),(11.5,2.5)],"acc",3.5)
arrow(6.9,4.3,6.9,3.2,"c2",3); label(7.2,4.2,"insulin: cells take sugar in","c2",a="start",b=True,s=12); arrow(8.2,.6,8.2,1.7,"c3",3) ; label(8,.6,"glucagon: liver lets sugar out","c3",a="end",b=True,s=12); label(3.9,4.3,"meal",b=True,s=13); arrow(3.9,4,4.1,3.2,"ink",2)
```

In **type 1 diabetes**, the body stops making insulin. Sugar stays in the blood even though the cells are starving for it, so the person needs insulin from outside. In **type 2**, the cells stop responding well to it. Insulin and glucagon work like a heater and an air conditioner: two opposite tools that keep one value steady.

### Blood flow

body → right side of the heart → lungs (picks up oxygen) → left side of the heart → body. **Arteries** carry blood *away* from the heart, **veins** bring it back, and exchange happens through the thin walls of **capillaries**.

```fig Blood goes around in a figure eight: lungs, body, and back through the heart each time. The heart is drawn as if it faces you, so its right side is on your left.
view(0,10,0,6.4,440)
blob([(3.9,6.1),(4.7,6),(4.7,5),(3.5,4.9),(3.3,5.5)],"acc",True); blob([(6.1,6.1),(5.3,6),(5.3,5),(6.5,4.9),(6.7,5.5)],"acc",True); label(7,5.5,"Lungs",a="start",b=True,s=15)
rect(3.5,2.4,1.45,1.6,"acc",rx=12); rect(5.05,2.4,1.45,1.6,"bad",rx=12); lines(4.22,3.2,["right","heart"],"on",b=True); lines(5.78,3.2,["left","heart"],"on",b=True)
rect(3.3,.2,3.4,1,"c3",rx=14); label(5,.7,"Body",c="on",b=True,s=15)
curve([(3.5,3.5),(2.3,4.2),(2.3,5.1),(3.2,5.5)],"acc",4,head=True); curve([(6.8,5.1),(7.9,4.6),(7.7,3.7),(6.6,3.4)],"bad",4,head=True); curve([(6.55,2.9),(8,2.5),(8,1.1),(6.8,.7)],"bad",4,head=True); curve([(3.2,.7),(2,1.1),(2,2.5),(3.4,2.9)],"acc",4,head=True)
lines(1.1,3.2,["low in","oxygen"],"acc",b=True); lines(9.1,3.2,["rich in","oxygen"],"bad",b=True)
```

Why go through the heart twice? Blood loses pressure when it squeezes through the tiny vessels in the lungs. It comes back to the heart for a second push before it goes around the body. The left side has the thicker wall, because it pumps to the whole body and the right side pumps only to the lungs.

Don't learn "arteries carry oxygen-rich blood" as the rule. It's usually true, but the artery to the *lungs* carries blood that is low in oxygen. The rule that always works is **a**rtery, **a**way.

### Senses and signals

**Receptors** respond to light, sound, touch, or chemicals and turn it into electrical signals. **Neurons** carry them to the brain, which makes sense of them and may send a signal to a muscle.

A **reflex** skips the brain at first: hot stove → spinal cord → arm muscle. You pull away before you feel pain, which saves time.

```fig A reflex takes the short way, through the spinal cord. The news reaches your brain a moment later.
view(0,12,0,5,500)
circ(6,4.1,.75,"c3",fill=True); label(6,4.1,"brain","c3",b=True); rect(5.7,.6,.6,2.7,"muted",solid=False,rx=12); lines(7.9,.75,["spinal cord"],b=True,s=13)
box(.4,1.6,2.2,1,"hot stove","bad"); box(9.3,1.6,2.3,1,"arm pulls","acc"); arrow(2.8,2.1,5.5,2.1,"bad",4); arrow(6.5,2.1,9.1,2.1,"acc",4); label(4.1,2.5,"1","bad",b=True,s=17); label(7.8,2.5,"2","acc",b=True,s=17); arrow(6,2.6,6,3.3,"c3",3); label(6.5,3.05,"3","c3",a="start",b=True,s=17); label(7,4.1,'"ouch!"',"c3",a="start",b=True,s=15)
```

Animals have senses that suit their lives. Bats use echoes, snakes sense infrared, and some birds sense Earth's magnetic field.

Nerves and hormones are like a phone call and a letter sent to everyone. A nerve signal reaches one place in a fraction of a second and stops. A hormone goes everywhere in the blood, takes longer, and lasts longer. Only cells with the right receptor respond to it. That suits jobs like growth, which take years.

### Immunity

Skin is the first barrier. White blood cells attack anything foreign. After an infection, **memory cells** remain and respond faster next time. That's how a **vaccine** works: it shows the immune system a harmless form of the germ, so that memory cells are ready.

```fig The second time, memory cells answer sooner and more strongly. A vaccine gives you the first hump safely.
view(0,12,0,4.8,500)
arrow(.8,.9,11.5,.9,"ink"); arrow(.8,.9,.8,4.6,"ink"); curve([(1.5,.9),(2.6,1),(3.6,1.9),(4.4,1.5),(5.4,1.1),(6.5,1.05)],"acc",3.5); curve([(6.5,1.05),(7,1.4),(7.7,3.9),(8.6,3.9),(9.8,3),(11.2,2.5)],"c5",3.5)
for x,t in ((1.5,"first time"),(6.5,"second time")): arrow(x,.1,x,.8,"bad",3); label(x+.2,.4,t,"bad",a="start",b=True,s=13)
label(3.6,2.3,"slow, small","acc",b=True); label(6.9,3.5,"fast, large","c5",a="end",b=True); label(1,4.5,"antibodies",a="start",s=12)
```

Why are you ill for a week the first time and not the second? The first time, the body has to find the few white cells that fit this germ and make millions of copies of them. That takes days, and meanwhile the germ multiplies. Afterward, memory cells stay behind. Next time they start at once, and you may never notice.

You need a new flu shot each year because the flu virus changes its surface, and the old memory cells no longer recognize it.

!!! trap "Breathing isn't cellular respiration"
    Breathing moves air. **Cellular respiration** happens inside cells and releases energy from sugar.

They're linked, which is why the words get mixed up. Breathing brings in the oxygen that cellular respiration uses, and takes away the carbon dioxide that it makes. Plants carry out cellular respiration too, and they have no lungs.

---quiz
Q: Which is an example of negative feedback?
* A cut bleeds more and more
*= Sweating cools the body when its temperature rises
* A child grows taller each year
* A person learns to ride a bicycle
E: The response works against the change and brings the temperature back to normal.
Q: Where does digested food mostly enter the blood?
* Mouth
* Stomach
*= Small intestine
* Large intestine
E: Its folded lining has a huge surface area. The large intestine mostly takes in water.
Q: Why can a person pull a hand away from a hot stove before feeling pain?
* The brain works faster in danger
*= The signal goes through the spinal cord directly to the muscles
* The muscles sense heat by themselves
* Hormones reach the hand quickly
E: The reflex path is shorter. The signal reaches the brain a moment later.
Q: Which two systems work together to bring oxygen to the cells?
* Digestive and skeletal
*= Respiratory and circulatory
* Nervous and excretory
* Muscular and endocrine
E: The lungs take in the oxygen, and the blood delivers it.
Q: How does a vaccine protect a person?
* It kills all bacteria in the body
* It adds an antibiotic to the blood
*= It causes the body to make memory cells that respond quickly to a later infection
* It stops germs from entering the lungs
E: The immune system practices on a harmless form.
Q: What does insulin do?
* Raises blood sugar
*= Helps cells take in sugar from the blood
* Breaks food down in the stomach
* Carries oxygen
E: This lowers blood sugar after a meal. Glucagon does the opposite.

=== growth-and-reproduction | Cell division and reproduction
tests: 5442:III
sum: Mitosis makes identical copies for growth and repair. Meiosis makes sex cells with half the chromosomes.

| | Mitosis | Meiosis |
|---|---|---|
| Purpose | growth, repair, asexual reproduction | making eggs and sperm |
| Divisions | 1 | 2 |
| Cells made | 2 | 4 |
| Chromosomes | same number (46 in people) | half (23) |
| Compared with the parent cell | identical | all different |

```fig Mitosis divides once and keeps 46 chromosomes. Meiosis divides twice and ends with 23.
view(0,10,0,5.6)
label(2.3,5.3,"Mitosis",b=True,s=15); label(7.5,5.3,"Meiosis",b=True,s=15); seg(4.6,.2,4.6,5.4,"grid",w=2)
def c(x,y,n,k,r=.5): disc(x,y,r,k); label(x,y,n,c="on",b=True,s=14)
for x in (1.3,3.3): arrow(2.3,3.9,x,2.6,"ink")
c(2.3,4.3,46,"acc"); c(1.3,2.1,46,"acc"); c(3.3,2.1,46,"acc"); label(2.3,.9,"2 identical cells",s=13)
for x in (6.3,8.7):
    arrow(7.5,3.9,x,3.15,"ink")
    for d in (-.6,.6): arrow(x,2.3,x+d,1.72,"ink"); c(x+d,1.3,23,("c2","c3","c5","bad")[int((x>7)*2+(d>0))],.45)
    c(x,2.7,23,"muted",.45)
c(7.5,4.3,46,"acc"); label(7.5,.35,"4 different cells",s=13)
```

Why does meiosis need two divisions? The cell starts with 46 chromosomes, in 23 pairs, and first copies them all. The first division separates the *pairs*, one from your mother and one from your father. The second separates the two *copies*. One copying followed by two divisions leaves each cell with half.

Why are the four cells different? When the pairs separate, it's chance which one goes to which side. With 23 pairs, that gives $2^{23}$, or about 8 million, combinations. The pairs also trade pieces before they part (**crossing over**). So brothers and sisters get different mixtures of the same parents' genes.

Half plus half makes a whole: when an egg (23) and a sperm (23) join, the new cell has 46. Without meiosis the number would double in every generation.

### The cell cycle

A cell spends most of its time in **interphase**, growing and copying its DNA. Then in mitosis: **prophase** (chromosomes become visible), **metaphase** (line up in the *m*iddle), **anaphase** (pulled *a*part), **telophase** (*t*wo nuclei form). **Cancer** is cell division that has lost its controls.

```fig Mitosis, with two pairs of copied chromosomes drawn for simplicity
view(0,12,0,4.2,500)
N=(("prophase","they appear"),("metaphase","middle"),("anaphase","apart"),("telophase","two nuclei"))
def X_(x,y,c): seg(x-.16,y-.26,x+.16,y+.26,c,w=4.5); seg(x+.16,y-.26,x-.16,y+.26,c,w=4.5)
for k,(t,u) in enumerate(N): x=1.5+3*k; label(x,.9,t,b=True,s=15); label(x,.4,u,"muted",s=13); (ell(x,2.6,1.15,1.15,"muted",fill=True) if k<3 else None)
for (x,y),c in zip(((1,2.9),(1.9,3),(1.2,2.1),(2,2.2)),("acc","c2","acc","c2")): X_(x,y,c)
for i,c in enumerate(("acc","c2","acc","c2")): X_(4.5,3.4-.55*i,c)
for i,c in enumerate(("acc","c2","acc","c2")):
    y=3.3-.45*i; [curve([(7.5+s*.45,y+.14),(7.5+s*.75,y),(7.5+s*.45,y-.14)],c,4) for s in (-1,1)]
for s in (-1,1): circ(10.5+s*.68,2.6,.66,"muted",fill=True); circ(10.5+s*.68,2.6,.45,"c3"); [seg(10.5+s*.68+d-.06,2.6+e-.1,10.5+s*.68+d+.06,2.6+e+.1,c,w=3.5) for d,e,c in ((-.15,.13,"acc"),(.14,.13,"c2"),(-.15,-.14,"acc"),(.14,-.14,"c2"))]
```

!!! ex "Counting chromosomes"
    A dog's body cells have 78 chromosomes.

    - A skin cell divides by mitosis: each new cell has 78.
    - A sperm cell, made by meiosis: 39.
    - A fertilized egg: $39+39=78$.

    The question usually turns on *which kind of cell*. Body cells have the full number. Eggs and sperm have half.

Cells normally stop dividing when they touch each other, when they're damaged, or when they're old. Cancer begins when changes in DNA break those brakes. That's why things that damage DNA, such as tobacco smoke and ultraviolet light, raise the risk.

### Asexual and sexual

| | Asexual | Sexual |
|---|---|---|
| Parents | one | two |
| Offspring | identical to the parent | varied |
| Good when | conditions are stable, because it's fast | conditions change, because some may survive |
| Examples | bacteria splitting, yeast budding, strawberry runners | most animals, flowering plants |

Why does sexual reproduction exist, if asexual is faster and needs no partner? Imagine a field of identical plants and one new disease. If it can kill one of them, it can kill them all. In a varied field, a few may happen to resist it. Variety is insurance. This happened in Ireland in the 1840s: most of the potatoes were one variety grown from cuttings, and one disease destroyed nearly the whole crop.

### Flowering plants

Pollen from the **anther** lands on the **stigma** (pollination). It grows down to the ovary, where fertilization takes place. The **ovule** becomes the seed and the **ovary** becomes the fruit. Bright flowers attract insects, and wind-pollinated flowers are small and dull.

```fig Inside a flower. Pollen travels from an anther to the stigma, then a tube grows down to an ovule.
view(0,12,0,6,500)
for s in (-1,1): blob([(6,1.2),(6+s*1.9,1.7),(6+s*3.1,3.4),(6+s*2.9,4.9),(6+s*2,4),(6+s*1,2)],"c3")
seg(6,0,6,1,"c5",w=7); blob([(6,.8),(6.7,1.3),(6.6,2.1),(6,2.5),(5.4,2.1),(5.3,1.3)],"c5"); seg(6,2.45,6,4.5,"c5",w=6); ell(6,4.6,.45,.16,"c5",fill=True,w=4)
for x in (5.7,6,6.3): disc(x,1.55,.14,"c4")
for s in (-1,1): curve([(6+s*.6,1.6),(6+s*1.2,2.6),(6+s*1.5,3.9)],"muted",3); ell(6+s*1.5,4.1,.18,.35,"c2",fill=True,w=3)
curve([(7.5,4.55),(7,5.3),(6.2,4.85)],"bad",2.5,head=True); label(7.1,5.55,"pollen","bad",b=True,s=13)
label(1.6,5,"stigma","c5",a="end",b=True); seg(1.8,5,5.5,4.65,"muted",w=1.5); label(1.6,3.9,"anther","c2",a="end",b=True); seg(1.8,3.9,4.25,4.05,"muted",w=1.5); label(10.1,1.9,"ovary → fruit","c5",a="start",b=True,s=13); seg(10,1.9,6.7,1.9,"muted",w=1.5); label(10.1,1.2,"ovule → seed",a="start",b=True,s=13); seg(10,1.2,6.45,1.5,"muted",w=1.5); label(10.1,4,"petal","c3",a="start",b=True); seg(10,4,9,4.1,"muted",w=1.5)
```

Each part makes sense when you know its job. Petals and nectar are advertising and payment for insects. Wind can't see colors, so grasses don't spend energy on petals. They make huge amounts of light pollen, which is why grass causes hay fever and roses seldom do.

Fruit has a job as well: moving the seeds. Sweet fruit gets eaten, and the seeds are dropped somewhere else. Burrs stick to fur, and maple seeds fly. A seed that falls directly under its parent would have to compete with it for light. By this definition a tomato, a cucumber, and a pea pod are all fruits.

### Genes and environment

Both affect how something grows. A plant with genes for tallness stays short in poor soil. Hydrangeas can be blue or pink depending on the acidity of the soil.

!!! trap "When DNA is copied"
    It is copied in interphase, **before** mitosis starts, not during it.

The order makes sense. In mitosis each new cell gets one full set, so there must already be two sets when it starts. You'd photocopy a document *before* handing copies to two people. Drawings show X-shaped chromosomes in prophase because each has already been copied, and the two copies are still joined.

---quiz
Q: A body cell of a fruit fly has 8 chromosomes. How many are in one of its egg cells?
N: 4
E: Meiosis halves the number.
V: 8/2==4
Q: What is the result of mitosis?
* Four cells with half the chromosomes
*= Two cells that are genetically identical to the original
* Two cells with half the chromosomes
* Four identical cells
E: It is used for growth and repair, so the copies have to match.
Q: A disease sweeps through a field in which every plant came from cuttings of one parent. Why might the entire field die?
* Cuttings have no DNA
*= The plants are genetically identical, so none may be resistant
* Cuttings can't make food
* The plants are too close to the Sun
E: The lack of variety is the cost of asexual reproduction.
Q: Which part of a flower develops into the fruit?
* Anther
* Stigma
* Petal
*= Ovary
E: The ovules inside it become the seeds.
Q: Identical twins raised in different homes have different heights. What does this show?
* The twins have different genes
*= The environment affects growth as well as genes
* Height isn't inherited at all
* One twin was formed by meiosis
E: Their genes are the same, so differences such as nutrition must account for it.

=== photosynthesis-and-respiration | Photosynthesis, respiration, and biomolecules
tests: 5442:III
sum: Photosynthesis stores the Sun's energy in sugar, and respiration releases it. Each uses what the other makes.

$$6\text{CO}_2+6\text{H}_2\text{O}+\text{light}\rightarrow\text{C}_6\text{H}_{12}\text{O}_6+6\text{O}_2$$

$$\text{C}_6\text{H}_{12}\text{O}_6+6\text{O}_2\rightarrow6\text{CO}_2+6\text{H}_2\text{O}+\text{energy (ATP)}$$

| | Photosynthesis | Cellular respiration |
|---|---|---|
| Who | plants, algae, some bacteria | nearly all living things, **including plants** |
| Where | chloroplasts | mitochondria |
| When | in light | all the time |
| Energy | stored | released |

```fig Each one's output is the other one's input
view(0,10,0,5)
blob([(.3,2.5),(1.7,3.4),(3.3,2.5),(1.7,1.6)],"c5",True); lines(1.8,2.5,["Chloroplast","photosynthesis"],"on",b=True,s=12); blob([(6.7,2.5),(8.3,3.4),(9.7,2.5),(8.3,1.6)],"c2",True); lines(8.2,2.5,["Mitochondrion","respiration"],"on",b=True,s=12)
curve([(2.5,3.4),(5,4.1),(7.4,3.4)],"c5",3.5,head=True); label(5,4.5,"sugar + oxygen",c="c5",b=True,s=15); curve([(7.4,1.6),(5,.9),(2.5,1.6)],"c2",3.5,head=True); label(5,.45,"carbon dioxide + water",c="c2",b=True,s=15)
arrow(.5,4.6,1.3,3.5,"c4",4); label(.75,4.7,"light",a="start",b=True); arrow(8.7,3.45,9.3,4.4,"c4",4); label(9.3,4.7,"ATP",b=True)
```

Compare the two equations. The same substances are on opposite sides, so one undoes the other. Photosynthesis is like charging a battery with light. Respiration uses up the charge. The *atoms* go around in a circle between the two. The *energy* doesn't. It comes in as sunlight and leaves as heat, which is why life needs the Sun every day.

Is respiration the same as burning? The overall equation is. But burning gives all its energy at once as heat, and a cell does it in many small steps and catches part of the energy as ATP.

**ATP** is the small molecule that cells spend directly.

### Where a tree's mass comes from

Mostly from **carbon dioxide in the air**, plus water. Not from the soil. Van Helmont grew a willow for five years. The tree gained about 74 kg, and the soil lost less than 100 g. Soil gives minerals, which are needed only in small amounts.

```fig Van Helmont's willow: almost none of the new mass came out of the soil
view(0,12,0,4.8,500)
seg(2.2,1.4,2.2,2.9,"c2",w=8); blob([(1.2,2.9),(1.5,3.9),(2.2,4.4),(2.9,3.9),(3.2,2.9),(2.2,2.6)],"c5",True); solid([(1.1,1.5),(3.3,1.5),(3,.5),(1.4,.5)],"muted")
label(4.9,3.4,"tree gained",a="start",b=True); rect(4.9,2.5,5.6,.6,"c5",rx=0); label(10.7,2.8,"74 kg","c5",a="start",b=True,s=15); label(4.9,1.7,"soil lost",a="start",b=True); rect(4.9,.8,.03,.6,"bad",rx=0); label(5.2,1.1,"under 0.1 kg","bad",a="start",b=True,s=15); arrow(.3,4.5,1.2,3.9,"acc",3); label(.3,4.7-.95,"CO₂","acc",b=True,a="start",s=14)
```

!!! ex "Explain the result"
    A plant in a closed jar is kept in the light, and the carbon dioxide in the jar goes *down*. In the dark it goes *up*. Why?

    - In the dark, only respiration is happening, so carbon dioxide is given off.
    - In the light, *both* are happening, but photosynthesis is faster. More is taken in than is given off.

    It would be wrong to say that respiration stops in the light. It goes on all the time. You just can't see it, because something larger hides it.

### Without oxygen

**Fermentation** releases a little energy when there's no oxygen. In yeast it makes alcohol and carbon dioxide, which makes bread rise. In hard-working muscles it makes lactic acid.

It's fair to be surprised that a heavy trunk comes from thin air. Yet the carbon in the wood has to come from somewhere, and the equation shows only one source of it: $\text{CO}_2$. When the wood burns, that carbon goes back into the air as the same gas, and only a handful of ash is left. The ash is the part that came from the soil.

### What limits photosynthesis

Light, carbon dioxide, temperature, and water. Raise one and the rate goes up until something else becomes the limit.

```fig More light helps until something else runs short. Then only more of that helps.
view(0,12,0,5,500)
arrow(1,.9,11.2,.9,"ink"); arrow(1,.9,1,4.8,"ink"); fn(lambda x:.9+1.7*(1-exp(-(x-1)/1.3)),1,10.6,"acc",w=3.5); fn(lambda x:.9+3*(1-exp(-(x-1)/2.3)),1,10.6,"c5",w=3.5); label(8.6,2.25,"normal CO₂","acc",b=True); label(8.6,4.25,"extra CO₂","c5",b=True); label(6,.4,"amount of light",b=True,s=13); label(1.2,4.6,"rate",a="start",b=True,s=13); label(2.6,1.3,"light is the limit",a="start",s=12); label(8.6,1.75,"CO₂ is the limit",s=12)
```

Think of making sandwiches from 20 slices of bread and 3 slices of cheese, one in each sandwich. More bread won't help. You need more cheese. The thing in shortest supply sets the limit. For a plant on a bright day, carbon dioxide may be the cheese, and that's why some greenhouse growers add it to the air. Temperature is different: too much heat *slows* the process, because the enzymes lose their shape.

### Molecules of life

| Type | Made of | Job |
|---|---|---|
| Carbohydrates | sugars | quick energy, plant structure |
| Lipids | fatty acids and glycerol | long-term energy, membranes |
| Proteins | amino acids | enzymes, muscle, and much more |
| Nucleic acids | nucleotides | DNA and RNA: information |

Why are proteins so varied? They're chains of 20 kinds of amino acids, as words are chains of 26 letters. Changing the order changes how the chain folds, and the *shape* decides what the protein can do. An enzyme has a pocket that fits its target as a lock fits a key. High heat or strong acid changes the shape, so the key no longer fits. You can see it happen when an egg white turns solid in a pan.

Fats store about twice as much energy per gram as carbohydrates. That suits an animal, which has to carry its store around.

!!! trap "Plants breathe out oxygen?"
    Students often say that plants photosynthesize and animals respire. Plants do both. In the dark they give off carbon dioxide, as animals do.
---quiz
Q: Where does most of the mass of a grown tree come from?
* Minerals in the soil
* Sunlight
*= Carbon dioxide from the air
* Fertilizer
E: The carbon in wood comes from the air. Light provides energy, not matter.
Q: Which statement about plants is correct?
* They carry out photosynthesis but not respiration
* They respire only at night
*= They respire all the time and photosynthesize in the light
* They get their energy from soil
E: Their cells need energy day and night.
Q: What are the products of photosynthesis?
* Carbon dioxide and water
*= Sugar and oxygen
* Sugar and carbon dioxide
* ATP and water
E: The products are the starting materials of respiration.
Q: Yeast mixed into dough makes bread rise. What causes it?
* Oxygen from photosynthesis
*= Carbon dioxide from fermentation
* Water vapor from the flour
* Lactic acid from respiration
E: The gas forms bubbles that are trapped in the dough.
Q: Which type of molecule are enzymes?
* Carbohydrates
* Lipids
*= Proteins
* Nucleic acids
E: They're made of amino acids, and their folded shape fits a particular substance.
Q: A plant in bright light is given more light, but its rate of photosynthesis doesn't rise. What is the best explanation?
* Plants can't use light
*= Something else, such as carbon dioxide, is now limiting the rate
* The plant has stopped respiring
* Light has changed to heat
E: Once light is plentiful, another factor sets the limit.

=== ecosystems | Ecosystems
tests: 5442:III
sum: Energy flows through an ecosystem once and is lost as heat. Matter is used again and again.

- **Producers** make food (plants, algae). **Consumers** eat other things. **Decomposers** (fungi, bacteria) break down dead material and return the nutrients.
- **Biotic** factors are living, and **abiotic** ones aren't (light, water, temperature).
- organism → population (one species) → community (all species) → ecosystem (plus the abiotic factors) → biome

### The 10% rule

Only about a tenth of the energy at one level reaches the next. The rest is used for living and leaves as heat.

```fig About 10% of the energy reaches each higher level
view(0,10,0,6,420)
for i,(w,t,e) in enumerate(((9,"Grass","10,000 kcal"),(6.6,"Grasshoppers","1,000 kcal"),(4.4,"Birds","100 kcal"),(2.4,"Hawk","10 kcal"))): box(5-w/2,.2+1.4*i,w,1.25,t,("acc","c3","c2","muted")[i],e,s=13)
```

!!! ex "Follow the energy"
    Grass stores 20,000 units of energy. How much reaches the hawk in grass → grasshopper → mouse → snake → hawk?

    | Level | Energy |
    |---|---|
    | Grass | 20,000 |
    | Grasshopper | 2,000 |
    | Mouse | 200 |
    | Snake | 20 |
    | Hawk | 2 |

    Each step keeps a tenth. After four steps, it's one ten-thousandth. A fifth animal would have almost nothing to live on.

Where does the other 90% go? The mouse spends it on moving and keeping warm, and some leaves as droppings. The hawk can eat only what the mouse *is*, not what it has already used. This is also why an acre of beans feeds more people than an acre of beans fed to cattle.

That is why there are few top predators and why food chains are short. In a food chain the arrow points to **the one that eats**: grass → rabbit → fox. It shows where the energy goes.

### Relationships

| Type | Effect | Example |
|---|---|---|
| Mutualism | + + | bees and flowers |
| Commensalism | + 0 | birds nesting in a tree |
| Parasitism | + − | ticks on a deer |
| Predation | + − | owl and mouse |
| Competition | − − | two species that need the same food |

To classify a relationship, ask about each partner separately: is it better off, worse off, or unaffected? Predation and parasitism have the same signs. The difference is that a predator kills quickly, and a parasite usually lives on a host that stays alive. A tick that killed its deer at once would lose its home.

### Population limits

**Carrying capacity** is the most that the environment can support. Limiting factors that get stronger with crowding (food, disease, predators) are **density-dependent**. Floods and fires aren't.

```fig Growth is fast while there's room, then levels off near the carrying capacity
view(0,12,0,5,500)
arrow(1,.9,11.2,.9,"ink"); arrow(1,.9,1,4.8,"ink"); seg(1,3.9,11,3.9,"c2",True,2.5); curve([(1+.25*i,.9+3/(1+exp(-(i*.25-3.6)*1.5))+(.28*sin((i*.25-5)*2.6)*exp(-(i*.25-5)*.25) if i>20 else 0)) for i in range(40)],"acc",3.5)
label(3,4.3,"carrying capacity","c2",b=True); label(6,.4,"time",b=True,s=13); label(1.2,4.75,"number",a="start",b=True,s=12); label(5.3,1.9,"plenty of food",a="start",b=True,s=13); label(8.6,2.9,"crowding pushes back",b=True,s=13)
```

Why does a population level off? Picture 10 deer in a forest with food for 200. At first almost all the young survive, and growth is fast. As numbers approach 200, there's less food for each deer, disease spreads more easily, and predators find them without much effort. Births and deaths come into balance. If the population goes far over the limit, the deer eat the plants faster than they grow back, and the forest may then support fewer than before.

### Cycles

- **Carbon:** photosynthesis takes it out of the air. Respiration, decay, and burning put it back.
- **Nitrogen:** the air is 78% nitrogen, but plants can't use it directly. **Bacteria** in soil and in the roots of beans and clover convert it.
- **Water:** evaporation, condensation, precipitation, runoff.

Keep two words apart: energy **flows** and matter **cycles**. Sunlight comes in one side and heat goes out the other, never to return. But the same carbon atom can go from the air into grass, then a cow, then the air again, for millions of years.

Burning fossil fuels matters because it puts back in a couple of centuries carbon that was buried over hundreds of millions of years. Trees and oceans can't take it up that fast.

Farmers plant beans or clover one year and corn the next. The bacteria in the bean roots leave nitrogen behind, which the corn needs.

### Change

**Succession** is how an area changes over time. **Primary** starts from bare rock, with lichens first. **Secondary** starts where soil remains, such as after a fire, and is faster. High **biodiversity** makes an ecosystem more stable, because if one species fails another can take its place. A **keystone species** has a far larger effect than its numbers suggest, such as sea otters that keep sea urchins from eating all the kelp.

!!! ex "Primary or secondary?"
    - Lava covers an island, and years later moss appears: **primary**. There was no soil.
    - A farm field is abandoned, and weeds, then shrubs, then trees grow: **secondary**. Soil and seeds were already there.
    - A glacier melts back and leaves bare rock: **primary**.

    Ask one question: was there soil at the start? Without it, lichens must first break down rock and die to make some, and that takes centuries.

!!! trap "Following a change through a food web"
    If snakes disappear, mice increase, so the grass that mice eat decreases. Take one arrow at a time.

```fig Arrows point to the eater. Take away the snake, and follow the arrows one at a time.
view(0,12,0,5,500)
P_={"grass":(6,.6,"c5"),"rabbit":(2.4,2.4,"acc"),"mouse":(6,2.4,"acc"),"insects":(9.6,2.4,"acc"),"hawk":(3,4.3,"c2"),"snake":(6.8,4.3,"bad"),"frog":(10.2,4.3,"c3")}
for a,b in (("grass","rabbit"),("grass","mouse"),("grass","insects"),("rabbit","hawk"),("mouse","hawk"),("mouse","snake"),("insects","frog")):
    x,y,_=P_[a]; u,v,_=P_[b]; L=sqrt((u-x)**2+(v-y)**2); arrow(x+(u-x)*.5/L,y+.42,u-(u-x)*.5/L,v-.45,"ink",2.2)
for t,(x,y,c) in P_.items(): chip(x,y,t,c,14,1.9)
no(8.15,4.3); label(7.2,2.75,"more","bad",a="start",b=True,s=13); label(7.2,.6,"less","bad",a="start",b=True,s=13)
```

Keep going if the question asks for more. Less grass means less food for rabbits, so they may fall too, even though no arrow joins snakes and rabbits. Write ↑ or ↓ beside each name as you go. If two effects pull in opposite directions, look for what the question says about which one is stronger.

---quiz
Q: Producers in a field store 50,000 units of energy. About how much reaches the animals that eat the plant-eaters?
* 5,000
*= 500
* 50
* 50,000
E: Plant-eaters get about 5,000, and their predators get about 500.
V: 50000/100==500
Q: In a food web, foxes eat rabbits and rabbits eat clover. A disease kills most of the foxes. What will probably happen first?
* Rabbits decrease and clover increases
*= Rabbits increase and clover decreases
* Rabbits and clover both increase
* Nothing changes
E: With fewer foxes, more rabbits survive, and they eat more clover.
Q: Clown fish live among the tentacles of sea anemones. The fish is protected, and the anemone gets scraps of food. What is this relationship?
*= Mutualism
* Commensalism
* Parasitism
* Competition
E: Both benefit.
Q: How do plants get most of the nitrogen they need?
* Directly from the air through their leaves
* From sunlight
*= From compounds in the soil made by bacteria
* From carbon dioxide
E: Nitrogen gas is too stable for plants to use.
Q: Which is an example of secondary succession?
* Lichens growing on new volcanic rock
*= Grasses and shrubs returning after a forest fire
* A glacier leaving bare rock
* Plants growing on a new sand dune
E: The soil and many seeds are still there, so recovery is faster.
Q: What does the arrow in "algae → shrimp" show?
* Shrimp are turning into algae
* Algae eat shrimp
*= Energy moves from the algae to the shrimp
* Shrimp are larger than algae
E: It points in the direction the energy goes, toward the eater.
Q: What happens to energy that isn't passed to the next level of a food chain?
* It is destroyed
* It returns to the Sun
*= Most of it leaves the organisms as heat
* It is recycled by decomposers for producers to use again
E: Decomposers recycle matter. Energy flows one way and has to be replaced by sunlight.

=== genetics | Heredity and DNA
tests: 5442:III
sum: You get one copy of each gene from each parent, and a dominant version hides a recessive one.

- **Gene:** a section of DNA that codes for a protein. **Allele:** a version of a gene.
- **Genotype:** the alleles (*Bb*). **Phenotype:** what you see (brown eyes).
- **Homozygous:** two the same (*BB*, *bb*). **Heterozygous:** two different (*Bb*).
- **Dominant** shows with one copy. **Recessive** shows only with two.

Why do you have two alleles? You got one set of chromosomes from each parent, so you have two copies of each gene. And why does a dominant allele show with only one copy? Often it's because the allele makes a working protein and the recessive one doesn't. One working copy makes enough. To show the recessive trait, *both* copies have to be the non-working kind.

From what you see, you can know only part of the story. Someone with the recessive trait must be *bb*. Someone with the dominant one may be *BB* or *Bb*, which is written *B_*.

### Punnett square

Two parents who are both *Bb*:

| | B | b |
|---|---|---|
| **B** | BB | Bb |
| **b** | Bb | bb |

```fig One letter from each parent. Three of the four boxes have at least one B.
view(0,7,0,5.4,340)
for i,g in enumerate("Bb"): chip(2.9+2.1*i,4.9,g,"acc",18,1); chip(.9,3.4-2*i,g,"c3",18,1)
for r in range(2):
    for k in range(2): rr=r==1 and k==1; rect(1.9+2.1*k,2.45-2*r,2,1.9,"c4" if not rr else "blue1",rx=6); label(2.9+2.1*k,3.4-2*r,"Bb" if r!=k else ("BB","bb")[r],b=True,s=24,c="on4" if not rr else "ink")
```

1 *BB* : 2 *Bb* : 1 *bb*. So $\frac34$ show the dominant trait and $\frac14$ the recessive. These are **chances for each child**, not a guarantee for a family of four.

!!! ex "Chances for several children"
    Both parents are *Bb*.

    - Chance that one child is *bb*: $\frac14$.
    - Chance that two children are both *bb*: $\frac14\times\frac14=\frac1{16}$.
    - They already have three *bb* children. What's the chance for the fourth? Still $\frac14$. Each child is a new draw from the same alleles, and the earlier ones change nothing.

    For *Bb* × *bb*, the boxes are *Bb*, *Bb*, *bb*, *bb*, so the chance is one half.

!!! ex "Working backwards"
    Two brown-eyed parents have a blue-eyed child. (Treat brown as dominant.) The child is *bb* and got one *b* from each, so both parents are *Bb*. A **test cross** with *bb* uses this idea to find an unknown genotype.

### Other patterns

- **Incomplete dominance:** a blend. Red × white gives pink.
- **Codominance:** both show. Blood type AB.
- **Sex-linked:** the gene is on the X chromosome. Males have only one X, so one recessive allele is enough. That's why color blindness is more common in males.
- **Polygenic:** many genes, such as height.

```fig Cross red with white. A blend is incomplete dominance. Both colors side by side is codominance.
view(0,12,0,4.6,500)
def fl(x,y,*C):
    for i,(a,b) in enumerate(reg(x,y,.48,6)): raw('<circle cx="%.1f" cy="%.1f" r="12.5" fill="%s" stroke="#a33" stroke-width="1.5"/>'%(a*41.667,(4.6-b)*41.667,C[i%len(C)]))
    disc(x,y,.25,"c4")
r_,w_="#d0352b","#ffffff"
for X,t in ((3,"incomplete dominance"),(9,"codominance")): fl(X-1.3,3.6,r_); fl(X+1.3,3.6,w_); label(X,3.6,"×",b=True,s=20); arrow(X,3.1,X,2.5,"ink",2.5); label(X,.4,t,b=True,s=15)
fl(3,1.6,"#f3a6b4"); fl(9,1.6,r_,w_); label(4.2,1.6,"pink",b=True,a="start"); label(10.2,1.6,"both",b=True,a="start")
```

Why are sex-linked traits passed on so unevenly? Use a superscript for the allele on the X. A mother who carries color blindness is $X^BX^b$, and a father with normal vision is $X^BY$.

| | $X^B$ | $Y$ |
|---|---|---|
| $X^B$ | $X^BX^B$ | $X^BY$ |
| $X^b$ | $X^BX^b$ | $X^bY$ |

No daughter is color blind, though half are carriers. Half of the sons are. A son gets his X from his *mother*, so he can't inherit an X-linked trait from his father.

### DNA to protein

DNA is a double helix with four bases that pair: **A–T** and **C–G**.

1. **Replication:** DNA copies itself before a cell divides.
2. **Transcription** (in the nucleus): a gene is copied to messenger RNA. RNA uses **U** in place of T.
3. **Translation** (at a ribosome): each three bases (a **codon**) call for one amino acid, and the chain folds into a protein.

DNA `TAC` → mRNA `AUG`.

```fig Three bases at a time. Change one letter and one amino acid may change with it.
view(0,12,0,5.4,500)
L=(("DNA","TACAAACCG","acc"),("mRNA","AUGUUUGGC","c2"))
for k,(t,s,c) in enumerate(L):
    y=4.1-1.5*k; label(1.9,y+.4,t,c,a="end",b=True,s=16)
    for i,l in enumerate(s): x=2.3+.95*i+.3*(i//3); rect(x,y,.9,.8,c,solid=False); label(x+.45,y+.4,l,b=True,s=17); (arrow(x+.45,y-.08,x+.45,y-.62,"muted",1.5) if k==0 else None)
label(1.9,.9,"protein","c5",a="end",b=True,s=16)
for j,a in enumerate(("Met","Phe","Gly")): x=2.3+3.15*j; arrow(x+1.4,2.5,x+1.4,1.5,"c5",2.5); disc(x+1.4,.9,.5,"c5"); label(x+1.4,.9,a,"on",b=True); (seg(x+1.9,.9,x+4.05,.9,"c5",w=4) if j<2 else None)
```

Think of a library whose cookbooks may not leave the building. DNA stays in the nucleus. You copy one recipe onto a card (mRNA), take the card to the kitchen (the ribosome), and cook the dish (the protein). If the card is damaged, you copy it again, and the book is safe.

!!! ex "From DNA to amino acids"
    DNA: `TAC GGA CTT`

    1. Pair each base, with U in place of T: `AUG CCU GAA`.
    2. Read in threes. That makes 3 codons, so 3 amino acids.

    Why threes? With four bases, two at a time would give only $4^2=16$ codes, too few for 20 amino acids. Three give $4^3=64$, which is more than enough. So several codons can mean the same amino acid, and that's why many mutations do nothing at all.

A **mutation** is a change in the DNA. Most have little or no effect, some are harmful, and a few help. Only mutations in egg or sperm cells are passed on.

!!! trap "Dominant isn't common or better"
    Having six fingers can come from a dominant allele, but it's rare. Dominant means only that one copy is enough to show.

A "strong" allele doesn't push the other one out. In a *Bb* parent, the *b* is still there, unchanged, and half of the children receive it. How common an allele is depends on history and on whether it helps survival, and has nothing to do with being dominant.

---quiz
Q: In peas, tall (T) is dominant over short (t). If Tt is crossed with tt, what fraction of the offspring are expected to be short?
N: 1/2
E: The offspring are Tt, Tt, tt, and tt.
Q: Two parents without a certain recessive disorder have a child with it. What are the parents' genotypes?
* Both homozygous dominant
*= Both heterozygous
* One homozygous recessive
* Both homozygous recessive
E: Each gave a recessive allele without showing the disorder. They're called carriers.
Q: One strand of DNA reads ATCGGA. What is the matching DNA strand?
*= TAGCCT
* UAGCCU
* ATCGGA
* CGATTC
E: A pairs with T and C with G. The version with U would be RNA.
Q: Why are males more likely than females to be color blind?
* The allele is dominant in males
*= The gene is on the X chromosome, and males have only one
* The gene is on the Y chromosome
* Males have more chromosomes
E: A female needs two copies of the recessive allele, and a male needs only one.
Q: What happens during translation?
* DNA is copied into DNA
* DNA is copied into RNA
*= A ribosome uses mRNA to put amino acids together
* A protein is broken down
E: The second option is transcription and the first is replication.
Q: Parents who are both Bb have three children with brown eyes (dominant). What is the chance that the fourth will have blue eyes (bb)?
* 0
*= 1/4
* 3/4
* 1
E: Each child is an independent event. Earlier children don't change the chance.
Q: Which mutation could be passed on to a person's children?
* One in a skin cell caused by sunlight
* One in a lung cell
*= One in a sperm cell
* One in a muscle cell
E: Only the DNA in eggs and sperm goes to the next generation.

=== evolution | Evolution
tests: 5442:III
sum: Individuals don't evolve. Populations do, because those with helpful inherited traits leave more offspring.

### Natural selection in four steps

1. **Variation:** individuals differ, because of mutations and sexual reproduction.
2. **Inheritance:** some of the differences are passed on.
3. **Struggle:** more are born than can survive.
4. **Selection:** those whose traits suit the environment survive and reproduce more. Over generations, their traits become common.

```fig The environment favors green beetles. No single beetle changes, but the population does.
view(0,10,0,4.2)
for g in range(3):
    X=.15+3.4*g; rect(X,.8,2.9,3,"soft",rx=12); label(X+1.45,.35,("first generation","later","much later")[g],b=True,s=13)
    for k in range(12):
        x,y=X+.42+.69*(k%4),1.3+.95*(k//4); col="c5" if (k*5)%12<(3,7,11)[g] else "c2"
        blob([(x-.24,y),(x,y+.17),(x+.24,y),(x,y-.17)],col,True); seg(x,y+.17,x,y-.17,"bg",w=1.5); disc(x+.25,y,.07,"ink")
    if g<2: arrow(X+2.95,2.3,X+3.38,2.3,"ink",3)
```

Notice what each step depends on. If all the beetles were the same color, birds would have nothing to select. If color weren't inherited, the survivors' young would be no greener than before. Take away any one step and the process stops.

Mutations happen at random. They don't come because they'd be useful. But *selection* isn't random at all, because the environment keeps some and removes others. So it's wrong to say that evolution is "all chance".

"Fittest" doesn't mean strongest. It means leaving the most offspring that survive. A small, dull insect that nobody notices may be fitter than a large, bright one.

!!! ex "Antibiotic resistance"
    In a large group of bacteria, a few happen to be resistant *already*. The antibiotic kills the others, and the resistant ones multiply. The drug didn't cause the resistance. It removed the competition.

```fig Orange bacteria were resistant from the start. The drug only cleared away the rest.
view(0,12,0,4.6,500)
pts=[(-.7,.7),(0,.9),(.7,.7),(-1,0),(-.35,.25),(.35,.2),(1,0),(-.7,-.65),(0,-.5),(.65,-.65),(0,-1.05)]
for X,k in ((2,0),(6,1),(10,2)):
    circ(X,2.7,1.5,"muted",fill=True)
    for i,(x,y) in enumerate(pts):
        r=i in (4,9); raw('<g%s>'%(' opacity=".25"' if k==1 and not r else '')); rect(X+x-.2,2.7+y-.11,.4,.22,"c2" if r or k==2 else "acc",rx=5); raw('</g>')
arrow(3.65,2.7,4.35,2.7,"ink",3); arrow(7.65,2.7,8.35,2.7,"ink",3); [label(x,.75,t,b=True,s=14) for x,t in ((2,"before"),(6,"after the drug"),(10,"a few days later"))]
```

An **adaptation** is an inherited trait that helps an organism survive or reproduce in its environment. If the environment changes, the same trait can become a disadvantage.

This explains the advice to use antibiotics only when they're needed. Every use kills the bacteria that are easy to kill and leaves the field to the others. Say "the *population* became resistant" and never "the bacterium became resistant because it needed to". Farmers see the same thing with insects and sprays.

### Evidence

- **Fossils:** older layers hold simpler or different forms, and transitional fossils link groups.
- **Homologous structures:** a human arm, a bat's wing, and a whale's flipper have the same bones, which points to a common ancestor.
- **Analogous structures:** a bird's wing and a butterfly's do the same job but are built differently. They evolved separately and are *not* evidence of a close relationship.
- **Vestigial structures:** the hip bones in whales.
- **Embryos** of related animals look alike at early stages.
- **DNA:** the more similar it is, the more recently two species shared an ancestor. This is the strongest evidence.

```fig Same bones in the same order, stretched for different jobs
view(0,12,0,5.6,500)
def limb(X,hum,fo,wr,fi,sp,w):
    y=5; seg(X,y,X,y-hum,"bad",w=w+3); y-=hum+.1; seg(X-.13,y,X-.13,y-fo,"acc",w=w); seg(X+.13,y,X+.13,y-fo,"c5",w=w); y-=fo+.15; [disc(X+d,y,.09,"c4") for d in (-.2,0,.2)]; y-=.13
    for i in range(5): a=radians(-90+sp*(i-2)); l=fi*(1,1.15,1.2,1.1,.75)[i] if fi<1.5 else fi*(.25,1,1.05,.95,.8)[i]; x0=X+.1*(i-2); seg(x0,y,x0+l*cos(a),y+l*sin(a),"c3",w=max(2,w-2))
limb(2,1.5,1.3,1,.9,14,6); limb(5.9,.75,1.2,1,1.75,24,4); limb(10,.6,.7,1,1.35,9,9)
[label(x,.35,t,b=True,s=15) for x,t in ((2,"human arm"),(5.9,"bat wing"),(10,"whale flipper"))]
```

Why are the same bones in such different limbs convincing? If you designed a flipper from nothing, you wouldn't give it finger bones. But if whales descend from land animals with legs, the bones are what you'd expect: an old plan, changed bit by bit. The same goes for hip bones in an animal with no legs.

To tell homologous from analogous, ask whether they're alike *inside* or only in *what they do*. The same structure with different jobs is homologous. The same job with different structures is analogous. Sharks and dolphins have the same outline because water favors that shape, and not because they're close relatives.

### New species

A **species** is a group that can breed together and have fertile offspring. If a population is split (by a river, a mountain, or an ocean), the parts change separately until they can no longer interbreed. Darwin's finches are the classic case.

!!! ex "How one species becomes two"
    1. A canyon slowly divides a population of squirrels.
    2. They can no longer mate across it, so genes aren't shared.
    3. Different mutations happen on each side, and the conditions differ too.
    4. After many generations they look and behave differently.
    5. Even if they meet again, they can't have fertile young. Now they're two species.

    Separation is the key. As long as they mate with each other, new traits spread through the whole group and keep it one species. A horse and a donkey can have a mule, but mules are almost always infertile, so horses and donkeys count as separate species.

**Extinction** happens when a species can't adapt fast enough. **Artificial selection** is when people choose which ones breed, as with dogs and crops.

!!! trap "Wanting and needing"
    Giraffes didn't get long necks by stretching, and traits don't appear because a species needs them. The variation comes first, and selection follows. Correcting this idea is a common teaching question.

When you correct a student, keep the observation and change the cause. Yes, giraffes have long necks, and yes, they reach high leaves. But in each generation some *already* had slightly longer necks. They ate better and had more young, who inherited the length. A useful question for the class is: "If you lift weights for years, will your children be born with big muscles?"

Another common mistake is "people came from monkeys". Humans and today's monkeys share an ancestor that was neither. They're cousins, not grandparents.

---quiz
Q: A student writes, "The moths turned dark so that birds couldn't see them." What is the best correction?
* The moths chose to become dark
*= Some moths were already dark, and they survived and reproduced more
* The birds made the moths dark
* The moths learned to be dark from their parents
E: Individual moths don't change on purpose. The population's mix of colors changed over generations.
Q: Which is the best evidence that bats and whales share an ancestor?
* Both live in groups
*= Their front limbs have the same arrangement of bones
* Both make sounds
* Both are active at night
E: The same structure used for different purposes (homology) points to common descent.
Q: Which gives the strongest evidence of how closely two species are related?
* Similar habitats
* Similar size
*= Similar DNA sequences
* Similar diet
E: Unrelated species can look alike or live alike because of similar environments.
Q: A population of lizards is divided when a canyon forms. After a very long time the two groups can't interbreed. What has happened?
* Extinction
*= Speciation
* Artificial selection
* Succession
E: Separation let the groups change independently until they became two species.
Q: Which is needed for natural selection to occur?
*= Inherited differences among individuals
* A change made by people
* Identical individuals
* Unlimited food
E: If all were the same, there would be nothing to select.
Q: Why do doctors tell patients to finish the full course of antibiotics?
* The drug becomes stronger with time
*= Stopping early can leave the more resistant bacteria alive to multiply
* The body becomes used to the drug
* Bacteria can't live after a week
E: The easiest to kill die first. Those left tend to be more resistant.
