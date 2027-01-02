=== student-thinking | Reading student work
tests: 5165:IB, 5164:II
sum: Work out the rule the student is actually following, then test whether it explains every answer.

About a quarter of 5165 and 30% of 5164 are set in a classroom. You see a student's work and must decide what the student understands. Students rarely answer at random. They apply a rule consistently, and it's the wrong rule or the right one in the wrong place.

### A method that works

1. Solve the problem yourself.
2. Find the exact step where the student's work differs.
3. State the student's rule in general terms, such as "subtracts the smaller digit from the larger one in each column".
4. Check that rule against **every** sample given. The right option explains all of them.

!!! ex "Find the rule"
    A student writes $43-27=24$ and $61-38=37$. In the first, $7-3=4$ instead of regrouping. In the second, $8-1=7$ and $6-3=3$, which gives 37. The rule "take the smaller digit from the larger in each column" explains both. "Forgets to subtract the tens" explains neither.

```fig The student follows a rule. Your job is to name it.
view(0,10,0,4.8)
for X,t,c,top,bot in ((.3,"Student","c2","24",["3 is smaller than 7,","so the student does 7 − 3"]),(5.4,"Correct","c5","16",["regroup: 13 − 7 = 6,","then 3 − 2 = 1"])):
    rect(X,1.2,4.3,3.5,"soft",rx=10,line=c); label(X+.3,4.3,t,a="start",c=c,b=True,s=15)
    for y,s in ((3.75,"43"),(3,"27")): label(X+2.2,y,s[0],s=24,b=True); label(X+2.8,y,s[1],s=24,b=True)
    label(X+1.5,3,"−",s=24,b=True); seg(X+1.3,2.55,X+3.1,2.55,"ink"); label(X+2.2,2.05,top[0],s=24,b=True,c=c); label(X+2.8,2.05,top[1],s=24,b=True,c=c); lines(X+2.15,.55,bot,s=13)
```

```fig The same wrong rule, "small digit from large digit", gives both answers
view(0,12,0,4.4,500)
for X,a,b,r in ((.8,"43","27","24"),(6.8,"61","38","37")):
    for y,t,c in ((3.7,a,"ink"),(2.9,b,"ink"),(1.9,r,"bad")):
        for j,d in enumerate(t): label(X+1+.75*j,y,d,c,b=True,s=24)
    label(X+.3,2.9,"−",b=True,s=24); seg(X+.2,2.4,X+2.2,2.4,w=3); rect(X+1.4,2.55,.7,1.5,"c4",solid=False); arrow(X+3,2.6,X+2.25,3.1,"c2",2.5)
    lines(X+3.05,2.3,[f"{max(a[1],b[1])} − {min(a[1],b[1])} = {r[1]}","upside down"],"c2",a="start",b=True,s=13); label(X+1.8,1,"correct: "+str(int(a)-int(b)),"c5",b=True,s=15)
```

### Common misconceptions by topic

| Topic | What students do | Why it seems right to them |
|---|---|---|
| Decimals | $0.35>0.8$ | 35 is more than 8 |
| Fractions | $\frac12+\frac13=\frac25$ | add everything you see |
| Multiplying | "always makes bigger" | it did with whole numbers |
| Equal sign | $8+4=\square+5$ gives 12 | "=" means "write the answer" |
| Variables | $3a+2b=5ab$ | combine whatever is there |
| Exponents | $2^3=6$ | an exponent looks like multiplying |
| Negatives | $-5>-3$ | 5 is more than 3 |
| Distributing | $3(x+4)=3x+4$ | the 3 is next to $x$ |
| Squaring | $(a+b)^2=a^2+b^2$ | it works for $(ab)^2$ |

```fig 2/5 is less than the 1/2 you started with. A picture shows the rule can't be right.
view(0,10,0,4.7)
def bar(y,n,k,c,t):
    for i in range(n): rect(2.4+7*i/n,y,7/n,.65,c if i<k else "muted",solid=i<k,rx=0,line="bg" if i<k else None)
    label(2.15,y+.32,t,c if c!="muted" else "ink",b=True,a="end",s=15)
bar(3.8,2,1,"acc","1/2"); bar(2.9,3,1,"c5","1/3"); bar(1.7,5,2,"bad","student: 2/5"); bar(.8,6,5,"c2","correct: 5/6"); seg(5.9,.6,5.9,4.6,"ink",True)
label(5.9,.3,"half",b=True,s=13)
```

