=== expressions-and-factoring | Expressions, formulas, and factoring
tests: 5165:IB, 5164:II, 5733:III
sum: Rewriting an expression doesn't change its value, but each form makes a different fact easy to see.

$x^2-6x+5$, $(x-1)(x-5)$, and $(x-3)^2-4$ are the same expression. The first shows where the graph crosses the $y$-axis (5), the second shows the zeros (1 and 5), and the third shows the lowest point $(3,-4)$. Questions often ask which form shows a given feature.

```fig Three forms of one expression, and the point each one hands you
view(-1.5,8,-5,7,460,330)
axes(1,nums=False); fn(lambda x:x*x-6*x+5,w=3); pt(0,5,c="c2"); pt(1,0,c="c5"); pt(5,0,c="c5"); pt(3,-4,c="c3")
label(1,5.6,"x² − 6x + 5: starts at 5","c2",a="start",b=True); label(3,1,"(x − 1)(x − 5)","c5",b=True); label(3,.4,"zeros 1 and 5","c5",s=13); lines(4.55,-3.6,["(x − 3)² − 4","lowest (3, −4)"],"c3",a="start",b=True,s=13)
```

Why do the forms show different things? Each makes one substitution easy.

- In $x^2-6x+5$, putting in $x=0$ wipes out everything but the 5.
- In $(x-1)(x-5)$, the value is 0 exactly when one of the factors is 0, so you can see 1 and 5.
- In $(x-3)^2-4$, the square can't be negative. Its smallest value is 0, at $x=3$, and then the whole expression is $-4$.

When a question asks for the form that "reveals" a feature, ask which number you could read off without doing any work.

### Factoring, in order

1. **Take out the common factor.** $6x^3-24x = 6x(x^2-4)$
2. **Count the terms.**
    - Two terms: look for a difference of squares, $a^2-b^2=(a-b)(a+b)$, or cubes, $a^3\pm b^3=(a\pm b)(a^2\mp ab+b^2)$.
    - Three terms: for $x^2+bx+c$, find two numbers that multiply to $c$ and add to $b$.
    - Four terms: group in pairs.
3. **Check each factor** to see if it breaks down again. $6x(x^2-4)=6x(x-2)(x+2)$

!!! ex "Finding the two numbers"
    Factor $x^2-2x-24$. You need two numbers that multiply to $-24$ and add to $-2$.

    1. The product is negative, so one number is positive and one is negative.
    2. The sum is negative, so the larger one is the negative one.
    3. Try the pairs of 24: $1,24$; $2,12$; $3,8$; $4,6$. Only 4 and 6 differ by 2.
    4. So the numbers are 4 and $-6$: $(x+4)(x-6)$.
    5. Multiply back to check: $x^2-6x+4x-24=x^2-2x-24$ ✓.

    "Multiply to $c$, add to $b$" comes straight from multiplying out: $(x+p)(x+q)=x^2+(p+q)x+pq$.

For $ax^2+bx+c$ with $a\ne1$, find two numbers that multiply to $ac$ and add to $b$, then split the middle term. For $6x^2+11x-10$: $ac=-60$, and 15 and $-4$ add to 11.

$$6x^2+15x-4x-10=3x(2x+5)-2(2x+5)=(3x-2)(2x+5)$$

```fig Factoring 6x² + 11x − 10 is finding the sides of this rectangle
view(0,10,0,4.7)
for x,y,w,h,t,c in ((2.4,2,3.4,1.7,"6x²","acc"),(5.8,2,2.4,1.7,"15x","c5"),(2.4,.7,3.4,1.3,"−4x","c5"),(5.8,.7,2.4,1.3,"−10","c2")): rect(x,y,w,h,c,solid=False,rx=0); label(x+w/2,y+h/2,t,b=True,s=18)
label(4.1,4.1,"2x",b=True,s=17); label(7,4.1,"+ 5",b=True,s=17); label(1.9,2.85,"3x",b=True,s=17); label(1.9,1.35,"− 2",b=True,s=17); label(5.3,.25,"15 and −4 multiply to −60 and add to 11",s=13)
```

In the split, $15x$ and $-4x$ were chosen so that both pairs share a factor. $6x^2+15x$ gives $3x(2x+5)$ and $-4x-10$ gives $-2(2x+5)$. Now $2x+5$ is common to both, so it can be taken out like any other factor. If the two parentheses don't match, check the sign you took out of the second pair.

### Why area models help

Multiplying $(x+3)(x+2)$ is finding the area of a rectangle with those sides. The four regions are the four products, and it is clear that $3x$ and $2x$ can't be left out.

```fig (x + 3)(x + 2) = x² + 2x + 3x + 6
view(-1.2,8.4,-.4,6.4,360)
poly([(0,2),(5,2),(5,6),(0,6)],"acc"); poly([(5,2),(8,2),(8,6),(5,6)],"c3"); poly([(0,0),(5,0),(5,2),(0,2)],"c2"); poly([(5,0),(8,0),(8,2),(5,2)],"muted")
label(2.5,4,"x²"); label(6.5,4,"3x"); label(2.5,1,"2x"); label(6.5,1,"6")
label(-.5,4,"x"); label(-.5,1,"2"); label(2.5,6.35,"x"); label(6.5,6.35,"3")
```

The model also shows why $(x+3)^2$ isn't $x^2+9$. A square with side $x+3$ has an $x$ by $x$ corner and a 3 by 3 corner, but there are also two strips, each $3x$. Leaving them out leaves holes in the square. So $(x+3)^2=x^2+6x+9$.

### Solving a formula for a letter

Use the same steps you would with numbers. To solve $A=P+Prt$ for $P$, the letter appears twice, so factor it out first: $A=P(1+rt)$, which gives $P=\frac{A}{1+rt}$.

!!! trap "What you can and can't cancel"
    You can cancel factors, not terms. $\frac{x^2-9}{x-3}=\frac{(x-3)(x+3)}{x-3}=x+3$ is fine. $\frac{x+6}{x}$ is not 6, because $x$ is a term of the numerator, not a factor of it.

Why does canceling work for factors only? Canceling means dividing the top and bottom by the same number. Dividing $(x-3)(x+3)$ by $x-3$ removes one factor and leaves the other. But dividing $x+6$ by $x$ has to divide *both* terms, which gives $1+\frac6x$. A number shows it at once: with $x=2$, $\frac{2+6}{2}=4$, not 6.

