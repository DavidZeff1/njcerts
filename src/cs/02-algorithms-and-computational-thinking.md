=== abstraction-and-decomposition | Abstraction, decomposition, and patterns
tests: 5652:II
sum: Break the problem into parts, notice what repeats, and hide the details that don't matter right now.

- **Decomposition:** split a problem into smaller ones. A game becomes input, movement, collisions, scoring, and drawing.
- **Pattern recognition:** see that several parts are the same problem. The player and the enemies all need to move and check for walls.
- **Abstraction:** keep what matters and leave out the rest. Write one `move` procedure with a parameter for *who* moves.
- **Algorithm design:** put the steps in an order that always works.

ETS asks you to tell these apart. Listing the parts of a job is decomposition. Replacing four similar blocks of code with one procedure that has parameters is abstraction, and it was noticing that they were similar (pattern recognition) that made it possible.

```fig Four blocks that differ in one word become one procedure with a parameter
view(0,12,0,5,500)
for k,t in enumerate(("up","down","left","right")): rect(.3,3.95-1.05*k,4.4,.85,"muted",solid=False); label(.55,4.37-1.05*k,"check wall, go",a="start",s=13); chip(3.85,4.37-1.05*k,t,("acc","c2","c5","c3")[k],12,1.3)
arrow(5,2.6,6.5,2.6,"ink",3); rect(6.9,1.7,4.8,1.8,"acc",solid=False); label(9.3,2.95,"move(direction)",b=True,s=16); label(9.3,2.25,"check wall, go direction",s=13); label(2.5,.3,"four copies to fix",b=True); label(9.3,1.2,"one place to fix","acc",b=True)
```

!!! ex "All four on one problem"
    Task: print report cards for a school.

    1. **Decompose:** read the grades, work out averages, choose comments, print.
    2. **Find patterns:** math, science, and art averages are all worked out in the same way.
    3. **Abstract:** write one `average(list)` procedure and use it for every subject.
    4. **Algorithm:** for each student, for each subject, compute the average, then print the card.

    Notice that step 3 was possible only because of step 2, and step 2 only because step 1 separated the averages from everything else.

Why break a problem up at all? You can hold only a few things in mind at once. A 500-line problem is too big to think about, but ten problems of 50 lines aren't. Small parts can also be tested one by one, so when something fails you know where to look.

### Abstraction is everywhere

A subway map leaves out streets and true distances because you need only the order of the stops. Calling `sqrt(x)` lets you use a square root without knowing how it's computed. A variable is an abstraction of a memory address. A Student object is an abstraction of a person that keeps the name and grades and leaves out the shoe size.

```fig The real tracks twist. The map keeps only the order of the stops, which is all a rider needs.
view(0,12,0,4.4,500)
Pt=((.6,1.2),(1.3,2.5),(1.9,2.9),(3.6,2.2),(4,3.6),(5.2,3.9))
for i in range(7): seg(.3+.8*i,.8,.3+.8*i,4.2,"grid",w=1); seg(.3,.9+.52*i,5.4,.9+.52*i,"grid",w=1)
curve(Pt,"c2",4); [disc(x,y,.16,"ink") for x,y in Pt]; label(2.8,.35,"the city",b=True)
arrow(5.7,2.5,6.5,2.5,"ink",3); seg(6.9,2.5,11.6,2.5,"c2",w=7); [(disc(6.9+.94*i,2.5,.22,"bg","ink"),label(6.9+.94*i,3.05,"ABCDEF"[i],b=True)) for i in range(6)]; label(9.2,.35,"the map",b=True)
```

Computing itself is built in layers. Each layer uses the one below without needing its details:

```fig Each layer hides the one below it
view(0,10,0,6.6,430)
for i,(a,b) in enumerate((("Transistors and gates","electrical signals"),("Machine code","binary instructions"),("Operating system","manages hardware"),("High-level language","readable code"),("Application","what the user sees"))): box(1,.2+1.25*i,8,1.1,a,"acc",b)
```

**Two kinds:** *procedural* abstraction hides how something is done (a procedure). *Data* abstraction hides how something is stored (a list or a class).

To tell the two kinds apart, ask what you no longer need to know. When you call `sort(list)`, you don't know the *steps*, so that's procedural. When you use `student.gpa`, you don't know how the number is *stored*. It might be saved, or worked out fresh each time. That's data abstraction.

### Why it matters

A change is made in one place. The program is shorter and easier to test. People can work on different parts if they agree on the **interface**: the name, the parameters, and what comes back.

!!! ex "From copies to one procedure"
    Three lines print `"Hello, Ana!"`, `"Hello, Ben!"`, and `"Hello, Cy!"`. Cover the parts that are the same. What's left is the name, so the name becomes the parameter:

    ```
    void greet ( String name )
        print "Hello, " + name + "!"
    end greet
    ```

    The rule is: **what changes becomes a parameter, and what stays the same becomes the body.** If the greeting later becomes "Welcome", you edit one line, and you can't forget the other copies.

!!! trap "Abstraction isn't vagueness"
    "Do something with the data" isn't an abstraction. It removes detail that you do need. The right level depends on the purpose: a weather model may ignore each tree but not the mountains.

To judge the level of detail, name the question that the program has to answer. For "what time does the next train leave?" you need stations and times. The color of the train is noise. For "help passengers find the right train", the color suddenly matters.

---quiz
Q: A programmer sees three blocks of code that compute the area of three different rectangles and replaces them with one procedure `area( width, height )`. Which best describes the change?
* Decomposition
*= Abstraction
* Iteration
* Encryption
E: The specific numbers were removed and replaced by parameters, which gives a general version. Decomposition would split one task into several.
Q: A team planning a school app lists: sign in, view timetable, message teacher, submit homework. What are they doing?
*= Decomposition
* Abstraction
* Pattern recognition
* Debugging
E: They are splitting one large problem into smaller parts that can be built separately.
Q: Which is the best example of data abstraction?
* Writing comments in a program
*= Using a list to hold student names without knowing how the list is stored in memory
* Printing each value in a loop
* Converting a number to binary
E: The programmer uses the operations on the list and doesn't see the details of storage.
Q: Which detail could a model for estimating how long a school evacuation takes most reasonably leave out?
* The number of students in each room
* The width of the hallways
* The number of exits
*= The color of the walls
E: An abstraction keeps the details that affect the answer.
Q: What is the main benefit of replacing repeated code with a call to one procedure?
* The program always runs faster
* The program uses no memory
*= A correction needs to be made in only one place
* The code no longer needs testing
E: Speed usually doesn't change much and can be slightly slower. The gain is in maintaining and understanding the code.

=== number-bases | Binary, decimal, and hexadecimal
tests: 5652:II
sum: Each place is worth the base times the place to its right. Hex is just binary in groups of four.

In decimal, 253 means $2\times100+5\times10+3\times1$. Binary works the same way with powers of 2, because a circuit has two easy states.

| Place | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|
| Bit | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |

```fig Eight switches. Add the place values of the ones that are on. Each group of four is one hex digit.
view(0,10,0,4.6)
for i,b in enumerate("10110101"):
    x=.65+1.24*i+(.03 if i>3 else -.03); on=b=="1"
    rect(x-.52,1.9,1.04,1.3,"c4" if on else "soft",rx=8,line="ink" if on else "muted"); label(x,2.55,b,c="on4" if on else "muted",b=True,s=22); label(x,3.65,2**(7-i),b=on,c="ink" if on else "muted")
for a,c,t in ((.1,"acc","8 + 2 + 1 = 11 = B"),(5.1,"c3","4 + 1 = 5")): seg(a+.05,1.5,a+4.75,1.5,c,w=3); label(a+2.4,1.05,t,c=c,b=True,s=15)
label(5,.3,"B5 in hex, 181 in decimal",b=True,s=15)
```

