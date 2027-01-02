=== real-numbers | Real numbers and their properties
tests: 5165:IA, 5164:I, 5733:I
sum: Which numbers can be written as fractions, which can't, and the rules that let you rearrange a calculation.

A number is **rational** if you can write it as one integer over another. In decimal form that means it either stops ($0.375 = \frac38$) or repeats forever ($0.\overline{27} = \frac{3}{11}$). If the decimal goes on without repeating, the number is **irrational**: $\sqrt2$, $\pi$, $e$.

```fig How the sets of numbers nest
view(0,10,0,5.4,520)
box(0,0,6.6,5.2,"","acc"); label(.3,4.8,"Rational",a="start",b=True); label(3.9,4.2,"3/4,  -0.2,  0.333…",a="start",s=13)
box(.4,.3,4.9,3.6,"","acc"); label(.7,3.5,"Integers",a="start",b=True); label(3.3,2.9,"-7, -1",a="start",s=13)
box(.8,.6,3.2,2,"","acc"); label(1.1,2.2,"Whole numbers",a="start",b=True); label(1.1,1.2,"0, 1, 2, 3 …",a="start",s=13)
box(7,0,3,5.2,"","c2"); label(8.5,4.8,"Irrational",b=True); label(8.5,2.8,"√2,  π,  e"); label(8.5,1.9,"0.1010010001…",s=13)
```

Why must a fraction's decimal stop or repeat? Think about long division. When you divide by 11, the remainder at each step can only be 0, 1, 2, … up to 10. If you ever get 0, the decimal stops. If you don't, you have only ten other remainders to use, so sooner or later one comes back. From that point every step repeats, because you are doing the same division again. An irrational number never falls into such a loop, which proves it can't have come from a fraction.

Be careful with the word "pattern". $0.1010010001\ldots$ has a pattern, but no block of digits repeats, so it's irrational. A square root is rational only when the number inside is the square of a rational number: $\sqrt{49}=7$ and $\sqrt{0.25}=0.5$ are rational, and $\sqrt{50}$ is not.

To turn a repeating decimal into a fraction, line up two copies and subtract the repeating part away. For $x = 0.\overline{27}$: $100x = 27.\overline{27}$, so $99x = 27$ and $x = \frac{27}{99} = \frac{3}{11}$. You multiply by 100 because the block that repeats has two digits.

```fig The endless tails match, so subtracting wipes them out
view(0,10,0,3.8)
rect(5,1.5,4.2,2.1,"c4",solid=False)
for y,l,w,t in ((3.1,"100x =","27.","272727…"),(2,"− x =","0.","272727…")):
    label(3.4,y,l,a="end",b=True,s=18); label(4.9,y,w,a="end",b=True,s=18); label(5.2,y,t,"c2",a="start",b=True,s=18)
seg(1.6,1.35,9.2,1.35); label(3.4,.8,"99x =",a="end",b=True,s=18); label(4.9,.8,"27",a="end",b=True,s=18); label(5.3,.8,"so x = 27/99 = 3/11","acc",a="start",b=True,s=15)
```

!!! ex "When only part of the decimal repeats"
    Turn $0.1\overline{6}$ into a fraction. The goal is two numbers with *identical* tails.

    1. Let $x=0.1666\ldots$
    2. Move the point past the part that doesn't repeat: $10x=1.666\ldots$
    3. Move it one full repeating block further: $100x=16.666\ldots$
    4. Subtract. The tails match, so they vanish: $90x=15$.
    5. So $x=\frac{15}{90}=\frac16$.

    Subtracting $x$ itself in step 4 would leave a decimal behind, because its tail doesn't line up with the others.

### What happens when you combine them

| Combine | Result | Why |
|---|---|---|
| rational + rational, rational × rational | always rational | a sum or product of fractions is a fraction |
| rational + irrational | always irrational | if the sum were rational, subtracting the rational part would make the irrational one rational |
| nonzero rational × irrational | always irrational | same argument with division |
| irrational + irrational, irrational × irrational | could be either | $\sqrt2 + (-\sqrt2) = 0$, but $\sqrt2+\sqrt3$ is irrational |

A set is **closed** under an operation if you can never leave the set by doing it. Integers are closed under addition, subtraction, and multiplication, but not division: $3 \div 2$ is not an integer. One counterexample is enough to show a set isn't closed.

### The three properties questions ask you to name

- **Commutative:** order doesn't matter. $a+b=b+a$. Fails for subtraction and division.
- **Associative:** grouping doesn't matter. $(a+b)+c=a+(b+c)$. The order stays the same and the parentheses move.
- **Distributive:** $a(b+c)=ab+ac$. It is the only one that connects two operations, and it explains factoring, combining like terms, and the standard multiplication algorithm.

```fig Swap, regroup, split: the number of dots never changes
view(0,12,0,5,500)
def dots(x,y,n,c): [disc(x+.42*i,y,.16,c) for i in range(n)]
label(0,4.4,"Commutative",b=True,a="start"); dots(3.4,4.4,3,"acc"); dots(4.8,4.4,2,"c2"); label(6.35,4.4,"=",b=True,s=18); dots(7.2,4.4,2,"c2"); dots(8.2,4.4,3,"acc"); label(11.9,4.4,"order",a="end")
label(0,3.2,"Associative",b=True,a="start"); dots(3.4,3.2,2,"acc"); dots(4.6,3.2,1,"c2"); dots(5.3,3.2,2,"c5"); rect(3.1,2.85,1.85,.7,"muted",solid=False,rx=12); label(6.35,3.2,"=",b=True,s=18); dots(7.2,3.2,2,"acc"); dots(8.4,3.2,1,"c2"); dots(9.1,3.2,2,"c5"); rect(8.1,2.85,1.75,.7,"muted",solid=False,rx=12); label(11.9,3.2,"grouping",a="end")
label(0,1.2,"Distributive",b=True,a="start")
for j in range(3): dots(3.4,1.7-.5*j,4,"acc"); dots(5.3,1.7-.5*j,2,"c2"); dots(7.2,1.7-.5*j,4,"acc"); dots(9.9,1.7-.5*j,2,"c2")
label(6.5,1.2,"=",b=True,s=18); label(9.25,1.2,"+",b=True,s=18); label(4.6,.15,"3 × (4 + 2)",b=True,s=13); label(7.85,.15,"3 × 4",b=True,s=13); label(10.1,.15,"3 × 2",b=True,s=13)
```

### How to tell which property was used
Compare the two sides and ask what moved.

| From | To | What changed | Property |
|---|---|---|---|
| $(4+9)+6$ | $(9+4)+6$ | the order of two numbers | commutative |
| $(9+4)+6$ | $9+(4+6)$ | only the parentheses | associative |
| $7\cdot103$ | $7\cdot100+7\cdot3$ | a multiplication was shared out | distributive |
| $5+0$ | $5$ | added nothing | identity |
| $5+(-5)$ | $0$ | added the opposite | inverse |

Mental math uses these without naming them. For $25\times17\times4$, you swap the order (commutative), then group $25\times4=100$ first (associative), and get 1700.

!!! trap "Order of operations"
    Multiplication and division have equal rank and go left to right, and so do addition and subtraction. $24 \div 6 \times 2$ is $4 \times 2 = 8$, not $24 \div 12 = 2$. Also, $-3^2 = -9$ because the exponent applies only to the 3, while $(-3)^2 = 9$.

Why do people get $24\div6\times2$ wrong? The word PEMDAS lists M before D, which looks like a ranking. It isn't one. Division is multiplication by a reciprocal, so $24\div6\times2$ means $24\cdot\frac16\cdot2$, and neither operation can outrank the other. The same goes for subtraction, which is adding the opposite.