---quiz
Q: Which is the complete factorization of $2x^3-50x$?
* $2x(x^2-25)$
*= $2x(x-5)(x+5)$
* $2x(x-5)^2$
* $(2x^2-10)(x+5)$
E: Take out $2x$ to get $2x(x^2-25)$, then factor the difference of squares. The first option is correct but not complete.
V: expand(2*x*(x-5)*(x+5)-(2*x**3-50*x))==0
Q: Which form of the function $f(x)=x^2-8x+7$ shows its minimum value directly?
* $f(x)=x^2-8x+7$
* $f(x)=(x-1)(x-7)$
*= $f(x)=(x-4)^2-9$
* $f(x)=x(x-8)+7$
E: A square is never negative, so the smallest value of $(x-4)^2-9$ is $-9$, at $x=4$.
V: expand((x-4)**2-9-(x**2-8*x+7))==0
Q: Solve $S=\dfrac{a}{1-r}$ for $r$.
* $r=\dfrac{a}{S}-1$
*= $r=1-\dfrac{a}{S}$
* $r=\dfrac{S-1}{a}$
* $r=1-aS$
E: $S(1-r)=a$, so $1-r=\frac aS$ and $r=1-\frac aS$.
Q: Which is a factor of $6x^2-7x-20$?
* $3x-4$
*= $2x-5$
* $6x+5$
* $x-4$
E: $6x^2-7x-20=(2x-5)(3x+4)$. Check the middle term: $8x-15x=-7x$.
V: expand((2*x-5)*(3*x+4)-(6*x**2-7*x-20))==0
Q: A student writes $(x+4)^2=x^2+16$. Which activity would most directly address the misunderstanding?
* Having the student memorize $(a+b)^2=a^2+2ab+b^2$
* Having the student practice squaring integers
*= Having the student find the area of a square with side $x+4$ split into four regions
* Having the student solve $x^2+16=0$
E: The area model shows two extra $4x$ rectangles, so the student sees why the middle term exists. Memorizing the formula doesn't explain what went wrong.
Q: If $x+y=9$ and $xy=14$, what is $x^2+y^2$?
N: 53
E: $(x+y)^2=x^2+2xy+y^2$, so $x^2+y^2=81-28=53$. The numbers are 2 and 7, and $4+49=53$.
V: 81-28==2**2+7**2

=== linear-equations-inequalities | Linear equations, inequalities, and absolute value
tests: 5165:IB, 5164:II, 5733:III
sum: Do the same thing to both sides, and flip the inequality sign when you multiply or divide by a negative.

Two equations are equivalent when they have the same solutions. Adding the same amount to both sides, or multiplying both sides by the same nonzero number, keeps them equivalent. That is all "moving a term across" means.

!!! ex "With the reason for each step"
    Solve $5(x-2)+4=2x+9$.

    | Step | Why it's allowed |
    |---|---|
    | $5x-10+4=2x+9$ | distributive property |
    | $5x-6=2x+9$ | combine like terms |
    | $3x-6=9$ | subtract $2x$ from both sides |
    | $3x=15$ | add 6 to both sides |
    | $x=5$ | divide both sides by 3 |

    Check in the *original* equation: $5(3)+4=19$ and $2(5)+9=19$ ✓. Checking a later line would miss a mistake made before it.

Think of a balance scale. The two sides weigh the same. Whatever you do to one side, you must do to the other, or it tips. "Undo" the operations in reverse order, like taking off shoes before socks: the last thing done to $x$ is the first thing you undo.

Solving a linear equation ends in one of three ways:

| You reach | Solutions | Example |
|---|---|---|
| $x=\text{number}$ | one | $3x+1=10$ |
| a false statement, $0=5$ | none | $2x+3=2x+8$ |
| a true statement, $0=0$ | every number | $2(x+3)=2x+6$ |

The last two rows aren't failures. When the $x$'s disappear, look at what's left. If it's false, no value of $x$ could ever make the sides equal. $2x+3$ and $2x+8$ are always 5 apart. If it's true, the two sides were the same expression all along.

### Turning words into equations

Name the unknown, then translate one phrase at a time. "Five less than twice a number" is $2n-5$, not $5-2n$: "less than" reverses the order.

| Words | Symbols | Note |
|---|---|---|
| 7 more than $n$ | $n+7$ | |
| 7 less than $n$ | $n-7$ | the order flips |
| 7 is less than $n$ | $7<n$ | "is" makes it a comparison |
| three times the sum of $n$ and 4 | $3(n+4)$ | "the sum" needs parentheses |
| at least 20 | $\ge20$ | 20 or more |
| at most 20 | $\le20$ | 20 or less |

To check a translation, put in a number. Five less than twice 10 should be 15. $2(10)-5=15$ ✓, but $5-2(10)=-15$.

!!! ex "Mixture"
    How many liters of 20% acid must be added to 6 liters of 50% acid to make 30% acid? Track the pure acid. $0.20x+0.50(6)=0.30(x+6)$, so $3-1.8=0.10x$ and $x=12$ liters. This makes sense: the target is closer to 20%, so you need more of the 20% solution.

```fig More of the weak acid goes in, because 30% is closer to 20% than to 50%
view(0,12,0,4.8,500)
def jar(x,w,h,p,t,u,c):
    rect(x-w/2,1.1,w,h,c,solid=False,rx=2); rect(x-w/2,1.1,w,h*p,c,rx=2); [seg(x+k*w/2,1.1,x+k*w/2,1.1+h+.45) for k in (-1,1)]; seg(x-w/2,1.1,x+w/2,1.1); label(x,.65,t,b=True); label(x,.2,u,"muted",s=13)
jar(2,2,2.4,.2,"12 L of 20%","2.4 L acid","acc"); label(3.9,2.3,"+",b=True,s=22); jar(5.4,1.4,1.7,.5,"6 L of 50%","3 L acid","c2"); label(7,2.3,"=",b=True,s=22); jar(9.6,2.5,2.9,.3,"18 L of 30%","5.4 L acid","c5"); label(6,4.5,"solid color = pure acid","muted",s=13)
```

### Inequalities

Everything works as before except one thing. Multiplying or dividing by a negative **reverses the sign**. You can see why with numbers: $2<5$, but $-2>-5$. Negating reflects the number line, so left and right swap.

$$7-2x<15\;\Rightarrow\;-2x<8\;\Rightarrow\;x>-4$$

```fig Multiplying by −1 flips the line over, so the point on the left ends up on the right
view(-6.4,6.4,-1,2.7,480,190)
nl(0,-6,6); [disc(v,0,.17,c) for v,c in ((2,"acc"),(5,"c2"),(-2,"acc"),(-5,"c2"))]
curve([(2,.2),(1.4,.75),(0,.95),(-1.4,.75),(-2,.25)],"acc",2.5,head=True); curve([(5,.2),(3.6,1.55),(0,2),(-3.6,1.55),(-4.95,.25)],"c2",2.5,head=True)
label(4.1,2.35,"2 < 5",b=True,s=16); label(-4.1,2.35,"−2 > −5",b=True,s=16)
```

You can always avoid the flip. In $7-2x<15$, add $2x$ to both sides instead: $7<15+2x$, so $-8<2x$ and $-4<x$. That is the same answer, and no negative was divided. Adding and subtracting never flip the sign, because they slide both numbers the same way along the line.

### Absolute value is distance

$|x-3|$ is the distance between $x$ and 3. That makes the two cases easy:

- $|x-3|<5$: within 5 of 3, so $-2<x<8$. One connected piece ("and").
- $|x-3|>5$: more than 5 away, so $x<-2$ **or** $x>8$. Two pieces.

```fig |x − 3| < 5 is everything within 5 of 3
view(-4,10,-1,1.2,480,95)
seg(-4,0,10,0,"ink",w=1.5)
for i in range(-4,11): seg(i,-.12,i,.12,"ink",w=1); label(i,-.55,i,"muted",s=11)
seg(-2,0,8,0,"acc",w=6); pt(-2,0,hollow=True); pt(8,0,hollow=True); pt(3,0,"center 3")
```

!!! trap "Isolate the absolute value first"
    In $2|x+1|-4=6$, get $|x+1|=5$ before splitting into two cases. And $|x+1|=-5$ has no solution, because a distance can't be negative.