$10110101_2=128+32+16+4+1=181$.

Why do the places double? With one digit in decimal you can count ten things, 0 to 9. Then you run out of symbols, so you start a new place worth 10. In binary you run out after 0 and 1, so the next place is worth 2. Then `11` is full at 3, and the next place is worth 4. Each new place is worth one more than everything the smaller places can hold together.

!!! ex "Reading a binary number"
    $11010_2$: write the place values under the digits, starting from the *right*: 16, 8, 4, 2, 1. Keep the ones above a 1: $16+8+2=26$. A common mistake is to start at 2 on the right. The rightmost place is always worth 1, in every base.

### Decimal to binary

Take out the largest power of 2 that fits, and repeat. $77=64+8+4+1$, so 1001101. Or divide by 2 repeatedly and read the remainders from **last to first**.

```fig 77 is filled by the largest power that fits, then the next: 64 + 8 + 4 + 1
view(0,80,-1.6,3,500,170)
x=0
for v,c in ((64,"acc"),(8,"c2"),(4,"c5"),(1,"c3")): rect(x,1,v,1.2,c,rx=1,line="bg"); label(x+v/2 if v>1 else 77.8,1.6 if v>1 else 2.6,v,"on" if v>1 else c,b=True,s=15); x+=v
for i,(p,b) in enumerate(((64,1),(32,0),(16,0),(8,1),(4,1),(2,0),(1,1))): X=10+9*i; label(X,.1,p,"muted",s=13); label(X,-.9,b,"acc" if b else "muted",b=True,s=22)
```

!!! ex "Dividing by 2"
    | 77 ÷ 2 | 38 | remainder 1 |
    |---|---|---|
    | 38 ÷ 2 | 19 | remainder 0 |
    | 19 ÷ 2 | 9 | remainder 1 |
    | 9 ÷ 2 | 4 | remainder 1 |
    | 4 ÷ 2 | 2 | remainder 0 |
    | 2 ÷ 2 | 1 | remainder 0 |
    | 1 ÷ 2 | 0 | remainder 1 |

    Read the remainders upward: `1001101`.

Why upward? The first division asks, "Is there one left over after pairing everything?" That's the ones place, the *last* digit. The next asks the same about the pairs, which is the twos place. So you find the digits from right to left.

### Hexadecimal

Base 16 uses 0–9 and then A = 10 to F = 15. Since $16=2^4$, each hex digit is exactly four bits.

`1011 0101` → B and 5 → `B5`. Check: $11\times16+5=181$.

To go from hex to binary, write four bits for every digit and keep the leading zeros: `3A` is `0011 1010`. People use hex because it's short and converts at sight. You see it in colors (`#FF8800`), memory addresses, and MAC addresses.

!!! ex "Both directions with hex"
    - `2F` to decimal: $2\times16+15=47$.
    - 200 to hex: $200\div16=12$ remainder 8. Twelve is C, so `C8`.
    - `11110` to hex: group in fours **from the right**, and add zeros on the left: `0001 1110` → `1E`.

    If you group from the left, you get `1111 0`, and the last group has the wrong place values.

### Ranges

$n$ bits give $2^n$ patterns. For whole numbers that is 0 to $2^n-1$, so 8 bits go from 0 to 255. Adding one more bit **doubles** the number of values. If a result needs more bits than there are, you get **overflow**: in 8 bits, $255+1$ wraps around to 0.

```fig With 8 bits the numbers sit on a wheel. One step past 255 lands on 0.
view(-5,5,-3,3,440)
circ(0,0,2.1,"muted"); 
for v,t in ((0,"0"),(32,"32"),(64,"64"),(96,"96"),(128,"128"),(160,"160"),(192,"192"),(224,"224")): a=radians(90-v*360/256); disc(2.1*cos(a),2.1*sin(a),.1,"ink"); label(2.62*cos(a),2.55*sin(a),t,b=True) if v else label(.25,2.55,"0",b=True,s=17,c="c2")
disc(-.44,2.05,.13,"c2"); label(-.85,2.55,"255","c2",b=True,s=17); curve([(-.42,1.8),(-.3,1.4),(-.08,1.4),(0,1.85)],"c2",3,head=True); label(0,.6,"255 + 1 = 0","c2",b=True,s=17); label(0,.05,"overflow",b=True)
```

Why does one more bit double the count? Take every pattern you already have. Put a 0 in front of each one, and then put a 1 in front of each one. That's two full sets.

To find how many bits you need, go up the powers of 2 until you have enough. For 50 states, $2^5=32$ is too few and $2^6=64$ is enough, so 6 bits. Remember that the largest number is one *less* than the count, because 0 takes one of the patterns.

### Adding in binary

$1+1=10_2$, so write 0 and carry 1. For $0110+0111$: $6+7=13=1101_2$.

!!! ex "Carrying, column by column"
    Add $0110+0111$ from the right.

    1. $0+1=1$. Write 1.
    2. $1+1=10$. Write 0, carry 1.
    3. $1+1+1=11$. Write 1, carry 1.
    4. $0+0+1=1$. Write 1.

    Result: `1101`. It's the same as decimal addition, except that you carry at 2 and not at 10.

!!! trap "Handy checks"
    A binary number that ends in 1 is odd. Adding a 0 to the right doubles the number. `10` is ten only in decimal: in binary it's 2, and in hex it's 16.
---quiz
Q: What is the largest whole number that can be stored in 6 bits?
N: 63
E: $2^6-1=63$. There are 64 values, but one of them is 0.
V: 2**6-1==63
Q: Which list is in order from least to greatest?
* $1F_{16},\ 11110_2,\ 32_{10}$
*= $11110_2,\ 1F_{16},\ 32_{10}$
* $32_{10},\ 1F_{16},\ 11110_2$
* $11110_2,\ 32_{10},\ 1F_{16}$
E: They are 30, 31, and 32.
V: int("11110",2)==30 and int("1F",16)==31
Q: What happens to the value of a binary whole number when a 0 is added at the right end?
* It increases by 1
*= It doubles
* It is multiplied by 10
* It doesn't change
E: Every bit moves one place left, and each place is worth twice as much. In decimal, the same action multiplies by 10.
Q: A system uses 5 bits for each user's ID. It must now support twice as many users. How many bits are needed?
* 5
*= 6
* 7
* 10
E: One more bit doubles the number of patterns, from 32 to 64.
Q: Which is the binary sum of $1011$ and $0110$?
* $1101$
* $10011$
*= $10001$
* $11101$
E: $11+6=17=10001_2$.
V: 0b1011+0b0110==0b10001
Q: Why is hexadecimal often used to show binary data?
* Computers store data in hexadecimal
*= Each hex digit stands for exactly four bits, so it is short and easy to convert
* Hexadecimal is more precise than binary
* Hexadecimal takes less memory to store
E: The machine still stores bits. Hex is only for people to read.

=== algorithms-and-pseudocode | Algorithms, flowcharts, and ETS pseudocode
tests: 5652:II
sum: Learn how ETS writes code before test day, so you spend your time on the logic and not the notation.

An **algorithm** is a finite, ordered set of clear steps that solves a problem. It must stop, and each step must have only one meaning. "Add some salt" isn't a step a computer can follow.

!!! ex "Is it an algorithm?"
    - "Keep guessing numbers until you feel happy." No. *Feel happy* isn't something a computer can check.
    - "Start at 1 and keep adding 2 until you reach 10." No. It goes 1, 3, 5, 7, 9, 11 and never lands on 10, so it never stops.
    - "Look at each card once, and keep the highest so far." Yes. Each step is clear, and it stops after the last card.