---quiz
Q: Which of these numbers is irrational?
* $\sqrt{49}$
* $0.\overline{142857}$
*= $\sqrt{50}$
* $-\frac{22}{7}$
E: $\sqrt{50}=5\sqrt2$, and 50 is not a perfect square, so its decimal never repeats. $\sqrt{49}=7$. The repeating decimal is $\frac17$. The fraction $\frac{22}{7}$ is only an approximation of $\pi$, and it is rational.
Q: Write $0.\overline{36}$ as a fraction in lowest terms. Type it like 3/7.
N: 4/11
E: Let $x=0.\overline{36}$. Then $100x - x = 36$, so $x=\frac{36}{99}=\frac{4}{11}$.
V: R(36,99)==R(4,11)
Q: Let $a$ be a nonzero rational number and $b$ an irrational number. Which expressions must be irrational?
*= $a+b$
*= $ab$
* $b^2$
* $b-b$
E: Adding or multiplying by a nonzero rational can't remove the irrational part. But $b^2$ can be rational ($b=\sqrt2$ gives 2), and $b-b=0$.
Q: A student rewrites $17 \times 98$ as $17\times 100 - 17 \times 2$. Which property makes this valid?
* Commutative property of multiplication
* Associative property of multiplication
*= Distributive property
* Identity property of multiplication
E: The student used $17(100-2)=17\cdot100-17\cdot2$. One factor is spread over a difference, which is the distributive property.
Q: What is the value of $-2^4 + 18 \div 3 \times 2$?
N: -4
E: $-2^4=-16$, because the exponent applies before the negative sign. Then $18\div3\times2=6\times2=12$ from left to right. The total is $-16+12=-4$.
V: -2**4+18/3*2==-4
Q: Which set is closed under division, leaving out division by zero?
* The integers
* The whole numbers
*= The nonzero rational numbers
* The irrational numbers
E: A fraction divided by a nonzero fraction is always a fraction. $1\div2$ breaks the first two sets, and $\sqrt2\div\sqrt2=1$ breaks the irrationals.

=== fractions-decimals-percents | Fractions, decimals, and percents
tests: 5164:I, 5733:I
sum: Three ways to write the same number, how the operations work, and why percent changes don't cancel.

A fraction $\frac{a}{b}$ is a division, $a \div b$. A percent is a fraction out of 100. Moving between them is only a change of form, so pick the form that makes the problem easy: $12.5\%$ of 64 is quick once you see it as $\frac18$ of 64.

### Why the operations work

**Adding** needs a common denominator because you can only count pieces of the same size. $\frac23+\frac14 = \frac{8}{12}+\frac{3}{12}=\frac{11}{12}$.

```fig Cut both into twelfths and the pieces are the same size, so you can count them
view(0,10,0,4.4)
def bar(y,n,k,c,t,X=1.6):
    for i in range(n): rect(X+7.8*i/n,y,7.8/n,.7,c if i<k else "muted",solid=i<k,rx=0,line="bg" if i<k else None)
    label(X-.25,y+.35,t,b=True,a="end",s=16)
bar(3.5,3,2,"acc","2/3"); bar(2.5,4,1,"c2","1/4")
for i in range(12): rect(1.6+.65*i,.9,.65,.7,("acc" if i<8 else "c2") if i<11 else "muted",solid=i<11,rx=0,line="bg" if i<11 else None)
label(1.35,1.25,"sum",b=True,a="end"); label(4.2,.4,"8 twelfths",c="acc",b=True); label(7.78,.4,"3 twelfths",c="c2",b=True)
```

**Multiplying** takes a part of a part. Shading $\frac34$ of a square one way and $\frac25$ the other way leaves $3\times2$ small boxes out of $4\times5$.

```fig 3/4 × 2/5 is 6 of the 20 equal boxes
view(0,8,0,5,320)
poly([(0,0),(8,0),(8,5),(0,5)],"ink",False)
poly([(0,0),(6,0),(6,2),(0,2)],"acc")
for i in range(1,4): seg(2*i,0,2*i,5,"muted",w=1)
for i in range(1,5): seg(0,i,8,i,"muted",w=1)
```

**Dividing** asks how many of one fit in the other. $\frac34\div\frac18$ asks how many eighths are in three quarters, which is 6. "Invert and multiply" works because dividing by $\frac18$ is the same as counting 8 pieces for every whole.

Here is the division rule in slow motion, for $\frac34\div\frac25$:

1. Ask how many $\frac25$s fit in 1 whole. One whole is $\frac55$, and $\frac55$ holds $\frac52$ groups of $\frac25$. So the answer for 1 is $\frac52$.
2. You don't have 1 whole, you have $\frac34$ of one. So you get $\frac34$ as many groups: $\frac34\times\frac52=\frac{15}{8}$.

That is all "flip and multiply" means. The flipped fraction is the number of groups in one whole. You can also see it with a common denominator: $\frac{15}{20}\div\frac{8}{20}$ asks how many 8s are in 15, which is $\frac{15}{8}$.

### Fast conversions
| Fraction | Decimal | Percent |
|---|---|---|
| $\frac12$ | 0.5 | 50% |
| $\frac14,\ \frac34$ | 0.25, 0.75 | 25%, 75% |
| $\frac15$ | 0.2 | 20% |
| $\frac18$ | 0.125 | 12.5% |
| $\frac13,\ \frac23$ | $0.\overline3,\ 0.\overline6$ | $33\frac13\%,\ 66\frac23\%$ |

You can build others from these. $\frac38$ is three eighths, so it is $3\times12.5\%=37.5\%$. To go from decimal to percent, multiply by 100, because a percent counts hundredths. So $0.07=7\%$ and $1.4=140\%$.

### Percent problems

Every basic percent problem is **part = percent × whole**. Find the whole first: it's the amount after the word "of". The other two quantities follow.

!!! ex "One relationship, three questions"
    - *What is 35% of 80?* The part is missing: $0.35\times80=28$.
    - *28 is what percent of 80?* The percent is missing: $28\div80=0.35=35\%$.
    - *28 is 35% of what number?* The whole is missing: $28\div0.35=80$.

    Before calculating, decide whether the answer should be bigger or smaller than what you were given. In the third question 28 is only a third or so of the whole, so the answer must be well above 28. That check catches multiplying where you should divide.

For percent change, divide by where you started: $\dfrac{\text{new}-\text{old}}{\text{old}}$. It is faster to use a multiplier. A 20% increase multiplies by 1.20, and a 20% decrease multiplies by 0.80.

!!! ex "Same percent up and down"
    A \$50 jacket goes up 20% to \$60, then comes down 20%. The second 20% is taken from \$60, so it is \$12, and the price ends at \$48. As multipliers: $1.2 \times 0.8 = 0.96$, a 4% loss overall. The two percents don't cancel because they are percents of different amounts.

```fig 20% of 50 is 10, but 20% of 60 is 12, so you end below where you began
view(0,10,-.5,5.2)
for x,v,c in ((1,50,"acc"),(4.2,60,"c5"),(7.4,48,"c2")): rect(x,0,1.6,v*.07,c); label(x+.8,v*.035,f"${v}","on",b=True,s=18)
seg(.5,0,9.5,0); seg(.5,3.5,9.5,3.5,"muted",True,1.5); arrow(2.7,3.7,4.1,4.15,"ink"); arrow(5.9,4.1,7.3,3.5,"ink"); label(3,4.45,"+20% = +$10",b=True); label(7.5,4.3,"−20% = −$12",b=True)
```

