=== studies-and-sampling | Samples, studies, and what you can conclude
tests: 5165:IV, 5164:V, 5733:II
sum: Random selection lets you talk about the whole population. Random assignment lets you talk about cause.

A **population** is everyone you want to know about. A **sample** is the part you measured. A number describing the population is a **parameter**, and one describing the sample is a **statistic**.

| | Random assignment to groups | No random assignment |
|---|---|---|
| **Random selection** | cause, for the whole population | link only, for the whole population |
| **No random selection** | cause, for people like these | link only, for people like these |

In an **experiment** the researcher decides who gets the treatment. In an **observational study** the researcher only records what happens. In an observational study you can't rule out a **confounding variable**. People who carry lighters get more lung cancer, but the lighters don't cause it.

```fig The lighter and the cancer move together because smoking is behind both
view(0,10,0,4.2)
box(3.6,2.9,2.8,1.1,"smoking","c2",sub="confounding variable"); box(.4,.5,2.8,1.1,"carries a lighter"); box(6.8,.5,2.8,1.1,"lung cancer"); arrow(4.1,2.85,2.3,1.7,"c2",3); arrow(5.9,2.85,7.7,1.7,"c2",3); seg(3.3,1.05,6.7,1.05,"muted",True,2); no(5,1.05); label(5,.4,"no cause here","bad",b=True)
```

### Sampling methods

- **Simple random:** every group of that size is equally likely, like names from a hat.
- **Stratified:** split into groups that differ (such as grades) and sample from *every* group.
- **Cluster:** split into groups that are each a mix (such as homerooms), pick some groups, and survey everyone in them.
- **Systematic:** every 10th person on a list, from a random start.

```fig Stratified takes some from every group. Cluster takes everyone from some groups.
view(0,10,0,4.8)
for X,t,hit in ((.1,"Stratified",lambda g,k:k in ((1,6,8),(0,4,7),(2,3,8))[g]),(5.3,"Cluster",lambda g,k:g==1)):
    label(X+2.3,4.5,t,b=True,s=15)
    for g in range(3):
        rect(X+1.55*g,1,1.45,3,"soft",rx=6,line="muted")
        for k in range(9):
            col=("acc","c3","c2")[g] if X<1 else ("acc","c3","c2")[(k+k//3+g)%3]
            x,y=X+1.55*g+.35+.38*(k%3),1.55+.95*(k//3)
            disc(x,y,.12,col)
            if hit(g,k): circ(x,y,.175,"ink")
label(5,.5,"Colors are kinds of people. A ring means chosen.",c="muted",s=13)
```

### Bias

A method is biased if it tends to miss in one direction. A bigger sample doesn't repair it.

- **Voluntary response:** only people with strong feelings reply.
- **Convenience:** you ask whoever is nearby.
- **Nonresponse:** the people who don't answer are different from those who do.
- **Question wording:** "Do you support wasting money on…?"

```fig A bigger sample tightens the random scatter, but bias keeps missing on the same side
view(0,12,0,4.4,500)
D=((.3,.5),(-.6,.2),(.1,-.6),(.65,-.2),(-.3,-.35),(-.1,.75),(.45,-.65),(-.7,-.35))
for i,(t,u,ox,k) in enumerate((("unbiased, small n","centered, spread out",0,1.25),("unbiased, large n","centered, tight",0,.4),("biased, small n","off to one side",.75,.6),("biased, large n","still off",.75,.25))):
    X=1.5+3*i; [circ(X,2.9,r,"muted") for r in (1.3,.85,.4)]; [disc(X+ox+a*k,2.9+ox*.5+b*k,.09,"c2" if ox else "acc") for a,b in D]; label(X,1.1,t,b=True,s=13); label(X,.6,u,"muted",s=12)
```

### Margin of error

A random sample gives an estimate that is off by chance. For a proportion, the 95% margin of error is about $\frac{1}{\sqrt n}$. With $n=400$ that is 5 points, so 52% means roughly 47% to 57%. That doesn't show a majority. To cut the margin in half you need **four times** as many people.

A **simulation** asks whether a result could be luck. If a coin lands heads 14 times out of 20, simulate 20 fair flips many times and see how often you get 14 or more. That happens about 6% of the time, so it isn't strong evidence that the coin is unfair.

!!! trap "Sample size and population size"
    1,000 random people give about the same accuracy for a town of 50,000 as for the whole country. The size of the sample matters, not the fraction of the population.