Every algorithm is built from just three pieces: **sequence** (one step after another), **selection** (an `if`), and **iteration** (a loop). When you read unfamiliar code, name which of these each part is before worrying about the details.

### ETS pseudocode

| Meaning | How ETS writes it |
|---|---|
| assign | `x ← 5` |
| compare | `==  ≠  <  >  ≤  ≥` |
| logic | `and`, `or`, `not` |
| arithmetic | `+ - * / ^ %` |
| remainder | `17 % 5` is 2 |
| join strings | `"a" + "b"` |
| comment | `// like this` |
| output | `print x` |

`/` gives a decimal result unless the question says otherwise, so `7 / 2` is 3.5. Arrays start at **index 0**. Blocks end with `end if`, `end for`, `end while`, and so on.

```
int findMax ( int[] list, int n )
    int max ← list[0]
    for ( int i ← 1; i < n; i ← i + 1 )
        if ( list[i] > max )
            max ← list[i]
        end if
    end for
    return max
end findMax
```

`max` starts as the first item, not 0. If it started at 0, a list of negative numbers would give the wrong answer. Questions often test this.

!!! ex "Trace it with a table"
    Run `findMax` on `{ -4, -9, -2, -7 }` with `n` = 4.

    | i | list[i] | list[i] > max? | max |
    |---|---|---|---|
    | start | | | -4 |
    | 1 | -9 | no | -4 |
    | 2 | -2 | yes | -2 |
    | 3 | -7 | no | -2 |

    It returns -2. If `max` had started at 0, no item would ever beat it, and the answer would be 0, which isn't even in the list. Starting with a real item avoids this.

    The loop starts at 1 because item 0 is already in `max`.

### Flowcharts

| Shape | Means |
|---|---|
| Oval | start or end |
| Rectangle | a process, such as an assignment |
| Diamond | a decision with yes and no exits |
| Parallelogram | input or output |

An arrow that goes back to an earlier step is a loop.

```fig Flowchart: print 1 to 5
view(0,10,0,8.2,400)
circ(4,7.6,.55,"acc",True); label(4,7.6,"Start",s=12); box(2.6,5.6,2.8,.9,"i ← 1"); arrow(4,7.05,4,6.5,"ink")
poly([(4,5),(5.6,4.1),(4,3.2),(2.4,4.1)],"c2"); label(4,4.1,"i ≤ 5?",s=13); arrow(4,5.6,4,5,"ink")
box(2.6,1.7,2.8,.9,"print i","c3"); arrow(4,3.2,4,2.6,"ink"); label(4.35,2.95,"yes",s=12); box(2.6,.2,2.8,.9,"i ← i + 1"); arrow(4,1.7,4,1.1,"ink")
seg(2.6,.65,1.2,.65,"ink"); seg(1.2,.65,1.2,4.1,"ink"); arrow(1.2,4.1,2.4,4.1,"ink"); arrow(5.6,4.1,7.6,4.1,"ink"); label(6.4,4.4,"no",s=12); circ(8.15,4.1,.55,"acc",True); label(8.15,4.1,"End",s=12)
```

```fig The shape tells you the job before you read the words
view(0,12,0,2.8,500)
ell(1.5,1.7,1.2,.65,"c5",fill=True); label(1.5,1.7,"start, end",b=True); rect(3.4,1.05,2.4,1.3,"acc",solid=False,rx=0); label(4.6,1.7,"x ← x + 1",b=True); poly([(7.6,2.65),(9,1.7),(7.6,.75),(6.2,1.7)],"c2"); label(7.6,1.7,"x > 5 ?",b=True); poly([(9.7,2.35),(11.9,2.35),(11.5,1.05),(9.3,1.05)],"c3"); label(10.6,1.7,"print x",b=True)
for x,t in ((1.5,"oval"),(4.6,"process"),(7.6,"decision"),(10.6,"input, output")): label(x,.3,t,"muted",b=True,s=13)
```

To turn a flowchart into code, look at the diamonds. If the arrows from a diamond go forward and later meet, it's an `if`. If one of them goes back to a point above the diamond, it's a loop, and the diamond holds the loop's condition.

### Same result or not?

Questions often show two versions and ask whether they're equivalent. Try ordinary values, then edge cases: 0, a negative, equal values, an empty list, and the first and last items.

!!! ex "Find the input that separates them"
    Version A prints "big" if `x > 10`. Version B prints "big" if `x ≥ 10`. Try 5 and both are silent. Try 20 and both print. They look the same until you try exactly 10: only B prints. Most near-identical pairs differ only *at the edge*, so test there first.

!!! trap "Swapping two variables"
    `a ← b` then `b ← a` leaves both with the old value of b. You need a third variable: `temp ← a`, `a ← b`, `b ← temp`.

```fig To swap two full glasses you need an empty third one
view(0,12,0,5,500)
def glass(x,y,c,t): (rect(x-.35,y,.7,.75,c,rx=2) if c else None); seg(x-.38,y,x-.38,y+1); seg(x+.38,y,x+.38,y+1); seg(x-.38,y,x+.38,y); label(x,y-.3 if t=="temp" else y+1.25,t,b=True,s=13)
for k,(A,B,T,u) in enumerate((("acc","c2",None,"start"),(None,"c2","acc","temp ← a"),("c2",None,"acc","a ← b"),("c2","acc",None,"b ← temp"))):
    X=1.5+3*k; glass(X-.65,2.6,A,"a"); glass(X+.65,2.6,B,"b"); glass(X,.9,T,"temp"); label(X,4.6,u,b=True,s=15)
    if k: arrow(*((X-.55,2.2,X-.3,1.95),(X+.2,3.1,X-.2,3.1),(X+.3,1.95,X+.55,2.2))[k-1],"ink")
```

Trace it with a = 3 and b = 8. After `a ← b`, both are 8, and the 3 is gone. Nothing in the program remembers it. An assignment doesn't trade values. It *overwrites* one. That's why you must save the value you are about to lose first.

---quiz
Q: After this code runs, what are the values of `x` and `y`?

```
int x ← 3
int y ← 8
x ← y
y ← x
```
* `x` is 8 and `y` is 3
* `x` is 3 and `y` is 8
*= `x` is 8 and `y` is 8
* `x` is 3 and `y` is 3
E: The third line replaces the 3, so it's lost. Then `y` gets the new value of `x`, which is 8.
Q: In a flowchart, which shape shows a point where the path splits according to a condition?
* Oval
* Rectangle
*= Diamond
* Parallelogram
E: A diamond holds a yes-or-no question with an exit for each answer.
Q: A procedure should return the smallest value in an array of integers. Which starting value for `min` always works, for any array with at least one item?
* 0
* 1000
* -1
*= The first item in the array
E: A fixed number fails when every item is larger than it (for 0 or -1) or when every item is above 1000. An item from the array is always a real candidate.
Q: What does this print when `n` is 6?

```
int result ← 1
while ( n > 1 )
    result ← result * n
    n ← n - 2
end while
print result
```
N: 48
E: It multiplies 6, 4, and 2: $6\cdot4\cdot2=48$. At $n=0$ the loop ends.
V: 6*4*2==48
Q: Which is not a requirement for a set of steps to be an algorithm?
* It ends after a finite number of steps
* Each step is clear
* It gives a correct result for valid input
*= It is written in a programming language
E: An algorithm can be in plain English, a flowchart, or pseudocode.
Q: Two versions of a program are meant to count the scores of 60 or more. Version A tests `score > 59` and version B tests `score ≥ 60`. When do they give different results?
* Never
* When a score is 60
*= When scores can be decimals, such as 59.5
* When a score is negative
E: For whole numbers the two conditions mean the same. But 59.5 is greater than 59 and less than 60.