!!! ex "Working backwards"
    A shirt costs \$34 after a 15% discount. The original is *not* \$34 plus 15%. The \$34 is 85% of the original, so the original is $34\div0.85=\$40$.

Why not just add the 15% back? Because the 15% was taken from the *original* price. Adding 15% of \$34 uses a smaller whole, and $34\times1.15=39.10$ falls short of \$40. Percents hide their wholes, so always ask "percent of what?"

**Percent and percentage points** are different. If a tax rate goes from 4% to 5%, it rose by 1 percentage *point*, but by 25 *percent*, because 1 is a quarter of 4.

!!! trap "Comparing decimals"
    Students often think 0.45 is bigger than 0.6 because 45 is bigger than 6. They are reading the decimal part as a whole number. Writing both to the same place, 0.45 and 0.60, fixes it. This misconception shows up in teaching questions.

```fig 0.6 is 60 hundredths, so it covers more of the square than 0.45
view(0,10,0,4.8)
for X,n,t in ((1,45,"0.45 = 45 of 100"),(5.7,60,"0.6 = 60 of 100")):
    for k in range(100): a,b=divmod(k,10); rect(X+.35*a,1+.35*b,.35,.35,("acc" if n==45 else "c2") if k<n else "muted",solid=k<n,rx=0,line="bg" if k<n else None)
    label(X+1.75,.5,t,b=True,s=15)
```
---quiz
Q: A store raises a price by 25% and later cuts the new price by 20%. How does the final price compare with the original?
* 5% higher
* 5% lower
*= The same
* 1% lower
E: $1.25\times0.80=1.00$. The percents differ because the second one is taken from a larger amount.
V: R(125,100)*R(80,100)==1
Q: After a 30% discount, a coat costs \$84. What was the original price, in dollars?
N: 120
E: \$84 is 70% of the original, so the original is $84\div0.70=120$.
V: 84/R(7,10)==120
Q: How many $\frac23$-cup servings are in 6 cups?
N: 9
E: $6\div\frac23=6\times\frac32=9$.
V: 6/R(2,3)==9
Q: A student says $\frac13+\frac14=\frac27$. Which question would best help the student see the error?
* What is the least common multiple of 3 and 4?
*= Is $\frac27$ larger or smaller than $\frac13$, and does that make sense after adding something to it?
* Can you check your arithmetic on $3+4$?
* What is $\frac27$ as a decimal?
E: $\frac27\approx0.286$ is less than $\frac13$, so adding made the number smaller. That contradiction shows the method itself is wrong. Asking for the LCM hands over a procedure without exposing the misconception.
Q: Which list is in order from least to greatest?
* $0.7,\ \frac58,\ 65\%,\ \frac23$
*= $\frac58,\ 65\%,\ \frac23,\ 0.7$
* $\frac58,\ \frac23,\ 65\%,\ 0.7$
* $65\%,\ \frac58,\ \frac23,\ 0.7$
E: As decimals: $\frac58=0.625$, $65\%=0.65$, $\frac23\approx0.667$, and $0.7$.
V: R(5,8)<R(65,100)<R(2,3)<R(7,10)
Q: The number of students in a club went from 40 to 50. What was the percent increase?
* 10%
* 20%
*= 25%
* 80%
E: The change is 10, and the starting amount is 40, so $\frac{10}{40}=25\%$. Dividing by 50 gives the tempting wrong answer of 20%.

=== ratios-and-proportions | Ratios, rates, and proportions
tests: 5164:I, 5733:I
sum: Two quantities are proportional when one is always the same multiple of the other.

A ratio compares two amounts by division. If a recipe uses 2 cups of rice for every 3 cups of water, then 4 goes with 6 and 10 goes with 15. The amounts change but the multiplier, $\frac32$ cups of water per cup of rice, does not. That multiplier is the **unit rate**, or constant of proportionality.

A relationship is proportional when $y=kx$. On a graph that is a straight line **through the origin**. In a table, $\frac{y}{x}$ is the same in every row.

```fig A proportional relationship, and one that is not
view(0,8,0,14,440,260)
axes(1,2,xl="hours",yl="cost ($)")
fn(lambda x:1.5*x); fn(lambda x:1.5*x+4,c="c2",d=True)
label(6.6,8.4,"y = 1.5x",c="acc"); label(4.2,12,"y = 1.5x + 4",c="c2")
```

The dashed line has the same rate but starts at \$4. Doubling the hours doesn't double the cost, so it isn't proportional.

Why does a proportional graph have to pass through the origin? Because nothing should cost nothing: 0 cups of rice need 0 cups of water. In $y=kx$, putting in $x=0$ always gives 0. If a fixed charge is added, $y=kx+b$, the relationship is still linear, but doubling $x$ no longer doubles $y$. That doubling test is the quickest check of all.

!!! ex "Is the table proportional?"
    Hours 2, 3, 5 and pay \$30, \$45, \$75. Divide each pay by its hours: 15, 15, 15. The ratio is constant, so it is proportional and the unit rate is \$15 an hour.

    Now try 2, 3, 5 with \$34, \$49, \$79. The ratios are 17, about 16.3, and 15.8, so it isn't proportional. Each extra hour still adds \$15, which means there is a fixed \$4 on top.

### Why cross-multiplying works
For $\frac{3}{8}=\frac{x}{20}$, multiply both sides by 8 and by 20. On the left the 8 cancels and leaves $3\cdot20$. On the right the 20 cancels and leaves $8x$. So $60=8x$ and $x=7.5$. Cross-multiplying is those two steps done at once. It works only when the equation is one fraction equal to one fraction.

### Part to part, or part to whole

If the ratio of red to blue is $3:5$, then red is $\frac35$ of *blue* and $\frac38$ of the *total*. Most mistakes in ratio problems come from mixing these up. Add the parts first when the problem gives you a total.

!!! ex "Splitting a total"
    A class of 32 has boys and girls in the ratio $3:5$. There are 8 parts, so each part is $32\div8=4$ students: 12 boys and 20 girls.

```fig Eight equal boxes share 32 students, so each box is 4
view(0,10,0,4.2)
cells(1,1.8,[4]*3,1,.9,"acc"); cells(4,1.8,[4]*5,1,.9,"c2")
label(2.5,3,"boys: 3 × 4 = 12","acc",b=True); label(6.5,3,"girls: 5 × 4 = 20","c2",b=True)
seg(1,1.4,9,1.4,"ink"); seg(1,1.25,1,1.55); seg(9,1.25,9,1.55); label(5,.95,"32 students ÷ 8 boxes = 4 per box",b=True); label(5,.35,"boys are 3/5 of the girls, but 3/8 of the class","muted",s=13)
```

!!! ex "When you know the difference, not the total"
    Red and blue beads are in the ratio $3:5$, and there are 14 more blue than red. Each box in the picture holds the same number. Blue has $5-3=2$ extra boxes, and those 2 boxes hold 14 beads. So each box is 7, giving 21 red and 35 blue.

    The only question that changes is *how many boxes does my number cover?* A total covers all 8 boxes. A difference covers 2.

### Two kinds of proportion

- **Direct:** both go up together. 5 notebooks cost \$8, so 15 cost \$24.
- **Inverse:** one goes up as the other goes down, and the *product* stays fixed. Four painters take 6 days, which is 24 painter-days, so three painters take 8 days.

Ask whether more of one means more of the other. If it does, set up equal ratios. If it means less, set up equal products.