### Right answer, wrong thinking

Some questions show a correct answer that came from bad reasoning. Reducing $\frac{16}{64}$ by crossing out the 6s gives $\frac14$, which is correct by luck. Try the method on $\frac{13}{39}$ to expose it. A good follow-up problem is one where the student's method gives a **different** result from the correct method.

### Unusual but valid methods

Don't mark a method wrong because it's unfamiliar. To compute $52-28$, a student who adds 2 to both numbers to get $54-30$ is using the fact that shifting both numbers keeps the difference. It always works. To judge a method, ask whether it works for all numbers, then try to say why with algebra: $(a+c)-(b+c)=a-b$.

```fig Slide both numbers up 2 and the gap between them stays 24
view(24,58,-1.2,2.5,490,170)
seg(25,0,57,0); [(seg(v,-.12,v,.12),label(v,-.5,v,"muted",s=12)) for v in (28,30,40,50)]; [(seg(v,-.12,v,.12),label(v,-.5,v,"muted",s=12)) for v in (52,54)]
seg(28,.6,52,.6,"acc",w=6); label(40,1,"52 − 28 = 24","acc",b=True); seg(30,1.5,54,1.5,"c2",w=6); label(42,1.95,"54 − 30 = 24","c2",b=True)
```

!!! trap "Tempting options that are true but not the answer"
    Wrong options are often true statements about math that don't describe this student. Before choosing, check that your option predicts exactly what the student wrote.
---quiz
Q: A student solves $4(x-3)=20$ by writing $4x-3=20$, and solves $2(x+5)=16$ by writing $2x+5=16$. What is the error?
* The student uses inverse operations in the wrong order
*= The student multiplies only the first term inside the parentheses
* The student doesn't combine like terms
* The student changes the sign of the second term
E: Both samples show the outside factor applied to $x$ only. The signs were kept, so the last option doesn't fit.
Q: A student says that $\frac{3}{7}>\frac{3}{5}$ because 7 is greater than 5. Which problem would the student probably also get wrong?
* Comparing $\frac27$ and $\frac57$
*= Comparing $\frac{4}{9}$ and $\frac{4}{11}$
* Comparing $\frac12$ and $\frac22$
* Adding $\frac37$ and $\frac27$
E: The error is thinking that a larger denominator makes a larger fraction. It shows up only when the denominators differ and the numerators match.
Q: To multiply $25\times36$, a student computes $100\times9$. Which best describes the method?
* It is not valid, because the numbers were changed
* It is valid only when one factor is 25
*= It is valid, because multiplying one factor by 4 and dividing the other by 4 keeps the product
* It is valid, because of the distributive property
E: $(25\cdot4)\cdot(36\div4)$. It works for any numbers, though it's most convenient here. It uses the associative property, not the distributive.
V: 25*36==100*9
Q: A student computes $\frac{26}{65}=\frac25$ by crossing out the 6s. Which fraction would best show that the method doesn't work?
* $\frac{19}{95}$
* $\frac{16}{64}$
*= $\frac{36}{61}$
* $\frac{49}{98}$
E: Crossing out gives $\frac31$, which is clearly wrong for a fraction less than 1. The other three happen to give correct answers, so they'd reinforce the method.
V: R(19,95)==R(1,5) and R(16,64)==R(1,4) and R(49,98)==R(4,8) and R(36,61)<1
Q: A student writes $5+3=8+2=10+4=14$ while adding 5, 3, 2, and 4. What does this show?
* The student can't add
*= The student treats the equal sign as "and the next result is"
* The student doesn't know the order of operations
* The student used the associative property incorrectly
E: The total is right, but $5+3$ isn't equal to $8+2$. The student sees "=" as a signal to compute, not as a statement that both sides are the same.
Q: Three students estimate $398\times21$. Ali does $400\times20$. Bea does $400\times21$. Cy does $390\times20$. Which statement is true?
* Only Ali's method is an acceptable estimate
* Ali's estimate is greater than the exact product
*= Bea's estimate is greater than the exact product, and Cy's is less
* Cy's estimate is the closest
E: Bea raised one factor and kept the other, so she's over. Cy lowered both, so he's under. The exact product is 8358, and the estimates are 8000, 8400, and 7800.
V: 398*21==8358

