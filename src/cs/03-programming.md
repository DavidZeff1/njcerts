=== variables-and-operators | Variables, types, and operators
tests: 5652:III
sum: A variable is a named place holding one value of one type, and operators run in a fixed order.

| Type | Holds | Watch for |
|---|---|---|
| `int` | whole numbers | overflow, and dividing by another int |
| `double`, `float` | decimals | tiny rounding errors |
| `boolean` | true or false | |
| `char` | one character | `'7'` isn't the number 7 |
| `String` | text | `+` joins |

```fig Each variable is a labeled jar that accepts only one type of thing
view(0,10,0,3.9)
for i,(t,v,n,c) in enumerate((("int","17","age","acc"),("double","3.9","gpa","c3"),("boolean","true","passed","c5"),("char","'7'","key","c2"),("String",'"Ana"',"name","c4"))):
    x=.15+1.98*i; rect(x+.25,2.75,1.3,.32,c,rx=3); rect(x,.75,1.8,2,c,False,14); label(x+.9,1.95,v,b=True,s=18); chip(x+.9,1.15,t,c,12,1.45); label(x+.9,.35,n,b=True); 
label(5,3.55,"the value is inside, the type is on the jar, the name is below",c="muted",s=13)
```

A **constant** is a value that is given a name and never changes, such as `TAX_RATE`. Names like that are easier to read than `0.06625`, and you change the value in one place.

What does `x ← x + 1` mean? As algebra it makes no sense, because no number equals itself plus one. But `←` is an instruction and not a statement of fact. It says, "Work out the right side using the old value, then store the result under the name on the left." If `x` was 5, the right side is 6, and now `x` is 6.

!!! ex "Trace the assignments"
    ```
    int a ← 4
    int b ← a + 2
    a ← 10
    print b
    ```
    It prints 6. When `b` was set, `a` was 4. Changing `a` later doesn't go back and change `b`. A variable stores a *value*, and doesn't remember where it came from. This differs from a spreadsheet, where a formula updates by itself.

### Integer division and remainder

In most languages, dividing two ints drops the decimal part. ETS says in the question when `/` does that. `17 % 5` is 2, the remainder. Remainders have many uses:

- `n % 2 == 0` tests for even
- `n % 10` gives the last digit
- `i % 7` cycles through 0 to 6, like days of the week

```fig 17 % 5: fill groups of 5, and the 2 that don't fit are the answer
view(0,12,0,3.4,500)
for g in range(3): rect(.4+2.9*g,1.3,2.7,1.2,"acc",solid=False); [disc(.75+2.9*g+.5*i,1.9,.18,"acc") for i in range(5)]
[disc(9.5+.55*i,1.9,.18,"c2") for i in range(2)]; label(4.6,.7,"17 / 5 gives 3 full groups","acc",b=True); label(9.8,.7,"17 % 5 is 2","c2",b=True); label(9.8,2.85,"left over","c2",b=True)
```

!!! ex "Using both together"
    Turn 200 minutes into hours and minutes: `200 / 60` with integer division is 3, and `200 % 60` is 20. So 3 hours and 20 minutes. The quotient counts the full groups, and the remainder is what's left over.

    To take a number apart digit by digit, use 10. For 572: `572 % 10` is 2 (the last digit), and `572 / 10` is 57 (the rest).

A trap to watch for: with ints, `1 / 2 * 10` is 0, because `1 / 2` becomes 0 first. But `10 * 1 / 2` is 5. Work from left to right and cut off the decimal *at each step*.

### Order of operations

1. parentheses
2. `^`
3. `not`, and a negative sign
4. `* / %` from left to right
5. `+ -` from left to right
6. `<  >  ≤  ≥`, then `==  ≠`
7. `and`
8. `or`

So `a or b and c` means `a or (b and c)`. Use parentheses when it isn't obvious.

```fig i % 7 goes round and round like the days of the week, so day 10 lands on 3
view(-4.2,5.6,-2.6,2.7,440)
circ(0,0,1.9,"muted")
for k in range(7): a=radians(90-k*360/7); disc(1.9*cos(a),1.9*sin(a),.33,"c2" if k==3 else "acc"); label(1.9*cos(a),1.9*sin(a),k,"on",b=True,s=15)
curve([(1.25*cos(radians(90-t)),1.25*sin(radians(90-t))) for t in range(0,500,25)],"c2",2.5,head=True); lines(2.9,1.1,["day 10:","one full lap,","then 3 more"],a="start",b=True,s=14)
```

!!! ex "One step at a time"
    Evaluate `7 + 3 * 2 > 10 and not ( 5 == 4 )`.

    1. Parentheses: `5 == 4` is false.
    2. `not false` is true.
    3. `3 * 2` is 6, and `7 + 6` is 13.
    4. `13 > 10` is true.
    5. `true and true` is **true**.

    The order makes sense when you see what each level needs. Arithmetic makes numbers, comparisons turn numbers into true or false, and logic combines those.

### Joining text and numbers

`"5" + "3"` is `"53"`, not 8. Input typed by a user is usually text, so you must convert it before doing arithmetic. Changing a value's type is called **casting**. Casting 3.9 to an int gives 3, because it cuts and doesn't round.

Why does `+` do two jobs? It looks at the types. Between two numbers it adds, and if either side is text, most languages join. Going from left to right, `1 + 2 + "3"` is `"33"`: first $1+2=3$, then 3 joined to `"3"`. But `"1" + 2 + 3` is `"123"`, because the first step already made text.

### Decimals aren't exact

One tenth can't be stored exactly in binary, just as $\frac13$ can't be in decimal. So `0.1 + 0.2 == 0.3` is false in many languages. Check whether two decimals are *close*: `abs(a - b) < 0.0001`. For money, store whole cents.

Add 0.1 ten times and the result may be 0.9999999999999999. Each stored value is off by a tiny amount, and the errors pile up. So a loop that runs `while ( x ≠ 1.0 )` may step right over 1 and never stop. Count with whole numbers, and use decimals for measuring.

!!! trap "= and =="
    One assigns and the other compares. ETS avoids the confusion by using `←` to assign, but questions about real code may not.