=== efficiency-and-limits | Efficiency and the limits of computing
tests: 5652:II
sum: What matters is how the work grows as the input grows, not how long one run takes.

Suppose one program does $n^2$ steps and another does $100n$. For 10 items the first is faster (100 against 1000). For 10,000 items it is a hundred times slower. **Big-O** keeps only the part that dominates for large inputs and drops constants.

| Growth | Name | Doubling $n$ makes the work | Example |
|---|---|---|---|
| $O(1)$ | constant | the same | reading `list[5]` |
| $O(\log n)$ | logarithmic | one more step | binary search |
| $O(n)$ | linear | 2 times | finding the maximum |
| $O(n\log n)$ | | a little more than 2 times | merge sort |
| $O(n^2)$ | quadratic | 4 times | comparing every pair |
| $O(2^n)$ | exponential | squared | trying every subset |

```fig The same input, five kinds of growth. Small differences on the left become enormous on the right.
view(-1,21,-9,105,460,260)
axes(5,25,xl="",yl="steps")
fn(lambda x:log2(x),1,20,"c5"); fn(lambda x:x,0,20,"acc"); fn(lambda x:x*log2(x),1,20,"c3"); fn(lambda x:x*x,0,10.1,"c4",w=3); fn(lambda x:2**x,0,6.7,"c2")
label(19,10,"log n",c="c5",b=True,s=13); label(19,27,"n",c="acc",b=True,s=13); label(16.2,76,"n log n",c="c3",b=True,s=13); label(10.6,90,"n²",b=True,s=14,a="start"); label(5.9,90,"2ⁿ",c="c2",b=True,a="end",s=14)
```

To find it in code, count loops. One loop over the items is $n$. A loop inside a loop is $n\times n$. Two loops one **after** the other are $n+n$, which is still $O(n)$. A loop that halves what's left is $\log n$.

```fig A loop inside a loop fills a square. One loop after another only adds a second row.
view(0,12,0,4.8,500)
for i in range(8):
    for j in range(8): disc(.9+.42*i,1.2+.42*j,.15,"c2")
    disc(7+.5*i,3,.15,"acc"); disc(7+.5*i,2.3,.15,"acc")
label(2.37,.6,"n × n = 64 steps","c2",b=True,s=15); label(8.75,1.6,"n + n = 16 steps","acc",b=True,s=15); label(8.75,3.6,"n = 8 items","muted",s=13)
```

Why drop constants and smaller terms? Take $3n^2+50n$ steps. At $n=10$ that's $300+500$, and the $50n$ matters more. At $n=10{,}000$ it's 300 million plus half a million, and the $50n$ hardly shows. Constants also depend on the computer: a faster one cuts every count by the same factor. Big-O describes the *shape* of the growth, which no new computer changes.

!!! ex "Count the steps"
    ```
    for ( int i ← 0; i < n; i ← i + 1 )
        for ( int j ← 0; j < n; j ← j + 1 )
            print i * j
        end for
    end for
    for ( int k ← 0; k < n; k ← k + 1 )
        print k
    end for
    ```
    The nested pair prints $n\times n$ times and the last loop $n$ times. The total is $n^2+n$, which is $O(n^2)$. One loop *inside* another multiplies, and one *after* another adds.

Look at the limits as well as the nesting. A loop inside a loop that always runs exactly 10 times gives $10n$, which is still $O(n)$.

### Reasonable and unreasonable time

ETS calls polynomial growth ($n$, $n^2$, $n^3$) **reasonable** and exponential or factorial growth **unreasonable**. With 60 items, $2^{60}$ is about a billion billion. Faster hardware barely helps: a computer twice as fast lets a $2^n$ algorithm handle one more item in the same time.

Folding a piece of paper gives a feel for doubling. Ten folds make about a thousand layers, twenty make a million, and thirty make a billion. An algorithm that tries every subset doubles its work with each new item in exactly this way. Someone who doubles the speed of the computer gains only one fold.

### Heuristics

When an exact answer would take too long, use a rule that gives a good answer quickly. For the **traveling salesperson problem** (the shortest route through every city), "always go to the nearest unvisited city" is a **heuristic**. It's fast and usually decent, but not guaranteed to be the best.

```fig Always going to the nearest city starts well and can end with a long trip back
view(0,12,0,4.8,500)
N=((0.5, 2.8), (1.6, 3.0), (0.8, 1.7), (4.5, 1.7), (2.1, 1.9), (3.4, 2.7), (3.2, 3.7))
D=lambda a,b:sqrt((a[0]-b[0])**2+(a[1]-b[1])**2)
def tour(X,o,c): L=sum(D(N[o[i]],N[o[i-1]]) for i in range(7)); [seg(X+N[o[i-1]][0],N[o[i-1]][1],X+N[o[i]][0],N[o[i]][1],c,w=3) for i in range(7)]; [disc(X+x,y,.15,"ink") for x,y in N]; disc(X+N[0][0],N[0][1],.2,"c4"); return L
g=[0]; 
while len(g)<7: g.append(min([k for k in range(7) if k not in g],key=lambda k:D(N[k],N[g[-1]])))
def perm(L): return [L] if len(L)<2 else [[a]+r for a in L for r in perm([b for b in L if b!=a])]
P=min(([0]+p for p in perm(list(range(1,7)))),key=lambda o:sum(D(N[o[i]],N[o[i-1]]) for i in range(7)))
a=tour(.1,g,"c2"); b=tour(6.5,P,"c5"); label(2.8,.6,f"nearest city first: {a:.1f}","c2",b=True,s=15); label(9.2,.6,f"shortest possible: {b:.1f}","c5",b=True,s=15)
```

When is a heuristic the right choice? Ask two questions. Would the exact answer take too long? Is a good answer good enough? A delivery company is happy with a route that's 5% longer than the best if it gets one in a second. A program that checks whether a bridge will hold shouldn't guess.

### Undecidable problems

Some problems can't be solved by *any* algorithm for every input. The well-known one is the **halting problem**: no program can look at any other program and input and always say correctly whether it will stop. This isn't about speed. It has been proved impossible.

- **Decidable:** an algorithm gives a correct yes or no for every input.
- **Undecidable:** no such algorithm exists, though it may be possible to answer for *some* inputs.

Why is it impossible? Suppose someone hands you a perfect checker, `halts(program)`. Write a new program that asks the checker about *itself* and then does the opposite: if the checker says "it stops", loop forever, and if it says "it loops", stop. Whatever the checker says about this program is wrong. So a perfect checker can't exist.

Be careful about what this does *not* say. For many particular programs it's easy to tell whether they stop. What can't exist is one method that is right about all of them.

### Space

Memory is a cost too. Often you can trade one for the other: storing results so that you don't recompute them uses more space and less time.

!!! trap "Unreasonable isn't unsolvable"
    An exponential algorithm does solve the problem. It just takes too long for large inputs. Undecidable means that no algorithm works at all.
