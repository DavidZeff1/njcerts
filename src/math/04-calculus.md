=== limits-and-continuity | Limits and continuity
tests: 5165:IIB
sum: A limit is the value a function is heading for, whether or not it ever gets there.

$\lim_{x\to2}f(x)=5$ means that you can keep $f(x)$ as close to 5 as you like by taking $x$ close enough to 2. The value *at* 2 doesn't matter. It could be 5, or 100, or missing.

```fig The limit at x = 2 is 3, but f(2) = 1
view(-1,5,-.6,5,360)
axes(1); fn(lambda x:x+1); pt(2,3,hollow=True); pt(2,1,"f(2) = 1",c="c2",dx=38,dy=16)
```

Think of walking toward a door. The limit is where your steps are leading. Whether the door is there, locked, or moved doesn't change where you were heading. A table shows the same thing for $\frac{x^2-9}{x-3}$ near 3:

| $x$ | 2.9 | 2.99 | 3 | 3.01 | 3.1 |
|---|---|---|---|---|---|
| value | 5.9 | 5.99 | none | 6.01 | 6.1 |

From both sides the values close in on 6, so the limit is 6, even though the function has no value at 3.

### Finding limits

1. **Substitute.** If you get a number, you're done.
2. **If you get $\frac00$,** the expression can be simplified. Factor and cancel, or multiply by a conjugate. $\frac{x^2-9}{x-3}=x+3$ for $x\ne3$, so the limit at 3 is 6.
3. **If you get a nonzero number over 0,** there's a vertical asymptote. Check the sign on each side.

!!! ex "Using a conjugate"
    $\lim_{x\to0}\dfrac{\sqrt{x+4}-2}{x}$ gives $\frac00$, and there is nothing to factor.

    1. Multiply top and bottom by $\sqrt{x+4}+2$.
    2. The top becomes $(x+4)-4=x$.
    3. Cancel the $x$: $\dfrac{1}{\sqrt{x+4}+2}$.
    4. Now substitute 0: $\frac{1}{2+2}=\frac14$.

Why are you allowed to cancel when the factor is 0 at that point? Because a limit looks at $x$ *near* 3 and never at 3 itself. Near 3, $x-3$ is tiny but not zero, and dividing by it is legal.

As $x\to\infty$ in a fraction of polynomials, only the leading terms matter. $\lim_{x\to\infty}\frac{3x^2+x}{5x^2-1}=\frac35$. One special limit is worth memorizing: $\lim_{x\to0}\frac{\sin x}{x}=1$ in radians.

To see why only the leading terms matter, divide everything by $x^2$: $\frac{3+1/x}{5-1/x^2}$. When $x$ is enormous, $\frac1x$ and $\frac1{x^2}$ are almost 0, and $\frac35$ is left. If the bottom has the higher degree the limit is 0, and if the top does, the values grow without bound.

### One-sided limits

$x\to2^-$ means from the left and $x\to2^+$ from the right. The limit exists only if both sides agree.

!!! ex "A piecewise limit"
    Let $f(x)=x+1$ for $x<2$ and $f(x)=x^2-2$ for $x\ge2$. From the left the values head to $2+1=3$. From the right they head to $4-2=2$. The two sides disagree, so $\lim_{x\to2}f(x)$ doesn't exist, even though $f(2)=2$.

### Continuity

A function is continuous at $a$ if three things hold: $f(a)$ exists, the limit exists, and they are equal. Each way of failing looks different:

| Break | What fails | Looks like |
|---|---|---|
| removable | value missing or wrong | a hole |
| jump | the two sides disagree | a step |
| infinite | no finite limit | a vertical asymptote |

```fig Three ways to break: a missing point, a step, and a run to infinity
view(0,12,0,4.4,500)
for i,(t,u) in enumerate((("removable","a hole"),("jump","a step"),("infinite","an asymptote"))): X=.1+4.1*i; rect(X,1.2,3.5,3,"muted",solid=False); label(X+1.75,.75,t,b=True,s=15); label(X+1.75,.3,u,"muted",s=13)
curve([(.3,1.7),(1,2.6),(1.85,2.9),(2.7,3),(3.4,3.8)],"acc",3.5); pt(1.85,2.9,c="acc",hollow=True); pt(1.85,1.8,c="acc")
curve([(4.4,1.7),(5.1,2.2),(5.9,2.3)],"c2",3.5); curve([(5.9,3.4),(6.7,3.5),(7.5,3.9)],"c2",3.5); pt(5.9,2.3,c="c2"); pt(5.9,3.4,c="c2",hollow=True)
seg(10.05,1.3,10.05,4.1,"muted",True); fn(lambda x:1.45-.35/(x-10.2),8.4,9.95,"c5",w=3.5); fn(lambda x:1.45+.35/(x-9.9),10.15,11.7,"c5",w=3.5)
```