```fig 52% with a 5-point margin could still be below half
view(44,60,-1.2,2,480,150)
rect(47,-.3,10,.6,"acc",solid=False,rx=3); nl(0,45,59,1,nums=False); disc(52,0,.2,"acc"); seg(50,-.75,50,1.1,"bad",True,2.5); label(49.8,1.35,"half","bad",b=True); [label(v,-.75,f"{v}%",b=True) for v in (47,52,57)]; label(54.6,.8,"about 47% to 57%",b=True)
```
---quiz
Q: A school wants to know students' opinion of the lunch menu. Which method is least likely to be biased?
* Asking the first 40 students in the lunch line
* Putting a survey link on the school website
*= Choosing 40 names at random from the full enrollment list
* Asking every member of the student council
E: Only random selection gives every student a chance. The students in the lunch line already buy lunch.
Q: Researchers record the coffee drinking and heart health of 10,000 adults for ten years. Coffee drinkers had fewer heart attacks. What can be concluded?
* Coffee prevents heart attacks
*= Coffee drinking and fewer heart attacks are associated, but the cause isn't established
* Nothing, because the sample is too small
* Heart health causes people to drink coffee
E: Nobody was assigned to drink coffee, so it is observational. Coffee drinkers may differ in other ways, such as age or income.
Q: A poll of 900 randomly chosen voters finds 54% in favor. The margin of error is about 3 points. Which is the best conclusion?
* Exactly 54% of all voters are in favor
*= It is plausible that between 51% and 57% of all voters are in favor
* 54% of the 900 are in favor, and nothing can be said about others
* There is a 54% chance the measure passes
E: Random selection lets you generalize, with the margin of error. All of the plausible range is above 50%.
Q: A district has 60% elementary students and 40% high school students. To be sure both are represented, a researcher takes a random sample from each level. What kind of sample is this?
* Cluster
* Systematic
*= Stratified
* Convenience
E: She samples from every group. In a cluster sample she would pick some whole groups and leave out the others.
Q: A poll has a margin of error of about 4 points. To get about 2 points, how should the sample size change?
* Double it
*= Multiply it by 4
* Halve it
* Multiply it by 16
E: The margin goes with $\frac{1}{\sqrt n}$, so halving it needs four times the sample.
Q: In an experiment, why are volunteers assigned to the treatment and control groups at random?
* So the results apply to the whole population
*= So the groups are alike on average in everything except the treatment
* So that the sample is large enough
* So that nobody knows which group they are in
E: Random *assignment* balances other variables and supports a claim about cause. Random *selection* is what lets you generalize. Not knowing your group is called blinding.

=== one-variable-data | Describing one set of data
tests: 5165:IV, 5164:V, 5733:II
sum: Report a center, a spread, and a shape. When there are outliers or skew, use the median and IQR.

**Mean:** the balance point, the total shared equally. **Median:** the middle value once the data are in order, or the average of the two middle values. **Mode:** the most common value.

An outlier drags the mean but barely moves the median. Salaries of 40, 42, 45, 48, and 400 thousand have a mean of 115 and a median of 45. The median describes the typical worker better.

```fig In a right-skewed distribution the long tail pulls the mean to the right of the median
view(0,10,0,5,420)
fn(lambda x:4.6*(x/1.5)**1.5*exp(1.5-x),.01,10); seg(0,0,10,0,"axis",w=1.5)
seg(2.18,0,2.18,4.08,"c2",True,1.5); seg(2.5,0,2.5,3.64,"c3",True,1.5); label(2.05,.5,"median",c="c2",s=12,a="end"); label(2.65,.5,"mean",c="c3",a="start",s=12)
```

```fig One 400 drags the balance point to 115. The middle person is still at 45.
view(0,440,-1.5,2.6,490,190)
seg(20,0,420,0,"ink",w=3); [disc(v,.28+.02*i,5,"acc") for i,v in enumerate((40,48,400))]; disc(44,.75,5,"acc"); disc(52,.75,5,"c2")
solid([(115,0),(103,-.55),(127,-.55)],"c5"); label(115,-.95,"mean 115","c5",b=True); arrow(52,1.75,52,1.1,"c2",2.5); label(52,2.1,"median 45","c2",b=True); label(400,.95,"400",b=True); label(270,.45,"salaries in thousands","muted",s=13)
```

### Spread

- **Range:** maximum − minimum. One outlier ruins it.
- **IQR:** $Q_3-Q_1$, the width of the middle half.
- **Standard deviation:** roughly the typical distance from the mean. You won't compute a long one by hand, but you must compare them by eye. Values packed near the mean have a smaller standard deviation.

A value is usually called an **outlier** if it is more than $1.5\times\text{IQR}$ below $Q_1$ or above $Q_3$.

### Changing every value

| You | Mean and median | Range, IQR, SD |
|---|---|---|
| add 5 to every value | go up by 5 | don't change |
| multiply every value by 2 | double | double |

Sliding the data doesn't spread it out. Stretching it does.

```fig Adding 5 slides the dots. Doubling also spreads them.
view(0,30,0,6,480,270)
for y,t,V,c in ((4.9,"data",(2,4,5,7),"ink"),(2.9,"+ 5",(7,9,10,12),"acc"),(.9,"× 2",(4,8,10,14),"c2")):
    label(3.5,y,t,a="end",b=True,s=16); seg(5,y-.35,29,y-.35,"muted"); [(disc(5+1.5*v,y,.55,c),label(5+1.5*v,y-.7,v,s=12)) for v in V]; seg(5+1.5*V[0],y+.55,5+1.5*V[-1],y+.55,c,w=3); label(5+.75*(V[0]+V[-1]),y+.9,f"range {V[-1]-V[0]}",c,b=True,s=12)
```