```fig Fewer painters, more days. The number of painter-days stays at 24.
view(0,12,0,4.6,480)
for X,p,d,c in ((1.1,4,6,"acc"),(6.3,3,8,"c2")):
    for i in range(d):
        for j in range(p): rect(X+.6*i,1+.6*j,.6,.6,c,solid=False,rx=0)
    for j in range(p): person(X-.4,1.03+.6*j,.52,c)
    label(X+.3*d,.55,f"{d} days",b=True); label(X+.3*d,1+.6*p+.35,f"{p} painters × {d} = 24",b=True,c=c)
```

!!! trap "Averaging speeds"
    You drive 60 miles at 60 mph and return at 30 mph. The average is not 45. The trip is 120 miles and takes $1+2=3$ hours, so the average speed is 40 mph. Always divide total distance by total time.

Why isn't it 45? A plain average counts both speeds equally, but you didn't spend equal time at them. You spent 2 hours at 30 mph and only 1 hour at 60 mph, so the slower speed counts double: $\frac{30+30+60}{3}=40$. The average would be 45 only if you had driven for equal *times*.

---quiz
Q: The ratio of cats to dogs at a shelter is $4:7$. There are 55 animals in total. How many are dogs?
N: 35
E: There are 11 parts and $55\div11=5$ animals per part. Dogs are 7 parts: 35.
V: 55/11*7==35
Q: Six workers finish a job in 10 days. At the same rate, how many days would 4 workers need?
* $6\frac23$
* 12
*= 15
* 24
E: The job takes 60 worker-days, and $60\div4=15$. Fewer workers need more time, so an answer under 10 can't be right.
V: 60/4==15
Q: Which table shows a proportional relationship?
* $x$: 1, 2, 3 and $y$: 5, 8, 11
*= $x$: 2, 4, 6 and $y$: 5, 10, 15
* $x$: 1, 2, 3 and $y$: 1, 4, 9
* $x$: 2, 4, 6 and $y$: 12, 6, 4
E: Only the second has a constant $\frac{y}{x}$, which is 2.5. The first is linear but doesn't pass through the origin. The last has a constant product, so it is inverse.
Q: A cyclist rides 24 miles at 12 mph and then 24 miles at 8 mph. What is the average speed for the whole ride, in mph?
N: 9.6
E: The times are 2 hours and 3 hours. Total distance over total time is $\frac{48}{5}=9.6$ mph.
V: R(48,5)==R(96,10)
Q: On a map, 2.5 cm represents 40 km. Two towns are 7 cm apart on the map. How far apart are they in km?
N: 112
E: Each centimeter is $40\div2.5=16$ km, and $7\times16=112$.
V: 7*40/R(5,2)==112
Q: A student solves "3 pens cost \$4, so what do 5 pens cost?" by reasoning "2 more pens, so 2 more dollars: \$6." What is the student's misconception?
* The student confused the unit rate with the total cost
*= The student used an additive relationship where a multiplicative one is needed
* The student treated a direct proportion as an inverse proportion
* The student mixed up part-to-part and part-to-whole ratios
E: Adding the same amount to both quantities keeps the *difference* fixed, not the ratio. The correct cost is $5\times\frac43\approx\$6.67$. This additive thinking is the most common error in early ratio work.

=== units-and-quantities | Units, conversion, and precision
tests: 5165:IA, 5164:I, 5733:I
sum: Treat units like factors that cancel, and don't claim more precision than your measurement has.

To convert a unit, multiply by a fraction equal to 1. Since 1 mile = 5280 feet, $\frac{5280\text{ ft}}{1\text{ mi}}$ equals 1 and doesn't change the quantity. Put the unit you want to remove on the opposite side so that it cancels.

The method works because you never change the amount, only its name. Multiplying by 1 does nothing to a quantity, and $\frac{5280\text{ ft}}{1\text{ mi}}$ is a way of writing 1, since the top and bottom are the same length.

Two fractions come from every conversion fact: $\frac{5280\text{ ft}}{1\text{ mi}}$ and $\frac{1\text{ mi}}{5280\text{ ft}}$. To choose, look at where the unwanted unit sits now. If miles are on top, pick the one with miles on the bottom.

!!! ex "Miles per hour to feet per second"
    $$\frac{45\text{ mi}}{1\text{ h}}\times\frac{5280\text{ ft}}{1\text{ mi}}\times\frac{1\text{ h}}{3600\text{ s}}=66\text{ ft/s}$$
    Miles cancel, hours cancel, and feet over seconds are left. If the leftover units aren't what you wanted, one of the fractions is upside down.

### Square and cubic units

A square yard is 3 feet by 3 feet, so it is **9** square feet, not 3. A cubic yard is 27 cubic feet. Convert the length and then square or cube the conversion factor.

```fig One square yard holds nine square feet
view(-1,5,-.4,3.2,300)
poly([(0,0),(3,0),(3,3),(0,3)],"acc")
for i in (1,2): seg(i,0,i,3,"acc",w=1); seg(0,i,3,i,"acc",w=1)
label(3.5,1.5,"3 ft"); label(1.5,-.3,"3 ft")
```

!!! ex "Carpet for a room"
    A room is 12 ft by 15 ft. Carpet costs \$30 per square yard.

    1. Area in square feet: $12\times15=180$.
    2. One square yard is 9 square feet, so divide: $180\div9=20$ square yards.
    3. Cost: $20\times30=\$600$.

    Check another way by converting first: 4 yd by 5 yd is 20 square yards. Dividing 180 by 3 gives 60 square yards and a price three times too high. That mistake converts only one of the two directions.

### Metric prefixes

| kilo | hecto | deka | base | deci | centi | milli |
|---|---|---|---|---|---|---|
| 1000 | 100 | 10 | 1 | 0.1 | 0.01 | 0.001 |

```fig Going down to a smaller unit, you need ten times as many
view(0,12,-.3,5.4,500)
for i,(t,v) in enumerate((("kilo","1000"),("hecto","100"),("deka","10"),("base","1"),("deci","0.1"),("centi","0.01"),("milli","0.001"))):
    h=3.9-.5*i; rect(.2+1.66*i,0,1.6,h,"c4" if t=="base" else "acc",solid=t=="base"); label(1+1.66*i,h+.28,t,b=True); label(1+1.66*i,.3,v,"on4" if t=="base" else "ink",s=13)
curve([(3.6,4.1),(6.4,4.2),(9.6,2.2)],"c2",3,head=True); label(8.2,4.4,"number × 10 each step","c2",b=True)
```

Each step is a factor of 10. Going to a smaller unit makes the number bigger: 3.2 km is 3200 m. A milliliter of water is 1 cubic centimeter and has a mass of about 1 gram.

Prefixes can also be chained. To change 2.5 kilometers into centimeters, go down one step at a time: 2.5 km is 2500 m, and each meter is 100 cm, so it is 250,000 cm. Or count places on the staircase: from kilo to centi is 5 steps, so move the decimal point 5 places.

### Rates with two units
In a rate such as 8 grams per cubic centimeter, both units can be converted, one at a time. To get kilograms per cubic meter:
$$\frac{8\text{ g}}{1\text{ cm}^3}\times\frac{1\text{ kg}}{1000\text{ g}}\times\frac{1{,}000{,}000\text{ cm}^3}{1\text{ m}^3}=8000\text{ kg/m}^3$$
The million appears because a cubic meter is $100\times100\times100$ cubic centimeters.

### Precision

A length recorded as 12.4 cm means it was measured to the nearest tenth, so the true value is between 12.35 and 12.45. If you use it to compute an area and your calculator shows 153.76, reporting all those digits claims more than you know. Round to match the least precise measurement.