If a function is continuous on $[a,b]$, it hits every value between $f(a)$ and $f(b)$. This is the **Intermediate Value Theorem**. If $f(1)=-2$ and $f(3)=5$, there is a zero somewhere between 1 and 3.

```fig To get from below the axis to above it without a break, the graph has to cross zero
view(-.5,4,-3,6,420,260)
axes(1,nums=False); curve([(1,-2),(1.5,-1.9),(2.1,.3),(2.6,2.2),(3,5)],"acc",3.5); pt(1,-2,c="ink"); pt(3,5,c="ink"); pt(2.03,0,c="c2"); label(1.15,-2.6,"f(1) = −2",b=True,a="start"); label(2.85,5,"f(3) = 5",b=True,a="end"); label(2.2,-.8,"a zero is in here","c2",b=True,a="start")
```

!!! ex "Choose k to make it continuous"
    Let $f(x)=kx+1$ for $x<3$ and $f(x)=x^2-2$ for $x\ge3$. The pieces must meet at 3. The right piece gives $9-2=7$, and the left gives $3k+1$. So $3k+1=7$ and $k=2$.

The Intermediate Value Theorem needs the word *continuous*. $\frac1x$ is $-1$ at $x=-1$ and $1$ at $x=1$, yet it is never 0. It jumps over zero at the break.

!!! trap "0/0 is not an answer"
    $\frac00$ doesn't mean 0, 1, or "does not exist". It means that you have more work to do.

Here is why it has no fixed value. $\frac{5x}{x}$, $\frac{x^2}{x}$, and $\frac{x}{x^3}$ all give $\frac00$ at $x=0$. Simplified, they are 5, $x$, and $\frac1{x^2}$, so their limits are 5, 0, and infinite. The form $\frac00$ tells you only that the top and bottom are racing to zero, and you have to find out which is faster.

---quiz
Q: What is $\displaystyle\lim_{x\to4}\frac{x^2-16}{x-4}$?
N: 8
E: $\frac{(x-4)(x+4)}{x-4}=x+4$, which approaches 8.
V: limit((x**2-16)/(x-4),x,4)==8
Q: What is $\displaystyle\lim_{x\to\infty}\frac{4x^3-x}{2x^3+7x^2}$?
N: 2
E: The leading terms give $\frac{4}{2}=2$.
V: limit((4*x**3-x)/(2*x**3+7*x**2),x,oo)==2
Q: Let $f(x)=kx+1$ for $x<2$ and $f(x)=x^2+3$ for $x\ge2$. For what $k$ is $f$ continuous?
N: 3
E: The right side gives 7 at $x=2$. The left must match: $2k+1=7$, so $k=3$.
V: 2*3+1==2**2+3
Q: What is $\displaystyle\lim_{x\to0}\frac{\sin3x}{x}$?
* $0$
* $1$
*= $3$
* Does not exist
E: Write it as $3\cdot\frac{\sin3x}{3x}$. The fraction approaches 1, so the limit is 3.
V: limit(sin(3*x)/x,x,0)==3
Q: Suppose $\lim_{x\to1^-}f(x)=4$, $\lim_{x\to1^+}f(x)=4$, and $f(1)=6$. Which statements are true?
*= $\lim_{x\to1}f(x)=4$
*= $f$ has a removable discontinuity at 1
* $f$ is continuous at 1
* $\lim_{x\to1}f(x)$ does not exist
E: The two sides agree, so the limit exists and is 4. It doesn't match $f(1)$, so there is a break that could be repaired by redefining one point.
Q: Which fact guarantees that $x^3+x-5=0$ has a solution between 1 and 2?
* The derivative is positive everywhere
*= $x^3+x-5$ is continuous, negative at 1, and positive at 2
* A cubic has three zeros
* The limit at infinity is infinite
E: The values are $-3$ and $5$. A continuous function must pass through 0 on the way.
V: 1+1-5==-3 and 8+2-5==5