### Displays

- **Dot plot, stem-and-leaf:** show every value. Good for small sets.
- **Histogram:** shows shape with bars for ranges of numbers. The bars touch. You can't recover the exact values.
- **Box plot:** shows the five-number summary (min, $Q_1$, median, $Q_3$, max). Good for comparing groups. It hides the number of values and any gaps.
- **Bar graph:** for categories. The bars don't touch.

!!! ex "Missing score"
    After four tests your mean is 82. What do you need on the fifth to average 85? The total must be $5\times85=425$, and you have $4\times82=328$, so you need 97.

!!! trap "Reading a box plot"
    Each section holds about 25% of the data, no matter how wide it is. A long section means that those values are spread out, not that there are more of them.

```fig Every section holds a quarter of the values. The last one is only more spread out.
view(0,21,-1,4.6,490,230)
Q=(1,5,7,10,19); rect(5,1.2,5,1.4,"acc",solid=False,rx=2); seg(7,1.2,7,2.6,"acc",w=4); seg(1,1.9,5,1.9,"acc",w=3); seg(10,1.9,19,1.9,"acc",w=3); [seg(v,1.5,v,2.3,"acc",w=3) for v in (1,19)]
for a,b,V in ((1,5,(1,2.3,3.6,4.6)),(5,7,(5.3,5.8,6.3,6.8)),(7,10,(7.3,8.1,8.9,9.7)),(10,19,(10.6,13,16,19))): [disc(v,3.4,.2,"c2") for v in V]; label((a+b)/2,4.1,"25%",b=True)
for v,t in zip(Q,("min","Q₁","median","Q₃","max")): label(v,.6,t,s=13)
```
---quiz
Q: A set of data has mean 50 and standard deviation 6. Every value is multiplied by 2 and then 10 is added. What are the new mean and standard deviation?
* 110 and 22
*= 110 and 12
* 100 and 12
* 110 and 6
E: The mean goes through both steps: $2(50)+10=110$. The standard deviation is stretched by 2, and adding 10 doesn't affect it.
Q: The mean of six numbers is 14. When a seventh number is included the mean is 15. What is the seventh number?
N: 21
E: The totals are $6\times14=84$ and $7\times15=105$, so the number is 21.
V: 7*15-6*14==21
Q: House prices in a town are strongly skewed right by a few mansions. Which pair best describes a typical price and its spread?
* Mean and standard deviation
* Mean and range
*= Median and interquartile range
* Mode and range
E: The median and IQR aren't pulled by extreme values.
Q: For the data 3, 5, 6, 8, 9, 11, 30, with $Q_1=5$ and $Q_3=11$, which is true?
* There are no outliers, because 30 is less than $3\times11$
*= 30 is an outlier, because it is greater than $11+1.5(6)=20$
* 3 is an outlier, because it is less than $Q_1$
* 30 is an outlier, because it is the maximum
E: The IQR is 6, so the upper limit is 20 and the lower limit is $-4$.
Q: Which set has the greatest standard deviation?
* 5, 5, 5, 5
* 4, 5, 5, 6
* 101, 102, 103, 104
*= 1, 1, 9, 9
E: All of its values are 4 from the mean. The third set has large numbers, but they are close together. Size isn't spread.
Q: A student looks at a box plot with a long right whisker and says, "Most of the data is on the right side." What does the student misunderstand?
* How to find the median
*= That each section holds about the same number of values, whatever its length
* That a box plot shows the mean
* That whiskers show outliers only
E: The right whisker holds about a quarter of the values. Its length shows they are spread out.

=== two-variable-data | Scatterplots, regression, and two-way tables
tests: 5165:IV, 5164:V, 5733:II
sum: A line of best fit predicts y from x, r measures how tightly the points follow a line, and neither shows cause.

Describe a scatterplot by **direction** (positive or negative), **form** (linear or curved), **strength**, and any unusual points.

```fig A positive linear association, its line of best fit, and one residual
view(0,11,0,11,340)
axes(2,2,xl="hours studied",yl="score")
D=[(1,2.6),(2,2.4),(3,4.6),(4,4.1),(5,6.4),(6,5.6),(7,8.4),(8,7.4),(9,9.2)]
fn(lambda x:1.45+.85*x,0,10.8,c="c2")
for a,b in D: pt(a,b)
seg(7,7.4,7,8.4,"c3",w=3); label(6.7,8.3,"residual",c="c3",a="end",s=13)
```

### The line

In $\hat y=52+4.3x$, with $x$ hours of study and $\hat y$ the predicted score:

- **Slope:** each extra hour goes with a predicted 4.3 more points.
- **Intercept:** someone who studies 0 hours is predicted to score 52. Sometimes this has no real meaning, such as the weight of a person 0 cm tall.
- **Residual:** actual − predicted. Positive means the point is above the line.