```fig Anything in the shaded band rounds to 12.4
view(12.28,12.52,-1,1.5,460,170)
rect(12.35,-.12,.1,.75,"c4",solid=False,rx=0); arrow(12.3,0,12.515,0,"ink"); arrow(12.5,0,12.285,0,"ink")
for i in range(5): v=12.3+.05*i; seg(v,-.12,v,.12); label(v,-.42,f"{v:.2f}" if i%2 else f"{v:.1f}",b=i%2==0,s=14)
label(12.4,.9,"true length is somewhere here",b=True); disc(12.4,0,.0028,"c2")
```

Why does rounding matter so much after multiplying? If a side is really anywhere from 12.35 to 12.45 cm, the area of the square is anywhere from about 152.5 to 155.0 cm². The digits after the decimal point in 153.76 are not wrong arithmetic, but they are meaningless, because even the 3 in 153 is uncertain.

!!! trap "Check the size of the answer"
    Before you calculate, decide whether the number should go up or down. Many wrong options come from multiplying where you should divide, and they are off by a factor of the conversion squared.

**Bigger unit, smaller number.** It takes fewer big steps than small steps to cross a room. So going from feet to yards the number must shrink, and going from hours to minutes it must grow. Say that sentence before you touch the numbers.

---quiz
Q: A car travels at 90 km/h. What is this in meters per second?
N: 25
E: $90\times\frac{1000}{3600}=25$ m/s.
V: R(90*1000,3600)==25
Q: A room is 12 feet by 15 feet. How many square yards of carpet cover it?
* 60
*= 20
* 180
* 27
E: The area is 180 square feet, and each square yard is 9 square feet, so $180\div9=20$. Dividing by 3 gives the wrong answer of 60.
V: R(12*15,9)==20
Q: How many cubic centimeters are in one cubic meter?
* 100
* 10,000
*= 1,000,000
* 1,000
E: A meter is 100 cm, and $100^3=1{,}000{,}000$.
Q: A rectangle's sides are measured as 4.2 cm and 3.1 cm, each to the nearest tenth. Which is the largest area the rectangle could have, to the nearest hundredth of a square centimeter?
* 13.02
* 13.23
*= 13.39
* 13.76
E: The true sides are below 4.25 and 3.15, and $4.25\times3.15=13.3875$. So a computed 13.02 is only reliable to about the nearest half unit.
V: R(425,100)*R(315,100)==R(133875,10000)
Q: Water flows at 6 gallons per minute. About how many liters is that per hour? (1 gallon ≈ 3.785 L)
* 95
* 227
*= 1363
* 81,756
E: $6\times3.785\times60\approx1362.6$.
V: abs(6*3.785*60-1362.6)<0.1
Q: Which measurement is the most reasonable estimate for the mass of an adult's bicycle?
* 1.2 kg
*= 12 kg
* 120 kg
* 1,200 g
E: A typical bicycle is 10 to 15 kg, which is 22 to 33 pounds. Note that 1,200 g and 1.2 kg are the same mass, so neither can be the single right answer.

=== number-theory | Primes, factors, and divisibility
tests: 5164:I, 5733:I
sum: Every whole number above 1 is built from primes in exactly one way, and that explains GCF, LCM, and divisibility.

A **prime** has exactly two factors, 1 and itself. That's why 1 is not prime (it has one factor) and 2 is the only even prime. A number with more than two factors is **composite**.

Break a number down until only primes are left, and you always get the same list. That is the Fundamental Theorem of Arithmetic. $360=2^3\cdot3^2\cdot5$ and nothing else.

```fig Two different trees, the same primes at the bottom: 2³ · 3² · 5
view(0,12,0,5.6,500)
def tree(E,N):
    for a,b in E: seg(N[a][0],N[a][1]-.3,N[b][0],N[b][1]+.3,"muted")
    for x,y,t,p in N: (disc(x,y,.36,"c2"),label(x,y,t,"on",b=True,s=15)) if p else label(x,y,t,b=True,s=16)
tree(((0,1),(0,2),(1,3),(1,4),(2,5),(2,6),(3,7),(3,8),(4,9),(4,10)),((3,5,360,0),(1.7,3.7,36,0),(4.5,3.7,10,0),(.9,2.4,4,0),(2.6,2.4,9,0),(4,2.4,2,1),(5.1,2.4,5,1),(.45,1,2,1),(1.35,1,2,1),(2.2,1,3,1),(3.1,1,3,1)))
tree(((0,1),(0,2),(1,3),(1,4),(2,5),(2,6),(4,7),(4,8),(6,9),(6,10)),((9,5,360,0),(7.7,3.7,20,0),(10.3,3.7,18,0),(7,2.4,5,1),(8.3,2.4,4,0),(9.7,2.4,2,1),(10.9,2.4,9,0),(7.85,1,2,1),(8.75,1,2,1),(10.45,1,3,1),(11.35,1,3,1)))
```

To find the list, divide by the smallest prime that works and keep going: $360\to180\to90\to45$ uses three 2s, $45\to15\to5$ uses two 3s, and 5 is prime. To decide whether a number is prime, you only need to test primes up to its square root. For 97, test 2, 3, 5, and 7. None divide it, and $11^2=121$ is already past 97, so 97 is prime. If 97 had a factor larger than its square root, the matching factor would be smaller than it, and you would have found it already.

This also explains why 1 isn't called prime. If it were, $6=2\cdot3=1\cdot2\cdot3=1\cdot1\cdot2\cdot3$ and no number would have just one list.

### GCF and LCM from the prime lists

Take $84=2^2\cdot3\cdot7$ and $90=2\cdot3^2\cdot5$.

- **GCF** uses what they share, with the smaller power: $2\cdot3=6$.
- **LCM** uses everything that appears, with the larger power: $2^2\cdot3^2\cdot5\cdot7=1260$.

```fig Sort the primes of 84 and 90. The overlap is the GCF, and everything together is the LCM.
view(0,10,-.3,5)
circ(3.6,2.6,2.2,"acc",True); circ(6.4,2.6,2.2,"c2",True)
label(1.7,4.65,"84",c="acc",b=True,s=18); label(8.3,4.65,"90",c="c2",b=True,s=18)
for x,y,v,c in ((2.5,3.2,2,"acc"),(2.5,2,7,"acc"),(5,3.2,2,"c5"),(5,2,3,"c5"),(7.5,3.2,3,"c2"),(7.5,2,5,"c2")): disc(x,y,.42,c); label(x,y,v,c="on",b=True,s=17)
label(2,-.1,"GCF = 2 · 3 = 6",c="c5",b=True,s=13); label(6.9,-.1,"LCM = 2 · 7 · 2 · 3 · 3 · 5 = 1260",b=True,s=13)
```

Why smaller powers for one and larger for the other? The GCF must divide *both* numbers. 84 has only one 3, so a GCF with two 3s couldn't divide it. The LCM must be a multiple of both. 90 needs two 3s, so an LCM with only one 3 would fail. Each number sets a limit, and you take the stricter one.

A quick check is that GCF × LCM equals the product of the two numbers: $6\times1260=7560=84\times90$.

To choose between them in a word problem, ask whether you are **splitting things up** into equal groups (GCF) or **waiting for cycles to line up** (LCM).

!!! ex "Two problems that look alike"
    *You have 24 pencils and 36 pens and want identical packs with nothing left over. What is the greatest number of packs?* You are splitting, so it's the GCF: 12 packs.

    *One bus comes every 24 minutes and another every 36. They leave together now. When do they next leave together?* Cycles are lining up, so it's the LCM: 72 minutes.