=== derivatives | What a derivative is, and how to find one
tests: 5165:IIB
sum: The derivative is the slope of the curve at a point, which is the rate of change at that instant.

Average rate of change is the slope between two points. Slide the second point toward the first and the line between them settles onto the tangent. The slope it settles to is the derivative.

$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$$

```fig Lines through (1, 1) and a second point close in on the tangent to y = x²
view(-.6,3.2,-.8,7,340,330)
axes(1); fn(lambda x:x*x); fn(lambda x:1+(x-1)*3.8,c="muted",d=True,w=1.5); fn(lambda x:1+(x-1)*3,c="muted",d=True,w=1.5); fn(lambda x:1+(x-1)*2,c="c2"); pt(1,1); label(2.75,3.4,"slope 2",c="c2")
```

For $f(x)=x^2$: $\frac{(x+h)^2-x^2}{h}=\frac{2xh+h^2}{h}=2x+h$, which goes to $2x$. Test questions often show a limit like $\lim_{h\to0}\frac{(3+h)^2-9}{h}$ and expect you to recognize $f'(3)$ for $f(x)=x^2$, which is 6.

```fig The slope of x² at each point is 2x: −4, −2, 0, 2, 4
view(-3,3,-1.2,5.6,420,320)
axes(1,nums=False); fn(lambda x:x*x,w=3)
for a,t in ((-2,"−4"),(-1,"−2"),(0,"0"),(1,"2"),(2,"4")): d=.62/sqrt(1+a*a*1.5); seg(a-d,a*a-2*a*d,a+d,a*a+2*a*d,"c2",w=4); pt(a,a*a,c="ink"); label(a+(.35 if a>0 else -.35 if a<0 else .3),a*a-.25 if a else .4,t,"c2",b=True,s=16,a="start" if a>=0 else "end")
```

Why not just put in $h=0$ at the start? You would be finding a slope from a single point, $\frac00$, and one point doesn't fix a line. So you keep two points, simplify until the $h$ on the bottom is gone, and only then let $h$ shrink to 0.

Two everyday pictures of the result:

- **Speedometer.** Distance over time for a whole trip is an average. The speedometer shows the speed at this instant, which is the average over a tiny moment.
- **Zooming in.** Zoom in far enough on a smooth curve and it looks straight. The derivative is the slope of that straight piece.

If $s(t)$ is position, $s'(t)$ is velocity and $s''(t)$ is acceleration.

Units help you read a derivative. If $C(x)$ is the cost in dollars of making $x$ chairs, $C'(50)=12$ means that when you are making 50 chairs, one more costs about \$12. The units are always output units per input unit.

### Rules

| Function | Derivative |
|---|---|
| $x^n$ | $nx^{n-1}$ |
| $e^x$ | $e^x$ |
| $\ln x$ | $\frac1x$ |
| $\sin x$ | $\cos x$ |
| $\cos x$ | $-\sin x$ |
| $fg$ | $f'g+fg'$ |
| $\dfrac fg$ | $\dfrac{f'g-fg'}{g^2}$ |
| $f(g(x))$ | $f'(g(x))\cdot g'(x)$ |

The product, quotient, and chain rules are given on the test. Practice recognizing when to use each. Rewrite roots and fractions as powers first: $\sqrt x=x^{1/2}$ and $\frac{1}{x^2}=x^{-2}$.

Where does the power rule come from? For $x^3$, expand $(x+h)^3=x^3+3x^2h+3xh^2+h^3$. Subtract $x^3$ and divide by $h$: $3x^2+3xh+h^2$. Every term but the first still has an $h$, so as $h\to0$ only $3x^2$ is left. In $x^n$ there are $n$ factors, and each one takes a turn at being the one that changes. That's the $n$ in front.

!!! ex "Product and quotient"
    - $x^2\sin x$: first' × second + first × second' $=2x\sin x+x^2\cos x$.
    - $\dfrac{x}{x^2+1}$: $\dfrac{1(x^2+1)-x(2x)}{(x^2+1)^2}=\dfrac{1-x^2}{(x^2+1)^2}$.

    In the quotient rule the order on top matters, because it is a subtraction. Start with the derivative of the *top*.

