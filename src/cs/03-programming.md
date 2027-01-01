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

### Integer division and remainder

In most languages, dividing two ints drops the decimal part. ETS says in the question when `/` does that. `17 % 5` is 2, the remainder. Remainders have many uses:

- `n % 2 == 0` tests for even
- `n % 10` gives the last digit
- `i % 7` cycles through 0 to 6, like days of the week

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

### Joining text and numbers

`"5" + "3"` is `"53"`, not 8. Input typed by a user is usually text, so you must convert it before doing arithmetic. Changing a value's type is called **casting**. Casting 3.9 to an int gives 3, because it cuts and doesn't round.

### Decimals aren't exact

One tenth can't be stored exactly in binary, just as $\frac13$ can't be in decimal. So `0.1 + 0.2 == 0.3` is false in many languages. Check whether two decimals are *close*: `abs(a - b) < 0.0001`. For money, store whole cents.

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

### Truth tables

| A | B | A and B | A or B | not A |
|---|---|---|---|---|
| T | T | T | T | F |
| T | F | F | T | F |
| F | T | F | T | T |
| F | F | F | F | T |

`or` is true when both are true. **XOR** (exclusive or) is true when exactly one is.

### De Morgan's laws

- `not (A and B)` is the same as `(not A) or (not B)`
- `not (A or B)` is the same as `(not A) and (not B)`

Say it in words. "It isn't true that I have both cash and a card" means that I'm missing at least one. When you take `not` inside, flip `and` with `or`. Comparisons flip too: `not (x < 5)` is `x ≥ 5`, not `x > 5`.

!!! ex "Simplify a loop condition"
    `not ( age < 18 or member == false )` becomes `age ≥ 18 and member == true`.

### Short-circuiting

In `A and B`, if A is false the answer is already false, so many languages skip B. That protects you: `if ( n ≠ 0 and total / n > 5 )` never divides by zero. In the other order it crashes.

!!! trap "Ranges"
    "Between 1 and 10" is `x ≥ 1 and x ≤ 10`. With `or`, every number passes. Writing `1 ≤ x ≤ 10` doesn't work in most languages.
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

### Count the passes

`for ( int i ← 0; i < n; i ← i + 1 )` runs $n$ times. With `i ≤ n` it runs $n+1$ times. This is the **off-by-one error**, the most common loop bug. Test the first and last values.

For nested loops, the inner loop runs completely for each pass of the outer one. If the outer runs 4 times and the inner 3, the body runs 12 times. If the inner limit depends on the outer variable, add: 1 + 2 + 3 + 4.

### Common patterns

- **Accumulate:** start at 0 (for a sum) or 1 (for a product), and update inside.
- **Count:** add 1 when a condition is met.
- **Find:** use a flag, or stop early with `return`.
- **Sentinel:** read until a special value appears, such as -1.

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

### Scope

A **local** variable exists only inside the procedure (or block) where it's declared. A **global** one can be used everywhere. Avoid globals when you can, because any part of the program could change one, and that makes bugs hard to find. If a local and a global share a name, the local one is used inside.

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

### Good procedures

One job each, with a name that says what it does. Use parameters instead of fixed numbers, so that you can reuse it. **Modularity** makes code easier to test, share, and replace.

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

| Operation | Array or list | Linked list |
|---|---|---|
| read item $i$ | immediate | walk from the start |
| insert at the front | shift everything | change one link |

### Two-dimensional arrays

`grid[r][c]` means row `r`, column `c`. To visit every item, loop over rows on the outside and columns on the inside. For the main diagonal use `grid[i][i]`.

```
int[][] m ← { { 1, 2, 3 }, { 4, 5, 6 } }
print m[1][2]      // row 1, column 2: prints 6
```

### Common array tasks

- **Sum, count, maximum:** one pass.
- **Reverse in place:** swap `a[i]` with `a[n - 1 - i]`, going only to the middle. If you go all the way, you swap everything back.
- **Shift left:** go from left to right: `a[i] ← a[i + 1]`. To shift *right*, go from right to left, or you copy the first value everywhere.

### Strings

A string acts like an array of characters. In `"praxis"`, index 0 is `p` and the length is 6. A **substring** call usually includes the start index and leaves out the end index, but read the question's definition. In many languages strings are **immutable**: a method gives you a new string and doesn't change the old one.

!!! trap "Removing while looping"
    If you remove item 2 while going forward, item 3 moves into its place and you skip it. Loop from the end to the start.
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

A **set** is like a dictionary with only keys. Use it for "have I seen this?" and removing duplicates.

### Choosing

