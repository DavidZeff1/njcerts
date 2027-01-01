=== functions | Functions, domain, and range
tests: 5165:IIA, 5164:III
sum: A function gives exactly one output for each input. The domain is what may go in, and the range is what comes out.

A vending machine is a function if pressing B4 always gives the same snack. Two buttons may give the same snack, but one button can't give two different ones. That is why the **vertical line test** works: a vertical line that hits a graph twice shows one input with two outputs.

```fig Left is a function: each button gives one snack. Right isn't: B4 could give two.
view(0,12,0,4.6,500)
for X,E,c in ((.6,((0,0),(1,0),(2,2)),"acc"),(6.8,((0,0),(1,1),(1,2),(2,2)),"bad")):
    for k,t in enumerate(("A1","B4","C2")): chip(X+.5,3.9-1.2*k,t,"ink",14)
    for k,t in enumerate(("chips","nuts","gum")): label(X+3.3,3.9-1.2*k,t,a="start",b=True,s=15)
    for a,b in E: arrow(X+1.05,3.9-1.2*a,X+3.15,3.9-1.2*b,c,2.5)
label(2.6,.4,"one arrow out of each","acc",b=True); label(8.8,.4,"two arrows out of B4","bad",b=True)
```

$f(3)$ means the output when the input is 3. It is not $f$ times 3. $f(x+h)$ means put $x+h$ in every place where $x$ was: for $f(x)=x^2-x$, $f(x+h)=(x+h)^2-(x+h)$.

```fig The vertical line test: hit twice means one input with two outputs
view(0,12,0,4.2,500)
for X,c in ((3,"acc"),(9,"c2")): seg(X-2.2,.9,X+2.2,.9); seg(X-2.2 if X==3 else X-1.4,.5,X-2.2 if X==3 else X-1.4,4)
fn(lambda x:1+.55*(x-3)**2,.7,5.3,"acc",w=3.5); seg(4.3,.5,4.3,4,"muted",True); disc(4.3,1+.55*1.69,.14,"ink"); label(3,.25,"function: one hit",b=True)
curve([(10.9,3.8),(9.4,3.2),(8.2,2.4),(9.4,1.6),(10.9,1)],"c2",3.5); seg(9.9,.5,9.9,4,"muted",True); disc(9.9,3.44,.14,"bad"); disc(9.9,1.37,.14,"bad"); label(9,.25,"not a function: two hits","bad",b=True)
```

### Finding a domain

Start with all real numbers and remove whatever breaks:

- a denominator of 0: $\frac{1}{x-4}$ excludes 4
- a negative under an even root: $\sqrt{2x-6}$ needs $x\ge3$
- a logarithm of zero or a negative: $\ln(5-x)$ needs $x<5$
- anything the situation rules out: you can't sell $-3$ or 2.5 tickets

### Finding a range

Look at which $y$-values the graph reaches. For $f(x)=(x-1)^2-4$, the square is at least 0, so the range is $y\ge-4$. For $f(x)=\frac1{x}$, no input gives 0, so the range is all $y\ne0$.

```fig Domain −2 ≤ x < 4 and range −1 ≤ y ≤ 3
view(-4,6,-2.4,4.4,400)
axes(1); fn(lambda x:3-(x+2)**2*.25 if x<2 else -1+(x-2)*1.0,-2,4,c="acc")
pt(-2,3); pt(4,1,hollow=True); pt(2,-1)
```

An open circle means the point is left out. In the graph above, 4 is not in the domain. The value $y=1$ is still in the range, because the curve reaches it somewhere else.

### Piecewise functions

Different rules apply on different intervals. Decide which interval the input is in, then use only that rule. Absolute value is one: $|x|$ is $-x$ when $x<0$ and $x$ when $x\ge0$.

```fig |x| is two rules joined at 0: −x on the left, x on the right
view(-4,4,-.8,4,420)
axes(1,nums=False); fn(lambda x:-x,-4,0,"c2",w=4); fn(lambda x:x,0,4,"acc",w=4); pt(0,0,c="ink"); label(-2.1,3.1,"−x","c2",b=True,s=18); label(2.1,3.1,"x","acc",b=True,s=18); label(-2,-.45,"x < 0","c2",b=True); label(2,-.45,"x ≥ 0","acc",b=True)
```

!!! trap "Function of what?"
    "Is $y$ a function of $x$?" and "is $x$ a function of $y$?" are different questions. For $y=x^2$, each $x$ gives one $y$, so $y$ is a function of $x$. But $y=4$ comes from both 2 and $-2$, so $x$ is not a function of $y$.
---quiz
Q: What is the domain of $f(x)=\dfrac{\sqrt{x+3}}{x-2}$?
* $x\ne2$
* $x\ge-3$
*= $x\ge-3$ and $x\ne2$
* $x>2$
E: The root needs $x+3\ge0$, and the denominator can't be 0. Both conditions apply.
Q: If $f(x)=2x^2-3x$, what is $f(-2)$?
N: 14
E: $2(4)-3(-2)=8+6=14$.
V: 2*4+6==14
Q: Which set of ordered pairs does not represent $y$ as a function of $x$?
* $\{(1,4),(2,4),(3,4)\}$
* $\{(0,1),(1,2),(2,4)\}$
*= $\{(1,2),(1,3),(2,5)\}$
* $\{(-1,1),(1,1),(0,0)\}$
E: The input 1 is paired with both 2 and 3. Repeated outputs are fine.
Q: What is the range of $g(x)=5-|x+2|$?
* $y\ge5$
*= $y\le5$
* $y\le-2$
* All real numbers
E: $|x+2|\ge0$, so subtracting it from 5 never gives more than 5.
Q: A taxi charges \$4 for up to 1 mile and \$2.50 for each additional mile or part of a mile. What is the cost of a 3.2-mile ride, in dollars?
N: 11.5
E: Beyond the first mile there are 2.2 miles, which counts as 3 parts. $4+3(2.50)=11.50$. This is a step function.
V: 4+3*R(5,2)==R(23,2)
Q: A student says $f(x+2)=f(x)+2$ for every function. Which function is a counterexample?
* $f(x)=x$
* $f(x)=x+7$
*= $f(x)=3x$
* $f(x)=x-1$
E: For $f(x)=3x$, $f(x+2)=3x+6$, but $f(x)+2=3x+2$. The others all have slope 1, so the claim happens to be true for them, and they would reinforce the misconception.