!!! ex "Chain rule"
    $y=(3x^2+1)^5$. The outside is $(\ )^5$ and the inside is $3x^2+1$. Differentiate the outside and leave the inside alone, then multiply by the derivative of the inside: $5(3x^2+1)^4\cdot6x=30x(3x^2+1)^4$.

The chain rule multiplies rates, like gears. If $y$ changes 3 times as fast as $u$, and $u$ changes 2 times as fast as $x$, then $y$ changes $3\times2=6$ times as fast as $x$. Forgetting the inside derivative leaves out one of the gears. Use the chain rule whenever something more than a plain $x$ is inside: $\sin(5x)$ gives $5\cos(5x)$, and $e^{x^2}$ gives $2xe^{x^2}$.

### When there is no derivative

At a corner ($|x|$ at 0), a cusp, a vertical tangent, or any break. Differentiable implies continuous, but continuous doesn't imply differentiable. $|x|$ is the standard counterexample.

```fig No single tangent: the slopes from each side disagree, or the slope is vertical, or the graph is broken
view(0,12,0,4.2,500)
for i,(t,c) in enumerate((("corner","acc"),("cusp","c2"),("vertical tangent","c5"),("break","c3"))): X=1.5+3*i; seg(X-1.3,1.2,X+1.3,1.2,"muted",w=1); label(X,.5,t,c=c,b=True)
seg(.4,3.7,1.5,1.7,"acc",w=3.5); seg(1.5,1.7,2.6,3.7,"acc",w=3.5)
fn(lambda x:1.7+1.9*abs(x-4.5)**.5,3.4,4.5,"c2",w=3.5); fn(lambda x:1.7+1.9*abs(x-4.5)**.5,4.5,5.6,"c2",w=3.5)
fn(lambda x:2.6+1.1*(abs(x-7.5)**(1/3))*(1 if x>7.5 else -1),6.4,8.6,"c5",w=3.5)
curve([(9.4,1.7),(10,2.1),(10.5,2.2)],"c3",3.5); curve([(10.5,3.1),(11,3.2),(11.6,3.7)],"c3",3.5); pt(10.5,2.2,c="c3"); pt(10.5,3.1,c="c3",hollow=True)
```

!!! trap "A product's derivative isn't the product of derivatives"
    For $x\cdot x^2=x^3$, the derivative is $3x^2$. Multiplying the separate derivatives gives $1\cdot2x=2x$, which is wrong.

A rectangle shows what is missing. Let the sides be $f$ and $g$, and let both grow a little. The new area is a strip along one side, $f'$ times $g$, *and* a strip along the other, $f$ times $g'$. Both strips count, which is why the product rule has two terms. For $x\cdot x^2$: $1\cdot x^2+x\cdot2x=3x^2$ ✓.

---quiz
Q: What is the slope of the tangent to $y=x^3-5x+2$ at $x=2$?
N: 7
E: $y'=3x^2-5$, and $3(4)-5=7$.
V: diff(x**3-5*x+2,x).subs(x,2)==7
Q: What does $\displaystyle\lim_{h\to0}\frac{(2+h)^3-8}{h}$ equal?
N: 12
E: This is $f'(2)$ for $f(x)=x^3$: $3(2)^2=12$.
V: limit(((2+t)**3-8)/t,t,0)==12
Q: If $f(x)=x^2e^{x}$, what is $f'(x)$?
* $2xe^x$
*= $xe^x(x+2)$
* $x^2e^x+2x$
* $2x+e^x$
E: Product rule: $2xe^x+x^2e^x=xe^x(2+x)$.
V: simplify(diff(x**2*exp(x),x)-x*exp(x)*(x+2))==0
Q: What is the derivative of $\sqrt{4x+1}$?
* $\dfrac{1}{2\sqrt{4x+1}}$
*= $\dfrac{2}{\sqrt{4x+1}}$
* $\dfrac{4}{\sqrt{4x+1}}$
* $2\sqrt{4x+1}$
E: $\frac12(4x+1)^{-1/2}\cdot4=\frac{2}{\sqrt{4x+1}}$. The first option forgets the inside derivative.
V: simplify(diff(sqrt(4*x+1),x)-2/sqrt(4*x+1))==0
Q: A particle's position is $s(t)=t^3-6t^2+9t$ meters. At what times, in seconds, is it at rest?
* $t=0$ and $t=3$
*= $t=1$ and $t=3$
* $t=2$ only
* $t=0$ only
E: At rest means velocity 0: $3t^2-12t+9=3(t-1)(t-3)=0$. At $t=0$ and 3 the *position* is 0, which isn't the question.
V: solveset(diff(t**3-6*t**2+9*t,t),t)==FiniteSet(1,3)
Q: Which statement about $f(x)=|x-4|$ is true?
* It is differentiable but not continuous at 4
*= It is continuous but not differentiable at 4
* It is neither continuous nor differentiable at 4
* It is both continuous and differentiable at 4
E: The graph has no break, but it has a corner. The slope is $-1$ on the left and $1$ on the right.