```fig The first time both rows land together is the LCM, 72 minutes
view(-12,84,-.4,3.4,500,170)
for y,n,c,t in ((2.3,24,"acc","bus A"),(.9,36,"c2","bus B")):
    seg(0,y,80,y,"muted"); label(-3,y,t,c,a="end",b=True,s=13)
    for k in range(0,73,n): disc(k,y,1.5,c)
    for k in range(0,72,n): curve([(k,y+.15),(k+n/2,y+.65),(k+n,y+.15)],c,2); label(k+n/2,y+.28,n,c,s=12)
seg(72,-.0,72,3.1,"c5",True,2.5); label(72,-.25,"72",c="c5",b=True,s=15); label(0,-.25,"0",s=13)
```

For large numbers there is a faster way to the GCF, the **Euclidean algorithm**. Divide, and replace the larger number with the remainder. For 84 and 90: $90-84=6$, and 6 divides 84 exactly, so the GCF is 6. It works because anything that divides both 84 and 90 must also divide their difference.

### Divisibility tests

| By | Test |
|---|---|
| 2, 5, 10 | look at the last digit |
| 4 | the last two digits form a multiple of 4 |
| 3 or 9 | the digits add to a multiple of 3 or 9 |
| 6 | passes both 2 and 3 |
| 8 | the last three digits form a multiple of 8 |

The digit-sum test works because $10, 100, 1000,\ldots$ each leave remainder 1 when divided by 9. So $472 = 4(99+1)+7(9+1)+2$, and what's left after removing multiples of 9 is $4+7+2$.

!!! ex "Find the missing digit"
    What digit makes $47\square2$ divisible by 9? The digits add to $13+\square$, and the next multiple of 9 is 18. So the digit is 5. For divisibility by 3 the sum only has to reach 15, 18, or 21, so 2, 5, and 8 all work.

The last-digit tests have a similar reason. Every number is some tens plus a last digit. Tens are always divisible by 2, 5, and 10, so only the last digit can spoil it. For 4 you need two digits, because 10 isn't a multiple of 4 but 100 is.

!!! trap "Combining tests"
    Passing the tests for 2 and 3 guarantees divisibility by 6, because 2 and 3 share no factors. Passing the tests for 2 and 4 does not guarantee 8: 12 passes both.

### Counting factors and using remainders

To count factors, add 1 to each exponent and multiply. $360=2^3\cdot3^2\cdot5^1$ has $4\cdot3\cdot2=24$ factors. For patterns that repeat, use the remainder. Powers of 7 end in 7, 9, 3, 1, repeating every 4, so $7^{50}$ ends in the same digit as $7^2$, since $50\div4$ leaves remainder 2. That digit is 9.

Why add 1 to each exponent? Build a factor of 360 by choosing how many 2s to use (0, 1, 2, or 3), how many 3s (0, 1, or 2), and how many 5s (0 or 1). That is $4\cdot3\cdot2$ sets of choices, and each set makes a different factor. The "+1" is the choice of using none.

It follows that only **perfect squares** have an odd number of factors. Factors come in pairs such as $4\times9$, and the only way to have one left over is a factor paired with itself, as in $6\times6=36$.

---quiz
Q: What is the least common multiple of 18 and 24?
N: 72
E: $18=2\cdot3^2$ and $24=2^3\cdot3$. Take the larger powers: $2^3\cdot3^2=72$.
V: lcm(18,24)==72
Q: A teacher has 48 markers and 60 stickers to split into identical kits with none left over. What is the greatest number of kits?
N: 12
E: This is splitting into equal groups, so find the GCF: $\gcd(48,60)=12$. Each kit gets 4 markers and 5 stickers.
V: gcd(48,60)==12
Q: What is the units digit of $3^{47}$?
N: 7
E: Powers of 3 end in 3, 9, 7, 1, and repeat every 4. $47$ leaves remainder 3 when divided by 4, so the digit matches $3^3=27$.
V: 3**47%10==7
Q: Which statement is a counterexample to the claim "If a number is divisible by both 4 and 6, it is divisible by 24"?
* 48 is divisible by 4, 6, and 24
*= 12 is divisible by 4 and 6 but not by 24
* 18 is divisible by 6 but not by 4
* 24 is divisible by 4 and by 6
E: A counterexample must satisfy the "if" part and break the "then" part. Only 12 does that. The claim fails because 4 and 6 share a factor of 2.
Q: How many positive factors does 200 have?
N: 12
E: $200=2^3\cdot5^2$, so there are $(3+1)(2+1)=12$ factors.
V: divisor_count(200)==12
Q: When $n$ is divided by 7 the remainder is 5. What is the remainder when $3n$ is divided by 7?
* 0
*= 1
* 5
* 15
E: Only the remainder matters: $3\times5=15$, and 15 leaves remainder 1 when divided by 7. Test it with $n=12$: $36=35+1$.
V: (3*12)%7==1

=== exponents-and-radicals | Exponents, roots, and scientific notation
tests: 5165:IA, 5164:I
sum: Every exponent rule comes from counting factors, and fractional exponents are roots written another way.

$a^3\cdot a^2$ is three $a$'s times two more, so it is $a^5$. All the other rules come from the same kind of counting.

```fig Count the factors: adding, cancelling and grouping
view(0,12,0,4.6,500)
def A(x,y,n,c,cut=0):
    for i in range(n): rect(x+.62*i,y,.55,.55,c,solid=False); label(x+.62*i+.275,y+.275,"a",b=True,s=15); (seg(x+.62*i,y,x+.62*i+.55,y+.55,"bad",w=3) if i<cut else None)
A(.3,3.6,3,"acc"); A(2.5,3.6,2,"c2"); label(2.33,3.87,"·",b=True,s=18); label(4.4,3.87,"a³ · a² = a⁵",a="start",b=True,s=16); label(8,3.87,"3 + 2 factors",a="start")
A(.3,2.4,5,"acc",2); seg(.25,2.25,3.4,2.25); A(.3,1.55,2,"c2",2); label(4.4,2.25,"a⁵ ÷ a² = a³",a="start",b=True,s=16); label(8,2.25,"5 − 2 left over",a="start")
for k in range(2): A(.3+2.15*k,.3,3,"c5")
label(4.9,.57,"(a³)² = a⁶",a="start",b=True,s=16); label(8,.57,"2 groups of 3",a="start")
```

| Rule | Because |
|---|---|
| $a^m a^n=a^{m+n}$ | you are combining the factors |
| $\dfrac{a^m}{a^n}=a^{m-n}$ | $n$ of them cancel |
| $(a^m)^n=a^{mn}$ | $n$ groups of $m$ factors |
| $a^0=1$ | $\frac{a^3}{a^3}$ is 1, and also $a^{3-3}$ |
| $a^{-n}=\dfrac{1}{a^n}$ | $\frac{a^2}{a^5}$ leaves three $a$'s on the bottom |
| $a^{1/n}=\sqrt[n]{a}$ | $(a^{1/2})^2$ must equal $a^1$ |

```fig Each step to the right divides by 2, so 2⁰ has to be 1 and negative powers have to be fractions
view(0,12,0,3.4,480)
for i,(p,v) in enumerate((("2³","8"),("2²","4"),("2¹","2"),("2⁰","1"),("2⁻¹","½"),("2⁻²","¼"))):
    c="acc" if i<3 else "c4" if i==3 else "c2"; rect(.1+2*i,.3,1.6,1.9,c,rx=8); label(.9+2*i,1.65,p,c="on4" if i==3 else "on",b=True,s=18); label(.9+2*i,.8,v,c="on4" if i==3 else "on",b=True,s=20)
    if i<5: curve([(1+2*i,2.3),(1.9+2*i,2.75),(2.8+2*i,2.35)],"ink",2,head=True); label(1.9+2*i,3.1,"÷ 2",b=True,s=13)
```