=== function-behavior | Reading how a function behaves
tests: 5165:IIA, 5164:III
sum: Where a graph rises, falls, turns, and crosses, and how fast it changes on average.

Describe behavior using $x$-intervals, not $y$-values. "Increasing on $(1,4)$" means that as $x$ goes from 1 to 4 the graph goes up.

```fig Reading a graph
view(-3,6,-3,5,440)
axes(1); fn(lambda x:.25*(x+2)*(x-1)*(x-4)*.8)
pt(-2,0,"zero",dx=-26); pt(1,0,"zero",dx=18); pt(4,0,"zero",dx=-20); pt(-.732,2.08,"local max"); pt(2.732,-2.08,"local min",dy=36)
```

Here the function increases until about $x=-0.7$, decreases until about $x=2.7$, and then increases. It is **positive** between $-2$ and 1 and after 4. Increasing and positive are different ideas: at $x=3.5$ the graph is rising but still below the axis.

### Average rate of change

This is the slope of the line between two points on the graph:

$$\frac{f(b)-f(a)}{b-a}$$

For a line it's the same everywhere. For a curve it depends on the interval. With $f(x)=x^2$, from 1 to 3 it is $\frac{9-1}{2}=4$, and from 3 to 5 it is $\frac{25-9}{2}=8$. If $f$ is a distance and $x$ is time, the average rate of change is the average speed. Calculus asks what happens as the interval shrinks to a point.

```fig On x², the same step of 2 climbs 8 and then 16, so the average rate doubles from 4 to 8
view(-.6,6.6,-4,27,440,300)
axes(1,5); fn(lambda x:x*x,0,5.2,w=3); seg(1,1,3,9,"c2",w=3.5); seg(3,9,5,25,"c5",w=3.5); [pt(x,x*x,c="ink") for x in (1,3,5)]
seg(1,1,3,1,"c2",True); seg(3,1,3,9,"c2",True); seg(3,9,5,9,"c5",True); seg(5,9,5,25,"c5",True); label(3.15,5,"rise 8: slope 4","c2",a="start",b=True); label(5.1,16,"rise 16:","c5",a="start",b=True); label(5.1,13.8,"slope 8","c5",a="start",b=True)
```

### Symmetry

- **Even:** $f(-x)=f(x)$, a mirror image in the $y$-axis. Example: $x^2$, $\cos x$.
- **Odd:** $f(-x)=-f(x)$, unchanged by a half turn about the origin. Example: $x^3$, $\sin x$.
- Most functions are neither. Test by substituting $-x$ and simplifying.

```fig Even folds onto itself across the y-axis. Odd fits after a half turn.
view(0,12,0,4.6,500)
for X in (3,9): seg(X-2.3,2.6,X+2.3,2.6,"muted",w=1); seg(X,.9,X,4.5,"muted",w=1)
fn(lambda x:2.6+.5*(x-3)**2-.6,1,5,"acc",w=3.5); disc(1.6,2.98,.14,"c2"); disc(4.4,2.98,.14,"c2"); seg(1.6,2.98,4.4,2.98,"c2",True); label(3,.4,"even: x², cos x",b=True,s=15)
fn(lambda x:2.6+.35*(x-9)**3,7.25,10.75,"c5",w=3.5); disc(10.4,2.6+.35*2.744,.14,"c2"); disc(7.6,2.6-.35*2.744,.14,"c2"); seg(7.6,1.64,10.4,3.56,"c2",True); disc(9,2.6,.1,"ink"); label(9,.4,"odd: x³, sin x",b=True,s=15)
```

### Graphs that tell a story

On a distance–time graph, steepness is speed, a flat part means stopped, and a downward slope means coming back. Students often read the graph as a picture of the road, and think a rising line means going uphill. That misconception is a favorite for teaching questions.

```fig A walk to the shop and back. The steeper the line, the faster the walk.
view(-.8,10.6,-.6,5.2,480)
axes(1,nums=False,xl="time",yl="distance from home")
for a,b,c in (((0,0),(3,2),"acc"),((3,2),(4,4),"c2"),((4,4),(7,4),"muted"),((7,4),(10,0),"c5")): seg(*a,*b,c,w=4.5)
label(1.9,.6,"slow","acc",b=True,a="start"); label(3.75,2.9,"fast","c2",b=True,a="start"); label(5.5,4.35,"stopped",b=True); label(8.75,2.5,"coming back","c5",b=True,a="start",s=13)
```

!!! trap "Which axis?"
    "What is the maximum?" asks for a $y$-value. "Where is the maximum?" asks for an $x$-value.
---quiz
Q: What is the average rate of change of $f(x)=x^3-2x$ from $x=1$ to $x=3$?
N: 11
E: $f(3)=21$ and $f(1)=-1$, so $\frac{21-(-1)}{2}=11$.
V: R((27-6)-(1-2),2)==11
Q: Which function is odd?
* $f(x)=x^3+1$
* $f(x)=x^2+x$
*= $f(x)=x^3-4x$
* $f(x)=|x|$
E: $f(-x)=-x^3+4x=-f(x)$. Adding a constant, as in the first option, breaks the symmetry about the origin.
Q: A distance-from-home graph rises steadily for 10 minutes, is flat for 5 minutes, then falls steeply to zero in 4 minutes. Which story fits?
* A person walks up a hill, along the top, and down the other side
*= A person walks away from home, stops, and returns home faster than they left
* A person walks away from home, stops, and keeps walking away faster
* A person speeds up, travels at constant speed, and slows down
E: The vertical axis is distance from home, so falling to zero means coming home. The steeper slope means a higher speed. The first option reads the graph as a picture.
Q: The table shows $x$: 0, 2, 4, 6 and $f(x)$: 5, 9, 11, 12. Which statement is supported?
* $f$ is increasing at a constant rate
*= $f$ is increasing, and its average rate of change is decreasing
* $f$ is decreasing
* $f$ is increasing, and its average rate of change is increasing
E: The outputs rise by 4, then 2, then 1 over equal steps, so it goes up more and more slowly.
Q: Over which interval is $f(x)=-(x-2)^2+9$ both positive and decreasing?
* $(-1,2)$
*= $(2,5)$
* $(5,\infty)$
* $(-1,5)$
E: The zeros are $-1$ and 5, and the maximum is at 2. It is positive on $(-1,5)$ and decreasing for $x>2$.
V: solveset(-(x-2)**2+9,x)==FiniteSet(-1,5)