The least-squares line makes the sum of the *squared* residuals as small as possible. If a plot of the residuals shows a curve, a straight line is the wrong model.

### Correlation, $r$

- Between $-1$ and $1$. The sign is the direction, and the size is the strength of the *linear* pattern.
- It has no units and doesn't change if you swap $x$ and $y$ or change units.
- $r^2$ is the fraction of the variation in $y$ that the line explains. If $r=-0.9$, then $r^2=0.81$.
- $r$ near 0 doesn't mean no relationship. A perfect U shape can have $r=0$.

```fig The sign of r is the direction. The size is how close to a line. A perfect U can score 0.
view(0,12,0,4.2,500)
N=(.25,-.3,.1,-.15,.35,-.25,.05,.3,-.35,.15)
for i,(t,g,k,c) in enumerate((("r ≈ 0.95",lambda u:u,.8,"acc"),("r ≈ 0.5",lambda u:.35*u,1.6,"c5"),("r ≈ −0.95",lambda u:-u,.8,"c2"),("r = 0",lambda u:1.9*u*u-.9,0,"c3"))):
    X=1.5+3*i; rect(X-1.3,1.1,2.6,2.8,"muted",solid=False); [disc(X+(-1+2*j/9),2.5+g(-1+2*j/9)*.95+N[(j*3)%10]*k,.1,c) for j in range(10)]; label(X,.55,t,c=c,b=True,s=15)
```

**Interpolating** inside the range of your data is reasonable. **Extrapolating** beyond it is risky, because the pattern may not continue.

### Two-way tables

| | Plays a sport | Doesn't | Total |
|---|---|---|---|
| Grade 7 | 45 | 55 | 100 |
| Grade 8 | 90 | 60 | 150 |
| Total | 135 | 115 | 250 |

Compare **percents within each group**, not raw counts: 45% of grade 7 and 60% of grade 8 play a sport. If the percents were equal, the variables would show no association.

```fig Compare the blue share of each bar: 45% and 60%. The raw counts hide it.
view(0,10,0,3.6)
for y,t,p in ((2.5,"Grade 7",45),(1.2,"Grade 8",60)): label(1.8,y+.35,t,a="end",b=True); rect(2.1,y,7.4*p/100,.7,"acc",rx=0); rect(2.1+7.4*p/100,y,7.4*(100-p)/100,.7,"muted",solid=False,rx=0); label(2.1+3.7*p/100,y+.35,f"{p}% play a sport","on",b=True); label(2.1+7.4*p/100+3.7*(100-p)/100,y+.35,f"{100-p}% don't",b=True)
label(5.8,.5,"percents within each grade","muted",s=13)
```

!!! trap "Correlation isn't cause"
    Ice cream sales and drownings rise together because hot weather raises both. Even $r=0.99$ from an observational study doesn't show that one causes the other.
---quiz
Q: A regression line for predicting weight (kg) from height (cm) is $\hat w=-90+0.95h$. A person 170 cm tall weighs 68 kg. What is the residual, in kg?
N: -3.5
E: The prediction is $-90+161.5=71.5$, and $68-71.5=-3.5$.
V: 68-(-90+R(95,100)*170)==-R(7,2)
Q: Which correlation shows the strongest linear relationship?
* $0.75$
* $0.10$
*= $-0.88$
* $-0.40$
E: Strength is the distance from 0. The sign only gives direction.
Q: Cities with more firefighters tend to have more fires. What is the best explanation?
* Firefighters cause fires
* The data must be wrong
*= Larger cities have both more firefighters and more fires
* There is no association
E: City size is a third variable that affects both.
Q: In the two-way table in this lesson, what is the probability that a randomly chosen student who plays a sport is in grade 7?
N: 1/3
E: The condition is "plays a sport", so the total is 135. $\frac{45}{135}=\frac13$. Using 100 answers a different question.
V: R(45,135)==R(1,3)
Q: Data from cars 1 to 8 years old give $\hat y=24000-2500x$ for price. What is the problem with using it for a 12-year-old car?
* The slope is negative
*= It extrapolates beyond the data and predicts a negative price
* The residuals would add to zero
* Nothing, because the line always applies
E: $24000-30000=-6000$. The pattern can't continue forever.
Q: The slope of a line predicting electricity bills (\$) from outside temperature (°F) in winter is $-1.8$. What does it mean?
* The bill is \$1.80 at 0°F
* The correlation is $-1.8$
*= For each degree warmer, the predicted bill is \$1.80 lower
* The bill falls 1.8% for each degree
E: Slope is predicted change in $y$ per unit of $x$. A correlation can never be less than $-1$.

=== probability | Probability
tests: 5165:IV, 5164:V, 5733:II
sum: Count what you want and divide by everything that could happen. For "and" multiply, for "or" add and remove the overlap.