```fig |x − 3| > 5 is everything farther than 5 from 3: two separate pieces
view(-5,11,-1.1,1.9,480,160)
nl(0,-4,10); seg(-4.3,0,-2,0,"c2",w=6); seg(8,0,10.3,0,"c2",w=6); pt(-2,0,c="c2",hollow=True); pt(8,0,c="c2",hollow=True); disc(3,0,.16,"ink")
arrow(3,.75,-1.9,.75,"acc"); arrow(3,.75,7.9,.75,"acc"); label(.5,1.25,"5 away","acc",b=True); label(5.5,1.25,"5 away","acc",b=True)
```

Why must it be alone first? The definition is about what's *inside* the bars: if $|\text{stuff}|=5$, then the stuff is 5 or $-5$. In $2|x+1|-4=6$, the stuff isn't equal to $6$ or $-6$, because other things have been done to it. Here $x+1=5$ or $x+1=-5$, so $x=4$ or $x=-6$.

---quiz
Q: For what value of $k$ does $4x+k=2(2x-3)$ have infinitely many solutions?
N: -6
E: The right side is $4x-6$. The two sides are identical only when $k=-6$. Any other value gives no solution.
V: expand(2*(2*x-3))==4*x-6
Q: What is the solution of $5-3x\ge 20$?
* $x\ge-5$
*= $x\le-5$
* $x\le5$
* $x\ge5$
E: $-3x\ge15$. Dividing by $-3$ reverses the sign: $x\le-5$. Check $x=-6$: $5+18=23\ge20$.
Q: Which describes the solutions of $|2x-1|>7$?
* $-3<x<4$
*= $x<-3$ or $x>4$
* $x>4$ only
* $x<-4$ or $x>3$
E: $2x-1>7$ gives $x>4$, and $2x-1<-7$ gives $x<-3$. "Greater than" means far away, so there are two pieces.
Q: A chemist mixes 10 liters of a 40% salt solution with some 10% salt solution to get a 20% solution. How many liters of the 10% solution are needed?
N: 20
E: $4+0.10x=0.20(10+x)$, so $4-2=0.10x$ and $x=20$.
V: 4+R(1,10)*20==R(1,5)*30
Q: One phone plan costs \$25 plus \$0.05 per text. Another costs \$15 plus \$0.09 per text. For how many texts do they cost the same?
N: 250
E: $25+0.05t=15+0.09t$ gives $10=0.04t$, so $t=250$.
V: 10/R(4,100)==250
Q: A student solves $-2x+6>10$ and writes "$-2x>4$, so $x>-2$." What should the teacher have the student do first?
* Redo the subtraction in the first step
*= Test a number greater than $-2$, such as 0, in the original inequality
* Graph $x>-2$ on a number line
* Rewrite the inequality as an equation
E: $x=0$ gives $6>10$, which is false, so the student finds out that the answer can't be right. That opens a discussion of why the sign flips.

=== slope-and-lines | Slope and equations of lines
tests: 5165:IB, 5164:II, 5733:III
sum: Slope is the change in y for each step of 1 in x, and one point plus a slope fixes the line.

Slope is a rate: $m=\dfrac{y_2-y_1}{x_2-x_1}$. If a taxi charges \$3 plus \$2.50 a mile, the slope is 2.50 dollars per mile and the $y$-intercept is the \$3 you pay before moving.

```fig You pay $3 before moving, then $2.50 for each mile
view(-.6,6.4,-2,18.5,440,280)
axes(1,5,xl="miles",yl="$"); fn(lambda x:3+2.5*x,0,6,w=3.5); pt(0,3,c="c2"); label(.35,1.5,"starts at 3","c2",a="start",b=True)
for x in (1,3): seg(x,3+2.5*x,x+1,3+2.5*x,"c5",w=3); seg(x+1,3+2.5*x,x+1,5.5+2.5*x,"c5",w=3)
label(2.15,6.6,"+2.50","c5",a="start",b=True); label(4.15,11.6,"+2.50","c5",a="start",b=True)
```

On a line, every pair of points gives the same slope. Any two slope triangles are similar, so rise over run is always the same ratio.

```fig Both slope triangles on y = ½x + 1 give the ratio 1/2
view(-1,8,-.6,5.4,440)
axes(1); fn(lambda x:.5*x+1)
poly([(0,1),(2,1),(2,2)],"c2"); poly([(2,2),(6,2),(6,4)],"c3")
label(1,.65,"2",c="c2"); label(2.3,1.45,"1",c="c2"); label(4,1.65,"4",c="c3"); label(6.35,3,"2",c="c3")
```

Three things to say about any slope:

- **Its sign:** positive goes up to the right, and negative goes down.
- **Its size:** a slope of 3 is steeper than $\frac13$, and $-3$ is exactly as steep as 3.
- **Its units:** units of $y$ *per* unit of $x$. In a word problem, "per", "each", and "every" usually mark the slope.

It doesn't matter which point you call first, as long as you use the same order on top and bottom. From $(1,5)$ and $(4,11)$: $\frac{11-5}{4-1}=2$ and $\frac{5-11}{1-4}=\frac{-6}{-3}=2$. Mixing the orders gives $-2$.

### Three forms

| Form | Use it when |
|---|---|
| $y=mx+b$ | you know the slope and starting value |
| $y-y_1=m(x-x_1)$ | you know a slope and any point |
| $Ax+By=C$ | two things add to a total, or you want both intercepts |

From standard form the slope is $-\frac AB$. To find an intercept, set the other variable to 0.

!!! ex "A line through two points"
    Find the line through $(2,7)$ and $(6,-1)$.

    1. Slope: $\dfrac{-1-7}{6-2}=\dfrac{-8}{4}=-2$.
    2. Use either point: $y-7=-2(x-2)$.
    3. Simplify: $y=-2x+11$.
    4. Check with the *other* point: $-2(6)+11=-1$ ✓.

    Point-slope form is the slope formula in disguise. Take $m=\frac{y-y_1}{x-x_1}$ and multiply both sides by $x-x_1$.

Where does $-\frac AB$ come from? Solve $Ax+By=C$ for $y$: $By=-Ax+C$, so $y=-\frac ABx+\frac CB$. The number in front of $x$ is the slope.

### Special slopes

- Horizontal line $y=c$: slope 0. Vertical line $x=c$: slope **undefined**, because the run is 0.
- Parallel lines: equal slopes. Perpendicular lines: slopes multiply to $-1$, so flip the fraction and change the sign. The line perpendicular to slope $\frac23$ has slope $-\frac32$.

```fig Flat is 0, upright is undefined, and a quarter turn flips the fraction and its sign
view(0,12,0,4.4,500)
def fr(X,t): rect(X,1,3.4,3.1,"muted",solid=False); label(X+1.7,.5,t,b=True,s=13)
fr(.1,"slope 0"); seg(.5,2.55,3.1,2.55,"acc",w=4); label(1.8,3,"rise 0",s=13)
fr(4.3,"slope undefined"); seg(6,1.3,6,3.8,"c2",w=4); label(6.3,2.55,"run 0",a="start",s=13)
fr(8.5,"2/3 and −3/2"); O=(10.2,2.3); seg(O[0]-1.35,O[1]-.9,O[0]+1.35,O[1]+.9,"acc",w=4); seg(O[0]-.8,O[1]+1.2,O[0]+.8,O[1]-1.2,"c2",w=4); sq(O,(O[0]+3,O[1]+2),(O[0]-2,O[1]+3),n=13)
```