---quiz
Q: An algorithm takes 3 seconds for 1,000 items and its running time is proportional to $n^2$. About how long will it take for 4,000 items?
* 12 seconds
* 24 seconds
*= 48 seconds
* 81 seconds
E: Four times the items means $4^2=16$ times the work: $3\times16=48$.
V: 3*16==48
Q: Which code pattern takes time proportional to $n$, not $n^2$?
* A loop over $n$ items inside another loop over $n$ items
*= A loop over $n$ items followed by a second loop over $n$ items
* Comparing each of $n$ items with every other item
* Filling an $n$ by $n$ grid
E: One after the other adds: $n+n=2n$, which is linear.
Q: What does it mean to say that the halting problem is undecidable?
* It takes exponential time to solve
* Nobody has found a solution yet
*= No algorithm can give the correct answer for every program and input
* No program ever halts
E: It has been proved that there is no such algorithm. For particular programs you may still be able to tell.
Q: A delivery company needs routes for 80 stops each morning. Which approach is most practical?
* Checking every possible order of the stops
*= A heuristic that quickly finds a good route that may not be the shortest
* Giving up, because the problem is undecidable
* Using a random order
E: The number of orders is $80!$, which is far too many. The problem is decidable, so the third option is wrong, but the exact approach takes unreasonable time.
Q: Which running times are considered reasonable?
*= $n^3$
*= $n\log n$
* $2^n$
* $n!$
E: Polynomial time or better is reasonable. Exponential and factorial are not.

=== searching | Linear and binary search
tests: 5652:II
sum: Binary search throws away half the list at each look, but it works only if the list is sorted.

**Linear search** checks each item in order. It works on any list. At worst it looks at all $n$ items, and on average about half if the item is there.

**Binary search** looks at the middle. If the target is smaller, drop the right half, and if it's larger, drop the left half. Repeat.

!!! ex "Find 23 in 11 sorted items"
    List: 2, 5, 8, 12, 16, 23, 38, 41, 56, 72, 91 (indexes 0 to 10).

    Low 0, high 10, middle 5: the item is 23. Found at the first look.

    For 41: middle 5 is 23, too small, so low = 6. Middle of 6 and 10 is 8: 56, too big, so high = 7. Middle of 6 and 7 is 6 (rounding down): 38, too small, so low = 7. Middle is 7: 41. Four looks.

```fig Binary search for 41. Each look removes about half of what is left.
view(0,11,-.2,5.2,480)
L=(2,5,8,12,16,23,38,41,56,72,91)
for r,(lo,hi,m) in enumerate(((0,10,5),(6,10,8),(6,7,6),(7,7,7))):
    y=4.1-1.25*r
    for i,v in enumerate(L):
        live=lo<=i<=hi; rect(i+.04,y,.92,.9,("c5" if v==41 else "c4") if i==m else "blue1" if live else "soft",rx=4)
        label(i+.5,y+.45,v,c=("on" if v==41 else "on4") if i==m else "ink" if live else "faint",b=i==m)
```

```
int binarySearch ( int[] a, int n, int target )
    int low ← 0
    int high ← n - 1
    while ( low ≤ high )
        int mid ← ( low + high ) / 2     // integer division
        if ( a[mid] == target )
            return mid
        else if ( a[mid] < target )
            low ← mid + 1
        else
            high ← mid - 1
        end if
    end while
    return -1
end binarySearch
```

If you wrote `low ← mid` instead of `mid + 1`, the search could get stuck on the same two items forever.

Why does binary search need sorted data? When you see that the middle is 23 and you want 41, you throw away everything to the left *without looking at it*. That's safe only if you know that everything to the left is smaller, and sorting is what guarantees that.

Three details are easy to get wrong:

- `low ≤ high`, not `low < high`. When the two are equal there is still one item to check.
- `mid + 1` and `mid - 1`. You've already looked at the middle, so leave it out.
- When `low` passes `high`, nothing is left, so the item isn't there and the procedure returns -1.

!!! ex "When the item isn't there"
    Look for 40 in the same list. Middle 5 is 23, go right. Middle 8 is 56, go left. Middle 6 is 38, go right, so low = 7. Middle 7 is 41, too big, so high = 6. Now low is greater than high. Stop: not found, after four looks. You never had to check the other seven items.

### How many looks?

Halving 1000 repeatedly gives 500, 250, 125, 62, 31, 15, 7, 3, 1. So 10 looks are enough at worst. In general it's the smallest $k$ with $2^k>n$. Doubling the list costs one more look. A million items need only 20.

```fig The most looks each search could need. The blue bars barely grow.
view(0,12,0,4.6,500)
for k,(n,b,w) in enumerate((("10","4",.55),("1,000","10",3.4),("1 million","20",7.6))):
    y=3.5-1.45*k; label(2.1,y+.35,n+" items",a="end",b=True); rect(2.4,y+.38,(.2,.32,.5)[k],.38,"acc",rx=1); label(2.55+(.2,.32,.5)[k],y+.57,f"binary: {b}","acc",a="start",b=True,s=13); rect(2.4,y-.1,w,.38,"c2",rx=1); label(2.55+w,y+.09,n,"c2",a="start",b=True,s=13)
solid([(9,.45),(9.2,.45),(9.4,1.05),(9.2,1.05)],"bg"); label(6.5,.15,"orange = linear (bars not to scale)","muted",s=12)
```

You have seen this before: it's how you guess a number from 1 to 1000 when told "higher" or "lower". Each question cuts the possibilities in half. Ten yes-or-no answers can separate $2^{10}=1024$ things, which covers 1000 but wouldn't cover 1100. That's also why doubling the list costs only *one* more look. The first look removes the half you added.

### Which to use

- Unsorted and searched once: linear. Sorting first costs more than the search saves.
- Sorted, or searched many times: binary, after sorting once.
- Very short lists: it doesn't matter.

!!! ex "Is sorting worth it?"
    A list has 1,000 unsorted names. Sorting takes about 10,000 steps.

    - **One search:** linear needs at most 1,000 steps. Sorting first needs 10,000 + 10. Use linear.
    - **500 searches:** linear needs up to 500,000 steps. Sorting once and then 500 binary searches needs $10{,}000+500\times10=15{,}000$. Sort first.

    The cost of sorting is paid once and shared by every search after it.

!!! trap "Unsorted data"
    Binary search on an unsorted list doesn't crash. It just may miss an item that is there, which is worse because nobody notices.

```fig Looking for 9 in an unsorted list. The middle is 7, so it goes right and throws away the half with the 9.
view(0,10,0,3)
cells(1.5,1.4,(3,9,7,2,5),1.4,1,"muted",hi=(2,),hc="acc",s=18); rect(1.5,1.4,2.8,1,"bad",solid=False,rx=0); label(2.9,2.75,"thrown away","bad",b=True); label(5,1,"9 > 7","acc",b=True); arrow(5.75,1,7.4,1,"acc",2.5); label(7.1,2.75,"searched, never found",b=True)
```
---quiz
Q: What must be true of a list before binary search can be used?
* It has an even number of items
* It has no repeated items
*= It is in sorted order
* It contains only numbers
E: The method decides which half to drop by comparing with the middle. That makes sense only if the list is in order. Names can be searched too, in alphabetical order.
Q: The list is 3, 7, 9, 14, 20, 26, 31, and the target is 26. Which values does binary search examine, in order?
* 3, 7, 9, 14, 20, 26
*= 14, 26
* 14, 20, 26
* 20, 26
E: The middle is index 3 (14), which is too small. The middle of indexes 4 to 6 is index 5 (26).
Q: A linear search looks for a value that isn't in a list of 500 items. How many items does it examine?
N: 500
E: It can't be sure until it has checked every one.
Q: An unsorted list of 10,000 names must be searched exactly once. Which approach does the least work?
*= Linear search
* Sort, then binary search
* Binary search without sorting
* Sort, then linear search
E: Sorting takes more steps than one linear search. Binary search without sorting may give a wrong answer.
Q: A binary search of 1,000,000 sorted items takes at most 20 looks. About how many are needed for 2,000,000?
* 40
*= 21
* 25
* 400
E: Each look halves the list, so doubling it adds one look.

=== sorting | Sorting algorithms
tests: 5652:II
sum: Know how each sort moves items, so that you can recognize it from a list after a few passes.