=== using-derivatives | Using derivatives: shape, maxima, and optimization
tests: 5165:IIB
sum: The sign of f′ tells you up or down, and the sign of f″ tells you which way the curve bends.

| Sign | Means |
|---|---|
| $f'>0$ | $f$ is increasing |
| $f'<0$ | $f$ is decreasing |
| $f''>0$ | concave up, like a cup (slopes are increasing) |
| $f''<0$ | concave down, like a cap |

A **critical point** is where $f'=0$ or $f'$ doesn't exist. It is a maximum if $f'$ goes from $+$ to $-$, a minimum if it goes from $-$ to $+$, and neither if the sign doesn't change. An **inflection point** is where $f''$ changes sign.

```fig Four pieces to build any graph from: the sign of f′ tilts it and the sign of f″ bends it
view(0,12,0,4.4,500)
for i,(p,t,u,c) in enumerate((([(.5,1.7),(1.5,2),(2.5,3.9)],"f′ + , f″ +","rising faster","acc"),([(3.5,1.7),(4.5,3.5),(5.5,3.9)],"f′ + , f″ −","rising slower","c5"),([(6.5,3.9),(7.5,3.6),(8.5,1.7)],"f′ − , f″ −","falling faster","c2"),([(9.5,3.9),(10.5,2),(11.5,1.7)],"f′ − , f″ +","falling slower","c3"))): curve(p,c,4.5,head=True); label(1.5+3*i,1,t,c,b=True); label(1.5+3*i,.45,u,s=13)
```

Why do peaks have slope zero? To the left of a peak you are climbing, so the slope is positive. To the right you are going down, so it is negative. A smooth slope can't get from positive to negative without passing through 0. At the top, for an instant, the ground is level.

There are two ways to decide what kind of point you have:

- **First derivative test:** check the sign of $f'$ on both sides. It always works.
- **Second derivative test:** put the critical point into $f''$. If it is positive, the curve is a cup there, so you have a minimum. If negative, a cap, so a maximum. If it is 0, the test tells you nothing and you go back to the first one.

!!! ex "Full analysis"
    $f(x)=x^3-3x^2-9x+5$. $f'(x)=3(x-3)(x+1)$, so the critical points are $-1$ and 3. Test values: $f'(-2)>0$, $f'(0)<0$, $f'(4)>0$. So there is a local maximum at $-1$ and a local minimum at 3. $f''(x)=6x-6$ changes sign at $x=1$, the inflection point.

Concavity is about how the slope changes, not whether the graph goes up. A graph can rise while bending down, like a ball slowing as it nears the top of its flight. Here is the whole example in one table:

| | $x<-1$ | $-1<x<1$ | $1<x<3$ | $x>3$ |
|---|---|---|---|---|
| $f'$ | + | − | − | + |
| $f''$ | − | − | + | + |
| shape | rising, cap | falling, cap | falling, cup | rising, cup |

### Graphs of f and f′ together

Where $f$ has a peak or valley, $f'$ crosses zero. Where $f$ is steepest, $f'$ has its own peak or valley.

```fig Solid curve f, dashed curve f′. The zeros of f′ line up with the turning points of f.
view(-3,3,-4.2,4.2,360)
axes(1); fn(lambda x:x**3-3*x); fn(lambda x:3*x*x-3,c="c2",d=True)
pt(-1,2); pt(1,-2); pt(-1,0,c="c2"); pt(1,0,c="c2")
```

### Greatest and least on an interval

On a closed interval, compare the values at the critical points **and the endpoints**. The largest is the maximum.

!!! ex "On a closed interval"
    Find the greatest and least values of $f(x)=x^3-3x$ on $[0,3]$.

    1. $f'(x)=3x^2-3=0$ at $x=\pm1$. Only 1 is in the interval.
    2. Values: $f(0)=0$, $f(1)=-2$, $f(3)=18$.
    3. The least value is $-2$ and the greatest is 18, at an endpoint.

    The endpoints matter because a graph can be at its highest simply because you stopped there, with no peak at all.