Two of these rules surprise people, so look at where they come from.

- **Why is $a^0=1$ and not 0?** Go down the powers of 2: 8, 4, 2. Each step divides by 2, so the next step after 2 is 1. Zero factors of 2 doesn't mean "nothing", it means nothing has multiplied the 1 you start from.
- **Why is $a^{1/2}$ a square root?** The rules should keep working for fractions. Then $a^{1/2}\cdot a^{1/2}=a^{1}$. The number that gives $a$ when multiplied by itself is $\sqrt a$, so there's no other choice.

So $a^{m/n}$ means take the $n$th root and raise it to the $m$th power. Do the root first to keep the numbers small: $27^{2/3}=(\sqrt[3]{27})^2=3^2=9$.

A negative exponent makes a **reciprocal**, not a negative number: $4^{-2}=\frac1{16}$, and $16^{-3/4}=\frac{1}{(\sqrt[4]{16})^3}=\frac18$.

!!! ex "Several rules at once"
    Simplify $\dfrac{(2x^3)^2\,x^{-1}}{8x^2}$.

    1. Square everything in the parentheses, including the 2: $4x^6$.
    2. Add exponents on top: $4x^6\cdot x^{-1}=4x^5$.
    3. Divide the numbers and subtract the exponents: $\dfrac{4x^5}{8x^2}=\dfrac{x^3}{2}$.

    The usual slip is in step 1, writing $2x^6$. The exponent outside applies to every factor inside, because $(2x^3)^2$ means $2x^3\cdot2x^3$.

### Simplifying radicals

Pull out perfect squares: $\sqrt{72}=\sqrt{36\cdot2}=6\sqrt2$. You can add radicals only when the part inside matches: $\sqrt{12}+\sqrt{27}=2\sqrt3+3\sqrt3=5\sqrt3$.

To clear a root from a denominator like $\frac{6}{3-\sqrt5}$, multiply top and bottom by the conjugate $3+\sqrt5$. The product $(3-\sqrt5)(3+\sqrt5)=9-5=4$ has no root left.

Here is that last one in full:
$$\frac{6}{3-\sqrt5}\cdot\frac{3+\sqrt5}{3+\sqrt5}=\frac{6(3+\sqrt5)}{4}=\frac{9+3\sqrt5}{2}$$
The conjugate works because $(a-b)(a+b)=a^2-b^2$ has no middle term. The two products containing a single $\sqrt5$ are opposites, so they cancel, and the one that is left has $\sqrt5$ squared.

To find the largest perfect square quickly, factor into primes and pull out pairs: $\sqrt{72}=\sqrt{2\cdot2\cdot2\cdot3\cdot3}=2\cdot3\sqrt2$. Each pair leaves the root as one number.

!!! trap "Roots don't split over addition"
    $\sqrt{9+16}=\sqrt{25}=5$, but $\sqrt9+\sqrt{16}=7$. In the same way $(a+b)^2\ne a^2+b^2$. Roots and powers split over multiplication, never over addition.

    Also, $\sqrt{x^2}=|x|$, not $x$. If $x=-3$, then $\sqrt{(-3)^2}=3$.

```fig √9 + √16 walks the two legs: 7. √(9 + 16) is the straight shortcut: 5.
view(-.6,7.5,-.7,3.7,420)
poly([(0,0),(4,0),(4,3)],"acc"); seg(0,0,4,0,"c2",w=5); seg(4,0,4,3,"c2",w=5); seg(0,0,4,3,"acc",w=5)
label(2,-.4,"√16 = 4","c2",b=True,s=16); label(4.25,1.5,"√9 = 3","c2",b=True,a="start",s=16); label(1.9,2.1,"√25 = 5","acc",b=True,a="end",s=16)
```

### Scientific notation

Write a number from 1 up to (but not including) 10, times a power of 10. Multiply the front numbers and add the exponents, then fix the front if it leaves that range: $(4\times10^5)(6\times10^{-2})=24\times10^3=2.4\times10^4$.

To add, the powers must match first, for the same reason fractions need a common denominator.

!!! ex "Adding with different powers"
    $3\times10^5+4\times10^4$. You can't add the 3 and the 4, because one counts hundred-thousands and the other counts ten-thousands. Rewrite the smaller one: $4\times10^4=0.4\times10^5$. Now both count the same thing, and the sum is $3.4\times10^5$. Check: $300{,}000+40{,}000=340{,}000$ ✓.

To compare two numbers in scientific notation, look at the power of 10 first. $2\times10^7$ is bigger than $9\times10^6$, because one more power of 10 outweighs any front number below 10.

---quiz
Q: What is the value of $64^{-2/3}$?
N: 1/16
E: $\sqrt[3]{64}=4$, then $4^2=16$, and the negative exponent gives the reciprocal, $\frac1{16}$.
V: Integer(64)**R(-2,3)==R(1,16)
Q: Which expression equals $\sqrt{50}-\sqrt{8}$?
* $\sqrt{42}$
*= $3\sqrt2$
* $7\sqrt2$
* $\sqrt{58}$
E: $5\sqrt2-2\sqrt2=3\sqrt2$. Subtracting inside the root is the common error.
V: simplify(sqrt(50)-sqrt(8)-3*sqrt(2))==0
Q: Simplify $\dfrac{(2x^3)^4}{8x^5}$ for $x\ne0$.
* $x^7$
*= $2x^7$
* $2x^2$
* $\frac14x^{7}$
E: $(2x^3)^4=16x^{12}$, because the 2 is raised to the fourth power too. Then $\frac{16x^{12}}{8x^5}=2x^7$.
V: simplify((2*x**3)**4/(8*x**5)-2*x**7)==0
Q: The mass of the Sun is about $2\times10^{30}$ kg and the mass of Earth is about $6\times10^{24}$ kg. About how many times as massive is the Sun?
* $3\times10^{6}$
*= $3.3\times10^{5}$
* $3.3\times10^{6}$
* $1.2\times10^{55}$
E: $\frac{2}{6}\approx0.33$ and $10^{30-24}=10^6$. So $0.33\times10^6=3.3\times10^5$.
Q: For which values of $x$ is $\sqrt{x^2}=-x$?
* No real values
* All real values
*= All $x\le0$
* Only $x=0$
E: $\sqrt{x^2}=|x|$, and $|x|=-x$ exactly when $x$ is zero or negative. For example, $x=-5$ gives $\sqrt{25}=5=-(-5)$.
Q: Which expression is equivalent to $\dfrac{4}{\sqrt7-\sqrt3}$?
*= $\sqrt7+\sqrt3$
* $\sqrt7-\sqrt3$
* $\dfrac{\sqrt7+\sqrt3}{4}$
* $2$
E: Multiply by the conjugate: $\frac{4(\sqrt7+\sqrt3)}{7-3}=\sqrt7+\sqrt3$. Note that $\sqrt7-\sqrt3$ is not $\sqrt4$.
V: simplify(4/(sqrt(7)-sqrt(3))-sqrt(7)-sqrt(3))==0

=== complex-numbers | Complex numbers
tests: 5165:IA
sum: Add one new number whose square is −1, keep the usual algebra rules, and every quadratic has a solution.

No real number squares to $-1$. So define $i$ with $i^2=-1$. A **complex number** has the form $a+bi$, where $a$ is the real part and $b$ is the imaginary part. Every real number is also complex, with $b=0$.

It may feel like cheating to invent a number. But every new kind of number began this way. Negative numbers were invented so that $3-5$ had an answer, and fractions so that $3\div5$ had one. Each time, the old rules were kept and one new fact was added. Here the new fact is $i^2=-1$, and everything else about complex numbers follows from ordinary algebra.