| You need to | Use |
|---|---|
| undo the latest action | stack |
| serve in order of arrival | queue |
| look something up by name or ID | dictionary |
| keep things in positions 0, 1, 2… | array or list |
| serve the most urgent first | priority queue |
| show parent-child structure | tree |

!!! trap "Stack plus stack"
    If you move everything from one stack to another, the order reverses. Doing it twice restores it. Moving a queue into another queue keeps the order.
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

### Four ideas

- **Encapsulation:** keep data `private` and allow changes only through public methods. Nobody can set `balance` to a negative number by mistake, because `deposit` checks. You can also change the inside later without breaking other code.
- **Inheritance:** `class Savings extends Account` gets everything in Account and adds more, such as an interest rate. This is an "**is a**" relationship: a savings account is an account.
- **Polymorphism:** the same call does the right thing for each type. If `Circle` and `Square` each define `area()`, then `shape.area()` runs the version that fits the object.
- **Abstraction:** users of a class need to know only what it does.

When a subclass writes its own version of an inherited method, it **overrides** it. Two methods in the same class with the same name but different parameters are **overloaded**.

### Is a, or has a?

A car **is a** vehicle, so use inheritance. A car **has an** engine, so make the engine an attribute (**composition**). If "is a" sounds wrong when you say it aloud, don't use inheritance.

!!! trap "Two names, one object"
    `Account c ← a` doesn't copy the account. Both names refer to the same object, so `c.deposit( 10 )` changes what `a` shows.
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

**Unit tests** check one procedure. **Integration tests** check that parts work together. **Regression tests** are old tests that you run again after a change, to be sure nothing broke. In **black-box** testing you look only at inputs and outputs, and in **white-box** testing you use the code to choose cases that reach every branch.

### Finding the bug

Make it happen reliably. Then narrow it down: print values, use a **breakpoint** to pause, and step through line by line. Change one thing at a time. Tracing by hand, or explaining the code aloud, finds many logic errors.

### Checking input

**Validation** asks whether the data is acceptable: right type, in range, right format, not empty. **Verification** asks whether it's what the user meant, such as typing a password twice. A date of birth of 03/04/2005 can be valid and still be wrong.

### Documentation and feedback

Comments should say **why**, not repeat the code. `// add 1 to i` is useless. `// skip the header row` helps. Documentation for a procedure gives its purpose, parameters, return value, and any conditions.

In a **code review** other programmers read your code. **User testing** shows you where real people get stuck. An **iterative** process builds a version, gets feedback, and improves it, again and again.

!!! trap "It works on my example"
    A test that passes shows only that this input works. If a question asks which test case shows that the code is wrong, look for the input that reaches the faulty branch.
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

### Usability

**Usability** is how easily people can do what they came to do. **User experience (UX)** is the wider feeling of using the product.

- **Consistency:** the same icon and word mean the same thing everywhere.
- **Feedback:** show that something is happening or has happened.
- **Visibility:** people shouldn't have to remember hidden commands.
- **Error prevention:** gray out buttons that don't apply, and use a date picker instead of a free text box.
- **Recovery:** offer undo, and write error messages that say how to fix the problem.
- **Accessibility:** works with a keyboard and a screen reader, and doesn't rely on color alone.

!!! ex "Error messages"
    "Error 0x80" tells the user nothing. "The password needs at least 8 characters. Yours has 6." says what's wrong and what to do.

### User-centered design

Find out who the users are and what they need, sketch a **prototype**, watch real people use it, and improve it. A paper prototype costs almost nothing, so problems are cheap to repair at that stage. The people you test with should be like the real users, not other programmers.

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

### Libraries and APIs

A **library** is code that somebody already wrote and tested. An **API** (application programming interface) says how to use it: the procedure names, parameters, and what they return. You need the API, not the inside. A web API lets your program ask another service for data, such as a weather forecast.

Libraries save time and are usually better tested than what you'd write. The cost is that you depend on someone else for corrections and security, and you must follow the license.

### IDE

An **integrated development environment** puts an editor, compiler or interpreter, and debugger together. Syntax coloring, auto-complete, and error underlining help you find mistakes early. It can't find logic errors for you.

**Version control** (such as Git) keeps every version, shows who changed what, and lets a team work on separate branches and merge them.

### Paradigms

- **Procedural (imperative):** steps in order, grouped into procedures. C.
- **Object-oriented:** objects with data and methods. Java.
- **Functional:** combining functions without changing data. Haskell.
- **Declarative:** say *what* you want, not how to get it. SQL.
- **Event-driven:** respond to events.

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