### Optimization

1. Write the quantity you want to maximize.
2. Use the given condition to get it down to one variable.
3. Differentiate, set to 0, and check that it is the kind of extreme you want.

!!! ex "Fence"
    You have 120 m of fence for three sides of a rectangle against a wall. $2w+l=120$, so $A=w(120-2w)=120w-2w^2$. $A'=120-4w=0$ gives $w=30$, $l=60$, and $A=1800$ m².

```fig Same 120 m of fence each time. The area climbs to 1800 and then falls.
view(0,12,-.3,5,500)
rect(.3,4.1,11.5,.25,"muted",rx=0); label(11.7,4.7,"wall",a="end",b=True)
for X,w,l in ((.5,15,90),(5.3,30,60),(9,45,30)): k=.045; c="c2" if w==30 else "acc"; rect(X,4.1-w*k,l*k,w*k,c,solid=False,rx=0); label(X+l*k/2,4.1-w*k/2,f"{w*l}",b=True,s=15); label(X+l*k/2,1.55,f"{w} × {l}",c=c,b=True); rect(X+l*k/2-.5,0,1,w*l/1800*1.15,c,rx=2)
seg(.3,0,11.8,0)
```

Look at what step 2 did. The area depended on two things, $w$ and $l$, and a derivative handles one variable at a time. The fence ties them together: every extra meter of width uses 2 meters that could have been length. Substituting builds that trade-off into the formula.

Before you finish, check that the answer is possible ($0<w<60$ here) and that you've answered the question asked: the width, the dimensions, or the area.

**Tangent line:** $y-f(a)=f'(a)(x-a)$. **L'Hôpital's rule:** if a limit gives $\frac00$ or $\frac\infty\infty$, you can differentiate the top and bottom separately and try again.

!!! ex "Using a tangent line to estimate"
    Estimate $\sqrt{26}$. Take $f(x)=\sqrt x$ at 25, where the value is easy. $f'(x)=\frac{1}{2\sqrt x}$, so $f'(25)=\frac1{10}$. The tangent line gives $5+\frac1{10}(26-25)=5.1$. The true value is about 5.099. Close to the point, the curve and its tangent are almost the same.

!!! trap "f′ = 0 isn't enough"
    $f(x)=x^3$ has $f'(0)=0$, but 0 is neither a maximum nor a minimum. The derivative is positive on both sides.
---quiz
Q: On which interval is $f(x)=x^3-12x$ decreasing?
* $(-\infty,-2)$
*= $(-2,2)$
* $(0,\infty)$
* $(-\sqrt{12},\sqrt{12})$
E: $f'(x)=3x^2-12<0$ when $x^2<4$.
V: solveset(3*x**2-12<0,x,S.Reals)==Interval.open(-2,2)
Q: What is the maximum value of $f(x)=x^3-3x+1$ on $[0,3]$?
N: 19
E: The critical point in the interval is $x=1$, where $f=-1$. The endpoints give $f(0)=1$ and $f(3)=19$. The maximum is at an endpoint.
V: 27-9+1==19
Q: At what $x$ does $f(x)=x^3-6x^2+4$ have an inflection point?
N: 2
E: $f''(x)=6x-12$, which changes sign at 2.
V: solve(diff(x**3-6*x**2+4,x,2),x)==[2]
Q: A rectangle has perimeter 48. What is its greatest possible area?
N: 144
E: $A=x(24-x)$, $A'=24-2x=0$, so $x=12$, and the rectangle is a square with area 144.
V: 12*12==144
Q: The graph of $f'$ is positive for $x<1$, zero at $x=1$, and negative for $x>1$. What is true of $f$ at $x=1$?
*= It has a local maximum
* It has a local minimum
* It has an inflection point
* It crosses the $x$-axis
E: $f$ rises and then falls. The option about crossing the axis confuses $f$ with $f'$.
Q: What is the equation of the tangent to $y=x^2+x$ at $x=1$?
* $y=2x$
*= $y=3x-1$
* $y=3x+2$
* $y=2x+1$
E: $y(1)=2$ and $y'(1)=3$, so $y-2=3(x-1)$.
V: expand(2+3*(x-1))==3*x-1