Treat $i$ like a variable, and replace $i^2$ with $-1$ whenever it appears.

- **Add:** $(3+2i)+(1-5i)=4-3i$
- **Multiply:** $(3+2i)(1-5i)=3-15i+2i-10i^2=3-13i+10=13-13i$
- **Divide:** multiply top and bottom by the **conjugate** (flip the sign of the $i$ part). It works because $(a+bi)(a-bi)=a^2+b^2$ is always real.

$$\frac{2+i}{3-i}=\frac{(2+i)(3+i)}{(3-i)(3+i)}=\frac{6+2i+3i+i^2}{10}=\frac{5+5i}{10}=\frac12+\frac12i$$

!!! ex "Multiplying, one step at a time"
    $(3+2i)(1-5i)$

    1. Multiply each part by each part, as with any two binomials: $3\cdot1$, $3\cdot(-5i)$, $2i\cdot1$, $2i\cdot(-5i)$.
    2. That gives $3-15i+2i-10i^2$.
    3. Replace $i^2$: $-10i^2=-10(-1)=+10$. Most mistakes happen here, because two negatives meet.
    4. Collect the real parts and the $i$ parts: $13-13i$.

Why does dividing need the conjugate? An answer should look like $a+bi$, but $\frac{2+i}{3-i}$ has $i$ on the bottom. Multiplying the bottom by $3+i$ gives $9-i^2=10$, a plain number, and then you can divide each part by 10. Multiplying by $3-i$ again wouldn't help, because $(3-i)^2=8-6i$ still contains $i$.

### Powers of $i$

They cycle every four: $i,\ -1,\ -i,\ 1$. Divide the exponent by 4 and use the remainder. $i^{39}$: 39 leaves remainder 3, so $i^{39}=i^3=-i$.

```fig Every multiplication by i is a quarter turn, so four of them bring you back
view(-3.6,3.6,-2.5,2.5,400)
circ(0,0,1.6,"muted"); seg(-2.2,0,2.2,0,"grid"); seg(0,-2.2,0,2.2,"grid")
for k,(x,y,t,u) in enumerate(((1.6,0,"1","i⁴"),(0,1.6,"i","i¹"),(-1.6,0,"−1","i²"),(0,-1.6,"−i","i³"))):
    arc(0,0,1.15,90*k+14,90*k+70,("acc","c2","c5","c3")[k],3); a=radians(90*k+76); b=radians(90*k+62); arrow(1.15*cos(b),1.15*sin(b),1.15*cos(a),1.15*sin(a),("acc","c2","c5","c3")[k],3)
    disc(x,y,.3,"ink"); label(x,y,t,"on",b=True,s=15); label(x*1.45+(.25 if x==0 else 0),y*1.38,u,b=True,s=16)
chip(0,0,"× i","ink",14)
```

The cycle comes from multiplying by $i$ again and again: $i\cdot i=-1$, then $-1\cdot i=-i$, then $-i\cdot i=-i^2=1$, and you're back at the start. Every four steps multiply by 1, which changes nothing, so you can throw away all the complete fours and keep the remainder. If the remainder is 0, as in $i^{40}$, the answer is 1.

### On the plane

Plot $a+bi$ at the point $(a,b)$. The **modulus** $|a+bi|=\sqrt{a^2+b^2}$ is the distance from the origin. The conjugate is the reflection across the real axis. Multiplying by $i$ turns a number 90° counterclockwise.

```fig 3 + 2i, its conjugate, and its modulus
view(-2,5,-3.2,3.6,340)
axes(1,xl="real",yl="imaginary")
arrow(0,0,3,2); pt(3,2,"3 + 2i",dx=26); pt(3,-2,"3 − 2i",c="c2",dx=26,dy=34)
label(1.1,1.4,"√13",c="acc")
```

```fig Multiply 3 + 2i by i and you get −2 + 3i: same length, turned 90°
view(-3.6,4.6,-1,4,420)
axes(1,nums=False,xl="real",yl="imaginary"); arrow(0,0,3,2,"acc",3); arrow(0,0,-2,3,"c2",3); arc(0,0,1.1,33.7,123.7,"ink",2); sq((0,0),(3,2),(-2,3),"ink",16)
label(3.1,2.35,"3 + 2i","acc",b=True,s=16); label(-2,3.4,"−2 + 3i","c2",b=True,s=16); label(.75,1.55,"90°",b=True)
```

### Where they appear

When a quadratic's discriminant $b^2-4ac$ is negative, the parabola misses the $x$-axis and the two solutions are complex. If the coefficients are real, they are always conjugates of each other. So if $2+3i$ is a solution, $2-3i$ must be too.

!!! ex "A quadratic with complex solutions"
    Solve $x^2-4x+13=0$.

    1. Discriminant: $(-4)^2-4(1)(13)=16-52=-36$. It is negative, so there are no real solutions.
    2. Formula: $x=\dfrac{4\pm\sqrt{-36}}{2}=\dfrac{4\pm6i}{2}=2\pm3i$.
    3. Check with the sum and product: the solutions add to 4 and multiply to $4+9=13$ ✓.

    You can see why they come in pairs. The formula gives the same real part each time, with $\pm$ in front of the $i$ part.

!!! trap "Split negative roots first"
    $\sqrt{-4}\cdot\sqrt{-9}$ is $2i\cdot3i=6i^2=-6$. If you multiply inside the roots first you get $\sqrt{36}=6$, which is wrong. The rule $\sqrt a\sqrt b=\sqrt{ab}$ fails when both are negative.
---quiz
Q: What is $(4-3i)(2+i)$?
* $8-3i$
*= $11-2i$
* $5-2i$
* $11+10i$
E: $8+4i-6i-3i^2=8-2i+3=11-2i$. Using $-3i^2=-3$ instead of $+3$ gives $5-2i$.
V: expand((4-3*I)*(2+I))==11-2*I
Q: What is $i^{102}$?
* $1$
*= $-1$
* $i$
* $-i$
E: 102 leaves remainder 2 when divided by 4, so $i^{102}=i^2=-1$.
V: I**102==-1
Q: What is the modulus of $5-12i$?
N: 13
E: $\sqrt{25+144}=\sqrt{169}=13$.
V: Abs(5-12*I)==13
Q: A quadratic with real coefficients has $3-4i$ as a root. Which could be the quadratic?
* $x^2-6x-25=0$
*= $x^2-6x+25=0$
* $x^2+6x+25=0$
* $x^2-6x+7=0$
E: The other root is $3+4i$. The sum is 6 and the product is $9+16=25$, so the equation is $x^2-6x+25=0$.
V: expand((x-3+4*I)*(x-3-4*I)-(x**2-6*x+25))==0
Q: Which expression equals $\dfrac{10}{1+3i}$?
* $10-30i$
*= $1-3i$
* $1+3i$
* $-\frac{5}{4}+\frac{15}{4}i$
E: Multiply by the conjugate: $\frac{10(1-3i)}{1+9}=1-3i$. Using $1-9=-8$ in the denominator gives the last option.
V: simplify(10/(1+3*I)-(1-3*I))==0
Q: What is the geometric effect of multiplying a nonzero complex number by $-i$?
* A reflection across the real axis
* A rotation of 90° counterclockwise about the origin
*= A rotation of 90° clockwise about the origin
* A rotation of 180° about the origin
E: Multiplying by $i$ turns 90° counterclockwise. Multiplying by $-i$ is the opposite turn. Check with 1: $1\cdot(-i)=-i$, which is straight down from the origin.