---quiz
Q: What is the value of `3 + 4 * 2 ^ 2 % 5`?
N: 4
E: The power comes first: $2^2=4$. Then `4 * 4 = 16` and `16 % 5 = 1`, from left to right. Then $3+1=4$.
V: 3+4*2**2%5==4
Q: A user types 12 and 30 into two text boxes, and a program shows their sum as 1230. What is the cause?
* Integer overflow
*= The inputs were joined as strings and never converted to numbers
* The variables were given poor names
* The program used `*` instead of `+`
E: `+` joins strings. Convert each input to a number first.
Q: Which expression is true exactly when a year `y` is divisible by 4 but not by 100?
* `y % 4 == 0 or y % 100 ≠ 0`
*= `y % 4 == 0 and y % 100 ≠ 0`
* `y / 4 == 0 and y / 100 ≠ 0`
* `y % 4 ≠ 0 and y % 100 == 0`
E: Both conditions must hold, so use `and`. A remainder of 0 means divisible.
Q: A program tests `total == 0.3` after adding 0.1 three times, and the test fails. Why?
* The variable `total` is out of scope
*= 0.1 has no exact binary representation, so small rounding errors add up
* 0.1 is stored as a string
* The computer added in the wrong order
E: Compare with a small tolerance instead.
Q: `n` is a positive integer. Which expression gives its tens digit? (Division of integers drops the decimal part.)
* `n % 10`
* `n / 10`
*= `( n / 10 ) % 10`
* `( n % 10 ) / 10`
E: For 4827: `4827 / 10 = 482`, and `482 % 10 = 2`. The first option gives the ones digit.
V: (4827//10)%10==2

=== conditions-and-logic | Conditions and Boolean logic
tests: 5652:III
sum: A chain of else-ifs stops at the first true test, so the order of the tests can change the result.

```
if ( score ≥ 90 )
    grade ← "A"
else if ( score ≥ 80 )
    grade ← "B"
else
    grade ← "C"
end if
```

```fig A score of 85 stops at the first gate that says yes
view(0,10,0,5.2)
def gate(x,y,t): solid([(x-1.35,y),(x,y+.85),(x+1.35,y),(x,y-.85)],"c4"); label(x,y,t,c="on4",b=True,s=14)
chip(1.5,4.85,"score = 85","ink",14); arrow(1.5,4.55,1.5,4,"ink"); gate(1.5,3.1,"≥ 90?"); arrow(2.85,3.1,7,3.1,"muted"); label(4.9,3.4,"yes",c="muted"); box(7,2.6,2.2,1,"grade A","muted")
arrow(1.5,2.25,1.5,1.85,"c5",3); label(1.75,2.07,"no",c="c5",b=True,a="start") ; gate(1.5,1,"≥ 80?"); arrow(2.85,1,7,1,"c5",3); label(4.9,1.3,"yes, so stop here",c="c5",b=True); rect(7,.5,2.2,1,"c5"); label(8.1,1,"grade B",c="on",b=True)
```

If you test `≥ 80` first, a 95 gets a B, because the first true branch wins and the others are skipped. If you replace `else if` with separate `if` statements, *every* test runs, and a later one can overwrite the result.

!!! ex "else if, or separate ifs?"
    Using the code above, a score of 95:

    - **With `else if`:** `95 ≥ 90` is true, so the grade is A. The rest is skipped.
    - **With separate `if`s:** the grade becomes A. Then `95 ≥ 80` is tested, which is also true, and the grade becomes B.

    Use `else if` when exactly one of the choices should happen. Use separate `if`s when several could apply at once, such as toppings on a pizza.

Why go from the highest down? By the time the program reaches `score ≥ 80`, it already knows that the score is under 90, because the first test failed. So that line really means "from 80 to 89".

### Truth tables

| A | B | A and B | A or B | not A |
|---|---|---|---|---|
| T | T | T | T | F |
| T | F | F | T | F |
| F | T | F | T | T |
| F | F | F | F | T |

`or` is true when both are true. **XOR** (exclusive or) is true when exactly one is.

```fig The shaded part is where the whole condition is true
view(0,12,0,4.2,500)
for i,(t,c) in enumerate((("A and B","acc"),("A or B","c5"),("A xor B","c2"))):
    X=2+4*i; r=1.05; a,b=X-.6,X+.6; y=2.5
    lens=[(a+r*cos(radians(k)),y+r*sin(radians(k))) for k in range(-55,56,5)]+[(b+r*cos(radians(k)),y+r*sin(radians(k))) for k in range(125,236,5)]
    if i==0: solid(lens,c)
    if i==1: disc(a,y,r,c); disc(b,y,r,c)
    if i==2: disc(a,y,r,c); disc(b,y,r,c); solid(lens,"bg")
    circ(a,y,r,"ink"); circ(b,y,r,"ink"); label(X-1.1,y,"A","on" if i else "ink",b=True,s=16); label(X+1.1,y,"B","on" if i else "ink",b=True,s=16); label(X,.6,t,c,b=True,s=16)
```

In everyday speech, "soup or salad" usually means one and not both. In programming, `or` includes both. If a rule says "under 12 or over 65 gets a discount", someone who met both would still get it.

!!! ex "Evaluate a longer condition"
    With `a = true`, `b = false`, `c = false`, find `a or b and c`. `and` goes first: `b and c` is false. Then `a or false` is **true**. If you go from left to right, you get `(a or b) and c`, which is false. The order changes the answer, so add parentheses when you write your own.

### De Morgan's laws

- `not (A and B)` is the same as `(not A) or (not B)`
- `not (A or B)` is the same as `(not A) and (not B)`

Say it in words. "It isn't true that I have both cash and a card" means that I'm missing at least one. When you take `not` inside, flip `and` with `or`. Comparisons flip too: `not (x < 5)` is `x ≥ 5`, not `x > 5`.

!!! ex "Simplify a loop condition"
    `not ( age < 18 or member == false )` becomes `age ≥ 18 and member == true`.

Why must `and` turn into `or`? To pass an `and`, you have to satisfy *every* part. So to fail it, missing just *one* is enough, and "at least one is missing" is an `or`. Going the other way, to fail an `or` you have to miss *all* of its parts, and that's an `and`.

Here is the proof by table for the first law:

| A | B | not (A and B) | (not A) or (not B) |
|---|---|---|---|
| T | T | F | F |
| T | F | T | T |
| F | T | T | T |
| F | F | T | T |

The last two columns match in every row, so the two expressions always agree.

### Short-circuiting

In `A and B`, if A is false the answer is already false, so many languages skip B. That protects you: `if ( n ≠ 0 and total / n > 5 )` never divides by zero. In the other order it crashes.

```fig With "and" only the overlap passes. With "or" every number passes at least one test.
view(-7,15.5,-1.4,4.2,500,210)
for y,a,b,t in ((3.3,1,13,"x ≥ 1"),(2.2,-3,10,"x ≤ 10")): label(-3.6,y,t,a="end",b=True); seg(a,y,b,y,"acc",w=6); disc(1 if a==1 else 10,y,.28,"acc")
label(-3.6,1.1,"and",a="end",c="c5",b=True,s=16); seg(1,1.1,10,1.1,"c5",w=9); label(-3.6,0,"or",a="end",c="bad",b=True,s=16); seg(-3,0,13,0,"bad",w=9); [label(v,-.95,v,b=True,s=13) for v in (1,10)]; seg(1,-.6,1,3.7,"muted",True,1.5); seg(10,-.6,10,3.7,"muted",True,1.5)
```

It works for `or` too. In `A or B`, if A is true, the whole is already true, so B is skipped. That matters if B does something besides giving a value. If B is a procedure that also adds 1 to a counter, the counter won't change when B is skipped.

!!! trap "Ranges"
    "Between 1 and 10" is `x ≥ 1 and x ≤ 10`. With `or`, every number passes. Writing `1 ≤ x ≤ 10` doesn't work in most languages.

Test the wrong version with 50. Is `50 ≥ 1`? Yes, so `x ≥ 1 or x ≤ 10` is already true. Now test -5. It fails the first part but passes the second. No number can fail both. For numbers *outside* the range you do want `or`: `x < 1 or x > 10`, since no number could be both.

---quiz
Q: Which expression is equivalent to `not ( x > 3 and y ≤ 7 )`?
* `x < 3 and y ≥ 7`
* `x ≤ 3 and y > 7`
*= `x ≤ 3 or y > 7`
* `x < 3 or y ≥ 7`
E: Flip `and` to `or` and negate each comparison. The opposite of `>` is `≤`, and the opposite of `≤` is `>`.
Q: What does this print when `t` is 85?

```
if ( t > 50 )
    print "warm "
end if
if ( t > 80 )
    print "hot "
else
    print "mild "
end if
```
* warm
* hot
*= warm hot
* warm mild
E: These are two separate `if` statements, so both are tested.
Q: A ride requires a rider to be at least 48 inches tall, or to be with an adult if at least 42 inches tall. Which condition is correct?
* `h ≥ 48 and ( h ≥ 42 or adult )`
*= `h ≥ 48 or ( h ≥ 42 and adult )`
* `( h ≥ 48 or h ≥ 42 ) and adult`
* `h ≥ 42 and adult`
E: Tall riders pass alone. Others need both the smaller height and an adult.
Q: Which condition is always true, for every value of `x`?
* `x > 5 and x < 10`
*= `x > 5 or x < 10`
* `x > 10 or x < 5`
* `x > 5 and x ≤ 5`
E: Every number is either above 5 or below 10, and some are both. The last option is never true.
Q: Why is `if ( i < n and list[i] == target )` safer than `if ( list[i] == target and i < n )` in many languages?
* It is shorter to type
*= If `i < n` is false, the second part is skipped, so no invalid index is read
* `and` always runs its second part first
* The two are different for every value of `i`
E: This relies on short-circuit evaluation. The second version reads `list[i]` before checking that `i` is valid.

=== loops-and-tracing | Loops and tracing code
tests: 5652:III
sum: To find what a loop does, make a table with a column for each variable and fill in a row for each pass.

| Loop | Use it when | Runs at least |
|---|---|---|
| `for` | you know how many times | 0 times |
| `while` | until something changes, test first | 0 times |
| `do … while`, `repeat … until` | the body must run once before testing | 1 time |

Note the difference in the last row. `while` continues **as long as** the condition is true. `until` continues **until** it's true.

How do you choose? If you can finish the sentence "do this ___ times" before the loop starts, use `for`. If you can only say "keep going as long as ___", use `while`. If the first try must always happen, as when asking for a password, test at the end.

To change `until` into `while`, put `not` in front: `repeat … until ( x > 5 )` goes on as long as `x ≤ 5`.

### Trace it

```
int a ← 2
int b ← 10
while ( a < b )
    a ← a * 2
    b ← b - 1
end while
print a + b
```

| Pass | a | b | a < b? |
|---|---|---|---|
| start | 2 | 10 | yes |
| 1 | 4 | 9 | yes |
| 2 | 8 | 8 | no, stop |

```fig The loop runs while the a line is below the b line. They meet after pass 2.
view(-.4,3.2,-1.2,12,420,220)
axes(1,2,xl="",yl="")
for c,L,d in (("c2",(2,4,8),1),("acc",(10,9,8),1)):
    for i in range(2): seg(i,L[i],i+1,L[i+1],c,w=3)
label(.12,1.1,"a = 2",c="c2",b=True,a="start"); label(1.1,3.2,"a = 4",c="c2",b=True,a="start"); label(.12,10.7,"b = 10",c="acc",b=True,a="start"); label(1.05,9.8,"b = 9",c="acc",b=True,a="start")
for x,y,c in ((0,2,"c2"),(1,4,"c2"),(0,10,"acc"),(1,9,"acc")): pt(x,y,c=c)
pt(2,8,c="c5"); label(2.1,8,"both 8: stop",a="start",c="c5",b=True); label(2.75,.7,"pass",c="muted",s=13)
```

It prints 16. The body always finishes before the condition is tested again.

Why make a table? Your memory has room for only a few changing values, and the question is designed to have one more than that. Give each variable a column, write a new row after each pass, and never skip a row because it "looks obvious". Order inside the body matters as well: if line 2 uses a value that line 1 has just changed, use the *new* one.

!!! ex "Trace a loop with an if inside"
    ```
    int total ← 0
    for ( int i ← 1; i ≤ 5; i ← i + 1 )
        if ( i % 2 == 1 )
            total ← total + i
        end if
    end for
    ```

    | i | odd? | total |
    |---|---|---|
    | 1 | yes | 1 |
    | 2 | no | 1 |
    | 3 | yes | 4 |
    | 4 | no | 4 |
    | 5 | yes | 9 |

    When a question asks "what does it do?", trace it first and then say it in words: it adds the odd numbers from 1 to 5.

### Count the passes

`for ( int i ← 0; i < n; i ← i + 1 )` runs $n$ times. With `i ≤ n` it runs $n+1$ times. This is the **off-by-one error**, the most common loop bug. Test the first and last values.

```fig One character makes the difference: i ≤ 5 also runs for i = 5
view(0,12,0,3.4,500)
for y,t,n,u in ((2.1,"i < 5",5,"5 passes"),(.6,"i ≤ 5",6,"6 passes")): label(1.9,y+.4,t,a="end",b=True,s=17); cells(2.3,y,range(n),1,.85,"acc",hi=(5,),hc="bad",s=17); label(8.8,y+.4,u,"acc" if n==5 else "bad",a="start",b=True,s=16)
```

In general, `for i from a to b`, with both ends included, runs $b-a+1$ times. The $+1$ is for the starting value, which also counts. From 3 to 7 is 3, 4, 5, 6, 7: five passes and not four.

For nested loops, the inner loop runs completely for each pass of the outer one. If the outer runs 4 times and the inner 3, the body runs 12 times. If the inner limit depends on the outer variable, add: 1 + 2 + 3 + 4.

```fig A fixed inner loop fills a rectangle. An inner limit that grows with the outer variable makes a staircase.
view(0,12,0,4.6,500)
for i in range(4):
    for j in range(3): disc(1.9+.65*j,3.6-.65*i,.23,"acc")
    for j in range(i+1): disc(8+.65*j,3.6-.65*i,.23,"c2")
    label(1.3,3.6-.65*i,i,"muted",s=13); label(7.4,3.6-.65*i,i+1,"muted",s=13)
label(2.5,4.3,"inner: 3 every time",b=True); label(9,4.3,"inner: up to i",b=True); label(2.5,.9,"4 × 3 = 12","acc",b=True,s=16); label(9,.9,"1 + 2 + 3 + 4 = 10","c2",b=True,s=16)
```

A clock is a nested loop. The minute hand goes through all 60 minutes for *each* hour, and then starts again. So the inner variable goes back to its first value every time the outer one moves on.

!!! ex "Print a triangle"
    ```
    for ( int r ← 1; r ≤ 3; r ← r + 1 )
        for ( int c ← 1; c ≤ r; c ← c + 1 )
            print "*"          // same line
        end for
        print newline
    end for
    ```
    Row 1 has 1 star, row 2 has 2, row 3 has 3: $1+2+3=6$ in all. The inner limit is `r`, so the rows grow.

### Common patterns

- **Accumulate:** start at 0 (for a sum) or 1 (for a product), and update inside.
- **Count:** add 1 when a condition is met.
- **Find:** use a flag, or stop early with `return`.
- **Sentinel:** read until a special value appears, such as -1.

Where you put the starting value matters. If `total ← 0` is *inside* the loop, the total is wiped out on every pass, and only the last item is left at the end. If you start a product at 0, it stays 0, because 0 times anything is 0.

!!! trap "Infinite loops"
    Something in the body must move the condition toward false. If nothing changes `a` or `b`, `while ( a < b )` never ends. Also check for skipping over the target: `while ( x ≠ 10 )` with `x` going 1, 3, 5, 7, 9, 11 never stops.
---quiz
Q: How many times does the body of this loop run?

```
for ( int i ← 3; i ≤ 20; i ← i + 4 )
    // body
end for
```
N: 5
E: `i` takes the values 3, 7, 11, 15, and 19. The next is 23, which fails.
V: len(list(range(3,21,4)))==5
Q: Which loop always runs its body at least once?
* `for`
* `while`
*= `do … while`
* All of them
E: It tests the condition after the body.
Q: This code should print the average of `n` scores. What is the bug?

```
int total ← 0
for ( int i ← 0; i < n; i ← i + 1 )
    total ← 0
    total ← total + score[i]
end for
print total / n
```
* The loop should use `i ≤ n`
*= `total` is reset to 0 on every pass
* The division should be inside the loop
* `i` should start at 1
E: Only the last score survives. The line `total ← 0` belongs before the loop, where it already is.
Q: What does this print?

```
for ( int r ← 1; r ≤ 3; r ← r + 1 )
    for ( int c ← 1; c ≤ r; c ← c + 1 )
        print "*"      // no line feed
    end for
    print "\n"         // line feed
end for
```
* Three rows of three stars
*= Rows of one, two, and three stars
* Rows of three, two, and one stars
* One row of six stars
E: The inner loop runs `r` times, so row 1 has one star, row 2 two, and row 3 three.
Q: For which starting value of `x` does this loop never end?

```
while ( x ≠ 0 )
    x ← x - 3
end while
```
* 0
* 3
* 9
*= 10
E: 10, 7, 4, 1, -2, … jumps past 0. Only multiples of 3 that are 0 or more reach it.

=== procedures-and-scope | Procedures, parameters, and scope
tests: 5652:III
sum: A procedure takes inputs, does one job, and may return a result. Variables made inside it disappear when it ends.

```
double average ( int a, int b )      // a and b are parameters
    return ( a + b ) / 2.0
end average

print average( 6, 9 )                // 6 and 9 are arguments
```

**Parameters** are the names in the definition. **Arguments** are the values you pass in. They're matched by position, so `subtract( 3, 8 )` and `subtract( 8, 3 )` differ.

**Returning** isn't printing. `return` hands a value back so that the program can use it. `print` only shows it on the screen. A `void` procedure returns nothing, so `x ← sayHello()` makes no sense. Code after a `return` that runs is never reached.

```fig return hands the value back to the program. print only puts it on the screen.
view(0,12,0,5,500)
for y,t,c in ((3,"return","acc"),(.6,"print","c2")):
    label(.5,y+.95,"6",b=True,s=17); label(.5,y+.35,"9",b=True,s=17); arrow(.9,y+.95,1.9,y+.8,"ink"); arrow(.9,y+.35,1.9,y+.5,"ink"); rect(2,y,3,1.3,c,solid=False); label(3.5,y+.85,"average",b=True,s=15); label(3.5,y+.4,t,c,b=True); arrow(5.2,y+.65,6.6,y+.65,c,3)
label(7.1,3.65,"7.5",b=True,s=17); arrow(7.6,3.65,8.6,3.65,"ink"); rect(8.7,3.15,2.9,1,"muted",solid=False); label(10.15,3.65,"x ← 7.5","acc",b=True,s=15); screen(6.8,.6,1.9,1.35,"c2","7.5",15); lines(10.2,1.3,["nothing left","to store"],"muted",b=True,s=13)
```

!!! ex "Follow a call"
    `print average( 6, 9 )`

    1. The program stops at this line and jumps to `average`.
    2. 6 is copied into `a`, and 9 into `b`.
    3. $(6+9)/2.0=7.5$ is returned.
    4. The call is *replaced* by 7.5, so the line becomes `print 7.5`.

    Thinking of the call as being replaced by its value makes nested calls easy. In `subtract( subtract( 9, 4 ), 2 )`, the inside one becomes 5 first, and then `subtract( 5, 2 )` gives 3.

    The `2.0` is deliberate. With `/ 2`, two ints would give 7.

### Scope

A **local** variable exists only inside the procedure (or block) where it's declared. A **global** one can be used everywhere. Avoid globals when you can, because any part of the program could change one, and that makes bugs hard to find. If a local and a global share a name, the local one is used inside.

```fig Code can see outward but not inward: inner boxes read the global, and nobody outside reads the locals
view(0,12,0,4.8,500)
rect(.3,.3,11.4,4.3,"muted",solid=False); label(.6,4.2,"the whole program",a="start",b=True); chip(9.6,4.15,"global: taxRate","c5",13,3.1)
for X,t,l,c in ((.8,"makeBill","local: total","acc"),(6.4,"makeTip","local: tip","c2")): rect(X,.7,4.8,2.3,c,solid=False); label(X+.3,2.6,t,a="start",b=True,s=15); chip(X+2.4,1.3,l,c,14,2.6)
arrow(9,3.05,9.4,3.75,"c5",2.5); arrow(4.5,3.05,8,3.95,"c5",2.5); arrow(6.3,1.3,4.6,1.3,"bad",2.5); no(6,1.3)
```

Why hide variables on purpose? Think of two offices that each have a drawer labeled "forms". Each can use its own without knowing about the other. If there were one shared drawer, anyone could empty it, and you'd have to ask everyone to find out who did. Local variables let you understand a procedure by reading *only that procedure*.

!!! ex "Same name, two variables"
    ```
    int count ← 10
    void test ( )
        int count ← 3
        count ← count + 1
        print count
    end test
    test( )
    print count
    ```
    It prints 4 and then 10. The `int` inside makes a *new* local variable. Without that `int`, the line would change the global one, and it would print 4 and 4.

### Pass by value or by reference

- **By value:** the procedure gets a *copy*. Changing the parameter doesn't affect the original.
- **By reference:** it gets the *location* of the original. Changes show outside.

```
void change ( int n, int[] list )
    n ← 99
    list[0] ← 99
end change

int x ← 5
int[] a ← { 1, 2, 3 }
change( x, a )
```

```fig x is copied, so the original is safe. Both array names lead to the same array.
view(0,10,0,4.8)
label(1.9,4.5,"Your program",b=True,s=15); label(8,4.5,"Inside change()",b=True,s=15); seg(5,.1,5,4.2,"grid",w=2)
box(1,3,1.8,.9,"x = 5","acc"); arrow(2.9,3.45,7,3.45,"muted"); chip(5,3.45,"copy","muted",13); box(7.1,3,1.8,.9,"n = 99","c2")
label(.5,1.2,"a",b=True,s=18); arrow(.8,1.2,1.4,1.2,"acc",3)
for i,v in enumerate((99,2,3)): rect(1.45+.95*i,.75,.9,.9,"c2" if i==0 else "blue1",rx=3); label(1.9+.95*i,1.2,v,b=True,c="on" if i==0 else "ink",s=16)
label(9,1.2,"list",b=True,s=18); arrow(8.5,1.2,4.45,1.2,"c2",3); label(6.5,.7,"same array",c="c2",b=True)
```

In languages such as Java, `x` is still 5, but `a[0]` is now 99. The array variable holds a reference, so the procedure works on the same array.

Two pictures make this clear. By value is handing someone a *photocopy* of your page: they can scribble on it, and yours stays clean. By reference is giving them the *address* of a shared document: whatever they write, you see.

What if the procedure says `list ← { 7, 8, 9 }`? In Java, that points the procedure's own name at a different array. The original array isn't touched. Changing what is *inside* the array shows outside. Changing *which* array the name refers to doesn't.

### Good procedures

One job each, with a name that says what it does. Use parameters instead of fixed numbers, so that you can reuse it. **Modularity** makes code easier to test, share, and replace.

Signs that a procedure should be split: you need the word "and" to describe it, it doesn't fit on one screen, or you've copied part of it somewhere else. Signs that something should be a parameter: you have two procedures that differ only in one number or one word.

!!! trap "Ignoring the returned value"
    `sort( list )` may change the list itself, or it may return a new sorted list and leave yours alone. If it returns one, you must write `list ← sort( list )`. Read the description in the question.
---quiz
Q: What does this print? Integers are passed by value.

```
void triple ( int n )
    n ← n * 3
end triple

int n ← 4
triple( n )
print n
```
N: 4
E: The procedure changes its own copy. The two variables only share a name.
Q: What does this print?

```
int g ( int x )
    if ( x > 10 )
        return x - 10
    end if
    return g( x * 2 ) + 1
end g

print g( 3 )
```
N: 4
E: `g(3) = g(6) + 1`, `g(6) = g(12) + 1`, and `g(12) = 2`. So `g(6) = 3` and `g(3) = 4`.
V: 12-10+1+1==4
Q: A procedure prints the area of a rectangle instead of returning it. What is the main drawback?
* It uses more memory
*= Other code can't use the result in a later calculation
* It can be called only once
* It can't have parameters
E: Return the value and let the caller decide whether to print it. That makes the procedure reusable.
Q: Why is it usually better to use parameters than global variables?
* Parameters use no memory
* Global variables can't hold numbers
*= A procedure that uses only its parameters can be understood, tested, and reused on its own
* Programs with global variables won't compile
E: With globals, you'd have to know the state of the whole program to predict what one procedure does.
Q: `power( base, exp )` returns `base` raised to `exp`. What is the value of `power( 2, power( 2, 3 ) )`?
N: 256
E: The inner call runs first: $2^3=8$. Then $2^8=256$.
V: 2**(2**3)==256

=== arrays-and-strings | Arrays, 2D arrays, and strings
tests: 5652:III
sum: Items are numbered from 0, so an array of n items ends at index n − 1.

```fig An array of 5 items: indexes run from 0 to 4
view(0,10,0,2.4,440)
for i,v in enumerate((14,3,27,8,19)): box(.5+1.8*i,.9,1.8,1.1,v); label(1.4+1.8*i,.45,"[%d]"%i,"muted",s=13)
```

Reading `list[5]` here is an **out-of-bounds** error. An array usually has a fixed size and one type. A **list** (such as Java's ArrayList or Python's list) can grow.

Why start at 0? The index says how many steps to go from the beginning. The first item is zero steps away. The computer finds item $i$ with one calculation: start address + $i$ × item size. That is also why reading any item takes the same time, whether it's item 3 or item 3 million. So in an array of length $n$, the last index is $n-1$.

| Operation | Array or list | Linked list |
|---|---|---|
| read item $i$ | immediate | walk from the start |
| insert at the front | shift everything | change one link |

To insert at the front of an array of 1,000 items, all 1,000 have to move over one place first. A linked list is like a treasure hunt, in which each clue tells you where the next one is. Adding a clue at the start is easy, but to find clue 500 you have to follow the first 499.

### Two-dimensional arrays

`grid[r][c]` means row `r`, column `c`. To visit every item, loop over rows on the outside and columns on the inside. For the main diagonal use `grid[i][i]`.

```
int[][] m ← { { 1, 2, 3 }, { 4, 5, 6 } }
print m[1][2]      // row 1, column 2: prints 6
```

```fig m[1][2]: go down to row 1, then across to column 2
view(0,10,0,3.8)
for r,V in enumerate(((1,2,3),(4,5,6))): cells(3.2,1.7-1.1*r,V,1.5,1.1,"muted",hi=(2,) if r else (),s=20); label(2.7,2.25-1.1*r,r,"acc",b=True,s=17)
for c in range(3): label(3.95+1.5*c,3.1,c,"c5",b=True,s=17)
label(1.9,1.15,"row →","acc",a="end",b=True); label(8.1,3.1,"← column","c5",a="start",b=True)
```

!!! ex "Add up each row"
    ```
    for ( int r ← 0; r < 2; r ← r + 1 )
        int sum ← 0
        for ( int c ← 0; c < 3; c ← c + 1 )
            sum ← sum + m[r][c]
        end for
        print sum
    end for
    ```
    It prints 6 and 15. `sum ← 0` is inside the outer loop, because each row needs a fresh start. Put it above both loops and you would print 6 and then 21, a running total. To add *columns*, swap the loops: columns on the outside, rows on the inside.

### Common array tasks

- **Sum, count, maximum:** one pass.
- **Reverse in place:** swap `a[i]` with `a[n - 1 - i]`, going only to the middle. If you go all the way, you swap everything back.
- **Shift left:** go from left to right: `a[i] ← a[i + 1]`. To shift *right*, go from right to left, or you copy the first value everywhere.

```fig Reversing in place: swap the ends and work inward. Stop at the middle.
view(0,10,0,4.4)
cells(1.5,2.3,"ABCDE",1.4,1,"acc",hi=(2,),hc="muted",s=19); cells(1.5,.3,"EDCBA",1.4,1,"c5",hi=(2,),hc="muted",s=19)
curve([(2.2,3.4),(5,4.25),(7.8,3.4)],"c2",2.5,head=True); curve([(7.8,3.4),(5,4.25),(2.2,3.4)],"c2",2.5,head=True); curve([(3.6,3.4),(5,3.8),(6.4,3.4)],"c3",2.5,head=True); curve([(6.4,3.4),(5,3.8),(3.6,3.4)],"c3",2.5,head=True); label(9,1.8,"2 swaps",b=True,s=15); arrow(5,2.15,5,1.45,"ink",2.5)
```

!!! ex "Why the direction of a shift matters"
    Shift `{ A, B, C, D }` right, going from left to right, with `a[i] ← a[i - 1]`.

    - i = 1: `A A C D`. The B is gone.
    - i = 2: `A A A D`. You copied the *new* A and not the old B.
    - i = 3: `A A A A`.

    Now go from right to left: `A B C C`, `A B B C`, `A A B C` ✓. Each item is moved *before* its place is overwritten.

### Strings

A string acts like an array of characters. In `"praxis"`, index 0 is `p` and the length is 6. A **substring** call usually includes the start index and leaves out the end index, but read the question's definition. In many languages strings are **immutable**: a method gives you a new string and doesn't change the old one.

!!! ex "Substrings"
    With `s = "praxis"`, and an end index that isn't included, `substring(1, 4)` takes indexes 1, 2, and 3: `"rax"`. The length is $4-1=3$. That's why languages leave the end out: the length is simply end minus start.

    Immutable means that `s.toUpperCase()` on a line by itself does nothing you can see. It makes a new string and nobody keeps it. Write `s ← s.toUpperCase()`.

!!! trap "Removing while looping"
    If you remove item 2 while going forward, item 3 moves into its place and you skip it. Loop from the end to the start.

```fig Remove B while moving forward: C slides into slot 1, and the loop goes on to slot 2 without seeing it
view(0,10,-.5,4.2)
cells(2,2.6,"ABCD",1.4,.95,"muted",hi=(1,),hc="bad",s=18,idx=True); no(4.1,3.85); cells(2,.7,"ACD",1.4,.95,"muted",hi=(1,),hc="c2",s=18,idx=True); arrow(5.3,2.15,4.5,1.75,"c2",2.5)
label(1.7,3.07,"i = 1",a="end",b=True); label(1.7,1.17,"i = 2",a="end",b=True); label(4.1,-.1,"skipped","c2",b=True); arrow(7.3,1.17,6.35,1.17,"ink",2.5); label(7.45,1.17,"looks here next",a="start",b=True,s=13)
```
---quiz
Q: An array `a` has 12 items. Which loop header visits every item exactly once with no error?
* `for ( int i ← 1; i ≤ 12; i ← i + 1 )`
* `for ( int i ← 0; i ≤ 12; i ← i + 1 )`
*= `for ( int i ← 0; i < 12; i ← i + 1 )`
* `for ( int i ← 0; i < 11; i ← i + 1 )`
E: Valid indexes are 0 to 11. The first two reach index 12, and the last misses index 11.
Q: What is in `a` after this code runs?

```
int[] a ← { 1, 2, 3, 4 }
for ( int i ← 1; i < 4; i ← i + 1 )
    a[i] ← a[i - 1]
end for
```
* 1, 1, 2, 3
*= 1, 1, 1, 1
* 2, 3, 4, 4
* 4, 1, 2, 3
E: Each step copies a value that was just overwritten. To shift right correctly, loop from the last index down.
Q: What does this print?

```
int[][] m ← { { 1, 2 }, { 3, 4 }, { 5, 6 } }
int s ← 0
for ( int r ← 0; r < 3; r ← r + 1 )
    s ← s + m[r][1]
end for
print s
```
N: 12
E: It adds column 1: $2+4+6$.
V: 2+4+6==12
Q: This code should reverse array `a` of length `n`, but it leaves the array unchanged. Why?

```
for ( int i ← 0; i < n; i ← i + 1 )
    int temp ← a[i]
    a[i] ← a[n - 1 - i]
    a[n - 1 - i] ← temp
end for
```
* The swap is written incorrectly
* The index `n - 1 - i` is out of bounds
*= It swaps every pair twice, so the loop should stop at `n / 2`
* `temp` should be declared before the loop
E: In the second half of the loop each pair is swapped back.
Q: You need to read items by position very often and rarely insert or remove. Which structure fits best?
*= Array
* Linked list
* Queue
* Stack
E: An array goes straight to any index. A linked list has to be walked from the start.

=== stacks-queues-maps | Stacks, queues, and dictionaries
tests: 5652:III
sum: A stack gives back the newest item, a queue the oldest, and a dictionary finds a value by its key.

**Stack: last in, first out (LIFO).** `push` adds to the top and `pop` removes from the top. Think of a pile of plates. Uses: undo, the back button, the call stack, matching brackets.

**Queue: first in, first out (FIFO).** `enqueue` adds at the back and `dequeue` removes from the front. Think of a line at a shop. Uses: print jobs, customer support, keyboard input.

```fig Both received A, then B, then C. The stack gives back C first, and the queue gives back A first.
view(0,12,0,4.6,460)
for i,t in enumerate("ABC"): box(1.4,.6+1.0*i,1.8,.9,t)
label(2.3,.2,"stack",s=13); arrow(3.5,3.05,4.6,3.7,"c2"); label(4.9,3.95,"pop C",c="c2",s=13)
for i,t in enumerate("CBA"): box(6.2+1.4*i,1.6,1.3,.9,t)
label(8.2,1.1,"queue",s=13); arrow(10.4,2.05,11.6,2.05,"c2"); label(10.9,2.6,"dequeue A",c="c2",s=13)
```

!!! ex "Checking brackets with a stack"
    Is `( [ ] )` balanced? Push every opening bracket. At every closing one, pop and see whether they match.

    | Read | Action | Stack |
    |---|---|---|
    | ( | push | ( |
    | [ | push | ( [ |
    | ] | pop [, which matches | ( |
    | ) | pop (, which matches | empty |

    An empty stack at the end means balanced. For `( [ ) ]`, the `)` would pop `[`, and that isn't a match. A stack is right here because the bracket opened *last* must be closed *first*.

To trace a question, draw the structure after every step. Write `pop` results down as they come out, because they are often what gets printed.

### Dictionary (map)

It stores **key → value** pairs, and each key is unique. Looking up `phone["Dana"]` goes almost straight to the answer however many entries there are, because a **hash function** turns the key into a location. Storing a value under a key that already exists **replaces** the old value.

```
for each word in text
    if ( counts contains word )
        counts[word] ← counts[word] + 1
    else
        counts[word] ← 1
    end if
end for
```

```fig The hash function turns the key straight into a slot number, so there's no searching
view(0,12,0,4.6,500)
for k,(t,s,n) in enumerate((("Dana",3,"555-0142"),("Omar",0,"555-0117"),("Lee",1,"555-0199"))):
    c=("acc","c2","c5")[k]; y=3.6-1.3*k; chip(1.1,y,t,c,14,1.5); arrow(2,y,3.7,2.5+(y-2.3)*.35,c,2.5); arrow(6.1,2.5-(k-1)*.3,7.5,3.9-1.05*s,c,2.5); rect(8.2,3.5-1.05*s,3.4,.85,c,solid=False,rx=0); label(9.9,3.92-1.05*s,f"{t}: {n}",b=True,s=13)
rect(3.8,1.6,2.2,1.5,"c4",solid=False); label(4.9,2.35,"hash",b=True,s=16); rect(8.2,3.5-2.1,3.4,.85,"muted",solid=False,rx=0); [label(7.85,3.92-1.05*s,s,"muted",b=True,s=13) for s in range(4)]
```

Here is the counting code on the text *to be or not to be*. The first *to* isn't there, so it's set to 1. The same goes for *be*, *or*, and *not*. The second *to* is there, so it becomes 2, and so does the second *be*. Without the check, the first `counts[word] + 1` would try to read a value that doesn't exist.

What if the hash function sends two keys to the same slot? That's called a **collision**. The dictionary keeps both there and checks the keys to tell them apart. A good hash function spreads the keys out so that this stays rare, and looking up stays fast.

A **set** is like a dictionary with only keys. Use it for "have I seen this?" and removing duplicates.

Keys must be unique, but values needn't be. Two people can share a phone number. Two entries can't share the same key, because then a lookup wouldn't know which one to return. So use something that can't repeat as the key: an ID number and not a name.

### Choosing

| You need to | Use |
|---|---|
| undo the latest action | stack |
| serve in order of arrival | queue |
| look something up by name or ID | dictionary |
| keep things in positions 0, 1, 2… | array or list |
| serve the most urgent first | priority queue |
| show parent-child structure | tree |

To choose, ask what you'll do *most often*. Say that you have a class list. If you usually go through everyone in order, use a list. If you usually look one person up by ID, use a dictionary. Both can store the same data. The difference is in which action is quick.

!!! trap "Stack plus stack"
    If you move everything from one stack to another, the order reverses. Doing it twice restores it. Moving a queue into another queue keeps the order.

```fig Pour one stack into another and the order flips. The last plate off is now on top.
view(0,12,0,4.4,500)
for X,V in ((2,"ABC"),(6,"CBA"),(10,"ABC")):
    for j,l in enumerate(V): rect(X-1,.9+.8*j,2,.7,("acc","c2","c5")["ABC".index(l)],rx=8); label(X,1.25+.8*j,l,"on",b=True,s=16)
    seg(X-1.3,.8,X+1.3,.8)
arrow(3.5,2.1,4.5,2.1,"ink",3); arrow(7.5,2.1,8.5,2.1,"ink",3); label(2,.4,"start",b=True); label(6,.4,"moved once: reversed",b=True); label(10,.4,"moved twice: restored",b=True)
```
---quiz
Q: A program checks whether brackets match in `{ [ ( ) ] }`. Which structure is the natural choice?
* Queue
*= Stack
* Dictionary
* 2D array
E: Each closing bracket must match the *most recent* open one, which is what a stack gives you.
Q: The values 1, 2, 3 are pushed onto stack S. All are popped from S and each is put into queue Q as it comes out. In what order do they leave Q?
* 1, 2, 3
*= 3, 2, 1
* 2, 1, 3
* 3, 1, 2
E: The stack reverses them to 3, 2, 1, and the queue keeps that order.
Q: `scores["Ann"] ← 90` is followed by `scores["Ann"] ← 75`. What does the dictionary hold for "Ann"?
* 90
*= 75
* Both 90 and 75
* 165
E: A key can appear only once, so the second assignment replaces the first.
Q: A shop's site must find a product's price from its product code as fast as possible, among millions of products. Which is best?
* A stack of products
* A queue of products
* An unsorted array searched from the start
*= A dictionary with the code as the key
E: The lookup time hardly depends on the number of products.
Q: Which situation is best modeled by a queue?
* The undo feature of a text editor
*= Documents waiting for a shared printer
* Going back through visited web pages
* Procedure calls waiting to finish
E: The first document sent should be printed first. The others all need the most recent item.

=== object-oriented-programming | Object-oriented programming
tests: 5652:III
sum: A class is the plan, and an object is a thing built from it that keeps its own data together with the actions on that data.

```
class Account
    private double balance

    public Account ( double start )      // constructor
        balance ← start
    end Account

    public void deposit ( double amount )
        if ( amount > 0 )
            balance ← balance + amount
        end if
    end deposit

    public double getBalance ( )
        return balance
    end getBalance
end class

Account a ← new Account( 100 )
Account b ← new Account( 50 )
a.deposit( 25 )
```

```fig One plan, many objects. Each one keeps its own balance.
view(0,10,0,4.8)
rect(.2,.7,3.9,3.5,"acc",rx=6); label(2.15,3.75,"class Account",c="on",b=True,s=15); seg(.5,3.35,3.8,3.35,"on",w=1.5); lines(2.15,2.1,["balance","","deposit( )","getBalance( )"],"on",s=14); label(2.15,.3,"the plan",c="muted")
for y,n,v,c in ((2.7,"a",125,"c5"),(.7,"b",50,"c2")): curve([(4.15,2.45),(5.2,2.5 if y>2 else 2.1),(6.2,y+.75)],c,3,head=True); rect(6.3,y,3.4,1.5,c,rx=12); label(6.9,y+.75,n,c="on",b=True,s=24); lines(8.4,y+.75,["balance",str(v)],"on",b=True,s=15)
label(5,3.25,"new",b=True); label(8,.3,"the objects",c="muted")
```

`a` now holds 125 and `b` still holds 50. Each object, or **instance**, has its own copy of the **attributes**. **Methods** are its procedures. The **constructor** runs when you write `new`.

A class is a cookie cutter and the objects are the cookies. The cutter isn't something you can eat, and bending one cookie doesn't change the others. In code, `class Account` on its own holds no money. Each `new` makes a real account with a balance of its own.

!!! ex "Trace the objects"
    | Line | a's balance | b's balance |
    |---|---|---|
    | `a ← new Account( 100 )` | 100 | |
    | `b ← new Account( 50 )` | 100 | 50 |
    | `a.deposit( 25 )` | 125 | 50 |
    | `b.deposit( -10 )` | 125 | 50 |

    The last line changes nothing, because `deposit` accepts only positive amounts. In `a.deposit( 25 )`, the object before the dot is the one that the method works on.

### Four ideas

- **Encapsulation:** keep data `private` and allow changes only through public methods. Nobody can set `balance` to a negative number by mistake, because `deposit` checks. You can also change the inside later without breaking other code.
- **Inheritance:** `class Savings extends Account` gets everything in Account and adds more, such as an interest rate. This is an "**is a**" relationship: a savings account is an account.
- **Polymorphism:** the same call does the right thing for each type. If `Circle` and `Square` each define `area()`, then `shape.area()` runs the version that fits the object.
- **Abstraction:** users of a class need to know only what it does.

Why go to the trouble of `private`? If `balance` were public, any line in a large program could set it. When it came out wrong, you'd have to check every line. With `private`, only the methods in the class can have done it, so there are only a few places to look.

Polymorphism saves you from long chains of `if`. Without it you'd write, "if it's a circle do this, else if it's a square do that", and you'd edit that chain every time you added a shape. With it, `shape.area()` never changes. You add a `Triangle` class with its own `area()`, and the old code already works with it.

When a subclass writes its own version of an inherited method, it **overrides** it. Two methods in the same class with the same name but different parameters are **overloaded**.

```fig balance is locked inside. The only way in is through deposit, and deposit checks.
view(0,12,0,4.4,500)
rect(5.2,.5,6.3,3.4,"acc",solid=False,rx=24); rect(8.6,1.4,2.3,1.6,"ink",rx=4); label(9.75,2.2,"balance","on",b=True,s=15); arc(9.75,3,.5,0,180,"ink",5); rect(4.7,2.2,2.1,1,"c5",rx=4); label(5.75,2.7,"deposit","on",b=True); arrow(6.9,2.6,8.4,2.4,"c5",3)
arrow(2.7,2.9,4.5,2.8,"c5",3); label(.3,2.95,"deposit(25)","c5",a="start",b=True,s=15); arrow(3.3,1.2,5,1.2,"bad",3); no(5.2,1.2); label(.3,1.2,"balance ← −500","bad",a="start",b=True,s=15)
```

!!! ex "Override or overload?"
    - `Animal` has `speak()`, and `Dog` writes its own `speak()`. Same name, same parameters, in a *subclass*: **override**.
    - `Printer` has `print( int )` and `print( String )`. Same name, different parameters, in the *same* class: **overload**.

    For an override, the object's real type decides which version runs. If `Animal x ← new Dog()`, then `x.speak()` barks, because the object is a Dog whatever the variable's type says.

### Is a, or has a?

A car **is a** vehicle, so use inheritance. A car **has an** engine, so make the engine an attribute (**composition**). If "is a" sounds wrong when you say it aloud, don't use inheritance.

Direction matters with inheritance. Every savings account is an account, but not every account is a savings account. So a `Savings` object can be used wherever an `Account` is expected, and not the other way around. The subclass gets what its parent has. The parent gets nothing from its children.

!!! trap "Two names, one object"
    `Account c ← a` doesn't copy the account. Both names refer to the same object, so `c.deposit( 10 )` changes what `a` shows.

```fig One call, shape.area(), and each object answers with its own formula
view(0,12,0,5,500)
box(4.2,3.9,3.6,.9,"Shape: area()","muted"); 
for X,t,u,c in ((2,"Circle","πr²","acc"),(6,"Square","s²","c2"),(10,"Triangle","½bh","c5")): seg(6,3.85,X,3.15,"muted"); label(X,2.85,t,b=True,s=15); label(X,.35,u,c,b=True,s=17)
disc(2,1.6,.85,"acc"); rect(5.2,.8,1.6,1.6,"c2",rx=0); solid([(9,.8),(11,.8),(10,2.4)],"c5"); label(1.2,4.3,'"is a"',b=True,c="muted",s=15)
```
---quiz
Q: What does this print? `Account` is the class in this lesson.

```
Account p ← new Account( 40 )
Account q ← p
q.deposit( 10 )
print p.getBalance( )
```
N: 50
E: `q` is another name for the same object, so the deposit shows through `p`.
Q: Why is `balance` declared `private`?
* To make the program faster
*= So that code outside the class can change it only through methods that check the change
* So that it can't ever change
* So that subclasses run in a separate process
E: This is encapsulation. The class protects its own rules.
Q: Which pair is best represented with inheritance?
* A library and a book
* A house and a door
*= A bird and a penguin
* A student and a backpack
E: A penguin *is a* bird. The others are "has a" relationships.
Q: `Dog` and `Cat` both extend `Animal`, and each has its own `speak()`. A loop calls `speak()` on every item in a list of animals, and each makes the right sound. Which idea is this?
* Encapsulation
*= Polymorphism
* Recursion
* Overloading
E: One call, different behavior depending on the object's actual type.
Q: In `Book b ← new Book( "Emma" )`, which term describes `b`?
* A class
* A method
*= An object, or instance
* A constructor
E: `Book` is the class, `Book( "Emma" )` calls the constructor, and `b` refers to the instance it creates.

=== testing-and-debugging | Testing, debugging, and documentation
tests: 5652:III
sum: Tests can show that a bug exists but not that none do, so choose the cases most likely to break the program.

### Three kinds of error

| Error | When you notice | Example |
|---|---|---|
| Syntax | the program won't compile or start | a missing `end if` |
| Runtime | it crashes while running | dividing by 0, index out of bounds |
| Logic | it runs and gives a wrong answer | using `<` instead of `≤` |

Logic errors are the hardest, because the computer doesn't complain.

```fig How far each bug lets you get before you find out
view(0,12,0,4.6,500)
label(4,4.25,"compile",b=True); label(7.4,4.25,"run",b=True); label(10.5,4.25,"result",b=True); seg(5.3,.4,5.3,4.5,"muted",True,1.5); seg(9.3,.4,9.3,4.5,"muted",True,1.5)
for y,t,x,c in ((3.3,"syntax",4,"bad"),(2.1,"runtime",7.4,"bad"),(.9,"logic",10,"bad")): label(2.1,y,t,a="end",b=True,s=16); seg(2.5,y,x-.3,y,"c5",w=7); 
no(4.1,3.3); label(4.5,2.8,"won't start",s=12); no(7.5,2.1); label(7.8,1.6,"crashes",s=12); arrow(9.5,.9,10.1,.9,"c5",3); label(10.3,1.1,"2 + 2 = 5","bad",a="start",b=True); label(10.3,.6,"no warning",a="start",s=12)
```

!!! ex "Name the error"
    ```
    int sum ← 0
    for ( int i ← 1; i ≤ n; i ← i + 1 )
        sum ← sum + list[i]
    end for
    print sum / n
    ```
    The array has items 0 to n - 1. This loop skips item 0 and then reads `list[n]`, which doesn't exist: a **runtime** error. If you change the condition to `i < n`, it no longer crashes, but item 0 is still skipped. Now it's a **logic** error, and worse, because it prints an answer that looks reasonable. If `n` is 0, the last line divides by zero, which is another runtime error.

### Choosing test cases

If a grade must be from 0 to 100, good tests are:

- **typical:** 75
- **boundaries:** 0 and 100, and just outside, -1 and 101
- **invalid:** "abc", or nothing

```fig Test the middle once, and test the edges on both sides
view(-22,122,0,5,460,160)
rect(0,2,100,.9,"c5",rx=0); rect(-22,2,22,.9,"c2",rx=0); rect(100,2,22,.9,"c2",rx=0); label(50,2.45,"valid grades",c="on",b=True)
for x,t,dx,y in ((-4,"-1",-5,3.9),(3,"0",3,3.9),(75,"75",0,3.9),(97,"100",-3,3.9),(104,"101",6,3.9)): pt(x,2.45,c="ink"); seg(x,2.6,x+dx,3.5,"ink",w=1.5); label(x+dx,y,t,b=True,s=15)
label(-11,1.4,"reject",c="c2",b=True); label(111,1.4,"reject",c="c2",b=True); label(50,.5,"most bugs hide at the two borders",c="muted")
```

Also try an empty list, a list with one item, repeated values, and items already in order. Most bugs are at the edges. Work out the expected result **before** you run it.

Why are bugs at the edges? In the middle, `<` and `≤` behave in the same way, and so do `n` and `n - 1`. Only at the edge do they give different results. So a test in the middle can't tell a right version from one that's off by one. Testing 75 and then 76 tells you almost nothing new. Testing 100 and then 101 does.

**Unit tests** check one procedure. **Integration tests** check that parts work together. **Regression tests** are old tests that you run again after a change, to be sure nothing broke. In **black-box** testing you look only at inputs and outputs, and in **white-box** testing you use the code to choose cases that reach every branch.

```fig Black box: compare what goes in with what comes out. White box: pick inputs that reach every branch.
view(0,12,0,4.6,500)
raw('<rect x="70.8" y="37.5" width="100" height="100" rx="4" fill="#111" stroke="#7a828c" stroke-width="2"/><text x="120.8" y="98" text-anchor="middle" font-size="30" font-weight="700" style="fill:#fff">?</text>'); arrow(.3,2.5,1.6,2.5,"acc",3); arrow(4.2,2.5,5.5,2.5,"acc",3); label(2.9,.6,"black box",b=True,s=15)
rect(7.4,1,3.4,3.1,"ink",solid=False,rx=4); poly([(9.1,3.8),(9.9,3.2),(9.1,2.6),(8.3,3.2)],"c2"); rect(7.7,1.4,1.1,.7,"acc",solid=False); rect(9.4,1.4,1.1,.7,"c5",solid=False); arrow(8.3,3.1,8.2,2.15,"acc",3); arrow(9.9,3.1,10,2.15,"c5",3); arrow(6.2,3.4,8.2,3.25,"ink",2.5); label(9.1,.5,"white box",b=True,s=15); yes(8.25,1.75); yes(9.95,1.75)
```

### Finding the bug

Make it happen reliably. Then narrow it down: print values, use a **breakpoint** to pause, and step through line by line. Change one thing at a time. Tracing by hand, or explaining the code aloud, finds many logic errors.

Work like a scientist. Make a guess about the cause, think of something that would be true if the guess is right, and check it. To narrow things down quickly, print a value halfway through the program. If it's correct there, the bug is in the second half. If not, it's in the first. Each check removes half of the code, just like binary search.

Why only one change at a time? If you change three things and the bug disappears, you don't know which one repaired it, or whether another has added a new problem.

### Checking input

**Validation** asks whether the data is acceptable: right type, in range, right format, not empty. **Verification** asks whether it's what the user meant, such as typing a password twice. A date of birth of 03/04/2005 can be valid and still be wrong.

!!! ex "What can a check catch?"
    | Typed | Check that catches it |
    |---|---|
    | age: *twelve* | type check |
    | age: 212 | range check |
    | email: `ana.example.com` | format check |
    | name: (blank) | presence check |
    | age: 21, when the person is 12 | none of them |

    The last one is valid: right type, in range. Only the person can say that it's wrong, which is why forms ask you to confirm.

### Documentation and feedback

Comments should say **why**, not repeat the code. `// add 1 to i` is useless. `// skip the header row` helps. Documentation for a procedure gives its purpose, parameters, return value, and any conditions.

In a **code review** other programmers read your code. **User testing** shows you where real people get stuck. An **iterative** process builds a version, gets feedback, and improves it, again and again.

!!! trap "It works on my example"
    A test that passes shows only that this input works. If a question asks which test case shows that the code is wrong, look for the input that reaches the faulty branch.

Testing can show that bugs are there, but it can't prove that there are none. To choose the test that exposes an error, work backwards. Find the suspicious line, ask which input would make it behave differently from the right version, and pick that input.

---quiz
Q: A procedure should return true when `n` is from 1 to 10, including both. Which set of tests is best?
* 2, 5, 8
* 5, 50, 500
*= 0, 1, 10, 11
* 1, 2, 3, 4
E: It checks both boundaries and the values just outside, where `<` and `≤` mistakes appear.
Q: This procedure should return the larger of two numbers. Which test shows the bug?

```
int larger ( int a, int b )
    if ( a > b )
        return a
    end if
    return a
end larger
```
* `larger( 7, 3 )`
* `larger( 5, 5 )`
*= `larger( 2, 9 )`
* `larger( 0, -4 )`
E: The bug is in the second return, which matters only when `b` is larger. The other three give correct answers by luck.
Q: A program compiles and runs, but the average it reports is always a little too low. What kind of error is it?
* Syntax error
* Runtime error
*= Logic error
* Compile error
E: The instructions are legal and nothing crashes, but they don't do what was intended.
Q: Which comment is the most useful?
* `x ← x + 1   // add 1 to x`
* `total ← 0   // set total to 0`
*= `i ← 1   // start at 1 because row 0 holds the column titles`
* `print total   // print the total`
E: It gives a reason that the code itself doesn't show.
Q: A form asks for an email address twice. What is the purpose?
* Validation, because it checks the format
*= Verification, because it checks that the user typed what they intended
* Encryption, because it hides the address
* Normalization, because it removes duplicates
E: Two matching entries make a typing mistake unlikely. Checking for an @ sign would be validation.
Q: After repairing a bug, a team runs all its earlier tests again. What is this called?
* Unit testing
* User testing
*= Regression testing
* Black-box testing
E: It makes sure that the repair didn't break something that worked before.

=== usability-and-events | Event-driven programs and usability
tests: 5652:III
sum: Many programs wait for the user to do something and then respond, so good design makes it obvious what to do and what happened.

In a **sequential** program, the code decides the order. In an **event-driven** one, the user does. An **event** (a click, a key press, a timer, a sensor reading) triggers an **event handler**, a procedure that you attached to it. Between events the program waits in an **event loop**.

```
when saveButton is clicked
    if ( nameBox is empty )
        show "Please enter a name"
    else
        save( nameBox.text )
        show "Saved"
    end if
end when
```

```fig The program waits. The user decides what happens next.
view(0,10,0,5)
box(3.3,3.7,3.4,1.1,"Event loop","muted","waiting"); box(7.2,1.9,2.7,1.2,"Event","c2","click, key, timer"); box(3.3,.2,3.4,1.1,"Event handler","acc","runs your code"); box(.1,1.9,2.7,1.2,"Feedback","c5",'"Saved"')
curve([(6.75,4.3),(8.1,4),(8.5,3.2)],"ink",2.5,head=True); curve([(8.5,1.85),(8.1,1),(6.8,.7)],"ink",2.5,head=True); curve([(3.25,.7),(1.9,1),(1.5,1.8)],"ink",2.5,head=True); curve([(1.5,3.15),(1.9,4),(3.2,4.3)],"ink",2.5,head=True)
```

Because you can't predict the order, handlers must cope with anything: a double click, or Save pressed before anything is typed.

A recipe is sequential: you follow it from top to bottom. A receptionist is event-driven. They wait, and when the phone rings they do one thing, and when someone walks in they do another. You can write down what to do for each event, but not the order in which they'll come.

!!! ex "Design for a strange order"
    The Save button's handler above checks for an empty name. What else could happen?

    - The user clicks Save twice quickly, and the record is stored twice. *Turn the button off after the first click.*
    - The user closes the window without saving. *Ask first, or save a draft.*
    - The connection drops in the middle of saving. *Keep what was typed and say so.*

    For each event, ask, "What if this comes first, twice, or at a bad moment?"

### Usability

**Usability** is how easily people can do what they came to do. **User experience (UX)** is the wider feeling of using the product.

- **Consistency:** the same icon and word mean the same thing everywhere.
- **Feedback:** show that something is happening or has happened.
- **Visibility:** people shouldn't have to remember hidden commands.
- **Error prevention:** gray out buttons that don't apply, and use a date picker instead of a free text box.
- **Recovery:** offer undo, and write error messages that say how to fix the problem.
- **Accessibility:** works with a keyboard and a screen reader, and doesn't rely on color alone.

These principles come from how memory works. It's much easier to *recognize* a command in a menu than to *recall* it from nothing. So show the choices. And people aren't careless when they make errors. If many of them press the wrong button, the button is in the wrong place. Blame the design first.

Feedback has a time limit. If nothing changes for more than about a second, people wonder if it worked and click again. A spinner or a progress bar answers the question before they ask it.

!!! ex "Error messages"
    "Error 0x80" tells the user nothing. "The password needs at least 8 characters. Yours has 6." says what's wrong and what to do.

```fig The same mistake, two messages. Only one tells you what to do next.
view(0,12,0,4.4,500)
for X,ok in ((.4,0),(6.4,1)):
    rect(X,.9,5.2,3.2,"muted",solid=False); label(X+.4,3.6,"Password",a="start",b=True); rect(X+.4,2.5,4.4,.75,"bad" if ok else "muted",solid=False); label(X+.7,2.85,"••••••",a="start",b=True,s=18)
    if ok: label(X+.4,2,"Needs at least 8 characters.","bad",a="start",b=True,s=13); label(X+.4,1.5,"Yours has 6.","bad",a="start",b=True,s=13)
    else: label(X+.4,1.8,"Error 0x80","bad",a="start",b=True,s=14)
label(3,.4,"now what?","muted",b=True); label(9,.4,"what's wrong and how to fix it","c5",b=True)
```

!!! ex "Match the problem to the principle"
    - The trash icon deletes in one screen and archives in another: **consistency**.
    - After you press Pay, nothing appears for ten seconds: **feedback**.
    - A date box accepts "next Tuesday" and then fails: **error prevention**.
    - Deleting a folder can't be undone: **recovery**.
    - Required fields are marked only in red: **accessibility**.

### User-centered design

Find out who the users are and what they need, sketch a **prototype**, watch real people use it, and improve it. A paper prototype costs almost nothing, so problems are cheap to repair at that stage. The people you test with should be like the real users, not other programmers.

```fig Each lap costs more to change, so start on paper
view(0,12,0,4.6,500)
K=((2,3.7,"find out what|users need","acc"),(6.2,3.7,"sketch a|prototype","c3"),(6.2,1.1,"watch real|people use it","c2"),(2,1.1,"improve it","c5"))
for x,y,t,c in K: box(x-1.3,y-.6,2.6,1.2,c=c); lines(x,y,t.split("|"),b=True,s=13)
arrow(3.4,3.7,4.8,3.7,"ink",2.5); arrow(6.2,3,6.2,1.8,"ink",2.5); arrow(4.8,1.1,3.4,1.1,"ink",2.5); arrow(3.3,1.8,4.9,3,"ink",2.5)
bars(8.6,1,[.25,1,2.6],.8,.35,1,"c2",("paper","app","released"),show=False); label(10.2,4.1,"cost of a fix","c2",b=True)
```

Why are programmers poor testers of their own work? They know where everything is, and they use the program in the way it was meant to be used. A new user doesn't have that map. To test well, give a person a task ("Order two tickets for Friday"), ask them to think aloud, and *don't help*. The moment you feel the urge to say "just click there", you've found a problem.

!!! trap "What users say and do"
    Asking "Do you like it?" gets polite answers. Watching someone try to complete a task shows where they get stuck.
---quiz
Q: Which program is the best fit for event-driven programming?
* Computing a payroll report each night
* Sorting a file of names
*= A drawing app with buttons, a canvas, and a color menu
* Converting a list of temperatures
E: The user decides what happens and when. The others run from start to finish without interaction.
Q: Users of a form often press Submit several times because nothing seems to happen. What is the best design change?
* Make the button larger
*= Show a "Sending…" message and disable the button until it's done
* Add a warning to the help page
* Require a password before submitting
E: The problem is missing feedback. Disabling the button also prevents duplicate submissions.
Q: Which method gives the best evidence about whether an app for older adults is easy to use?
* Asking the developers to rate it
* Counting the lines of code
*= Watching several older adults try to complete typical tasks
* Asking teenagers whether they like the design
E: Test with people like the real users, doing real tasks.
Q: Which is the best error message for an invalid date?
* "Invalid input."
* "Error 12."
* "You made a mistake."
*= "Enter the date as MM/DD/YYYY, for example 04/15/2027."
E: It tells the user exactly how to correct it, and it doesn't blame them.
Q: What is an event handler?
* A loop that repeats a fixed number of times
*= A procedure that runs when a particular event happens
* A device that detects mouse movement
* A list of all the events in a program
E: You attach it to an event, such as a click, and the system calls it when the event occurs.

=== languages-and-tools | Languages, translation, libraries, and paradigms
tests: 5652:III
sum: The processor runs only machine code, so every other language must be translated, before or during the run.

| Level | Example | Good | Bad |
|---|---|---|---|
| Machine code | `10110000 01100001` | runs directly | unreadable, and different for each processor |
| Assembly | `MOV AL, 61h` | exact control of hardware | long, tied to one processor |
| High-level | `x ← 97` | readable, portable | must be translated |

Assembly is translated by an **assembler**. **Low-level** languages are close to the hardware. They're used for device drivers and small embedded systems, where every byte counts.

```fig One instruction at three heights. Higher is easier for people, and lower is closer to the machine.
view(0,12,0,4.8,500)
for k,(t,u,c) in enumerate((("high-level","x ← 97","acc"),("assembly","MOV AL, 61h","c5"),("machine code","10110000 01100001","c2"))):
    y=3.5-1.5*k; rect(2.6-.5*k,y,5.8+k,1,c,solid=False); label(5.5,y+.5,u,b=True,s=17-k); label(9.9,y+.5,t,c,b=True,a="start",s=13)
    if k: arrow(5.5,y+1.45,5.5,y+1.05,"ink",2.5)
person(1.1,3.5,1.1,"acc"); rect(.25,.6,.9,.7,"c2",rx=2); [seg(.4+.2*i,.45,.4+.2*i,.6,"c2",w=2) for i in range(4)]; [seg(.4+.2*i,1.3,.4+.2*i,1.45,"c2",w=2) for i in range(4)]; label(.7,.95,"CPU","on",b=True,s=12)
```

Why not write everything in assembly, if it's so exact? One line of high-level code may stand for ten of assembly, and programmers write about the same number of lines a day in either. Processors also differ: assembly for a phone won't run on a laptop. You accept those costs only when you need control over every byte or every microsecond.

Translation goes only one way easily. The machine code has lost the variable names and comments, which helped people but meant nothing to the processor.

### Compiled or interpreted

| | Compiler | Interpreter |
|---|---|---|
| Translates | the whole program, before running | line by line, while running |
| Result | an executable file | nothing saved |
| Speed when running | faster | slower |
| Syntax errors | reported before it runs | found when that line is reached |
| Moving to another system | compile again | works wherever there's an interpreter |
| Usual examples | C, C++, Rust | Python, JavaScript |

```fig A compiler translates the whole book first. An interpreter translates as it reads aloud.
view(0,10,0,4.8)
label(0,4.5,"Compiler",c="acc",b=True,a="start",s=15); label(0,2,"Interpreter",c="c2",b=True,a="start",s=15)
for x,w,t,s in ((0,2.5,"all the code",""),(3.7,2.7,"executable file",""),(7.6,2.3,"runs fast","")): box(x,2.9,w,1.1,t,"acc",s,13)
arrow(2.5,3.45,3.7,3.45,"acc",3); arrow(6.4,3.45,7.6,3.45,"acc",3)
for i in range(3): x=3.4*i; rect(x,.4,1.35,1.1,"c2"); label(x+.68,.95,"line "+str(i+1),c="on",b=True,s=13); arrow(x+1.38,.95,x+1.9,.95,"c2",2); label(x+2.45,.95,"run it",b=True,s=13) ; (arrow(x+2.98,.95,x+3.38,.95,"c2",2) if i<2 else None)
```

Some do both. Java compiles to **bytecode**, which a virtual machine then runs on any system.

!!! ex "When do you find out?"
    A program has a spelling mistake in line 90, inside an `if` that seldom runs.

    - **Compiled:** the compiler reads everything first and refuses to build. You find out today.
    - **Interpreted:** the program runs well for weeks, until the day that line is reached. Then it stops.

    That's why testing every branch matters even more in interpreted languages. In exchange, you can change a line and run it at once, with no build step. That makes them pleasant for learning and trying things out.

### Libraries and APIs

A **library** is code that somebody already wrote and tested. An **API** (application programming interface) says how to use it: the procedure names, parameters, and what they return. You need the API, not the inside. A web API lets your program ask another service for data, such as a weather forecast.

Libraries save time and are usually better tested than what you'd write. The cost is that you depend on someone else for corrections and security, and you must follow the license.

An API is like a restaurant menu. It lists what you can ask for and what you'll get. You don't go into the kitchen, and the kitchen can buy a new oven without changing the menu. As long as the names, parameters, and results stay the same, a library can be rewritten inside and your program won't notice.

### IDE

An **integrated development environment** puts an editor, compiler or interpreter, and debugger together. Syntax coloring, auto-complete, and error underlining help you find mistakes early. It can't find logic errors for you.

**Version control** (such as Git) keeps every version, shows who changed what, and lets a team work on separate branches and merge them.

```fig Version control: two people work on separate branches, then merge. Every dot can be restored.
view(0,12,0,4,500)
seg(.6,2,11.4,2,"acc",w=5); curve([(2.2,2),(3.2,3.1),(4.4,3.2),(6.2,3.2),(7.2,2)],"c2",5); curve([(3.9,2),(4.9,.9),(6.1,.8),(8.4,.8),(9.6,2)],"c5",5)
for x,y,c in ((.9,2,"acc"),(2.2,2,"acc"),(3.9,2,"acc"),(7.2,2,"acc"),(9.6,2,"acc"),(11,2,"acc"),(4.4,3.2,"c2"),(5.7,3.2,"c2"),(6.1,.8,"c5"),(7.9,.8,"c5")): disc(x,y,.2,c)
label(5,3.7,"Ana: new menu","c2",b=True); label(7,.3,"Ben: fix login","c5",b=True); label(1.3,1.5,"main","acc",b=True); label(7.5,2.5,"merge",b=True,a="start"); label(9.8,2.5,"merge",b=True)
```

What problem does version control solve? Without it, teams end up with files called `final`, `final2`, and `final2_really`, and two people overwrite each other's work. With it, every saved point (a **commit**) has an author, a date, and a message. If today's change breaks something, you can go back to yesterday. If two people have changed the same line, it reports a **merge conflict**, and a person decides.

### Paradigms

- **Procedural (imperative):** steps in order, grouped into procedures. C.
- **Object-oriented:** objects with data and methods. Java.
- **Functional:** combining functions without changing data. Haskell.
- **Declarative:** say *what* you want, not how to get it. SQL.
- **Event-driven:** respond to events.

The same job in two styles shows the difference. Add up the even numbers in a list:

- **Imperative:** set a total to 0, go through the list, and if an item is even, add it. You describe each step.
- **Declarative (SQL):** `SELECT SUM(n) FROM list WHERE n % 2 = 0`. You describe the result, and the database chooses the steps.

Many languages, such as Python, support several.

!!! trap "Compiled doesn't mean correct"
    A compiler checks grammar, not meaning. `area ← width + height` compiles without complaint.
---quiz
Q: A company sells software and doesn't want customers to see its source code. Which is the best reason to use a compiled language?
* Compiled programs have no bugs
*= Customers receive an executable file, not the source
* Compiled programs run on every kind of processor without change
* Compiled languages are easier to learn
E: The compiler's output is machine code. It normally works on only one kind of processor and system.
Q: Which language is declarative?
* C
* Java
*= SQL
* Assembly
E: `SELECT name FROM students WHERE grade = 9` says what you want, and the database decides how to find it.
Q: What does a programmer need to know to use a library procedure?
* How the procedure is written
* The name of the library's author
*= Its name, its parameters, and what it returns
* The machine code it produces
E: That is its interface. The details are hidden, which is an example of abstraction.
Q: Which are features of a typical IDE?
*= A debugger that can pause the program
*= Coloring that shows keywords and strings
* Automatic correction of all logic errors
* Permission to use any library without a license
E: Tools help you to find errors, but only you know what the program is supposed to do.
Q: An interpreted program runs correctly for ten minutes and then stops with a syntax error. How is that possible?
* Interpreted programs can't have syntax errors
*= The interpreter didn't reach the faulty line until then
* The compiler missed the error
* The computer ran out of memory
E: A purely line-by-line interpreter finds an error only when it gets to that line. A compiler would have reported it before the program started. (Some modern interpreters check the grammar of the whole file first.)
Q: Why might a programmer write a small part of a program in assembly language?
* It is easier to read
* It works on every processor
*= It gives direct control of the hardware when speed or memory is critical
* It has more libraries
E: The price is code that's harder to write and tied to one type of processor.