If all outcomes are equally likely, $P(A)=\dfrac{\text{outcomes in }A}{\text{all outcomes}}$. Probabilities go from 0 to 1. The **complement** rule, $P(\text{not }A)=1-P(A)$, is the fast way to do "at least one" problems.

**Theoretical** probability comes from reasoning, and **experimental** from data. As the number of trials grows, the experimental value settles toward the theoretical one (the law of large numbers). It doesn't "make up for" earlier results: after five heads, a fair coin is still 50-50.

### Or

$$P(A\text{ or }B)=P(A)+P(B)-P(A\text{ and }B)$$

You subtract the overlap because it was counted twice. For drawing a king or a heart: $\frac{4}{52}+\frac{13}{52}-\frac1{52}=\frac{16}{52}$. If the events can't both happen (**mutually exclusive**), the overlap is 0.

```fig 4 kings + 13 hearts counts the king of hearts twice, so take one away: 16 cards
view(0,12,0,4.6,500)
for r,s in enumerate("♠♣♦♥"):
    for k,t in enumerate("A23456789TJQK"):
        a,b=t=="K",s=="♥"; c="c2" if a and b else "acc" if a else "c5" if b else None; X,Y=.9+.84*k,3.5-.85*r
        rect(X,Y,.78,.78,c or "muted",solid=bool(c),rx=3); label(X+.39,Y+.39,("10" if t=="T" else t)+s,"on" if c else "muted",b=bool(c),s=12)
label(4.5,.45,"13 hearts","c5",b=True); label(10.8,.45,"4 kings","acc",b=True)
```

### And

$$P(A\text{ and }B)=P(A)\cdot P(B\mid A)$$

$P(B\mid A)$ is the probability of $B$ given that $A$ happened. If knowing $A$ doesn't change the chance of $B$, the events are **independent**, and you just multiply $P(A)P(B)$.

!!! ex "With and without replacement"
    A bag has 5 red and 3 blue marbles. The chance of two reds *with* replacement is $\frac58\cdot\frac58=\frac{25}{64}$. *Without* it, the second draw is from 4 reds out of 7: $\frac58\cdot\frac47=\frac{5}{14}$.

```fig Two draws without replacement. Multiply along a branch, and add between branches.
view(0,10,0,5.6)
B=(((.4,2.8),(3.3,4.2),"5/8","bad",.3),((.4,2.8),(3.3,1.4),"3/8","acc",-.3),((3.3,4.2),(6.2,5),"4/7","bad",.3),((3.3,4.2),(6.2,3.5),"3/7","acc",-.3),((3.3,1.4),(6.2,2.1),"5/7","bad",.3),((3.3,1.4),(6.2,.6),"2/7","acc",-.3))
for a,b,*z in B: seg(*a,*b,"muted",w=2.5)
for a,b,t,c,o in B:
    label((a[0]+b[0])/2,(a[1]+b[1])/2+o*1.2,t,b=True); disc(*b,.3,c); label(*b,"R" if c=="bad" else "B",c="on",b=True,s=13)
disc(.4,2.8,.14,"ink")
for y,t in ((5,"red, red = 20/56"),(3.5,"red, blue = 15/56"),(2.1,"blue, red = 15/56"),(.6,"blue, blue = 6/56")): label(6.75,y,t,a="start",s=14,b=y==5)
```

!!! ex "At least one"
    Roll a die 3 times. The chance of at least one six is 1 minus the chance of none: $1-\left(\frac56\right)^3=\frac{91}{216}\approx0.42$. It isn't $\frac36$.

### Conditional probability

$P(A\mid B)=\dfrac{P(A\text{ and }B)}{P(B)}$. Shrink the sample space to $B$, then see how much of it is $A$. When a problem gives test accuracy and rates, imagine 1,000 people and make a table.

!!! ex "Positive test"
    A disease affects 1% of people. A test catches 90% of cases and wrongly flags 5% of healthy people. Of 10,000 people, 100 are ill, and 90 of them test positive. Of 9,900 healthy people, 495 test positive. So the chance that a person with a positive test is ill is $\frac{90}{585}\approx15\%$.

```fig Among everyone who tests positive, the truly ill are the small piece: 90 out of 585
view(0,12,0,5,500)
label(6,4.7,"10,000 people",b=True,s=15); rect(.5,3.5,11,.7,"muted",solid=False,rx=2); rect(.5,3.5,.18,.7,"bad",rx=0); label(.9,3.85,"100 ill","bad",a="start",b=True); label(7,3.85,"9,900 healthy",b=True)
arrow(1.2,3.4,1.6,2.55,"ink"); arrow(7,3.4,6.6,2.55,"ink"); label(1.9,3,"90% caught",a="start",s=13); label(7.1,3,"5% wrongly flagged",a="start",s=13)
rect(.5,1.5,11*90/585,.9,"bad",rx=2); rect(.5+11*90/585,1.5,11*495/585,.9,"c4",rx=2); label(1.35,1.95,"90","on",b=True,s=16); label(6.8,1.95,"495","on4",b=True,s=16); label(1.35,1.1,"ill",b=True,c="bad"); label(6.8,1.1,"healthy",b=True); label(6,.45,"585 positive tests: 90 ÷ 585 ≈ 15%",b=True,s=15)
```