=== transformations-of-functions | Transformations, compositions, and inverses
tests: 5165:IIA
sum: Changes outside the function move the graph the way you expect, and changes inside do the opposite.

Start with the graph of $y=f(x)$.

| Change | Effect |
|---|---|
| $f(x)+k$ | up $k$ |
| $f(x-h)$ | **right** $h$ |
| $a\,f(x)$ | stretch vertically by $a$ |
| $f(bx)$ | **shrink** horizontally by $b$ |
| $-f(x)$ | reflect across the $x$-axis |
| $f(-x)$ | reflect across the $y$-axis |

Inside changes seem backwards because they change the input before $f$ sees it. In $f(x-3)$, you need $x=3$ to feed $f$ a 0. Whatever used to happen at 0 now happens at 3, so the graph moves right.

```fig y = x² and y = (x − 3)² − 2
view(-3,6.5,-3,6,400)
axes(1); fn(lambda x:x*x,c="muted",d=True); fn(lambda x:(x-3)**2-2); pt(0,0,c="muted"); pt(3,-2,"(3, −2)",dy=36)
```

```fig Outside numbers move the height. Inside numbers work on x, so they look backwards.
view(0,12,0,7.6,500)
g=lambda x:1.5*max(0,1-abs(x)) 
T=(("f(x) + 2","up 2",lambda x:g(x)+1,"acc"),("f(x − 3)","right 3",lambda x:g(x-1.1),"c2"),("2f(x)","twice as tall",lambda x:1.75*g(x),"c5"),("f(2x)","half as wide",lambda x:g(2*x),"c3"),("−f(x)","upside down",lambda x:-g(x),"acc"),("f(−x + 1)","mirror left–right",None,"c2"))
for i,(t,u,h,c) in enumerate(T[:5]):
    X,Y=(2+4*i,4.9) if i<3 else (4+4*(i-3),1.35+(.9 if i==4 else 0)*.5)
    seg(X-1.7,Y,X+1.9,Y,"muted",w=1); seg(X,Y-.3,X,Y+2.4,"muted",w=1); fn(lambda x:Y+g(x-X),X-1.6,X+1.6,"muted",True); fn(lambda x:Y+h(x-X),X-1.6,X+2.15,c,w=3.5) if i==1 else fn(lambda x:Y+h(x-X),X-1.6,X+1.6,c,w=3.5)
    B=Y-.65; a=1.55 if i==4 else .95
    label(X-a,B,t,c,b=True,s=14); label(X+a,B,u,s=12)
```

### Composition

$(f\circ g)(x)=f(g(x))$ means do $g$ first, then $f$. Order matters. If $f(x)=x^2$ and $g(x)=x+1$, then $f(g(x))=(x+1)^2$ but $g(f(x))=x^2+1$.

For the domain of $f(g(x))$, $x$ must be allowed in $g$, and $g(x)$ must be allowed in $f$.

```fig Same two machines, different order, different result
view(0,12,0,4,500)
for y,a,b,m,e,ca,cb in ((2.4,"g: add 1","f: square","4","16","acc","c2"),(.5,"f: square","g: add 1","9","10","c2","acc")):
    label(.5,y+.5,"3",b=True,s=18); arrow(.9,y+.5,1.9,y+.5,"ink"); box(2,y,2.6,1,a,ca); arrow(4.7,y+.5,5.5,y+.5,"ink"); label(6,y+.5,m,b=True,s=18); arrow(6.4,y+.5,7.2,y+.5,"ink"); box(7.3,y,2.6,1,b,cb); arrow(10,y+.5,10.9,y+.5,"ink"); label(11.4,y+.5,e,b=True,s=18)
label(6,3.75,"f(g(3)) = 16",b=True); label(6,1.85,"g(f(3)) = 10",b=True)
```

### Inverses

An inverse undoes the function: $f^{-1}(f(x))=x$. To find one, write $y=f(x)$, swap $x$ and $y$, and solve for $y$. For $f(x)=\frac{2x-1}{3}$: $x=\frac{2y-1}{3}$ gives $y=\frac{3x+1}{2}$.

Swapping $x$ and $y$ reflects the graph across the line $y=x$. It also swaps the domain and range. A function has an inverse function only if it is **one-to-one**, which means every horizontal line hits it at most once. $x^2$ fails, so we limit it to $x\ge0$ before calling $\sqrt x$ its inverse.

```fig Swap the coordinates and every point jumps across the line y = x
view(-.8,5,-.8,5,360)
axes(1); seg(-.5,-.5,4.8,4.8,"muted",True); fn(lambda x:x*x,0,2.2,w=3.5); fn(lambda x:sqrt(x),0,4.9,"c2",w=3.5); pt(2,4,c="acc"); pt(4,2,c="c2"); seg(2.1,3.9,3.9,2.1,"ink",True,1.5)
label(1.85,4.4,"(2, 4)","acc",b=True,a="end"); label(4.1,1.6,"(4, 2)","c2",b=True); label(1,3,"x², x ≥ 0","acc",b=True); label(3.2,1.25,"√x","c2",b=True,s=16)
```

!!! trap "Notation"
    $f^{-1}(x)$ is the inverse function, not $\frac{1}{f(x)}$. If $f(x)=2x$, then $f^{-1}(x)=\frac x2$, while $\frac1{f(x)}=\frac{1}{2x}$.

!!! trap "Factor before reading a shift"
    $f(2x-6)$ is $f(2(x-3))$, so the shift is 3 to the right, not 6.