=== integrals | Integrals and area
tests: 5165:IIB
sum: An integral adds up infinitely many thin slices, and you can find it by running a derivative backwards.

If you drive at a steady 50 mph for 3 hours, the distance is $50\times3$, the area of a rectangle under the speed graph. If the speed changes, split the time into thin slices, treat the speed as constant in each, and add the areas. As the slices get thinner the total becomes exact. That limit is the **definite integral**.

```fig Four left rectangles under y = x² + 1 on [0, 2]. They come out too small because the curve is rising.
view(-.4,2.6,-.5,5.4,340,300)
axes(1); 
for i in range(4): poly([(i*.5,0),(i*.5+.5,0),(i*.5+.5,(i*.5)**2+1),(i*.5,(i*.5)**2+1)],"c2")
fn(lambda x:x*x+1)
```

!!! ex "Adding rectangles by hand"
    Estimate the area under $y=x^2+1$ from 0 to 2 with four rectangles, using left ends.

    1. Each width is $\frac{2-0}{4}=0.5$.
    2. The heights at 0, 0.5, 1, and 1.5 are 1, 1.25, 2, and 3.25.
    3. Area: $0.5(1+1.25+2+3.25)=3.75$.

    The exact answer is $\frac{14}{3}\approx4.67$. Using right ends gives 5.75, which is too big. On a rising curve, left ends fall short and right ends overshoot. Averaging the two (the trapezoid rule) gives 4.75, which is much closer.

### The Fundamental Theorem

If $F'=f$, then

$$\int_a^b f(x)\,dx=F(b)-F(a)$$

Accumulating a rate gives the total change. Integrating velocity gives displacement. Integrating liters per minute gives liters. It also says that $\frac{d}{dx}\int_a^x f(t)\,dt=f(x)$: the two operations undo each other.

```fig Area above the axis counts as plus and area below counts as minus
view(-.5,7,-1.6,2,460,240)
g=lambda x:1.5*sin(x)
poly([(pi*i/40,g(pi*i/40)) for i in range(41)],"acc"); poly([(pi+2.4*i/40,g(pi+2.4*i/40)) for i in range(41)]+[(pi+2.4,0)],"c2"); axes(1,nums=False,xl="time",yl="velocity"); fn(g,0,pi+2.4,"ink",w=3); label(pi/2,.65,"+","acc",b=True,s=26); label(4.5,-.65,"−","c2",b=True,s=26); label(3.35,1.5,"forward","acc",b=True,a="start"); label(3,-1.2,"backward","c2",b=True,a="end")
```

Why should undoing a derivative give an area? Let $A(x)$ be the area under $f$ from $a$ up to $x$. Move $x$ a tiny bit to the right. The area grows by a thin strip whose height is $f(x)$. So the *rate* at which the area grows is $f(x)$, which says $A'=f$. To find the area, look for a function whose derivative is $f$.

!!! ex "Exact value"
    $\int_0^2(x^2+1)\,dx=\left[\frac{x^3}{3}+x\right]_0^2=\left(\frac83+2\right)-0=\frac{14}{3}$. Put in the top limit, put in the bottom limit, and subtract.

### Antiderivatives

$$\int x^n\,dx=\frac{x^{n+1}}{n+1}+C\ (n\ne-1)\qquad\int\frac1x\,dx=\ln|x|+C\qquad\int e^x\,dx=e^x+C$$
$$\int\cos x\,dx=\sin x+C\qquad\int\sin x\,dx=-\cos x+C$$

The $+C$ is there because functions that differ by a constant have the same derivative. If you are given a point, use it to find $C$.

The power rule for integrals runs the derivative rule backwards. To differentiate, multiply by the power and then lower it. To integrate, raise the power and then divide by it. You can check every answer by differentiating it.

!!! ex "Finding C"
    $f'(x)=6x^2-4$ and $f(1)=5$. Then $f(x)=2x^3-4x+C$. Use the point: $2-4+C=5$, so $C=7$. Without the point you would have a whole family of curves, all the same shape and shifted up or down. The point picks out one.

**Substitution** is the chain rule in reverse. In $\int 2x(x^2+1)^4\,dx$, let $u=x^2+1$, so $du=2x\,dx$. The integral becomes $\int u^4\,du=\frac{(x^2+1)^5}{5}+C$.