!!! trap "Exclusive isn't independent"
    If two events can't happen together, then knowing that one happened tells you that the other didn't. So mutually exclusive events (with nonzero probability) are *never* independent.

```fig Early luck fades as the number of flips grows. The line settles near one half.
view(-30,620,-.12,1.08,480,230)
seg(0,0,610,0); seg(0,0,0,1); seg(0,.5,610,.5,"c2",True,2.5); curve([(4,1),(12,.75),(22,.82),(40,.6),(60,.64),(90,.45),(130,.55),(170,.47),(230,.53),(300,.485),(380,.515),(470,.495),(600,.503)],"acc",3); label(600,.6,"½","c2",b=True,s=18); label(300,-.08,"number of flips",s=13); label(75,.95,"share of heads so far","acc",a="start",b=True)
```
---quiz
Q: Two fair dice are rolled. What is the probability that the sum is 9?
N: 1/9
E: The pairs are (3,6), (4,5), (5,4), and (6,3), so $\frac{4}{36}=\frac19$.
V: R(sum(1 for a in range(1,7) for b in range(1,7) if a+b==9),36)==R(1,9)
Q: $P(A)=0.5$, $P(B)=0.4$, and $P(A\text{ or }B)=0.7$. Which is true?
*= $A$ and $B$ are independent
* $A$ and $B$ are mutually exclusive
* $P(A\text{ and }B)=0.9$
* $P(A\mid B)=0.4$
E: $P(A\text{ and }B)=0.5+0.4-0.7=0.2$, which equals $0.5\times0.4$. So they're independent, and $P(A\mid B)=0.5$.
Q: A box has 4 good batteries and 2 dead ones. Two are taken without replacement. What is the probability that both are good?
N: 2/5
E: $\frac46\cdot\frac35=\frac{12}{30}=\frac25$.
V: R(4,6)*R(3,5)==R(2,5)
Q: A free-throw shooter makes 80% of shots, independently. What is the probability that she misses at least one of 3 shots?
* 0.008
* 0.2
*= 0.488
* 0.6
E: $1-0.8^3=1-0.512=0.488$. Adding $0.2$ three times double-counts.
V: 1-R(8,10)**3==R(488,1000)
Q: A fair coin has landed tails 6 times in a row. A student says that heads is now more likely. What is the student's misconception?
* That the coin is unfair
*= That independent trials balance out in the short run
* That probability can be greater than 1
* That experimental probability equals theoretical probability
E: This is the gambler's fallacy. The coin has no memory, so the next flip is still $\frac12$.
Q: In a class, 18 students take art, 15 take music, 7 take both, and 4 take neither. How many students are in the class?
N: 30
E: $18+15-7=26$ take at least one, plus 4 who take neither.
V: 18+15-7+4==30

=== counting-and-distributions | Counting, expected value, and the binomial
tests: 5165:IV
sum: Decide whether order matters, and find the long-run average by weighting each outcome by its probability.

**Multiplication principle:** if there are 4 shirts and 3 pairs of pants, there are $4\times3=12$ outfits. Multiply the number of choices at each step.

```fig 4 shirts, each with 3 choices of pants: 12 paths
view(0,12,0,4.6,500)
for i in range(4):
    X=1.6+2.95*i; seg(6,4.2,X,2.95,"muted"); rect(X-.45,2.2,.9,.7,("acc","c2","c5","c3")[i],rx=4); rect(X-.72,2.55,1.44,.35,("acc","c2","c5","c3")[i],rx=4)
    for j in range(3): Y=X+.85*(j-1); seg(X,2.15,Y,1.5,"muted"); c=("ink","muted","acc")[j]; rect(Y-.25,1.15,.5,.25,c,rx=1); rect(Y-.25,.5,.2,.7,c,rx=1); rect(Y+.05,.5,.2,.7,c,rx=1)
disc(6,4.2,.13,"ink"); label(6,.1,"4 × 3 = 12",b=True,s=15)
```

| | Formula | Order matters? | Example |
|---|---|---|---|
| Permutation | ${}_nP_r=\dfrac{n!}{(n-r)!}$ | yes | president, vice president, secretary |
| Combination | ${}_nC_r=\dfrac{n!}{r!\,(n-r)!}$ | no | a committee of 3 |

A combination is a permutation divided by $r!$, because each group of $r$ was counted once for each order. To decide which to use, swap two of the chosen people. If the result is different, order matters.