**Why flip and change the sign?** Picture a slope triangle with run 3 and rise 2. Turn it a quarter turn. The side that went across now goes up, and the side that went up now goes across, in the opposite direction. So run and rise trade places and one of them changes sign: $\frac23$ becomes $-\frac32$.

**Why is a vertical line undefined and not 0?** Slope asks how much you rise for each step across. A flat line rises 0 for each step, which is a fine answer. A vertical line never takes a step across, so the question has no answer.

!!! ex "Perpendicular through a point"
    Find the line through $(4,1)$ perpendicular to $2x-3y=6$. That line has slope $\frac23$, so use $-\frac32$: $y-1=-\frac32(x-4)$, or $y=-\frac32x+7$.

!!! trap "Reading slope from a graph"
    Check the scale on each axis before counting squares. If each square is 1 across and 10 up, a line that rises one square per square has slope 10. Questions use unequal scales for this reason.

The cure is to read two points off the axes, with their labels, and use the formula. Counting squares measures the picture. The formula measures the numbers.

---quiz
Q: What is the slope of the line through $(-2,7)$ and $(4,-5)$?
N: -2
E: $\frac{-5-7}{4-(-2)}=\frac{-12}{6}=-2$.
V: R(-5-7,4+2)==-2
Q: Which line is perpendicular to $y=\frac34x-2$ and passes through $(3,5)$?
* $y=\frac34x+\frac{11}{4}$
* $y=-\frac34x+\frac{29}{4}$
*= $y=-\frac43x+9$
* $y=\frac43x+1$
E: The slope must be $-\frac43$. Then $5=-\frac43(3)+b$ gives $b=9$.
V: -R(4,3)*3+9==5
Q: A tank holds 80 liters and drains at a steady rate. After 6 minutes it holds 62 liters. Which equation gives the liters $V$ after $t$ minutes?
* $V=80-18t$
*= $V=80-3t$
* $V=62-3t$
* $V=80-6t$
E: It lost 18 liters in 6 minutes, so 3 liters per minute, starting from 80.
Q: What is the $x$-intercept of $5x-2y=20$?
* $(0,-10)$
*= $(4,0)$
* $(-10,0)$
* $(0,4)$
E: Set $y=0$: $5x=20$, so $x=4$. The point $(0,-10)$ is the $y$-intercept.
Q: The equation $F=\frac95C+32$ converts Celsius to Fahrenheit. What does the slope mean?
* The temperature in Fahrenheit when it is 0°C
*= Each rise of 1 degree Celsius is a rise of 1.8 degrees Fahrenheit
* Each rise of 1 degree Fahrenheit is a rise of 1.8 degrees Celsius
* Water freezes at 32°F
E: Slope is the change in output (F) per unit of input (C). The 32 is the intercept.
Q: Points $(1,2)$, $(4,8)$, and $(k,20)$ lie on one line. What is $k$?
N: 10
E: The slope is $\frac{6}{3}=2$. From $(4,8)$ the rise to 20 is 12, so the run is 6 and $k=10$.
V: R(20-8,10-4)==2

=== systems | Systems of equations and inequalities
tests: 5165:IB, 5164:II
sum: The solution is the point that satisfies every equation at once, which is where the graphs meet.

A single linear equation in two variables has a whole line of solutions. A second equation picks out the point (if any) that is on both lines.

| Lines | Solutions | How the algebra ends |
|---|---|---|
| cross once (different slopes) | one | $x=\ldots$ |
| parallel (same slope, different intercept) | none | $0=7$ |
| the same line | infinitely many | $0=0$ |

```fig One crossing, no crossing, or the same line twice
view(0,12,0,4.4,500)
for i,(t,u) in enumerate((("one solution","x = 4"),("no solution","0 = 7"),("infinitely many","0 = 0"))):
    X=.1+4.1*i; rect(X,1.2,3.5,3,"muted",solid=False); label(X+1.75,.75,t,b=True); label(X+1.75,.28,u,"muted",s=13)
    seg(X+.4,1.7,X+3.1,3.5,"acc",w=8 if i==2 else 3.5)
    if i==0: seg(X+.4,3.6,X+3.1,1.9,"c2",w=3.5); disc(X+1.84,2.66,.15,"ink")
    if i==1: seg(X+.4,2.4,X+2.8,4,"c2",w=3.5)
    if i==2: seg(X+.4,1.7,X+3.1,3.5,"c2",w=3)
```

You can often tell which case you have before solving. Write both in the form $y=mx+b$. Different slopes must cross once. Equal slopes never cross, unless the intercepts are equal too, and then it's one line written twice. For example, $2x+4y=10$ and $x+2y=5$ look different, but the first is just double the second.

!!! ex "Substitution, step by step"
    $y=2x-1$ and $3x+2y=19$.

    1. The first equation says that $y$ and $2x-1$ are the same number. So replace $y$ in the second: $3x+2(2x-1)=19$.
    2. Now there is only one unknown: $7x-2=19$, so $x=3$.
    3. Go back for $y$: $y=2(3)-1=5$.
    4. Check in the equation you haven't just used: $3(3)+2(5)=19$ ✓.

    Keep the parentheses in step 1. Without them the 2 multiplies only the $2x$, and not the $-1$.

### Substitution or elimination

Use **substitution** when a variable is already alone, such as $y=2x-1$. Use **elimination** when both equations look like $Ax+By=C$. Multiply so that one variable has opposite coefficients, then add.

!!! ex "Elimination"
    $3x+2y=16$ and $5x-4y=12$. Double the first equation: $6x+4y=32$. Add: $11x=44$, so $x=4$ and $y=2$. Adding works because you are adding equal amounts to both sides.

Why does elimination aim for opposites? Each equation has two unknowns, and you can't solve for two at once. Adding $4y$ and $-4y$ makes $y$ vanish, which leaves one unknown. If the coefficients don't match, as in $3y$ and $4y$, multiply one equation by 4 and the other by 3 to get $12y$ in both, then subtract.

!!! ex "Tickets"
    A show sold 200 tickets for \$1,900. Adults paid \$12 and students paid \$5. One equation counts tickets, $a+s=200$, and the other counts dollars, $12a+5s=1900$. Substituting $s=200-a$ gives $7a=900$, and $a\approx128.6$. That isn't a whole number, so the figures in the problem can't be right. Checking whether an answer makes sense is part of modeling.

Most word problems with two unknowns follow this shape: one equation counts *things*, and the other counts their *value* (money, weight, points). Writing a small table with a row for each kind of thing and columns for number, value each, and total value keeps them apart.

### A line and a parabola

Set them equal and solve the quadratic. For $y=x^2$ and $y=x+2$: $x^2-x-2=0$, so $x=2$ or $x=-1$, giving $(2,4)$ and $(-1,1)$. There can be 0, 1, or 2 solutions, and the discriminant tells you which.

```fig y = x² and y = x + 2 agree at two points
view(-3,3.6,-.8,6,420,330)
axes(1); fn(lambda x:x*x,w=3); fn(lambda x:x+2,c="c2",w=3); pt(-1,1,c="ink"); pt(2,4,c="ink"); label(-1.3,1.3,"(−1, 1)",b=True,a="end"); label(2.3,3.8,"(2, 4)",b=True,a="start")
```

### Inequalities

Each inequality shades one side of its line. Use a dashed line for $<$ and $>$, solid for $\le$ and $\ge$. The solutions of the system are where the shading overlaps. Test a point like $(0,0)$ to decide which side to shade.