---quiz
Q: The graph of $y=f(x)$ passes through $(4,-2)$. Which point must be on $y=f(x+1)+5$?
* $(5,3)$
*= $(3,3)$
* $(3,-7)$
* $(5,-7)$
E: You need $x+1=4$, so $x=3$. Then $y=-2+5=3$.
Q: If $f(x)=\sqrt{x}$ and $g(x)=x-5$, what is the domain of $f(g(x))$?
* $x\ge0$
*= $x\ge5$
* $x\ge-5$
* All real numbers
E: $f(g(x))=\sqrt{x-5}$ needs $x\ge5$. For $g(f(x))=\sqrt x-5$, the domain would be $x\ge0$.
Q: If $f(x)=\dfrac{x+4}{3}$, what is $f^{-1}(2)$?
N: 2
E: Find the input that gives 2: $\frac{x+4}{3}=2$ means $x=2$. In general $f^{-1}(x)=3x-4$.
V: 3*2-4==2
Q: Which describes how to get $y=-\sqrt{x+2}$ from $y=\sqrt x$?
*= Shift left 2 and reflect across the $x$-axis
* Shift right 2 and reflect across the $x$-axis
* Shift left 2 and reflect across the $y$-axis
* Shift down 2 and reflect across the $y$-axis
E: The $+2$ inside shifts left. The negative outside changes the sign of every output, which reflects across the $x$-axis.
Q: If $f(x)=x^2+1$ and $g(x)=2x-3$, what is $f(g(4))$?
N: 26
E: $g(4)=5$, then $f(5)=26$. Doing $f$ first gives $g(17)=31$, the reversed answer.
V: 5**2+1==26
Q: Which function has an inverse that is also a function on its whole domain?
* $f(x)=x^2-4$
* $f(x)=|x|$
*= $f(x)=x^3+2$
* $f(x)=\cos x$
E: $x^3+2$ is always increasing, so each output comes from only one input. The others repeat outputs.

=== function-models | Linear, quadratic, and exponential models
tests: 5165:IIA, 5164:III
sum: Equal differences mean linear, equal second differences mean quadratic, and equal ratios mean exponential.

With inputs going up in equal steps, look at the outputs:

| $x$ | 0 | 1 | 2 | 3 | Pattern |
|---|---|---|---|---|---|
| Linear | 5 | 8 | 11 | 14 | add 3 each time |
| Quadratic | 5 | 6 | 9 | 14 | differences 1, 3, 5 go up by 2 |
| Exponential | 5 | 10 | 20 | 40 | multiply by 2 each time |

A linear function changes by the same **amount** per step. An exponential one changes by the same **percent** per step. That is the key phrase in word problems: "grows by 30 people a year" is linear, and "grows by 3% a year" is exponential.

```fig 10x, x², and 2ˣ: the exponential passes the others in the end
view(0,9,0,110,420,270)
axes(1,20); fn(lambda x:10*x,c="c3"); fn(lambda x:x*x,c="c2"); fn(lambda x:2**x)
label(8.4,92,"10x",c="c3"); label(8.6,62,"x²",c="c2"); label(6.1,84,"2ˣ",c="acc")
```

```fig Adding 3 each time makes even steps. Multiplying by 2 makes steps that keep growing.
view(0,12,-.5,5.2,500)
bars(.6,0,[5,8,11,14],1,.25,.1,"acc",("0","1","2","3")); bars(6.6,0,[5,10,20,40],1,.25,.1,"c2",("0","1","2","3"))
label(3,3.4,"linear: + 3","acc",b=True,s=16); label(8.1,3.4,"exponential: × 2","c2",b=True,s=16)
```

Any growing exponential eventually passes any polynomial, no matter how small it starts, because its increases keep growing in proportion to its size.

### Exponential models

$$y=a\cdot b^t$$

$a$ is the starting amount and $b$ is the multiplier per step. For growth at rate $r$, $b=1+r$. For decay, $b=1-r$. So $y=800(0.93)^t$ starts at 800 and loses 7% each step, not 93%.

- **Compound interest:** $A=P\left(1+\frac rn\right)^{nt}$ for $n$ times a year, or $A=Pe^{rt}$ if it is continuous.
- **Half-life:** $A=A_0\left(\frac12\right)^{t/h}$. After $t$ years you have been through $\frac th$ half-lives.

```fig Half-life: every equal step of time removes half of what is left
view(-.35,4.5,-12,112,460,250)
axes(1,25,nums=False,xl="",yl=""); fn(lambda x:100*.5**x,0,4.4,w=3.5)
label(2.7,92,"percent left after each half-life",b=True)
for k in range(5): v=100*.5**k; (seg(k,0,k,v,"c2",True) if k else None); pt(k,v,c="c2"); label(k+.08,v+7,f"{v:g}%",a="start",b=True); label(k if k else .1,-7,k,"muted",s=12)
```

!!! ex "Build a model from two points"
    A culture has 300 cells at hour 0 and 2400 at hour 3. Exponential: $300b^3=2400$, so $b^3=8$ and $b=2$. The model is $y=300\cdot2^t$. Linear: the slope is 700 per hour, so $y=300+700t$. At hour 5 they predict 9600 and 3800. The choice of model matters most when you go beyond your data.

!!! trap "Doubling every 3 hours"
    That is $y=a\cdot2^{t/3}$, not $a\cdot2^{3t}$. Check by putting in $t=3$: you should get exactly $2a$.
---quiz
Q: The table shows $x$: 0, 1, 2, 3 and $y$: 4, 6, 9, 13.5. Which type of function fits?
* Linear
* Quadratic
*= Exponential
* None of these
E: Each output is 1.5 times the one before. The differences 2, 3, 4.5 aren't constant.
Q: A car worth \$24,000 loses 15% of its value each year. Which expression gives its value after $t$ years?
* $24000(0.15)^t$
*= $24000(0.85)^t$
* $24000(1.15)^t$
* $24000-0.15t$
E: Losing 15% leaves 85% each year, so the multiplier is 0.85.
Q: A substance has a half-life of 8 days. What fraction of it is left after 24 days?
N: 1/8
E: 24 days is 3 half-lives, and $\left(\frac12\right)^3=\frac18$.
V: R(1,2)**3==R(1,8)
Q: Which situation is best modeled by a linear function?
* The number of bacteria that double every hour
* The area of a square as its side length increases
*= The cost of a gym with a \$30 joining fee and \$20 a month
* The balance of an account earning 2% a year, compounded
E: The cost rises by the same amount, \$20, every month. Doubling and percent growth are exponential, and area is quadratic.
Q: A population is $P=500\cdot2^{t/6}$, where $t$ is in years. How often does it double?
* Every 2 years
* Every 3 years
*= Every 6 years
* Every 12 years
E: The exponent goes up by 1 each time $t$ goes up by 6.
Q: A student says that $f(x)=1000x$ will always be greater than $g(x)=2^x$ for $x>1$ because 1000 is so much bigger than 2. Which value of $x$ gives a counterexample?
* 5
* 10
* 13
*= 14
E: $2^{14}=16384$ and $1000\cdot14=14000$. At 13, $8192<13000$. Exponential growth always overtakes linear growth.
V: 2**14>14000 and 2**13<13000