```fig Six different officer lists, but all six are the same committee
view(0,12,0,4.3,500)
C=dict(A="acc",B="c2",C="c5")
for k,w in enumerate(("ABC","ACB","BAC","BCA","CAB","CBA")):
    X,Y=.5+2*(k%3),2.5-1.5*(k//3)
    for j,l in enumerate(w): disc(X+.28+.52*j,Y+.5,.24,C[l]); label(X+.28+.52*j,Y+.5,l,"on",b=True,s=13)
arrow(6.6,2.3,8.1,2.3,"ink",3); label(7.3,2.75,"÷ 3!",b=True,s=16); circ(10,2.3,1.35,"muted",True)
for l,x,y in (("A",10,2.95),("B",9.5,2),("C",10.5,2)): disc(x,y,.33,C[l]); label(x,y,l,"on",b=True,s=16)
label(3.3,.45,"order matters: 6",b=True); label(10,.45,"order doesn't: 1",b=True); label(3.3,3.75,"president, vice president, secretary","muted",s=13)
```

For arrangements with repeated letters, divide by the factorial of each repeat: LEVEL has $\frac{5!}{2!\,2!}=30$.

### Expected value

$$E(X)=\sum x\cdot P(x)$$

It is the average result over many repeats, not the most likely single result.

!!! ex "Is the game fair?"
    You pay \$2 to roll a die and win \$9 on a six. The expected winnings are $9\cdot\frac16=1.50$, so you lose \$0.50 per game on average. A fair price would be \$1.50. To compare insurance plans or warranties, compute the expected cost of each.

### Binomial

Use it when there's a **fixed number** of **independent** trials, each a success or failure, with the **same probability**. The chance of exactly $k$ successes in $n$ trials is

$$\binom nk p^k(1-p)^{n-k}$$

$p^k(1-p)^{n-k}$ is the chance of one particular order, and $\binom nk$ counts the orders. The mean is $np$ and the standard deviation is $\sqrt{np(1-p)}$.

!!! ex "Three heads in five flips"
    $\binom53\left(\frac12\right)^5=\frac{10}{32}=\frac5{16}$.

```fig Heads in five fair flips: how many of the 32 orders give each count
view(-.7,5.7,-1.6,11.6,440,220)
for k,v in enumerate((1,5,10,10,5,1)): rect(k-.4,0,.8,v,"c2" if k==3 else "acc",rx=3); label(k,v+.75,f"{v}/32",b=True,s=13); label(k,-.8,str(k),b=k==3)
seg(-.6,0,5.6,0,"axis",w=1.5)
```

!!! trap "At least"
    "At least 1" is 1 minus "none". "At least 3 of 5" means adding the chances of 3, 4, and 5.
---quiz
Q: How many ways can a committee of 3 be chosen from 9 people?
N: 84
E: Order doesn't matter: $\frac{9\cdot8\cdot7}{6}=84$. The count of 504 is for ordered choices.
V: binomial(9,3)==84
Q: How many different 4-digit codes use the digits 0–9 with no digit repeated?
N: 5040
E: $10\cdot9\cdot8\cdot7=5040$. Order matters in a code, and codes may start with 0.
V: 10*9*8*7==5040
Q: A raffle sells 500 tickets at \$2 each. One wins \$400 and two win \$50. What is the expected net result of buying one ticket?
* A gain of \$1.00
* A loss of \$0.80
*= A loss of \$1.00
* A loss of \$2.00
E: Expected winnings are $\frac{400+100}{500}=\$1$, less the \$2 price.
V: R(400+100,500)-2==-1
Q: A quiz has 4 true-false questions, and a student guesses on all of them. What is the probability of exactly 2 correct?
N: 3/8
E: $\binom42\left(\frac12\right)^4=\frac{6}{16}=\frac38$.
V: binomial(4,2)*R(1,2)**4==R(3,8)
Q: Which situation is binomial?
* Drawing cards without replacement until an ace appears
*= Counting how many of 20 independent customers buy, if each buys with probability 0.3
* Counting the number of rolls needed to get a six
* Drawing 5 marbles without replacement from a bag of 12 and counting the reds
E: It needs a fixed number of independent trials with the same probability. Without replacement the probabilities change, and the "until" situations don't have a fixed number of trials.
Q: In how many ways can the letters of BANANA be arranged?
N: 60
E: $\frac{6!}{3!\,2!\,1!}=\frac{720}{12}=60$.
V: factorial(6)/(factorial(3)*factorial(2))==60

=== normal-distribution | The normal distribution
tests: 5165:IV
sum: For bell-shaped data, the number of standard deviations from the mean tells you how unusual a value is.

Heights, test scores, and measurement errors often pile up around the middle and thin out evenly on both sides. A normal distribution is fixed by its mean $\mu$ and standard deviation $\sigma$.

```fig The 68–95–99.7 rule
view(-3.6,3.6,-.11,.46,480,250)
area(lambda x:.3989*exp(-x*x/2),-3,3); area(lambda x:.3989*exp(-x*x/2),-2,2); area(lambda x:.3989*exp(-x*x/2),-1,1); fn(lambda x:.3989*exp(-x*x/2)); seg(-3.6,0,3.6,0,"axis",w=1.5)
for i in range(-3,4): label(i,-.03,"μ" if i==0 else ("μ%+dσ"%i).replace("-","−").replace("1",""),"muted",s=12)
label(-.5,.13,"34%"); label(.5,.13,"34%"); label(-1.5,.04,"13.5%",s=12); label(1.5,.04,"13.5%",s=12)
label(0,-.085,"68% within 1σ, 95% within 2σ, 99.7% within 3σ",s=13)
```