```fig y ≤ −x + 5 and y > ½x: the overlap is the shaded wedge
view(-3,7,-2,6,400)
axes(1)
poly([(-3,-1.5),(10/3,5/3),(-1,6),(-3,6)],"acc")
fn(lambda x:-x+5); fn(lambda x:.5*x,c="c2",d=True)
```

Why does one test point settle a whole side? The line is where the two sides of the inequality are equal. To go from "less than" to "greater than" you have to pass through "equal", so the answer can change only when you cross the line. Everywhere on one side gives the same answer. If the line passes through $(0,0)$, choose a different test point, such as $(1,0)$.

A **corner** of the overlap is where two boundary lines meet, so you find it by solving those two equations. Problems about the greatest profit or lowest cost always have their answer at a corner, because moving along an edge keeps raising the value or keeps lowering it until the edge ends.

!!! trap "Finish the question"
    You solve for $x$, but the question asks for $x+y$, or for the number of students rather than adults. The value of $x$ is usually one of the wrong options.
---quiz
Q: If $2x+3y=19$ and $4x-y=3$, what is $x+y$?
N: 7
E: From the second, $y=4x-3$. Then $2x+12x-9=19$, so $x=2$, $y=5$, and $x+y=7$.
V: 2*2+3*5==19 and 4*2-5==3
Q: For what value of $k$ does the system $3x-6y=9$ and $x-2y=k$ have infinitely many solutions?
N: 3
E: Dividing the first equation by 3 gives $x-2y=3$. The two are the same line only when $k=3$.
Q: How many points do the graphs of $y=x^2-4x+7$ and $y=2x-2$ share?
* None
*= One
* Two
* Infinitely many
E: $x^2-6x+9=0$ is $(x-3)^2=0$, which has one solution. The line touches the parabola at $(3,4)$.
V: discriminant(x**2-4*x+7-(2*x-2),x)==0
Q: Which point satisfies both $y<2x+1$ and $x+y\ge4$?
* $(0,5)$
* $(1,3)$
*= $(3,2)$
* $(2,1)$
E: $(3,2)$: $2<7$ and $5\ge4$. The point $(1,3)$ fails because $3<3$ is false, so points on a dashed line don't count. $(2,1)$ has a sum of only 3.
Q: Two numbers have a sum of 50, and one is 8 more than twice the other. What is the larger number?
N: 36
E: $n+(2n+8)=50$ gives $n=14$. The larger is $2(14)+8=36$. Stopping at 14 is the trap.
V: 14+36==50 and 2*14+8==36
Q: A student solving by elimination gets $0=-6$ and says "I must have made a mistake." What is the best response?
* The student is right, because a system always has a solution
* The solution is $(0,-6)$
*= If the steps are correct, the system has no solution and the lines are parallel
* If the steps are correct, every point on the line is a solution
E: A false statement with no variables means no pair $(x,y)$ can satisfy both. Graphing the lines would confirm they are parallel.

=== quadratics | Quadratic equations and parabolas
tests: 5165:IB, 5164:II, 5733:III
sum: Factoring, completing the square, and the formula all find where a parabola crosses the x-axis.

The graph of $y=ax^2+bx+c$ is a parabola. It opens up when $a>0$ and down when $a<0$. Its axis of symmetry is $x=-\frac{b}{2a}$, halfway between the zeros. Plug that in to get the vertex, which is the maximum or minimum.

```fig y = x² − 4x + 3: zeros at 1 and 3, vertex halfway between them at (2, −1)
view(-1.5,5.5,-2,5,360)
axes(1); fn(lambda x:x*x-4*x+3); seg(2,-2,2,5,"c2",True,1.5)
pt(1,0); pt(3,0); pt(2,-1,"(2, −1)",dy=36,dx=26); pt(0,3,"(0, 3)",dx=30,dy=6)
```

Why is the axis at $-\frac{b}{2a}$? A parabola is symmetric, so the axis sits halfway between any two points at the same height. In $y=ax^2+bx+c$, the height is $c$ when $x=0$. It is $c$ again when $ax^2+bx=0$, that is, at $x=-\frac ba$. Halfway between 0 and $-\frac ba$ is $-\frac{b}{2a}$.

The size of $a$ sets the width. At one step from the vertex the graph has moved $a$, and at two steps $4a$. So a large $a$ makes a narrow parabola and a small $a$ a wide one.

### Which method to use

1. **Square roots** if there's no $x$ term: $3(x-2)^2=48$ gives $x-2=\pm4$.
2. **Factoring** if it factors quickly: $x^2-4x+3=(x-1)(x-3)=0$. This works because a product is 0 only when one of the factors is 0.
3. **The formula** for everything else: $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$.

!!! ex "One equation, three ways"
    Solve $x^2-6x+5=0$.

    - **Factoring:** $(x-1)(x-5)=0$, so $x=1$ or 5.
    - **Completing the square:** $x^2-6x=-5$. Add 9 to both sides: $(x-3)^2=4$. So $x-3=\pm2$, and $x=5$ or 1.
    - **Formula:** $x=\dfrac{6\pm\sqrt{36-20}}{2}=\dfrac{6\pm4}{2}$, which is 5 or 1.

    All three agree, so choose the quickest. Factoring is fast when the numbers are friendly. If you haven't found the pair in about 20 seconds, use the formula.

Don't forget the $\pm$ when you take a square root. $x^2=16$ asks which numbers have a square of 16, and there are two of them.

**Completing the square** turns $x^2+bx$ into a square by adding $\left(\frac b2\right)^2$. For $x^2-6x+2$: half of $-6$ is $-3$, its square is 9, so it equals $(x-3)^2-9+2=(x-3)^2-7$. Now you can read the vertex, $(3,-7)$. The quadratic formula is this process done once with letters.

```fig Move the small strips around the square and a corner is missing. Fill it and the square is complete.
view(0,12,0,5.2,500)
def sqr(X,full):
    rect(X,1.9,2.4,2.4,"acc",solid=False,rx=0); label(X+1.2,3.1,"x²",b=True,s=18); rect(X+2.4,1.9,1,2.4,"c2",solid=False,rx=0); rect(X,.9,2.4,1,"c2",solid=False,rx=0); label(X+2.9,3.1,"3x",b=True,s=15); label(X+1.2,1.4,"3x",b=True,s=15); label(X+1.2,4.65,"x",b=True); label(X+2.9,4.65,"3",b=True)
sqr(.8,0); poly([(3.2,.9),(4.2,.9),(4.2,1.9),(3.2,1.9)],"bad",False,True); label(3.7,1.4,"?","bad",b=True,s=17); label(2.5,.4,"x² + 6x",b=True,s=16)
arrow(5,2.6,6.6,2.6,"ink",3); label(5.8,3,"+ 9",b=True,s=16,c="c5"); sqr(7.3,1); rect(9.7,.9,1,1,"c5",rx=0); label(10.2,1.4,"9","on",b=True,s=16); label(9,.4,"(x + 3)²",b=True,s=16)
```

### The discriminant

$b^2-4ac$ is the part under the root, so it tells you the kind of solutions before you solve.