=== sequences | Sequences and series
tests: 5165:IIA, 5164:III
sum: An arithmetic sequence is a linear function on the counting numbers, and a geometric one is an exponential function.

**Arithmetic:** add the same $d$ each time. To reach term $n$ from term 1 you take $n-1$ steps, so

$$a_n=a_1+(n-1)d$$

**Geometric:** multiply by the same $r$ each time.

$$a_n=a_1\,r^{\,n-1}$$

The $n-1$ is there because the first term has had no steps yet. Forgetting it gives an answer that is one step too far.

### Two ways to define a sequence

- **Explicit:** jumps straight to term $n$. $a_n=5+3(n-1)$.
- **Recursive:** gives the start and how to get the next one. $a_1=5,\ a_n=a_{n-1}+3$.

A recursive rule without a starting value isn't complete.

### Adding the terms

Arithmetic: pair the first with the last. Every pair has the same total, so the sum is the number of terms times the average of the ends:

$$S_n=\frac{n(a_1+a_n)}{2}$$

So $1+2+\cdots+100=\frac{100(101)}{2}=5050$.

```fig Two copies of 1 + 2 + 3 + 4 + 5 make a 5 by 6 rectangle, so one copy is half of 30
view(0,12,0,4.4,480)
def st(x,y,n,c,up):
    for i in range(n):
        for j in range(i+1 if up else n-i): rect(x+.6*i,y+.6*((n+1)-1-j if not up else j),.56,.56,c,rx=2)
st(.4,.7,5,"acc",True); label(4.4,2.3,"× 2 =",b=True,s=17); st(6,.7,5,"acc",True)
for i in range(5):
    for j in range(i+1,6): rect(6+.6*i,.7+.6*j,.56,.56,"c2",rx=2)
label(1.9,.3,"15",b=True,s=15); label(7.5,.3,"5 wide",b=True); label(9.3,2.5,"5 + 1 = 6 tall",a="start",b=True)
```

Geometric: $S_n=\dfrac{a_1(1-r^n)}{1-r}$. If $|r|<1$, the terms shrink fast enough that the infinite sum settles at $\dfrac{a_1}{1-r}$. For example $1+\frac12+\frac14+\cdots=2$. If $|r|\ge1$ there's no finite sum.

```fig Each new piece fills half the space that's left, so the total closes in on 2 and never passes it
view(0,12,0,4.6,480)
x,y,w,h=1,1,3.3,3.3; rect(x,y,w,h,"acc",line="bg",rx=0); label(x+w/2,y+h/2,"1","on",b=True,s=20); x=4.3
C=("c2","c5","c3","acc","c2","c5"); N=("1/2","1/4","1/8","1/16","","")
for k in range(6):
    if k%2==0: rect(x,y,w,h/2,C[k],line="bg",rx=0); label(x+w/2,y+h/4,N[k],"on",b=True,s=18-3*k//1 if k<4 else 8); y+=h/2; h/=2
    else: rect(x,y,w/2,h,C[k],line="bg",rx=0); label(x+w/4,y+h/2,N[k],"on",b=True,s=(16 if k==1 else 9)); x+=w/2; w/=2
poly([(4.3,1),(7.6,1),(7.6,4.3),(4.3,4.3)],"ink",False); lines(8,2.9,["1 + 1/2 = 1.5","+ 1/4 = 1.75","+ 1/8 = 1.875","+ 1/16 = 1.9375"],a="start",b=True,s=14,gap=1.6); label(4.3,.5,"all of it fits in an area of 2",b=True)
```

!!! ex "Growing patterns"
    A row of 1 square takes 4 toothpicks, 2 squares take 7, and 3 take 10. Each new square shares a side, so it adds 3. The rule is $4+3(n-1)=3n+1$. Another student might see $n$ squares with 4 sides, less the $n-1$ shared ones: $4n-(n-1)$. Both are correct, and showing they're equal is a good use of algebra.

```fig Every new square adds 3 toothpicks (orange), because one side is already there
view(0,12,-.9,1.9,480)
for x0,n in ((.4,1),(3,2),(7.2,3)):
    for i in range(n):
        x=x0+1.3*i; c="c2" if i else "acc"
        for a in ((x+.08,1.3,x+1.22,1.3),(x+.08,0,x+1.22,0),(x+1.3,.08,x+1.3,1.22)): seg(*a,c,w=5)
    seg(x0,.08,x0,1.22,"acc",w=5); label(x0+.65*n,-.5,("4","4 + 3 = 7","4 + 3 + 3 = 10")[n-1],b=True,s=15)
```

!!! trap "Counting terms"
    From 12 to 50 in steps of 2 there are $\frac{50-12}{2}+1=20$ terms, not 19. Count the steps, then add 1 for the starting term.
---quiz
Q: What is the 20th term of 7, 11, 15, 19, …?
N: 83
E: $7+19(4)=83$. Using 20 steps instead of 19 gives 87.
V: 7+19*4==83
Q: The 3rd term of a geometric sequence is 12 and the 6th is 96. What is the first term?
N: 3
E: Three steps multiply by 8, so $r=2$. Go back two steps from 12: $12\div4=3$.
V: 3*2**2==12 and 3*2**5==96
Q: What is the sum of the infinite series $18+6+2+\frac23+\cdots$?
N: 27
E: $r=\frac13$, so the sum is $\frac{18}{1-\frac13}=\frac{18}{2/3}=27$.
V: 18/(1-R(1,3))==27
Q: A theater has 15 seats in the first row, and each row has 2 more than the one before. How many seats are in the first 12 rows?
N: 312
E: Row 12 has $15+11(2)=37$. The sum is $\frac{12(15+37)}{2}=312$.
V: R(12*(15+37),2)==312
Q: Which recursive rule matches $a_n=6\cdot3^{\,n-1}$?
* $a_1=3,\ a_n=6a_{n-1}$
*= $a_1=6,\ a_n=3a_{n-1}$
* $a_1=6,\ a_n=a_{n-1}+3$
* $a_1=18,\ a_n=3a_{n-1}$
E: At $n=1$ the value is 6, and each step multiplies by 3.
Q: An arithmetic sequence can be seen as a function. What is its domain?
* All real numbers
* All positive real numbers
*= The positive integers
* The set of its terms
E: There is a first term and a second term, but no 1.5th term. The graph is separate dots on a line, not the whole line.