Start with **7 3 9 1 5** for each.

### Selection sort

Find the smallest item in the unsorted part and swap it to the front.

`7 3 9 1 5` → `1 3 9 7 5` → `1 3 9 7 5` → `1 3 5 7 9`

```fig Selection sort on 7 3 9 1 5. Green bars are in their final places.
view(0,12,0,4.2,480)
for k,(L,n) in enumerate((((7,3,9,1,5),0),((1,3,9,7,5),1),((1,3,9,7,5),2),((1,3,5,7,9),3))):
    for i,v in enumerate(L): rect(.15+3*k+.53*i,1,.47,.3*v,"c5" if i<n else "acc",rx=2); label(.385+3*k+.53*i,.65,v,s=13)
    label(1.45+3*k,.15,"start" if k==0 else "pass "+str(k),b=True,s=13)
```

Look at the second arrow: nothing changed, because 3 was already the smallest of what was left. Selection sort doesn't notice that the work is done. It still has to look through the whole unsorted part to be sure. That's why it takes the same time on a sorted list as on a shuffled one.

After $k$ passes, the first $k$ items are the smallest ones, in their final places.

### Insertion sort

Take the next item and slide it back into place among those already done, as when sorting a hand of cards.

`7 3 9 1 5` → `3 7 9 1 5` → `3 7 9 1 5` → `1 3 7 9 5` → `1 3 5 7 9`

After $k$ passes, the first $k+1$ items are in order *among themselves* but may not be final. It's very fast on a list that's nearly sorted.

Follow the 1. It's compared with 9, then 7, then 3, and each of them moves one place to the right to make room. On a list that's nearly sorted, each item stops after one comparison, so the whole job takes about $n$ steps. On a list in reverse order, each item travels all the way to the front, which is the worst case.

### Bubble sort

Compare neighbors and swap them if they're out of order, again and again.

`7 3 9 1 5` → `3 7 1 5 9` → `3 1 5 7 9` → `1 3 5 7 9`

After $k$ passes, the **last** $k$ items are the largest, in their final places.

Why does the largest end up last after one pass? Once the largest item is reached, it wins every comparison that follows, so it's carried along to the end. The second pass does the same for the second largest. Small items, on the other hand, move left only one place per pass, which is what makes bubble sort slow.

### Merge sort

Split the list in half until each piece has one item, then merge pairs of sorted pieces. It is recursive, and needs extra memory for the merging.

```fig Split down to single items, then merge in order on the way back up
view(0,12,0,6.6,500)
def row(y,G,c,w=.72):
    for x,V in G: cells(x-len(V)*w/2,y,V,w,.7,c,s=14)
row(5.7,((6,(7,3,9,1,5)),),"muted"); row(4.5,((3.3,(7,3)),(8.6,(9,1,5))),"muted"); row(3.3,((2.2,(7,)),(4.4,(3,)),(7.1,(9,)),(9.8,(1,5))),"muted")
row(2.1,((3.3,(3,7)),(8.6,(1,5,9))),"acc"); row(.9,((6,(1,3,5,7,9)),),"c5")
for a,b,c,d in ((5,5.65,3.6,5.25),(7,5.65,8.3,5.25),(3,4.45,2.4,4.05),(3.6,4.45,4.2,4.05),(8.1,4.45,7.3,4.05),(9.1,4.45,9.6,4.05),(2.4,3.25,3,2.85),(4.2,3.25,3.6,2.85),(7.3,3.25,8.1,2.85),(9.6,3.25,9.1,2.85),(3.6,2.05,5.2,1.65),(8.3,2.05,6.8,1.65)): arrow(a,b,c,d,"ink",1.5)
label(11.9,4.85,"split",a="end",b=True); label(11.9,2.45,"merge","acc",a="end",b=True); label(6,.4,"1 and 5 also split and merge in between","muted",s=12)
```

!!! ex "Merging two sorted halves"
    Merge `3 7 9` and `1 5`. Compare only the *front* items each time.

    1. 3 or 1? Take 1. Left: `3 7 9` and `5`.
    2. 3 or 5? Take 3.
    3. 7 or 5? Take 5. The second list is empty.
    4. Take the rest: 7, 9.

    Result: `1 3 5 7 9`. This is fast because each half is already in order, so the smallest item left must be at one of the two fronts.

Why $n\log n$? Halving $n$ items down to single ones takes about $\log_2n$ levels, and merging at each level touches all $n$ items.

### Quicksort

Choose a pivot, put smaller items before it and larger ones after, then do the same to each side.

| Sort | Typical | Worst | Notes |
|---|---|---|---|
| Selection | $n^2$ | $n^2$ | few swaps, never faster |
| Insertion | $n^2$ | $n^2$ | about $n$ if nearly sorted |
| Bubble | $n^2$ | $n^2$ | about $n$ if already sorted and it stops early |
| Merge | $n\log n$ | $n\log n$ | needs extra memory |
| Quick | $n\log n$ | $n^2$ | bad pivots cause the worst case |

Quicksort is at its best when the pivot lands near the middle, so that each side has about half the items. If the pivot is always the smallest, one side is empty and the other has everything else, and it turns into a slow selection sort. Taking the first item as the pivot of an already sorted list does exactly that.

For 1000 items, $n^2$ is a million and $n\log_2n$ is about 10,000.

!!! trap "Identify it from a snapshot"
    Look at the ends. Smallest items fixed at the front suggests selection. Largest items fixed at the end suggests bubble. A front part that's in order but missing small values that appear later is insertion.

```fig The same list after two passes of each sort. The outlined part gives it away.
view(0,12,0,4.8,500)
for k,(t,V,H,u) in enumerate((("selection",(1,3,9,7,5),(0,1),"smallest, final"),("insertion",(3,7,9,1,5),(0,1,2),"in order, but 1 is still to come"),("bubble",(3,1,5,7,9),(3,4),"largest, final"))):
    y=3.6-1.5*k; label(2.1,y+.4,t,a="end",b=True,s=15); cells(2.4,y,V,.85,.8,"muted",hi=H,hc=("c5","c4","c5")[k],s=16); label(6.95,y+.4,u,a="start",b=True,s=13)
```
---quiz
Q: A list starts as 8 4 6 2 9 1. After two passes of a sort it is 1 2 6 4 9 8. Which sort is it?
*= Selection sort
* Insertion sort
* Bubble sort
* Merge sort
E: The two smallest values are in their final places at the front. Pass 1 swaps 8 and 1, and pass 2 swaps 4 and 2.
Q: A list starts as 5 2 8 1 9 3. After some passes it is 1 2 5 8 9 3. Which sort is it?
* Selection sort
*= Insertion sort
* Bubble sort
* Quicksort
E: The first five are in order among themselves and the 3 hasn't been handled yet. Selection sort would have put 3 in third place by now, and bubble sort would have 9 at the end.
Q: What is the list 6 2 8 3 after one full pass of bubble sort, moving left to right?
* 2 3 6 8
*= 2 6 3 8
* 2 6 8 3
* 3 2 6 8
E: Compare 6 and 2, swap: 2 6 8 3. Compare 6 and 8, no swap. Compare 8 and 3, swap: 2 6 3 8.
Q: A log of 100,000 records is already in order except for a few recent ones. Which simple sort is the best choice?
* Selection sort
*= Insertion sort
* Any of them, because they all take $n^2$ steps
* None, because it's already sorted
E: Insertion sort does little work when each item is near its place. Selection sort always searches the entire unsorted part.
Q: Why is merge sort faster than selection sort for large lists?
* It uses no comparisons
*= It splits the list about $\log n$ times and does about $n$ work at each level
* It uses less memory
* It works only on sorted lists
E: That gives $n\log n$ against $n^2$. It uses more memory, not less.