| $b^2-4ac$ | Real solutions | Graph |
|---|---|---|
| positive | two (rational if it's a perfect square) | crosses the axis twice |
| zero | one | touches it at the vertex |
| negative | none (two complex) | misses it |

```fig The sign of b² − 4ac counts the crossings
view(0,12,0,4.6,500)
for i,(k,t,u,c) in enumerate(((-.9,"positive","2 real solutions","acc"),(0,"zero","1 real solution","c5"),(.7,"negative","none (2 complex)","c2"))):
    X=2+4*i; seg(X-1.6,2.3,X+1.6,2.3,"ink"); fn(lambda x:2.3+k+1.5*(x-X)**2,X-1.3,X+1.3,c,w=3.5); label(X,.8,t,c=c,b=True,s=15); label(X,.3,u,s=13)
    for s in ((-1,1) if k<0 else (0,) if k==0 else ()): disc(X+s*sqrt(-k/1.5),2.3,.13,"ink")
```

For $ax^2+bx+c=0$ the solutions add to $-\frac ba$ and multiply to $\frac ca$. That's a fast way to check your work.

You can see why by multiplying out $a(x-r)(x-s)=ax^2-a(r+s)x+ars$. Matching this with $ax^2+bx+c$ gives $b=-a(r+s)$ and $c=ars$. For $2x^2-7x+3=0$, the solutions should add to $\frac72$ and multiply to $\frac32$. They are 3 and $\frac12$ ✓.

!!! ex "Projectile"
    A ball's height is $h=-16t^2+64t+80$ feet. The highest point is at $t=-\frac{64}{2(-16)}=2$ seconds, where $h=144$ feet. It lands when $h=0$: $-16(t^2-4t-5)=0$ gives $t=5$ or $t=-1$. Reject $-1$, because time starts at 0.

```fig The ball's height over time. The other zero, t = −1, is before the throw.
view(-1.6,5.8,-22,165,460,270)
axes(1,40,xl="seconds",yl="feet"); fn(lambda t:-16*t*t+64*t+80,0,5,w=3.5); fn(lambda t:-16*t*t+64*t+80,-1,0,"muted",True,2); pt(2,144,c="c2"); pt(0,80,c="c5"); pt(5,0,c="ink"); pt(-1,0,c="bad",hollow=True); label(2,118,"144 ft at 2 s","c2",b=True) ; label(4.75,14,"lands at 5 s",b=True,a="end"); label(.35,68,"starts at 80 ft","c5",b=True,a="start")
```

!!! trap "Set it equal to zero first"
    $(x-2)(x+3)=6$ does *not* mean $x-2=6$ or $x+3=6$. Expand to $x^2+x-12=0$, then factor. Also don't divide $x^2=5x$ by $x$, because that throws away the solution $x=0$.

Why does this only work with 0? Zero is special. If two numbers multiply to 0, one of them has to be 0. But if two numbers multiply to 6, they could be 2 and 3, or 12 and $\frac12$, or endless others. Knowing the product is 6 tells you nothing about either factor alone. Here the real solutions are $x=3$ and $x=-4$, and $(3-2)(3+3)=6$ ✓.

---quiz
Q: What are the solutions of $x^2=5x$?
* $x=5$ only
*= $x=0$ and $x=5$
* $x=0$ and $x=-5$
* $x=\pm\sqrt5$
E: $x^2-5x=x(x-5)=0$. Dividing both sides by $x$ loses the solution 0.
Q: What is the minimum value of $f(x)=2x^2-12x+7$?
N: -11
E: The vertex is at $x=\frac{12}{4}=3$, and $f(3)=18-36+7=-11$. The question asks for the value, not the location.
V: 2*9-36+7==-11
Q: For which values of $k$ does $x^2+kx+9=0$ have no real solutions?
* $k>6$
*= $-6<k<6$
* $k<-6$ or $k>6$
* $k=\pm6$
E: You need $k^2-36<0$, so $k^2<36$, which means $-6<k<6$.
Q: A rock is thrown up from a cliff. Its height is $h=-5t^2+20t+60$ meters. After how many seconds does it hit the ground, where $h=0$?
N: 6
E: $-5(t^2-4t-12)=0$ gives $(t-6)(t+2)=0$. Time can't be negative, so $t=6$.
V: -5*36+120+60==0
Q: The solutions of $2x^2-7x+4=0$ are $r$ and $s$. What is $r+s$?
* $-\frac72$
* $2$
*= $\frac72$
* $7$
E: The sum is $-\frac ba=\frac72$. You don't need to solve the equation.
V: simplify(sum(solve(2*x**2-7*x+4,x))-R(7,2))==0
Q: A student solves $(x-3)(x+1)=12$ by writing "$x-3=12$ or $x+1=12$." What idea has the student misapplied?
* The distributive property
*= The zero product property, which only works when the product is 0
* The commutative property of multiplication
* The square root property
E: If two numbers multiply to 12, neither has to be 12. Only 0 forces one factor to be 0. The correct solutions are $5$ and $-3$.
V: (5-3)*(5+1)==12 and (-3-3)*(-3+1)==12

=== polynomials | Polynomials, zeros, and long-run shape
tests: 5165:IB
sum: Zeros and factors are the same information, and the leading term decides what happens far from the origin.

If $f(c)=0$, then $(x-c)$ is a factor, and the graph meets the $x$-axis at $c$. All three statements say the same thing (the **Factor Theorem**).

It is a special case of the **Remainder Theorem**: when you divide $f(x)$ by $x-c$, the remainder is $f(c)$. So you can find the remainder of $x^3-4x+1$ divided by $x-2$ without dividing: $f(2)=8-8+1=1$.

Here is why the Remainder Theorem is true. Dividing 17 by 5 gives $17=5\cdot3+2$. Dividing a polynomial by $x-c$ works the same way: $f(x)=(x-c)\cdot q(x)+r$. Now put in $x=c$. The first part becomes 0 times something, and all that's left is $f(c)=r$. If that remainder is 0, then $f(x)=(x-c)\cdot q(x)$, so $x-c$ is a factor. That is the Factor Theorem.

### End behavior

Far from zero the leading term outgrows everything else, so look only at its degree and sign.

| Degree | Leading coefficient positive | Negative |
|---|---|---|
| even | up on both sides | down on both sides |
| odd | down on the left, up on the right | up on the left, down on the right |

```fig Even degree: both ends agree. Odd degree: the ends go opposite ways. A minus sign flips everything.
view(0,12,0,4.4,500)
for i,(t,u,g,c) in enumerate((("even, +","up, up",lambda x:x**4-1.6*x*x,"acc"),("even, −","down, down",lambda x:-x**4+1.6*x*x,"c2"),("odd, +","down, up",lambda x:1.1*(x**3-1.1*x),"c5"),("odd, −","up, down",lambda x:-1.1*(x**3-1.1*x),"c3"))):
    X=1.5+3*i; seg(X-1.3,2.7,X+1.3,2.7,"muted",w=1); fn(lambda x:2.7+g(1.13*(x-X)),X-1.25,X+1.25,c,w=3.5); label(X,.85,t,c=c,b=True,s=15); label(X,.35,u,s=13)
    for s in (-1,1): y=g(1.41*s); q=1 if y>0 else -1; arrow(X+1.21*s,2.7+g(1.367*s),X+1.28*s,2.7+y+.15*q,c,3.5)
```

Numbers show how completely the leading term wins. In $f(x)=x^3-100x$, at $x=5$ the second term is larger: $125-500=-375$. At $x=100$, it is $1{,}000{,}000-10{,}000$, and the second term hardly matters. At $x=1000$ it is a hundredth of a percent.

You don't need the table if you remember two shapes. Even degrees behave like $x^2$ and odd degrees like $x^3$. Then a negative leading coefficient flips the picture over.

### Multiplicity

If a factor appears twice, as in $(x-1)^2$, the graph **touches** the axis at 1 and turns back, because a square doesn't change sign. If it appears an odd number of times, the graph **crosses**.

```fig y = 0.4(x + 2)(x − 1)²: crosses at −2, touches at 1
view(-3.6,3.6,-2.2,3,400,230)
axes(1); fn(lambda x:.4*(x+2)*(x-1)**2); pt(-2,0,"crosses",dx=-32); pt(1,0,"touches",dy=34)
```

Look at the signs near the zero. In $0.4(x+2)(x-1)^2$, just left of 1 and just right of 1 the square is positive both times, so $f$ stays on the same side of the axis. Near $-2$, the factor $x+2$ goes from negative to positive, so $f$ changes sign and the graph must cross.

**From graph to equation.** Read each zero, decide whether the graph crosses or touches, and write a factor for each. Then use one more point to find the number in front. If a graph crosses at $-2$, touches at 1, and passes through $(0,0.8)$, then $a(0+2)(0-1)^2=0.8$, so $a=0.4$.

### Finding all the zeros

A degree-$n$ polynomial has exactly $n$ complex zeros, counting repeats. With real coefficients, the non-real ones come in conjugate pairs, so an odd-degree polynomial always has at least one real zero.

For integer coefficients, any rational zero is $\pm\frac{\text{factor of the constant}}{\text{factor of the leading coefficient}}$. Try those, divide by the factor you find, and finish with the quadratic formula.

!!! ex "Full factorization"
    $f(x)=x^3-2x^2-5x+6$. Candidates are $\pm1,\pm2,\pm3,\pm6$. $f(1)=0$, so $x-1$ is a factor. Dividing leaves $x^2-x-6=(x-3)(x+2)$. The zeros are 1, 3, and $-2$. With the graphing calculator you can find a zero quickly by graphing, then divide.

```fig Three zeros, three factors: f(x) = (x + 2)(x − 1)(x − 3)
view(-3.4,4.4,-7,10.5,460,300)
axes(1,2,nums=False); fn(lambda x:x**3-2*x*x-5*x+6,w=3.5)
for x,t,c,dx,a in ((-2,"x + 2","c2",-.25,"end"),(1,"x − 1","c5",.3,"start"),(3,"x − 3","c3",.3,"start")): pt(x,0,c=c); label(x+dx,1,t,c,a=a,b=True,s=15) if x!=3 else label(x+.3,-1.2,t,c,a="start",b=True,s=15)
```

How do you do the division? **Synthetic division** uses only the coefficients. For $x^3-2x^2-5x+6$ divided by $x-1$:

| | $x^3$ | $x^2$ | $x$ | constant |
|---|---|---|---|---|
| coefficients | 1 | $-2$ | $-5$ | 6 |
| add 1 × the previous result | | 1 | $-1$ | $-6$ |
| result | 1 | $-1$ | $-6$ | **0** |

Bring down the 1. Multiply it by 1 and add to $-2$, which gives $-1$. Multiply that by 1 and add to $-5$, which gives $-6$. Multiply that by 1 and add to 6, which gives 0, the remainder. The results $1,-1,-6$ are the coefficients of $x^2-x-6$. If a power is missing, write 0 for it.

!!! trap "Signs"
    A zero at $x=-2$ gives the factor $(x+2)$, not $(x-2)$. And dividing by $x+2$ means evaluating at $-2$.

The reason is that a factor has to be 0 at its zero. At $x=-2$, $x+2=0$ but $x-2=-4$. To check any factor, put the zero in and see that you get 0.

---quiz
Q: What is the remainder when $2x^3-3x^2+5$ is divided by $x+1$?
N: 0
E: Evaluate at $x=-1$: $-2-3+5=0$. So $x+1$ is a factor.
V: 2*(-1)**3-3*(-1)**2+5==0
Q: The polynomial $p$ has degree 5 and real coefficients. Two of its zeros are $2-i$ and $4i$. How many real zeros does it have?
* 0
*= 1
* 2
* 3
E: The conjugates $2+i$ and $-4i$ must also be zeros. That makes four non-real zeros, so exactly one of the five is real.
Q: Which describes the graph of $f(x)=-2x^4+x^3-7$ far from the origin?
* Up on both ends
*= Down on both ends
* Down on the left, up on the right
* Up on the left, down on the right
E: The leading term is $-2x^4$: even degree, negative coefficient.
Q: A polynomial graph crosses the $x$-axis at $-3$, touches it at $2$, and has the smallest possible degree. Which could be its equation?
* $y=(x+3)(x-2)$
*= $y=(x+3)(x-2)^2$
* $y=(x-3)(x+2)^2$
* $y=(x+3)^2(x-2)$
E: Crossing needs an odd power at $-3$, and touching needs an even power at 2.
Q: If $x-2$ is a factor of $x^3+kx-10$, what is $k$?
N: 1
E: $f(2)=8+2k-10=0$, so $k=1$.
V: 8+2*1-10==0
Q: Which identity explains why $25^2-24^2=49$ can be computed mentally?
* $(a-b)^2=a^2-2ab+b^2$
*= $a^2-b^2=(a-b)(a+b)$
* $(a+b)^2=a^2+2ab+b^2$
* $a^3-b^3=(a-b)(a^2+ab+b^2)$
E: $25^2-24^2=(25-24)(25+24)=1\cdot49$. The same idea shows that the difference of consecutive squares is always odd.

=== rational-and-radical-equations | Rational expressions and extraneous solutions
tests: 5165:IB
sum: Clearing a denominator or squaring both sides can create answers that don't work, so check every one.

A rational expression is a fraction with polynomials. Factor first, then cancel common **factors**. Keep track of the values that made the original denominator zero, because they stay excluded even after you cancel.

$$\frac{x^2-x-6}{x^2-9}=\frac{(x-3)(x+2)}{(x-3)(x+3)}=\frac{x+2}{x+3},\qquad x\ne\pm3$$

To add, get a common denominator, as with ordinary fractions: $\frac{2}{x}+\frac{3}{x+1}=\frac{2(x+1)+3x}{x(x+1)}=\frac{5x+2}{x(x+1)}$.

Why does the restriction survive? $\frac{x+2}{x+3}$ is perfectly happy at $x=3$, where it equals $\frac56$. But the original has $\frac{0}{0}$ there, which has no value. The two expressions agree everywhere *except* at 3, so they are equal only if you say "$x\ne3$". Forgetting this is like saying two people have the same address when one of them doesn't have a house.

!!! ex "Subtracting: watch the second numerator"
    $$\frac{5}{x-1}-\frac{x+3}{x(x-1)}=\frac{5x-(x+3)}{x(x-1)}=\frac{4x-3}{x(x-1)}$$
    The minus sign applies to the whole of $x+3$. Writing $5x-x+3$ is the most common error in this kind of problem.

### Graphs

- A factor that cancels makes a **hole**.
- A factor left in the denominator makes a **vertical asymptote**.
- For the **horizontal asymptote**, compare degrees. If the bottom is larger, it's $y=0$. If they are equal, it's the ratio of leading coefficients. If the top is larger, there isn't one.

```fig y = (x + 2)/(x + 3): vertical asymptote x = −3, horizontal asymptote y = 1
view(-8,4,-4,6,380)
axes(1,nums=False); fn(lambda x:(x+2)/(x+3),-8,-3.02); fn(lambda x:(x+2)/(x+3),-2.98,4)
seg(-3,-4,-3,6,"c2",True,1.5); seg(-8,1,4,1,"c2",True,1.5); label(-3.7,-3.4,"x = −3",c="c2",a="end"); label(3,1.5,"y = 1",c="c2")
```

Each feature has a reason.

- **Hole:** near a canceled factor the value settles down, but at that exact point there is $\frac00$, so one point is missing.
- **Vertical asymptote:** the bottom gets close to 0 while the top doesn't. Dividing by a tiny number gives a huge one: $\frac{5}{0.001}=5000$.
- **Horizontal asymptote:** far out, only the leading terms matter. In $\frac{3x^2+1}{2x^2-x}$ the value gets close to $\frac{3x^2}{2x^2}=\frac32$.

A graph can never cross a vertical asymptote, because there is no value there. It *can* cross a horizontal one, which only describes what happens far away.

### Solving equations

Multiply both sides by the common denominator. For $\frac{x}{x-2}=\frac{2}{x-2}+3$, multiplying by $x-2$ gives $x=2+3x-6$, so $x=2$. But $x=2$ makes the original denominators zero. The equation has **no solution**, and 2 is called **extraneous**.

For a radical equation, isolate the root and square: $\sqrt{x+7}=x-5$ becomes $x+7=x^2-10x+25$, so $x^2-11x+18=0$ and $x=9$ or $x=2$. Check: $\sqrt{16}=4$ works, but $\sqrt9=3\ne-3$, so 2 is extraneous.

```fig The line meets the root curve at 9. Squaring lets in the dashed half too, and that's where 2 comes from.
view(-8,13,-6,6.5,480,290)
axes(2,2,nums=False); fn(lambda x:sqrt(x+7),-7,13,w=3.5); fn(lambda x:-sqrt(x+7),-7,13,"muted",True); fn(lambda x:x-5,c="c2",w=3); pt(9,4,c="c5"); pt(2,-3,c="bad",hollow=True)
label(8.6,5.4,"x = 9 works","c5",b=True,a="end"); label(1.3,-5.1,"x = 2 is extraneous","bad",b=True,a="start"); label(-3.4,2.9,"√(x + 7)","acc",b=True); label(5.3,-1.2,"x − 5","c2",b=True,a="start")
```

!!! ex "A shared-work problem"
    Ana paints a room in 6 hours and Ben in 3. How long do they take together?

    1. In one hour Ana paints $\frac16$ of the room and Ben paints $\frac13$.
    2. Together, in one hour, they paint $\frac1t$ of it: $\frac16+\frac13=\frac1t$.
    3. Multiply by $6t$: $t+2t=6$, so $t=2$ hours.

    Adding the times (9 hours) or averaging them (4.5) can't be right, because Ben alone needs only 3. Rates add, and times don't.

### Why extra answers appear

Squaring isn't reversible. $3\ne-3$, yet $3^2=(-3)^2$. So the squared equation accepts solutions of $\sqrt{x+7}=-(x-5)$ as well. In the same way, multiplying by $x-2$ is multiplying by 0 when $x=2$, and $0=0$ is always true. Your steps show that *if* there is a solution, it is in your list. Checking tells you which ones really are.

!!! trap "Rational inequalities"
    Don't multiply $\frac{x-1}{x+2}>0$ by $x+2$, because you don't know its sign. Find where the top and bottom are zero ($1$ and $-2$) and test a number in each interval: the answer is $x<-2$ or $x>1$.

```fig Signs of (x − 1)/(x + 2): the top changes sign at 1, the bottom at −2
view(-6.5,5.5,-1,4.5,480,220)
def row(y,t,z,s):
    label(-6.4,y,t,a="start",b=True)
    for k,x in enumerate((-3.2,-.5,2.8)): label(x,y,s[k],"c5" if s[k]=="+" else "bad",b=True,s=20)
row(3.9,"x − 1",1,"−−+"); row(3,"x + 2",-2,"−++"); seg(-6.4,2.5,5,2.5,"muted",w=1); row(2,"quotient",0,"+−+")
seg(-2,.3,-2,4.3,"muted",True,1.5); seg(1,.3,1,4.3,"muted",True,1.5); nl(0,-4,4); seg(-4.5,0,-2,0,"c5",w=6); seg(1,0,4.5,0,"c5",w=6); pt(-2,0,c="c5",hollow=True); pt(1,0,c="c5",hollow=True)
```

The sign problem has a simple cause. Multiplying an inequality by a negative number flips it. But $x+2$ is negative for some values of $x$ and positive for others, so you would have to flip for some and not for others. A sign chart avoids this. The fraction can only change sign where its top or bottom is 0, so one test value settles each interval.

---quiz
Q: What is the solution set of $\sqrt{2x+3}=x$?
* $\{-1,3\}$
*= $\{3\}$
* $\{-1\}$
* No solution
E: Squaring gives $x^2-2x-3=0$, so $x=3$ or $-1$. Check $-1$: $\sqrt1=1\ne-1$, so it is extraneous.
V: solveset(sqrt(2*x+3)-x,x,S.Reals)==FiniteSet(3)
Q: The graph of $y=\dfrac{x^2-4}{x^2-x-2}$ has a hole at which $x$-value?
N: 2
E: $\frac{(x-2)(x+2)}{(x-2)(x+1)}$. The factor $x-2$ cancels, so there is a hole at 2. The factor $x+1$ stays, so $x=-1$ is an asymptote.
V: cancel((x**2-4)/(x**2-x-2))==(x+2)/(x+1)
Q: What is the horizontal asymptote of $y=\dfrac{6x^2-x}{2x^2+5}$?
* $y=0$
*= $y=3$
* $y=6$
* There is none
E: The degrees are equal, so it is the ratio of leading coefficients, $\frac62=3$.
V: limit((6*x**2-x)/(2*x**2+5),x,oo)==3
Q: Which is equal to $\dfrac{1}{x-1}-\dfrac{1}{x+1}$?
* $0$
* $\dfrac{-2}{x^2-1}$
*= $\dfrac{2}{x^2-1}$
* $\dfrac{2x}{x^2-1}$
E: $\frac{(x+1)-(x-1)}{(x-1)(x+1)}=\frac{2}{x^2-1}$. Forgetting to distribute the minus sign gives $\frac{0}{\ldots}$.
V: simplify(1/(x-1)-1/(x+1)-2/(x**2-1))==0
Q: Why must solutions to $\sqrt{x+5}=x-1$ be checked in the original equation?
* Because $x+5$ could be negative for real $x$
*= Because squaring both sides can turn a false equation into a true one
* Because a square root always has two values
* Because quadratics always have two solutions
E: Squaring makes $a=b$ and $a=-b$ look the same. The symbol $\sqrt{\ }$ means only the nonnegative root, so the third option is false.
Q: Ana can paint a room in 6 hours and Ben can paint it in 3. Working together, how many hours do they take?
N: 2
E: In one hour they do $\frac16+\frac13=\frac12$ of the room, so it takes 2 hours. The answer must be less than 3, since Ben alone takes 3.
V: 1/(R(1,6)+R(1,3))==2