=== choosing-examples | Choosing problems, models, and explanations
tests: 5165:IIA, 5164:I
sum: A good example shows exactly the idea you want, and a bad one lets a wrong method give the right answer.

### Picking an example

Ask two questions about each option:

1. Does it have the structure you want to teach?
2. Can a student get it right **without** understanding that idea?

!!! ex "Checking who understands exponents"
    To see whether a student knows that $a^b$ isn't $a\times b$, $2^2$ is a poor choice, because both give 4. $3^2$ separates them (9 and 6). In the same way, don't teach mean and median with 2, 4, 6, where they're equal.

### Sequencing

Go from simple to hard by adding **one** difficulty at a time. For linear equations: $x+5=12$, then $3x=12$, then $3x+5=12$, then $3x+5=x+12$, then $3(x+5)=x+12$. Questions ask you to order problems or to find the one that doesn't belong in a set.

### Matching a model to an idea

| Model | Good for | Weak for |
|---|---|---|
| Number line | order, distance, negatives, adding fractions | multiplying two fractions |
| Area model | multiplying, fractions of fractions, $(x+a)(x+b)$ | negative quantities |
| Base-ten blocks | place value, regrouping | numbers past the thousands |
| Two-color counters | adding integers, zero pairs | fractions |
| Balance scale | keeping an equation balanced | negative coefficients |
| Double number line, tape diagram | ratios and percents | |
| Graphing tool | seeing how changing $a$ in $ax^2$ affects the shape | proving a result |

### Kinds of division

- **Sharing:** 12 cookies among 3 children. How many each?
- **Grouping (measuring):** 12 cookies, 3 to a bag. How many bags?

```fig Both are 12 ÷ 3 = 4. On the left 4 is the size of a share; on the right it's the number of bags.
view(0,12,0,4.4,500)
for i in range(3): X=1+1.7*i; circ(X,2.3,.72,"acc",True); [disc(X+a,2.3+b,.17,"c2") for a,b in ((-.24,.24),(.24,.24),(-.24,-.24),(.24,-.24))]; person(X,3.25,.95,"acc")
for i in range(4): X=6.9+1.35*i; rect(X-.5,1.6,1,1.5,"c5",solid=False,rx=8); [disc(X,1.95+.4*b,.17,"c2") for b in range(3)]
label(2.7,1,"sharing: 3 children",b=True); label(2.7,.5,"how many each?","muted",s=13); label(8.9,1,"grouping: 3 to a bag",b=True); label(8.9,.5,"how many bags?","muted",s=13)
```

For $2\div\frac14$, grouping makes sense: how many quarter-hours are in 2 hours? Sharing among a quarter of a person doesn't. You may be asked to choose a story for $\frac34\div\frac12$. "How many half-cup scoops fill three quarters of a cup?" is right. "What is half of three quarters?" is $\frac34\times\frac12$.

```fig ¾ ÷ ½ asks how many half-cup scoops fit in three quarters of a cup: one and a half
view(-.3,10.3,0,4.2)
label(0,3.85,"¾ cup",b=True,a="start",c="acc",s=15)
for i in range(4): rect(2.5*i,2.3,2.42,1.1,"acc" if i<3 else "soft",rx=4,line="acc"); label(2.5*i+1.2,2.85,"¼",c="on" if i<3 else "muted",b=True,s=16)
rect(0,.9,4.92,1,"c2"); label(2.45,1.4,"1 scoop",c="on",b=True,s=15); rect(5,.9,2.42,1,"c2"); label(6.2,1.4,"½ scoop",c="on",b=True,s=15); rect(7.5,.9,2.42,1,"bg",rx=4,line="c2"); label(8.7,1.4,"not filled",c="muted",s=13); label(5,.35,"1½ scoops",b=True,s=15)
```

### Judging an explanation