=== recursion | Recursion
tests: 5652:II
sum: A recursive procedure solves a big case by calling itself on a smaller one, until it reaches a case it can answer directly.

Every recursive procedure needs two things:

1. A **base case** that returns without calling itself.
2. A **recursive case** that moves *toward* the base case.

```
int factorial ( int n )
    if ( n == 0 )
        return 1
    end if
    return n * factorial( n - 1 )
end factorial
```

Think of standing in a long line and wanting to know your position. You ask the person in front, "What's your number?" They don't know either, so they ask the next person. The one at the front says, "I'm 1", and the answers come back: 2, 3, 4. The front person is the base case. Everyone else does a small piece of work, adding 1, and trusts the answer from ahead.

To write one, don't try to follow every call in your head. Ask, "If someone gave me the answer for the slightly smaller problem, how would I finish?" For a factorial: given $(n-1)!$, multiply by $n$.

### Tracing

Write each call on its own line and leave it waiting. When you hit the base case, fill in the answers from the bottom up.

```
factorial(4) = 4 * factorial(3)
factorial(3) = 3 * factorial(2)
factorial(2) = 2 * factorial(1)
factorial(1) = 1 * factorial(0)
factorial(0) = 1
then 1, 1, 2, 6, 24
```

```fig Calls go down the stairs to the base case. Answers come back up.
view(0,10,0,5.6)
for i,(n,a) in enumerate(((4,24),(3,6),(2,2),(1,1),(0,1))):
    x,y=1.05*i,4.5-1.05*i; rect(x,y,2.3,.8,"c5" if n==0 else "acc",rx=5); label(x+1.15,y+.4,f"factorial({n})",c="on",b=True,s=13)
    if n: label(x+2.5,y+.4,f"waits, then returns {a}",a="start",s=13)
    else: label(x+2.5,y+.4,"base case: returns 1",a="start",c="c5",b=True,s=13)
curve([(.35,4.2),(.6,2.4),(3.8,.35)],"c2",2.5,head=True); label(.1,1.5,"calls",c="c2",b=True,a="start")
curve([(9.6,.6),(9.75,2.6),(9.2,5)],"c5",2.5,head=True); label(9.2,5.35,"answers",c="c5",b=True)
```

Each waiting call uses memory on the **call stack**. If the base case is missing or never reached, calls pile up until the memory is gone: a **stack overflow**. `factorial(-1)` does that here, since subtracting 1 moves away from 0.

!!! ex "Trace one you haven't seen"
    ```
    int mystery ( int n )
        if ( n < 10 )
            return n
        end if
        return ( n % 10 ) + mystery( n / 10 )     // integer division
    end mystery
    ```

    ```
    mystery(472) = 2 + mystery(47)
    mystery(47)  = 7 + mystery(4)
    mystery(4)   = 4      // base case
    ```

    Now go back up: $7+4=11$, and $2+11=13$. It adds the digits.

    `n % 10` is the last digit, and `n / 10` is the number without it. Each call has one digit fewer, so it must reach the base case.

### Before or after the call

```
void show ( int n )
    if ( n > 0 )
        show( n - 1 )
        print n
    end if
end show
```

`show(3)` prints 1 2 3, because each print waits until the smaller call is finished. Put the print *before* the call and it prints 3 2 1.

```fig A folder holds files and more folders, and each of those is the same problem, only smaller
view(0,12,0,4.8,500)
def fold(x,y,w,h,c,t): rect(x,y+h-.1,w*.35,.3,c,rx=3); rect(x,y,w,h,c,solid=False,rx=4); label(x+.2,y+h-.32,t,a="start",b=True,s=13)
fold(.4,.3,11.2,4,"acc","school"); page(.8,.7,.8,1.1,"muted"); page(1.9,.7,.8,1.1,"muted"); fold(3.1,.6,8.1,2.9,"c2","math"); page(3.5,.9,.8,1.1,"muted"); fold(4.8,.85,6,1.95,"c5","unit 1"); page(5.3,1.1,.75,1,"muted"); page(6.4,1.1,.75,1,"muted"); lines(9,1.6,["only files here:","base case"],"c5",b=True,s=13)
```

Why does the order change? In `show`, the line `print n` is waiting under the recursive call. `show(3)` can't print until `show(2)` is completely finished, and that can't print until `show(1)` is. So the smallest prints first. When the print comes before the call, each one prints at once and *then* hands over to the smaller call.

### Recursion or a loop?

Anything you can do with recursion you can do with a loop, and the reverse. Recursion is clearer for things that contain smaller copies of themselves: folders inside folders, trees, and merge sort. A loop usually uses less memory.

Checking a recursive procedure takes three questions:

1. Is there a base case?
2. Does every call get closer to it?
3. Is the smaller answer used correctly?

`factorial(n)` with `if (n == 1)` as the base case passes for 4 but fails for 0: it goes to -1, -2, and never stops. Always try the smallest input allowed.

!!! trap "Calls that branch"
    `fib(n) ← fib(n-1) + fib(n-2)` recomputes the same values many times. `fib(5)` makes 15 calls in total. The number of calls grows exponentially, while a loop needs about $n$ steps.

```fig fib(5) makes 15 calls. The same answers are worked out again and again.
view(0,12,0,5.2,500)
C={3:"c2",2:"c5",1:"muted",0:"muted",4:"acc",5:"acc"}
def T(n,x,y,w):
    if n>1:
        for m,d in ((n-1,-w),(n-2,w)): seg(x,y,x+d,y-1,"muted"); T(m,x+d,y-1,w*.53)
    disc(x,y,.33,C[n]); label(x,y,n,"on",b=True,s=14)
T(5,6.2,4.7,2.9); lines(8.2,.55,["3 worked out 2 times","2 worked out 3 times"],"ink",a="start",b=True,s=13,gap=1.6)
```

Compare the two kinds. `factorial(5)` makes one call at each level, 6 calls in all. `fib` makes two calls at each level, so the tree spreads out. `fib(3)` is worked out twice inside `fib(5)`, and `fib(30)` makes over two million calls. The repair is to *save* each answer the first time and look it up after that, which is called **memoization**.

---quiz
Q: What does `mystery( 4 )` return?

```
int mystery ( int n )
    if ( n ≤ 1 )
        return 1
    end if
    return mystery( n - 1 ) + n
end mystery
```
N: 10
E: It adds $4+3+2+1$. The base case gives 1 when $n$ is 1.
V: 4+3+2+1==10
Q: What does `f( 13 )` print?

```
void f ( int n )
    if ( n > 0 )
        f( n / 2 )       // integer division
        print n % 2
    end if
end f
```
* 1011
*= 1101
* 13
* 1110
E: The calls are 13, 6, 3, 1, 0. The prints happen on the way back: 1, 1, 0, 1. It converts to binary: $13=1101_2$.
V: bin(13)=="0b1101"
Q: What is wrong with this procedure?

```
int count ( int n )
    if ( n == 0 )
        return 0
    end if
    return 1 + count( n - 2 )
end count
```
* It has no base case
*= It never reaches the base case when `n` is odd
* It always returns 0
* It can't call itself inside a return statement
E: From 5 it goes to 3, 1, -1, -3, and so on, skipping 0. Using `n ≤ 0` would repair it.
Q: Which problem is the most natural fit for recursion?
* Adding two numbers
* Printing a message 10 times
*= Finding the total size of a folder that may contain other folders
* Reading one line of input
E: A folder's size is its files plus the sizes of the folders inside it, which is the same problem on something smaller.
Q: What happens when a recursive procedure has no base case?
* It returns 0
* It runs once
*= It keeps calling itself until the memory for calls runs out
* The compiler turns it into a loop
E: Each call adds to the call stack, which leads to a stack overflow.