=== logarithms | Logarithms and exponential equations
tests: 5165:IIA
sum: A logarithm is an exponent. $\log_b x$ asks what power of $b$ gives $x$.

$\log_2 8=3$ because $2^3=8$. The two statements say the same thing, so switch between them freely:

$$\log_b x=y\quad\Longleftrightarrow\quad b^y=x$$

```fig The same three numbers, asked a different way. The log is the exponent.
view(0,10,0,3.6)
for x,y,t,c in ((1.2,2,"2","acc"),(1.75,2.5,"3","c2"),(2.5,2,"=","ink"),(3.3,2,"8","c5")): label(x,y,t,c,b=True,s=34 if t!="3" else 22)
for x,y,t,c,s in ((6.15,2,"log","ink",30),(6.85,1.75,"2","acc",20),(7.45,2,"8","c5",34),(8.2,2,"=","ink",34),(9,2,"3","c2",34)): label(x,y,t,c,b=True,s=s)
arrow(4.2,2,5.1,2,"ink",2.5); arrow(5.1,2,4.2,2,"ink",2.5); label(2.2,.9,"2 to what power is 8?","muted"); label(7.4,.9,"power 3","c2",b=True)
```

$\log$ with no base means base 10, and $\ln$ means base $e\approx2.718$. You can only take the log of a positive number, because a positive base raised to any power is positive.

### The rules are the exponent rules

| Log rule | Comes from |
|---|---|
| $\log_b(MN)=\log_b M+\log_b N$ | $b^m b^n=b^{m+n}$ |
| $\log_b\frac MN=\log_b M-\log_b N$ | $\frac{b^m}{b^n}=b^{m-n}$ |
| $\log_b M^p=p\log_b M$ | $(b^m)^p=b^{mp}$ |

Logs turn multiplying into adding. To use a calculator for another base, change it: $\log_5 40=\dfrac{\ln40}{\ln5}\approx2.29$. That is reasonable, since $5^2=25$ and $5^3=125$.

```fig y = 2ˣ and y = log₂x are mirror images in the line y = x
view(-4,6,-4,6,340)
axes(1); fn(lambda x:2**x); fn(lambda x:log2(x),.05,6,c="c2"); fn(lambda x:x,c="muted",d=True,w=1.5)
label(1.2,4.6,"2ˣ",c="acc"); label(4.8,1.5,"log₂x",c="c2")
```

```fig On a log scale, each multiplication is one equal step: 4 × 8 is 2 steps + 3 steps
view(-1.5,6.7,-1,2.9,480,220)
for k in range(7): seg(k,-.12,k,.12); label(k,-.45,2**k,b=True,s=15); label(k,.38,k,"c2",s=13)
seg(-.2,0,6.2,0); label(-.3,.38,"log₂","c2",a="end",b=True,s=13); label(-.3,-.45,"number",a="end",b=True,s=13)
seg(0,1.1,2,1.1,"acc",w=9); seg(2,1.1,5,1.1,"c5",w=9); label(1,1.55,"log₂4 = 2","acc",b=True); label(3.5,1.55,"log₂8 = 3","c5",b=True); label(2.5,2.3,"log₂32 = 5",b=True,s=16)
```

### Solving equations

**Variable in the exponent:** isolate the power, then take logs. For $3\cdot2^{x}=60$: $2^x=20$, so $x=\frac{\ln20}{\ln2}\approx4.32$. If both sides can be written with the same base, compare the exponents: $4^{x}=8$ is $2^{2x}=2^3$, so $x=\frac32$.

**Variable inside a log:** combine into one log, then rewrite as a power. For $\log_2 x+\log_2(x-2)=3$: $x(x-2)=8$, so $x^2-2x-8=0$ and $x=4$ or $-2$. Reject $-2$, because $\log_2(-2)$ doesn't exist.

!!! trap "There is no rule for a sum inside"
    $\log(M+N)$ is not $\log M+\log N$, and $\frac{\log M}{\log N}$ is not $\log M-\log N$.
---quiz
Q: What is $\log_3\frac1{81}$?
N: -4
E: $3^{-4}=\frac1{81}$.
V: Integer(3)**-4==R(1,81)
Q: What is the solution of $\log_3(x)+\log_3(x-6)=3$?
* $-3$ and $9$
*= $9$ only
* $4.5$ only
* $-3$ only
E: $x(x-6)=27$ gives $(x-9)(x+3)=0$. The value $-3$ would need the log of a negative number.
V: 9*(9-6)==27
Q: Which is equal to $2\ln x-\ln y+\ln 3$?
* $\ln(2x-y+3)$
* $\ln\dfrac{x^2}{3y}$
*= $\ln\dfrac{3x^2}{y}$
* $\ln\dfrac{6x}{y}$
E: The 2 becomes a power, adding multiplies, and subtracting divides.
Q: Solve $5\cdot e^{2x}=35$. Which is the exact solution?
*= $\dfrac{\ln7}{2}$
* $\ln\dfrac72$
* $\dfrac{\ln35}{10}$
* $2\ln7$
E: Divide by 5 first: $e^{2x}=7$, so $2x=\ln7$.
V: simplify(5*exp(2*log(7)/2)-35)==0
Q: Money doubles when $(1.06)^t=2$. About how many years is that?
* 8.3
*= 11.9
* 16.7
* 33.3
E: $t=\frac{\ln2}{\ln1.06}\approx11.9$. The rule of 72 gives a quick check: $72\div6=12$.
V: abs(log(2)/log(1.06)-11.9)<0.01
Q: The Richter scale is logarithmic with base 10. How many times as great is the wave amplitude of a magnitude 7 earthquake as that of a magnitude 4?
* 3
* 30
*= 1000
* 10,000
E: Each step of 1 multiplies the amplitude by 10, so three steps multiply it by $10^3$.

=== unit-circle | Radians and the unit circle
tests: 5165:IIA
sum: On a circle of radius 1, the point at angle θ is (cos θ, sin θ). Almost everything in trigonometry can be read from that.

A **radian** measures an angle by the length of arc it cuts on a circle of radius 1. A full circle is $2\pi$, so $180^\circ=\pi$ radians. Multiply by $\frac{\pi}{180}$ to get radians and by $\frac{180}{\pi}$ to get degrees. In radians, arc length is simply $s=r\theta$ and sector area is $\frac12r^2\theta$.