Because the curve is symmetric, half the data is above the mean. So the share above $\mu+\sigma$ is $\frac{100-68}{2}=16\%$, and above $\mu+2\sigma$ it is 2.5%.

### z-scores

$$z=\frac{x-\mu}{\sigma}$$

This is how many standard deviations $x$ is above the mean. It lets you compare values from different scales.

!!! ex "Which score is better?"
    Maya got 86 on a test with mean 80 and SD 4. Leo got 90 on one with mean 82 and SD 8. Maya's $z$ is 1.5 and Leo's is 1.0, so Maya did better compared with her class.

```fig Maya is 1.5 standard deviations up and Leo is 1.0, so Maya stands out more
view(-3.4,3.4,-1.6,1.5,480,250)
g=lambda z:1.25*exp(-z*z/2); area(g,-3.3,1); fn(g,-3.3,3.3,"ink",w=3); seg(-3.3,0,3.3,0)
for z,c,t,u in ((1,"c2","Leo","90"),(1.5,"acc","Maya","86")): seg(z,0,z,g(z)+(.12 if z==1 else .3),c,w=3); label(z+.08,g(z)+(.24 if z==1 else .38),t,c,b=True,a="start",s=15)
label(-3.3,-.35,"z",a="start",b=True); label(-3.3,-.8,"Maya",c="acc",a="start",b=True,s=13); label(-3.3,-1.25,"Leo",c="c2",a="start",b=True,s=13)
for z in range(-2,4): label(z,-.35,z,b=True,s=13); label(z,-.8,80+4*z,"acc",s=13); label(z,-1.25,82+8*z,"c2",s=13)
```

!!! ex "Working backwards"
    Battery lives have mean 40 hours and SD 5. How long do the top 2.5% last? The top 2.5% starts at $z=2$: $40+2(5)=50$ hours or more.

On the test, the graphing calculator can give areas for other $z$-values, but most questions can be done with the 68–95–99.7 rule and symmetry.

### Sample means

Averages vary less than single values. The standard deviation of the mean of $n$ values is $\frac{\sigma}{\sqrt n}$. By the **Central Limit Theorem**, for large samples the averages are close to normal even if the original data aren't.

```fig Averages of 4 spread half as much as single values. Averages of 16, a quarter as much.
view(-3.4,3.4,-.5,4.4,460,250)
for n,c in ((1,"acc"),(4,"c5"),(16,"c2")): s=1/sqrt(n); fn(lambda x:exp(-x*x/(2*s*s))/s,-3.3,3.3,c,w=3.5)
seg(-3.3,0,3.3,0); label(-1.5,.75,"single values","acc",b=True,a="end"); label(.85,1.55,"averages of 4","c5",b=True,a="start"); label(.45,3.2,"averages of 16","c2",b=True,a="start"); label(0,-.3,"μ",b=True,s=16)
```

!!! trap "Check the shape first"
    The 68–95–99.7 rule applies only to roughly normal data. Using it for skewed data such as incomes gives nonsense, sometimes including negative incomes.
---quiz
Q: Heights are normal with mean 170 cm and standard deviation 8 cm. About what percent of people are between 162 and 186 cm?
* 68%
*= 81.5%
* 95%
* 84%
E: From $-1\sigma$ to $+2\sigma$: $34+34+13.5=81.5$.
Q: Scores are normal with mean 500 and standard deviation 100. About what percent are above 600?
N: 16
E: 68% are within one SD, which leaves 32% outside, and half of that is above.
V: R(100-68,2)==16
Q: A value of 72 has $z=-1.5$ in a distribution with standard deviation 6. What is the mean?
N: 81
E: $72=\mu-1.5(6)$, so $\mu=81$.
V: 72+R(3,2)*6==81
Q: Which data are least likely to be approximately normal?
* Heights of adult women in one country
* Errors in repeated measurements of a length
*= Household incomes in a large city
* Weights of cereal boxes filled by one machine
E: Incomes are strongly skewed right, with a few very large values.
Q: A population has standard deviation 20. What is the standard deviation of the mean of a random sample of 25?
N: 4
E: $\frac{20}{\sqrt{25}}=4$.
V: 20/sqrt(25)==4
Q: Ana scored 78 on a history test (mean 70, SD 5) and 84 on a science test (mean 80, SD 2). On which did she do better compared with the class?
* History, because she was 8 points above the mean
*= Science, because her $z$-score was higher
* They are equal
* Science, because 84 is higher than 78
E: $z=1.6$ in history and $z=2$ in science. The last option gives the right test for the wrong reason.