=== randomness | Random numbers
tests: 5652:II
sum: Computers follow instructions exactly, so most "random" numbers come from a formula that only looks random.

A **pseudorandom number generator** starts from a number called a **seed** and applies a formula over and over. The results pass tests for randomness, but the same seed always gives the same sequence. **True** randomness comes from the physical world, such as electrical noise or the timing of key presses.

That repeatability is useful. With a fixed seed you can rerun a simulation exactly, which makes it possible to debug. For passwords and encryption it's a weakness: if someone can guess the seed (say, the clock time), they can work out the "random" key. Security needs a special unpredictable generator.

```fig Same seed in, same "random" numbers out, every time
view(0,12,0,4,500)
for k,(s,V,c) in enumerate(((42,(6,1,4,4,2),"acc"),(42,(6,1,4,4,2),"acc"),(7,(3,5,1,6,6),"c2"))):
    y=3-1.2*k; chip(1.2,y+.35,f"seed {s}",c,14,1.9); arrow(2.3,y+.35,3.2,y+.35,"ink"); rect(3.4,y,2.3,.75,"muted",solid=False); label(4.55,y+.37,"formula",b=True); arrow(5.9,y+.35,6.8,y+.35,"ink"); cells(7,y,V,.8,.75,c,s=16)
label(11.3,2.75,"=",b=True,s=22)
```

Here is a tiny generator: multiply by 5, add 3, and keep the remainder after dividing by 16. Start from the seed 7:

$7\to(7\cdot5+3)\bmod16=6\to(33)\bmod16=1\to8\to11\to10\to\dots$

The numbers look mixed up, but there's nothing random about them. Start from 7 again and you'll get the same list. Real generators use far bigger numbers, so the pattern takes an enormous time to repeat.

Programs often take the clock time as the seed, so that a game is different every time you play. That's fine for a game. For a password, an attacker who knows roughly when you made it can try every second of that day, which is only 86,400 possibilities.

### Getting the range you want

If `random()` gives a decimal from 0 up to but not including 1, then this gives a whole number from `low` to `high`:

`floor( random() * ( high - low + 1 ) ) + low`

The $+1$ is there because you need to count both ends. For a die: `floor( random() * 6 ) + 1`.

If `randInt(a, b)` includes both ends, then `randInt(1, 6) + randInt(1, 6)` isn't the same as `randInt(2, 12)`. Two dice make 7 more likely than 2, while the second version makes every total equally likely.

```fig Two dice pile up at 7. randInt(2, 12) treats every total the same.
view(0,12,-.5,4.6,500)
bars(.3,0,[1,2,3,4,5,6,5,4,3,2,1],.4,.08,.55,"acc",[str(k) for k in range(2,13)],show=False,hi=(5,)); bars(6.5,0,[3.27]*11,.4,.08,.55,"c5",[str(k) for k in range(2,13)],show=False)
label(2.9,4.2,"randInt(1, 6) + randInt(1, 6)",b=True,s=13); label(9.1,4.2,"randInt(2, 12)",b=True,s=13); label(2.9,3.6,"6 of 36 ways","c2",b=True,s=12)
```

!!! ex "Build the formula in steps"
    You want a whole number from 5 to 12.

    1. How many values? $12-5+1=8$.
    2. `random() * 8` gives a decimal from 0 up to, but not including, 8.
    3. `floor` cuts it to a whole number from 0 to 7.
    4. Add 5: from 5 to 12 ✓.

    Check the ends. The smallest `random()` is 0, which gives 5. The largest is just under 1, which gives $7+5=12$. Without the $+1$ you would never get 12.

Why does a total of 7 come up most? There are six pairs that make 7, from 1+6 to 6+1, and only one pair that makes 2. Each pair is equally likely, but the totals aren't.

### What it's used for

- Games: shuffles, dice, enemy moves
- Simulation: customers arriving, disease spreading
- Sampling: choosing people for a survey
- Security: keys and one-time codes
- Algorithms: choosing a random pivot in quicksort, so that no particular input is always slow

A **Monte Carlo** method estimates an answer by random trials. Throw random points at a square with a circle inside it. The fraction that lands in the circle is about $\frac\pi4$. More trials give a better estimate.

```fig Monte Carlo: count the random points that land in the circle, and you can estimate π
view(0,10,0,5)
rect(.2,.2,4.6,4.6,"soft",rx=0,line="ink"); circ(2.5,2.5,2.3,"acc",True)
s=[7]; n=[0]
def r(): s[0]=(s[0]*16807)%2147483647; return s[0]/2147483647
for i in range(8): r()
for i in range(200):
    a,b=r(),r(); q=(a-.5)**2+(b-.5)**2<=.25; n[0]+=q; disc(.2+4.6*a,.2+4.6*b,.055,"acc" if q else "c2")
lines(7.5,3.6,[f"{n[0]} of 200 points","are in the circle"],b=True,s=15); lines(7.5,2.1,[f"4 × {n[0]}/200 = {4*n[0]/200:.2f}","π = 3.14…"],"muted",s=15)
```

!!! ex "Estimating π"
    You throw 1,000 random points, and 790 land in the circle. The fraction is 0.79, and that should be close to $\frac\pi4$. So $\pi\approx4(0.79)=3.16$.

    Why $\frac\pi4$? If the radius is 1, the circle's area is $\pi$ and the square around it is $2\times2=4$. Points spread evenly, so the share that lands in the circle is the share of the area.

    To make the error about half as large, you need about four times as many points.

!!! trap "One run proves little"
    The program's output changes from run to run. To test code that uses random numbers, fix the seed, or check the range and the average over many runs.

What can you check when the output keeps changing? For a die, run it 6,000 times. Every result must be from 1 to 6, each should appear about 1,000 times, and both 1 *and* 6 must appear. If 6 never does, the $+1$ is missing. A single roll of 4 would have told you nothing.

---quiz
Q: `random()` returns a decimal $r$ with $0\le r<1$. Which expression gives a random whole number from 5 to 12, including both?
* `floor( random() * 12 ) + 5`
* `floor( random() * 7 ) + 5`
*= `floor( random() * 8 ) + 5`
* `floor( random() * 5 ) + 12`
E: There are $12-5+1=8$ values. Using 7 never gives 12.
Q: Why might a programmer set a fixed seed?
* To make the numbers truly random
* To make the program run faster
*= To get the same sequence each time so that a bug can be reproduced
* To make a password harder to guess
E: The same seed gives the same sequence, which is bad for security but good for debugging.
Q: Which source gives numbers that are truly random, not pseudorandom?
* A formula seeded with the current time
* A formula seeded with 0
*= Measurements of radioactive decay
* The digits of $\pi$ in order
E: Physical processes are unpredictable. A formula always gives the same results from the same start.
Q: A program simulates 10 coin flips and gets 8 heads. What is the best conclusion?
* The random number generator is broken
*= This can happen by chance, so more trials are needed to judge
* The coin has an 80% chance of heads
* The next flips will mostly be tails
E: Eight or more heads in 10 fair flips happens about 5% of the time.
V: abs(R(45+10+1,1024)-R(5469,100000))<R(1,1000)
Q: Which expression simulates the sum of two ordinary dice? `randInt(a, b)` includes both ends.
* `randInt( 2, 12 )`
* `2 * randInt( 1, 6 )`
*= `randInt( 1, 6 ) + randInt( 1, 6 )`
* `randInt( 1, 12 )`
E: The first makes 2 and 7 equally likely. The second can give only even numbers.