How do you know when to substitute? Look for a function *and its derivative* together. In the example, $x^2+1$ is inside and its derivative, $2x$, is waiting outside. If only a number is missing, you can supply it: $\int x(x^2+1)^4\,dx$ has $x\,dx=\frac12du$, so the answer gets a $\frac12$ in front. If you change the limits to $u$-values, you don't need to go back to $x$.

### Area

Area below the axis counts as negative in an integral. For the area between two curves, integrate top minus bottom from one crossing to the next.

!!! ex "Between two curves"
    $y=x+2$ and $y=x^2$ cross at $-1$ and 2, with the line on top. $\int_{-1}^{2}(x+2-x^2)\,dx=\left[\frac{x^2}{2}+2x-\frac{x^3}{3}\right]_{-1}^{2}=\frac{10}{3}-\left(-\frac76\right)=\frac92$.

```fig Each thin strip is (top − bottom) tall. Add them from −1 to 2 to get 9/2.
view(-2.2,3,-.7,5,400,320)
for i in range(15): x=-1+.2*i; m=x+.1; rect(x,m*m,.2,m+2-m*m,"acc",solid=False,rx=0)
axes(1,nums=False); fn(lambda x:x*x,w=3.5); fn(lambda x:x+2,c="c2",w=3.5); pt(-1,1,c="ink"); pt(2,4,c="ink"); label(-.1,2.75,"top: x + 2","c2",b=True,a="end"); label(1.5,1.3,"bottom: x²","acc",b=True,a="start")
```

!!! trap "Displacement or distance?"
    $\int v\,dt$ gives displacement, where backwards cancels forwards. For total distance, split where $v=0$ and add the sizes.

!!! ex "Both on one trip"
    A robot's velocity is $v=t-2$ meters per second from $t=0$ to $t=5$. It moves backwards until $t=2$, then forwards.

    - Displacement: $\int_0^5(t-2)\,dt=\left[\frac{t^2}2-2t\right]_0^5=2.5$ m.
    - Backwards: a triangle with area $\frac12(2)(2)=2$. Forwards: $\frac12(3)(3)=4.5$.
    - Distance: $2+4.5=6.5$ m, and displacement: $4.5-2=2.5$ m ✓.

    Displacement tells you where you ended up. Distance tells you how worn your shoes are.

---quiz
Q: What is $\displaystyle\int_1^3(3x^2-2)\,dx$?
N: 22
E: $[x^3-2x]_1^3=(27-6)-(1-2)=22$.
V: integrate(3*x**2-2,(x,1,3))==22
Q: What is the area enclosed by $y=4-x^2$ and the $x$-axis?
N: 32/3
E: The zeros are $\pm2$. $\int_{-2}^2(4-x^2)\,dx=16-\frac{16}{3}=\frac{32}{3}$.
V: integrate(4-x**2,(x,-2,2))==R(32,3)
Q: If $f'(x)=6x-4$ and $f(1)=5$, what is $f(3)$?
N: 21
E: $f(x)=3x^2-4x+C$. $f(1)=-1+C=5$ gives $C=6$, and $f(3)=27-12+6=21$.
V: 3*9-12+6==21
Q: Which is $\displaystyle\int x\cos(x^2)\,dx$?
* $\frac{x^2}{2}\sin(x^2)+C$
*= $\frac12\sin(x^2)+C$
* $2\sin(x^2)+C$
* $\sin(x^2)+C$
E: Let $u=x^2$, so $x\,dx=\frac12du$. Check by differentiating: $\frac12\cos(x^2)\cdot2x$.
V: simplify(diff(sin(x**2)/2,x)-x*cos(x**2))==0
Q: Water flows into a tank at $r(t)=6t$ liters per minute. How many liters enter from $t=0$ to $t=4$?
N: 48
E: $\int_0^4 6t\,dt=[3t^2]_0^4=48$. Multiplying the final rate by the time gives 96, which is too much because the rate started at 0.
V: integrate(6*t,(t,0,4))==48
Q: A particle has velocity $v(t)=t-2$ for $0\le t\le4$. Which is correct?
*= Displacement 0, distance 4
* Displacement 4, distance 4
* Displacement 0, distance 0
* Displacement 4, distance 0
E: The two triangles, one below and one above the axis, each have area 2. They cancel in the displacement and add in the distance.
V: integrate(t-2,(t,0,4))==0 and integrate(Abs(t-2),(t,0,4))==4