```fig The first quadrant of the unit circle
view(-.12,1.5,-.12,1.16,440)
seg(0,0,1.15,0,"axis",w=1.5); seg(0,0,0,1.12,"axis",w=1.5); arc(0,0,1,0,90)
for a,t in ((30,"π/6: (√3/2, 1/2)"),(45,"π/4: (√2/2, √2/2)"),(60,"π/3: (1/2, √3/2)")):
    x=cos(radians(a)); y=sin(radians(a)); seg(0,0,x,y,"muted",w=1.2); pt(x,y); label(x+.04,y+.03,t,a="start",s=13)
label(.24,.055,"30°",s=11)
```

```fig One radian: the arc is exactly as long as the radius
view(-3,4.6,-2.3,2.4,440)
circ(0,0,2,"muted"); wedge(0,0,2,0,57.3,"acc"); ell(0,0,2,2,"c2",0,57.3,w=7); seg(0,0,2,0,"c5",w=5); label(1,-.3,"radius","c5",b=True); label(2.2,1.1,"arc = radius","c2",a="start",b=True); label(.62,.33,"1 rad",b=True,s=13); label(0,-1.3,"about 6.28 of these",b=True,s=13); label(0,-1.65,"fill the circle (2π)",b=True,s=13)
```

You need only three pairs. The values $\frac12,\frac{\sqrt2}{2},\frac{\sqrt3}{2}$ go up in size. As the angle grows from 30° to 60°, sine goes up through them and cosine goes down.

### Other quadrants

1. Find the **reference angle**, the acute angle to the $x$-axis.
2. Use its value from the first quadrant.
3. Get the sign from the quadrant. Cosine is the $x$-coordinate and sine is the $y$-coordinate, so sine is positive above the axis and cosine is positive to the right.

!!! ex "cos(5π/6) and tan(4π/3)"
    $\frac{5\pi}{6}=150^\circ$ is 30° from the axis, in quadrant II, where $x$ is negative: $\cos\frac{5\pi}{6}=-\frac{\sqrt3}{2}$.

    $\frac{4\pi}{3}=240^\circ$ is 60° from the axis, in quadrant III, where both are negative: $\tan\frac{4\pi}{3}=\frac{-\sqrt3/2}{-1/2}=\sqrt3$.

```fig Cosine is left–right and sine is up–down, so the quadrant gives the sign
view(-3.2,3.2,-2.6,2.6,420)
circ(0,0,2.1,"muted"); seg(-2.7,0,2.7,0,"ink"); seg(0,-2.5,0,2.5,"ink")
for x,y,q,s,c in ((1,1,"I","+","+"),(-1,1,"II","+","−"),(-1,-1,"III","−","−"),(1,-1,"IV","−","+")):
    label(x*.95,y*1.45 if y>0 else -.5,q,b=True,s=16); label(x*.95,y*1.45-.45 if y>0 else -.95,"sin "+s,"c5" if s=="+" else "bad",b=True); label(x*.95,y*1.45-.85 if y>0 else -1.35,"cos "+c,"c5" if c=="+" else "bad",b=True)
```

### Identities that come straight from the circle

- $\sin^2\theta+\cos^2\theta=1$, because $(\cos\theta,\sin\theta)$ is 1 from the origin (Pythagoras).
- $\tan\theta=\dfrac{\sin\theta}{\cos\theta}$, the slope of the radius.
- $\cos(-\theta)=\cos\theta$ and $\sin(-\theta)=-\sin\theta$, by reflecting across the $x$-axis.

!!! trap "Calculator mode"
    $\sin(30)$ in radian mode is about $-0.99$. If the angle contains $\pi$, use radians. If it has a degree sign, use degrees.
---quiz
Q: What is $\sin\dfrac{7\pi}{6}$?
N: -1/2
E: $\frac{7\pi}6=210^\circ$ has a 30° reference angle and is in quadrant III, where sine is negative.
V: sin(7*pi/6)==-R(1,2)
Q: Convert $\dfrac{5\pi}{12}$ to degrees.
N: 75
E: $\frac{5\cdot180}{12}=75$.
V: R(5*180,12)==75
Q: If $\cos\theta=-\frac35$ and $\theta$ is in quadrant II, what is $\tan\theta$?
* $\frac43$
* $-\frac34$
*= $-\frac43$
* $\frac45$
E: $\sin\theta=\frac45$, positive in quadrant II. So $\tan\theta=\frac{4/5}{-3/5}=-\frac43$.
Q: A circle has radius 9 cm. How long, in cm, is the arc cut off by a central angle of $\frac{2\pi}{3}$?
* $3\pi$
*= $6\pi$
* $12\pi$
* $27\pi$
E: $s=r\theta=9\cdot\frac{2\pi}{3}=6\pi$. That is a third of the circumference, $18\pi$.
Q: In which quadrant is $\sin\theta<0$ and $\tan\theta<0$?
* I
* II
* III
*= IV
E: Sine is negative in III and IV. Tangent is negative where sine and cosine have opposite signs, so cosine must be positive: quadrant IV.
Q: Which expression equals $\cos(\pi-\theta)$ for every $\theta$?
* $\cos\theta$
*= $-\cos\theta$
* $\sin\theta$
* $-\sin\theta$
E: The angle $\pi-\theta$ is the mirror image of $\theta$ in the $y$-axis, so the $x$-coordinate changes sign and the $y$-coordinate doesn't.
V: simplify(cos(pi-x)+cos(x))==0

=== trig-graphs | Periodic models and trig equations
tests: 5165:IIA
sum: Amplitude, midline, and period describe any wave, and one trig equation usually has many solutions.

$$y=A\sin\big(B(x-C)\big)+D$$

- **Midline** $y=D$: halfway between the highest and lowest values.
- **Amplitude** $|A|$: the distance from the midline to the top.
- **Period** $\dfrac{2\pi}{|B|}$: how long one full cycle takes.
- **Phase shift** $C$: how far it has moved right.

```fig y = 2 sin(πx/3) + 3: midline 3, amplitude 2, period 6
view(-1,13,-1,6,480,230)
axes(1); fn(lambda x:2*sin(pi*x/3)+3); seg(-1,3,13,3,"c2",True,1.5)
arrow(1.5,3,1.5,5,"c2"); label(2.1,3.9,"2",c="c2"); arrow(1.5,5.5,7.5,5.5,"c3"); label(4.5,5.8,"6",c="c3")
```