A valid explanation says *why*, applies to every case, and doesn't assume its conclusion. Three examples don't prove a general claim, but one counterexample disproves it.

!!! ex "Odd plus odd is even"
    "Because $3+5=8$ and $7+9=16$" is only evidence. "Each odd number is pairs plus one left over, and the two leftovers make another pair" explains every case. In algebra: $(2a+1)+(2b+1)=2(a+b+1)$.

```fig Each odd number is pairs plus one left over, and the two leftovers pair up
view(0,12,0,3.6,500)
def prs(x,n,c): [(disc(x+.55*i,2.6,.2,c),disc(x+.55*i,2.05,.2,c)) for i in range(n)]
prs(.7,3,"acc"); disc(2.35,2.05,.2,"c2"); label(3.1,2.3,"+",b=True,s=22); prs(3.9,4,"c5"); disc(6.1,2.05,.2,"c2"); label(6.9,2.3,"=",b=True,s=22); prs(7.7,3,"acc"); prs(9.35,4,"c5"); disc(11.55,2.6,.2,"c2"); disc(11.55,2.05,.2,"c2"); rect(11.25,1.7,.6,1.25,"c2",solid=False,rx=8)
label(1.5,1.2,"odd",b=True,s=15); label(4.9,1.2,"odd",b=True,s=15); label(9.6,1.2,"all in pairs: even",b=True,s=15)
```

!!! trap "Tricks that expire"
    "Multiplying makes bigger", "you can't take a big number from a small one", and "to multiply by 10, add a zero" all fail later: with fractions, negatives, and decimals. Questions like to ask which rule won't hold for new kinds of numbers.
---quiz
Q: A teacher wants to check whether students can tell area from perimeter. Which rectangle is the worst choice?
* 3 by 5
* 2 by 8
*= 4 by 4
* 1 by 7
E: A 4 by 4 square has area 16 and perimeter 16, so a student who mixes them up still gets the right number.
V: 4*4==2*(4+4)
Q: Which story matches $\frac45\div\frac1{10}$?
* Sam had $\frac45$ of a pizza and ate $\frac{1}{10}$ of it. How much did he eat?
*= A ribbon is $\frac45$ meter long. How many pieces $\frac{1}{10}$ meter long can be cut from it?
* A trail is $\frac45$ mile long and Jo walks $\frac1{10}$ mile. How much is left?
* A tank is $\frac45$ full and is shared by 10 people. How much does each get?
E: Division here asks how many tenths are in four fifths: 8. The others are multiplication, subtraction, and division by 10.
Q: Which set of equations is ordered from least to most difficult for students beginning algebra?
* $2x+3=x-4$; $x+3=7$; $2x+3=7$
*= $x+3=7$; $2x+3=7$; $2x+3=x-4$
* $2x+3=7$; $x+3=7$; $2x+3=x-4$
* $x+3=7$; $2x+3=x-4$; $2x+3=7$
E: The steps go from one operation, to two operations, to a variable on both sides.
Q: A student claims that the product of two numbers is always greater than either number. Which is the best counterexample to use with a student who knows only positive numbers?
* $3\times4$
* $-2\times5$
*= $\frac12\times6$
* $1.5\times2$
E: $\frac12\times6=3$, which is less than 6. The negative example also breaks the claim, but it uses numbers the student hasn't met.
Q: Which student explanation is a valid general argument that the sum of three consecutive integers is a multiple of 3?
* $1+2+3=6$, $4+5+6=15$, and $10+11+12=33$ are all multiples of 3
*= Take one from the largest and give it to the smallest, and all three equal the middle number
* One of any three consecutive integers is a multiple of 3
* The digits of the sum always add to a multiple of 3
E: The sum is three times the middle number, in every case. The first is only examples. The third is true, but it doesn't show that the *sum* is a multiple of 3. The fourth restates the claim.
Q: A teacher wants to show why $-3-(-5)=2$. Which model is best suited to this?
* An area model
* Base-ten blocks
*= Two-color counters, adding zero pairs until five negatives can be removed
* A fraction strip
E: Start with 3 negatives, add 2 zero pairs, and take away 5 negatives. That leaves 2 positives.