!!! ex "Build a model from a description"
    A Ferris wheel is 40 m across, its lowest point is 2 m up, and it turns once every 60 seconds. You start at the bottom. The highest point is 42, so the midline is $\frac{42+2}{2}=22$, and the amplitude is 20. The period is 60, so $B=\frac{2\pi}{60}=\frac{\pi}{30}$. Cosine starts at its *top*, so flip it to start at the bottom: $h=-20\cos\left(\frac{\pi t}{30}\right)+22$. Check $t=0$: $-20+22=2$ ✓.

```fig The seat's height traces a wave: one full turn of the wheel is one period, 60 seconds
view(-46,68,-5,48,500,233)

for k in range(8): t=radians(45*k); seg(-23,22,-23+20*cos(t),22+20*sin(t),"muted",w=1.2)
ell(-23,22,20,20,"acc",w=3); disc(-23,2,1.7,"c2"); disc(-23,22,1.1,"ink"); seg(3,0,68,0); seg(3,0,3,46); 
curve([(3+i,22-20*cos(pi*i/30)) for i in range(0,62)],"c2",3.5)
for y,t in ((2,"2 m"),(22,"22 m"),(42,"42 m")): seg(-20,y,68,y,"muted",True,1); label(68,y+2.6,t,a="end",b=True,s=13)
label(3,-3,"0 s",s=12); label(33,-3,"30 s",s=12); label(63,-3,"60 s",s=12)
```

Tangent has period $\pi$, not $2\pi$, with vertical asymptotes where $\cos x=0$.

### Solving trig equations

To solve $2\sin x-1=0$ on $[0,2\pi)$: $\sin x=\frac12$. The reference angle is $\frac\pi6$, and sine is positive in quadrants I and II, so $x=\frac\pi6$ or $\frac{5\pi}6$. A calculator's $\sin^{-1}$ gives only the first. For all solutions, add $2\pi n$.

If you see a squared function, treat it as a quadratic. $2\cos^2x-\cos x-1=0$ factors as $(2\cos x+1)(\cos x-1)=0$. If sine and cosine are mixed, use $\sin^2x=1-\cos^2x$ to get only one of them.

```fig The wave reaches ½ twice in one turn. The calculator gives only the first.
view(-.6,6.7,-1.4,1.5,480,240)
axes(1,nums=False); fn(lambda x:sin(x),0,6.28,w=3.5); seg(0,.5,6.28,.5,"c2",True,2.5); [(pt(x,.5,c="c2"),seg(x,.5,x,0,"c2",True)) for x in (pi/6,5*pi/6)]
label(pi/6,-.2,"π/6","c2",b=True,s=16); label(5*pi/6,-.2,"5π/6","c2",b=True,s=16); label(5.6,.7,"y = ½","c2",b=True)
```

### Inverse functions return one angle

They have limited ranges so that they are functions: $\sin^{-1}$ gives $[-\frac\pi2,\frac\pi2]$, $\cos^{-1}$ gives $[0,\pi]$, and $\tan^{-1}$ gives $(-\frac\pi2,\frac\pi2)$. These ranges are on the test's formula sheet.

Other identities worth knowing: $\sin2\theta=2\sin\theta\cos\theta$, and $\cos2\theta=\cos^2\theta-\sin^2\theta$.

!!! trap "Adjust the interval when the angle is multiplied"
    $\sin2x=1$ on $[0,2\pi)$ has two solutions, not one. $2x$ runs up to $4\pi$, so $2x=\frac\pi2$ or $\frac{5\pi}2$, and $x=\frac\pi4$ or $\frac{5\pi}4$.
---quiz
Q: What is the period of $y=3\cos(4x)-1$?
* $4$
* $8\pi$
*= $\dfrac{\pi}{2}$
* $3$
E: $\frac{2\pi}{4}=\frac\pi2$. The 3 is the amplitude and the $-1$ is the midline.
Q: The depth of water in a harbor varies between 3 m and 11 m. What are the amplitude and midline of a sine model?
* Amplitude 8, midline $y=7$
*= Amplitude 4, midline $y=7$
* Amplitude 4, midline $y=8$
* Amplitude 8, midline $y=3$
E: The midline is $\frac{3+11}2=7$, and the amplitude is half the range, $\frac{11-3}{2}=4$.
Q: How many solutions does $2\cos^2x=1$ have on $[0,2\pi)$?
N: 4
E: $\cos x=\pm\frac{\sqrt2}{2}$, which happens at $\frac\pi4,\frac{3\pi}4,\frac{5\pi}4,\frac{7\pi}4$. Forgetting the negative root gives 2.
V: len(solveset(2*cos(x)**2-1,x,Interval.Ropen(0,2*pi)))==4
Q: A tide is high at $t=0$ hours with height 5 m, and low at $t=6$ with height 1 m. Which model fits?
* $h=2\sin\left(\frac{\pi t}{6}\right)+3$
*= $h=2\cos\left(\frac{\pi t}{6}\right)+3$
* $h=2\cos\left(\frac{\pi t}{3}\right)+3$
* $h=4\cos\left(\frac{\pi t}{6}\right)+1$
E: It starts at the maximum, so use cosine. High to low is half a cycle, so the period is 12 and $B=\frac{2\pi}{12}=\frac\pi6$.
V: 2*cos(pi*6/6)+3==1
Q: What are the solutions of $\sin x\cos x=0$ on $[0,2\pi)$?
* $0,\ \pi$
* $\frac\pi2,\ \frac{3\pi}2$
*= $0,\ \frac\pi2,\ \pi,\ \frac{3\pi}2$
* $\frac\pi4,\ \frac{5\pi}4$
E: Either factor may be 0. Sine is 0 at $0$ and $\pi$, and cosine is 0 at $\frac\pi2$ and $\frac{3\pi}2$.
Q: What is $\cos^{-1}\left(-\frac12\right)$?
* $-\frac\pi3$
* $\frac\pi3$
*= $\frac{2\pi}3$
* $\frac{4\pi}3$
E: The output must be between $0$ and $\pi$. Both $\frac{2\pi}3$ and $\frac{4\pi}3$ have cosine $-\frac12$, but only the first is in range.
V: acos(-R(1,2))==2*pi/3
