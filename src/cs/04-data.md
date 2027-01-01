=== digital-representation | How bits store text, images, and sound
tests: 5652:IV
sum: Everything is stored as numbers. More bits per sample means better quality and larger files.

A **bit** is 0 or 1. A **byte** is 8 bits. A byte has no meaning of its own: `01000001` could be the number 65, the letter A, or a shade of gray. The program decides how to read it.

```fig The same eight bits. The program decides what they mean.
view(0,12,0,4.4,500)
cells(.3,1.8,"01000001",.6,.85,"muted",hi=(1,7),s=16)
for k,(t,c) in enumerate((("as a number","acc"),("as text","c2"),("as a gray","c5"))): y=3.6-1.4*k; arrow(5.3,2.22,6.8,y,c,2.5); label(7,y,t,a="start",b=True,s=15)
label(10.6,3.6,"65","acc",b=True,s=24); label(10.6,2.2,"A","c2",b=True,s=24); raw('<rect x="%.1f" y="%.1f" width="42" height="30" fill="#414141"/>'%(10.6*500/12-21,(4.4-.8)*500/12-15))
```

### Text

**ASCII** uses 7 bits for 128 characters, enough for English. `A` is 65, `B` is 66, and `a` is 97, so uppercase letters sort before lowercase. **Unicode** covers the world's writing systems and emoji. UTF-8 is the usual way to store it, with 1 to 4 bytes for each character.

### Images

A **bitmap** is a grid of pixels.

$$\text{size in bits}=\text{width}\times\text{height}\times\text{bits per pixel}$$

With 8 bits for each of red, green, and blue, a pixel takes 24 bits and can be about 16.7 million colors. **Vector** graphics store shapes as instructions ("circle here, radius 5"), so they stay sharp at any size. Use them for logos and bitmaps for photos.

```fig Zoom in: the bitmap shows its squares, and the vector is drawn fresh at any size
view(0,12,0,5,500)
def q(X,Y,s,n):
    for i in range(n):
        for j in range(n):
            if (i+.5-n/2)**2+(j+.5-n/2)**2<(n/2)**2: rect(X+i*s,Y+j*s,s*1.02,s*1.02,"acc",rx=0)
q(.5,2.3,.11,10); arrow(1.8,2.85,2.5,2.85,"ink"); q(2.7,1.3,.32,10); label(3.2,.6,"bitmap: a grid of pixels","acc",b=True)
disc(7.05,2.85,.55,"c2"); arrow(7.8,2.85,8.5,2.85,"ink"); disc(10.3,2.9,1.6,"c2"); label(9.3,.6,"vector: circle, radius 5","c2",b=True)
```

### Sound

Sound is a smooth, **analog** wave. To make it **digital**, measure its height many times a second.

```fig Sampling: measure the wave at regular times and store the numbers
view(0,10,-1.7,1.7,460,190)
seg(0,0,10,0,"axis",w=1); fn(lambda x:1.2*sin(x*1.1)+.3*sin(x*2.7),c="muted",w=2)
for i in range(1,20):
    x=i*.5; y=round((1.2*sin(x*1.1)+.3*sin(x*2.7))*3)/3; seg(x,0,x,y,"acc",w=1.5); pt(x,y)
```

- **Sample rate:** measurements per second. CD audio uses 44,100.
- **Bit depth:** how finely each one is recorded.
- Size in bits = sample rate × bit depth × channels × seconds.

Something is always lost between samples. That is the difference between analog and digital.

### Compression

| | Lossless | Lossy |
|---|---|---|
| Original can be restored | exactly | no |
| Size | smaller | much smaller |
| For | text, code, medical images | photos, music, video |
| Formats | ZIP, PNG, FLAC | JPEG, MP3, MP4 |

**Run-length encoding** is a simple lossless method: `WWWWWWBBB` becomes `6W3B`. It works well on drawings with large areas of one color and badly on photos, where it can make the file *larger*.

```fig Run-length encoding counts repeats. Long runs shrink, and mixed pixels grow.
view(0,12,0,4.4,500)
def px(y,s): [raw('<rect x="%.1f" y="%.1f" width="22.9" height="29" fill="%s" stroke="#7a828c" stroke-width="1.5"/>'%((.3+.55*i)*41.667,(4.4-y-.7)*41.667,"#111" if l=="B" else "#fff")) for i,l in enumerate(s)]
px(3,"WWWWWWBBB"); arrow(5.5,3.35,6.5,3.35,"ink",2.5); cells(6.8,3,"6W3B",.65,.7,"c5",s=17); label(9.8,3.35,"9 becomes 4","c5",a="start",b=True,s=13)
px(1.1,"WBWBBWBWB"); arrow(5.5,1.45,6.5,1.45,"ink",2.5); label(6.8,1.45,"1W1B1W2B1W1B1W1B","bad",a="start",b=True,s=15); label(6.8,.75,"9 becomes 16","bad",a="start",b=True,s=13)
```

!!! trap "Bits and bytes"
    Network speeds are in **bits** (Mbps) and file sizes in **bytes** (MB). A 40 MB file at 20 Mbps takes $40\times8\div20=16$ seconds, not 2.
---quiz
Q: A 60 MB file is downloaded at a steady 24 megabits per second. How many seconds does it take?
N: 20
E: $60\times8=480$ megabits, and $480\div24=20$.
V: 60*8/24==20
Q: Which file should be compressed only with a lossless method?
* A holiday photo
* A song for a phone
*= The source code of a program
* A video call
E: Losing even one character could break the program. People don't notice small losses in photos, music, and video.
Q: A sound recording's sample rate is doubled and its bit depth is unchanged. What happens?
* The file size stays the same and the quality improves
*= The file is twice as large and follows the original wave more closely
* The file is half as large
* The file is twice as large and plays twice as fast
E: Twice as many measurements are stored for each second.
Q: Why does a logo saved as a vector graphic stay sharp on a billboard?
* It has more pixels
* It uses lossless compression
*= It is redrawn from shape descriptions at whatever size is needed
* It uses more colors
E: A bitmap has a fixed number of pixels, so enlarging it only makes the squares bigger.
Q: The same byte appears as "A" in one program and 65 in another. What explains this?
* One of the programs has a bug
* The byte changed when it was copied
*= Each program interprets the same bits in a different way
* The byte was encrypted
E: Bits have meaning only according to the rule used to read them.
Q: Which best describes the change from an analog signal to a digital one?
* Continuous values are stored with no loss of detail
*= Continuous values are measured at intervals and rounded to a limited set of values
* Discrete values are turned into a smooth wave
* A signal is made louder
E: Both the sampling in time and the rounding of each value lose some detail.

=== encryption | Encryption
tests: 5652:IV
sum: Encryption scrambles a message so that only someone with the right key can read it.

**Plaintext** goes in, **ciphertext** comes out. The **key** controls the scrambling. Good encryption stays safe even if everybody knows the method, as long as the key is secret.

### Caesar cipher

Shift every letter by a fixed amount. With a shift of 3, `CAT` → `FDW`. There are only 25 useful shifts, so trying all of them (**brute force**) breaks it at once. Any cipher that always replaces a letter with the same letter also gives itself away by **frequency**: the most common letter in the ciphertext is probably E.

```fig Shift 3: slide the second alphabet over and read straight down. C becomes F, A becomes D, T becomes W.
view(0,26,-.3,4.6,500,150)
for i in range(26): l=chr(65+i); m=chr(65+(i+3)%26); h=l in "CAT"; rect(i+.05,2.6,.9,1.3,"acc" if h else "muted",solid=h,rx=2); label(i+.5,3.25,l,"on" if h else "ink",b=h,s=13); rect(i+.05,.4,.9,1.3,"c2" if h else "muted",solid=h,rx=2); label(i+.5,1.05,m,"on" if h else "ink",b=h,s=13); (arrow(i+.5,2.5,i+.5,1.8,"ink",2) if h else None)
```

### Symmetric and asymmetric

| | Symmetric | Asymmetric (public key) |
|---|---|---|
| Keys | one shared key for both directions | a pair: public and private |
| Speed | fast | slow |
| Problem | how do you share the key safely? | how do you know whose public key it is? |
| Example | AES | RSA |

With public key encryption, anyone can use your **public** key to lock a message, but only your **private** key can open it. You never have to send a secret first.

```fig To send Ben a secret, Ana uses Ben's public key. Only Ben's private key opens it.
view(0,12,.4,2.7,480)
box(0,.8,2.6,1.1,"Ana's message","c3",s=12); arrow(2.6,1.35,4.4,1.35,"ink"); label(3.5,2.35,"Ben's public key",c="acc",s=11)
box(4.4,.8,2.8,1.1,"X9#q!7…","muted",s=13); arrow(7.2,1.35,9.2,1.35,"ink"); label(8.2,2.35,"Ben's private key",c="c2",s=11); box(9.2,.8,2.7,1.1,"Ben reads it","c3",s=12)
```

**HTTPS** uses both. Public key encryption agrees on a shared key, and then the faster symmetric encryption protects the data. A **digital certificate**, signed by a trusted authority, shows that the public key really belongs to that website.

### Digital signatures

Go the other way. You sign with your **private** key, and anyone can check it with your public key. That proves who sent it and that it hasn't been changed.

### Hashing isn't encryption

A **hash** turns data into a fixed-length code and can't be reversed. Sites store hashes of passwords and not the passwords. When you sign in, the site hashes what you typed and compares.

```fig Encryption can be undone with the key. A hash can't be undone at all.
view(0,12,0,4.8,500)
label(1.3,3.6,"hello",b=True,s=16); box(4,3.1,2.6,1,"encrypt","acc"); arrow(2.2,3.75,3.9,3.75,"acc",2.5); arrow(6.7,3.75,8.3,3.75,"acc",2.5); arrow(8.3,3.4,6.7,3.4,"c5",2.5); arrow(3.9,3.4,2.2,3.4,"c5",2.5); label(8.5,3.6,"x9$Kq",a="start",b=True,s=16); label(5.3,2.7,"back again with the key","c5",b=True,s=13)
label(1.3,1.3,"hello",b=True,s=16); box(4,.8,2.6,1,"hash","c2"); arrow(2.2,1.45,3.9,1.45,"c2",2.5); arrow(6.7,1.45,8.3,1.45,"c2",2.5); label(8.5,1.3,"2cf24dba…",a="start",b=True,s=16); arrow(8.3,1.05,7.3,1.05,"bad",2.5); no(7.05,1.05); label(5.3,.35,"no way back","bad",b=True,s=13)
```

### Key length

Each additional bit doubles the number of keys to try. A 128-bit key has $2^{128}$ possibilities, which is beyond any brute-force search today.

!!! trap "Which key?"
    To send a secret: the **receiver's public** key. To sign: the **sender's private** key. Nobody else ever uses a private key.
---quiz
Q: Maya wants to send Raj a message that only Raj can read, using public key encryption. Which key does she use?
* Maya's private key
* Maya's public key
*= Raj's public key
* Raj's private key
E: Only Raj's private key can open what his public key locked, and only Raj has it.
Q: What is the main difficulty with symmetric encryption between two strangers on the internet?
* It is too slow for long messages
*= They need a safe way to share the key first
* It can't encrypt images
* The key must be public
E: Anyone who sees the key can read everything. Public key methods solve this.
Q: Why is a simple letter-substitution cipher weak even though it has a huge number of possible keys?
* The key is too long to remember
* Computers can't store the key
*= Letter frequencies in the language show through in the ciphertext
* It uses a public key
E: The attacker doesn't need to try all the keys. The most common symbols point to E, T, and A.
Q: A website stores only hashes of passwords. What is the benefit?
* Users can sign in without a password
* The site can email users their password if they forget it
*= Someone who steals the database doesn't get the passwords directly
* The hash can be decrypted when it's needed
E: A hash can't be reversed. That is also why a good site can only reset your password and never tell you what it was.
Q: How does adding one bit to a key change a brute-force attack?
* It adds one more key to try
*= It doubles the number of keys to try
* It makes the attack impossible
* It has no effect
E: $n$ bits give $2^n$ keys, so each additional bit multiplies the total by 2.

=== data-tools | Spreadsheets, databases, and cleaning data
tests: 5652:IV
sum: Tools turn raw data into answers, but the answer is only as good as the data and the question.

### Spreadsheets

A **formula** starts with `=`. When you copy it, **relative** references shift and **absolute** references (with `$`) don't. If C2 holds `=B2*$F$1` and you copy it down to C3, you get `=B3*$F$1`. That suits a fixed tax rate in F1.

```fig Copy the formula down: B2 moves to B3, and $F$1 stays put
view(0,12,0,4.8,500)
W=(0.6,2.5,2.5,3.4,1.6); X=[.2,.8,3.3,5.8,9.2]; 
for c,t in enumerate(("","A","B","C","F")): rect(X[c],4,W[c],.6,"muted",solid=False,rx=0); label(X[c]+W[c]/2,4.3,t,b=True,s=13)
for r,V in enumerate((("","Price","Tax","7%"),("Pen","2.00","=B2*$F$1",""),("Book","9.00","=B3*$F$1",""),("Bag","25.00","=B4*$F$1",""))):
    y=3.1-.9*r; rect(X[0],y,.6,.9,"muted",solid=False,rx=0); label(.5,y+.45,r+1,b=True,s=13)
    for c,v in enumerate(V): rect(X[c+1],y,W[c+1],.9,"c4" if v=="7%" else "acc" if c==1 and r else "muted",solid=False,rx=0); label(X[c+1]+W[c+1]/2,y+.45,v,b=r>0 and c==2 or v=="7%",s=14)
label(11.45,3.55,"fixed","c2",b=True)
```

| Function | Gives |
|---|---|
| `SUM(A1:A10)` | the total |
| `AVERAGE(A1:A10)` | the mean |
| `COUNTIF(A1:A10,">60")` | how many are over 60 |
| `IF(B2>=60,"Pass","Fail")` | one of two results |

**Sort** changes the order. **Filter** hides rows that don't match, without deleting them. A **pivot table** summarizes by category. Changing one input to see what happens is **what-if analysis**.

### Databases

A **relational** database keeps data in tables. Each row is a **record** and each column is a **field**. A **primary key** identifies each record uniquely, such as a student ID (not a name, which can repeat). A **foreign key** in one table points to the primary key of another. That way each fact is stored once.

```fig The phone number lives in one row. The foreign key leads every class to it.
view(0,11,0,4.6,480)
def tab(x,y,ws,rows,c,t):
    label(x,y+.35,t,a="start",b=True,c=c,s=15)
    for r,row in enumerate(rows):
        xx=x
        for w,v in zip(ws,row): rect(xx,y-.7*(r+1),w-.04,.66,c if r==0 else "soft",rx=2); label(xx+w/2,y-.7*(r+.53),v,c="on" if r==0 else "ink",b=r==0,s=13); xx+=w
tab(0,3.8,(1.6,2),(("class","teacher_id"),("Art","T1"),("Math 6","T2"),("Math 7","T2")),"acc","Classes")
tab(5.8,3.8,(.9,1.5,2.6),(("id","name","phone"),("T1","Ruiz","555-0101"),("T2","Chen","555-0102")),"c3","Teachers")
arrow(3.62,2.73,5.75,2.73,"c2",2.5); arrow(3.62,2.03,5.75,2.03,"c2",2.5); curve([(3.62,1.33),(4.6,1.45),(5.72,1.88)],"c2",2.5,head=True)
label(2.6,.5,"foreign key",c="c2",b=True); label(6.25,.9,"primary key",c="c2",b=True,a="start"); seg(6.25,1.15,6.2,1.65,"c2",w=1.5)
```

```
SELECT name, grade
FROM students
WHERE grade >= 90
ORDER BY name
```

Storing a teacher's phone number once in a Teachers table, and not on every class record, avoids **redundancy** and conflicting copies.

### Collecting and cleaning

Data comes from surveys, sensors, web pages, transactions, and public sets. Before you use it:

- remove duplicates
- decide what to do with missing values: leave out, or fill in and say so
- make formats match: "NJ", "N.J.", and "New Jersey"
- check impossible values, such as an age of 212

Cleaning isn't the same as deleting results you don't like. An unusual value may be true.

```fig Cleaning fixes the form of the data. It doesn't drop answers you don't like.
view(0,12,0,5,500)
def tb(X,R): 
    for k,(a,b,c) in enumerate(R): y=3.7-.75*k; rect(X,y,4.6,.7,c or "muted",solid=False,rx=2); label(X+.25,y+.35,a,a="start",b=True,s=13); label(X+4.35,y+.35,b,a="end",b=True,s=13)
tb(.2,(("NJ","34",None),("New Jersey","41","c4"),("N.J.","212","bad"),("NJ","34","c4"),("PA","97",None))); tb(7.2,(("NJ","34",None),("NJ","41","c5"),("NJ","missing","c5"),("PA","97","c2")))
arrow(5.1,2.5,6.9,2.5,"ink",3); label(2.5,4.75,"raw",b=True,s=15); label(9.5,4.75,"clean",b=True,s=15); label(9.5,.95,"97 is unusual but possible: keep it","c2",b=True,s=12); label(2.5,.35,"yellow: same place, or a repeat","muted",s=12)
```

### Big data

Sets too large for ordinary tools need many computers working in parallel. Size doesn't remove bias. A million replies from one website still describe only the people who use it.

**Aggregating** combines records into summaries. It shows patterns and protects individuals, but hides detail. **Metadata** (who made a file, and when) helps you search and organize.

!!! trap "Correlation in big data"
    With enough variables, some will match by pure chance. Finding a pattern is the start of an investigation, not proof of a cause.
---quiz
Q: Cell D2 contains `=B2+C$1`. It is copied to D5. What does D5 contain?
* `=B2+C$1`
*= `=B5+C$1`
* `=B5+C$4`
* `=B5+C$5`
E: B2 moves down three rows. The `$` locks row 1.
Q: Which field is the best primary key for a table of library members?
* Last name
* Birth date
*= Member number
* Town
E: It must be unique for each record and never change. The others can repeat.
Q: A survey data set has ages of 14, 15, 15, 16, and 155. What is the best way to handle 155?
* Leave it, because all data must be used
* Change it to 15 without comment
*= Treat it as an entry error, check the source if possible, and note what was done
* Delete the entire data set
E: It's impossible, and probably a typing mistake, but guessing silently makes the data less trustworthy.
Q: What does filtering a spreadsheet do?
* Deletes the rows that don't match
*= Hides the rows that don't match
* Puts the rows in order
* Combines rows into totals
E: The rows are still there and come back when you clear the filter. Ordering is sorting.
Q: An app collects 2 million ratings from its own users and concludes that "people love our app." What is the main weakness?
* The sample is too small
*= People who dislike the app may have stopped using it, so they aren't included
* Ratings can't be averaged
* The data must be encrypted first
E: A biased sample stays biased at any size.
Q: Why are student records and course records kept in separate, linked tables?
* To make the file larger
*= So that each fact is stored once and updated in one place
* Because a table can hold only one record
* So that no keys are needed
E: Repeated copies can disagree after an update. Keys link the tables.

=== simulation-and-modeling | Simulation and models
tests: 5652:IV
sum: A model leaves things out on purpose, so its results are only as good as its assumptions.

A **model** is a simplified version of something real. A **simulation** runs a model over time to see what happens.

### Why simulate

- the real thing is dangerous (a nuclear accident), expensive (crash tests), slow (climate), or too fast or small (chemical reactions)
- you can change one thing and run it again
- you can test designs before you build one

```fig Change one thing and run it again: half the contacts gives a lower, later peak
view(-.5,10.5,-.8,5,470)
def run(b):
    S,I,o=.99,.01,[]
    for k in range(100): o.append((k*.1,I*9)); n=b*S*I; S-=n; I+=n-.1*I
    return o
curve(run(.5)[::4],"c2",3.5); curve(run(.25)[::4],"acc",3.5); seg(0,0,10.2,0); seg(0,0,0,4.8); label(3,4.4,"usual contacts","c2",a="start",b=True); label(6.3,1.9,"half the contacts","acc",a="start",b=True); label(5,-.45,"days",s=13); label(.2,4.75,"number ill",a="start",s=13)
```

### What it can't do

The results follow from the assumptions. If a traffic model assumes that nobody ever has an accident, it can't tell you about delays from accidents. A simulation can also have bugs, and it can look more certain than it is.

Check a model by comparing it with **known** real data. If it reproduces last year's results, you can trust it a little more for next year's. If it doesn't, change it and try again.

```fig Check the model against what really happened, then adjust and run it again
view(0,10,0,4.8)
blob([(1.6,4.4),(3,3.7),(2.9,2.6),(1.5,2.3),(.3,2.9),(.35,3.9)],"c5",True); lines(1.65,3.35,["Real","world"],"on",b=True,s=15)
arrow(3.1,3.4,4,3.4,"ink",2.5); label(3.45,4.4,"simplify",s=13); box(4,2.7,2.2,1.4,"Model","acc"); arrow(6.2,3.4,7.3,3.4,"ink",2.5); label(6.75,3.95,"run",s=13); box(7.3,2.7,2.5,1.4,"Results","c3")
box(3.2,.2,3.8,1.1,"Compare with real data","c4",s=14)
curve([(8.5,2.65),(8.4,1.2),(7.05,.75)],"ink",2.5,head=True); curve([(1.6,2.2),(1.8,1.1),(3.15,.75)],"ink",2.5,head=True); arrow(5.1,1.35,5.1,2.65,"c2",3); label(5.3,2,"adjust",c="c2",b=True,a="start",s=13)
```

!!! ex "Modeling an epidemic"
    Include: number of contacts per day, chance of infection per contact, and days until recovery. Leave out: names and eye color. Maybe include: age, travel, vaccination. Each addition makes the model more realistic, but slower, and it needs more data.

### Random or fixed

A **deterministic** model gives the same result every time for the same inputs, such as a falling ball. A **stochastic** model uses random numbers, like customers arriving at a shop. Run it many times and look at the spread of results, not at one run.

```fig Run it twice. The falling ball repeats exactly, and the shop's line doesn't.
view(0,12,0,4.6,500)
for X,t in ((.5,"deterministic: one answer"),(6.8,"stochastic: a spread of answers")): seg(X,1.1,X+4.7,1.1); seg(X,1.1,X,4.4); label(X+2.35,.5,t,b=True,s=13)
fn(lambda x:4.2-.14*(x-.5)**2,.5,5.1,"acc",w=6); fn(lambda x:4.2-.14*(x-.5)**2,.5,5.1,"c4",w=2)
for c,V in (("acc",(1,2,1.5,3,2.4,2.8,1.8,2.2)),("c2",(1,1.2,2.4,2,3.2,3.4,2.9,3.5)),("c5",(1,1.6,.9,1.4,1.1,2,1.3,1.5)),("c3",(1,1.4,2,2.6,1.8,1.6,2.5,1.9))): curve([(6.8+.64*i,.95+v*.85) for i,v in enumerate(V)],c,2.5)
```

### Too simple, or too complex

Leaving out something important gives wrong results. Including everything makes the model slow and hard to understand. The question to ask is whether a detail would change the answer to *your* question.

!!! trap "A simulation isn't an experiment"
    It shows what would happen *if the assumptions are true*. It can't discover a cause that nobody put into it.
---quiz
Q: Which is the best reason to use a simulation to train airline pilots?
* Simulations are always more accurate than real flights
*= Rare emergencies can be practiced safely and repeated
* Pilots don't need to fly real aircraft afterward
* Simulators have no assumptions
E: Safety, cost, and repetition are the advantages. The simulator still simplifies reality.
Q: A model of a school cafeteria line assumes that every student takes exactly 20 seconds. Real lines are longer than the model predicts. What is the best next step?
* Conclude that the real line is wrong
* Run the same model more times
*= Change the model to let serving times vary, and compare again
* Remove students from the model
E: When predictions don't match real data, improve the assumptions. Running a deterministic model again gives the same result.
Q: Which detail is least important in a simulation of how long shoppers wait to pay?
* The number of open registers
* How often shoppers arrive
* How long each payment takes
*= The brands of the items bought
E: Leaving out details that don't affect the question is good abstraction.
Q: A simulation with random arrivals gives an average wait of 4 minutes on one run and 9 on the next. What should the user do?
* Report the first result
* Report the lower result
*= Run it many times and report the typical wait and how much it varies
* Conclude that the program has a bug
E: Variation is expected in a stochastic model.
Q: Which conclusion about a climate simulation is most reasonable?
* Its predictions are certain because a computer made them
* It is useless because it leaves out some details
*= Its predictions are more trustworthy if it also reproduces past climate correctly
* It proves that its assumptions are true
E: Checking against known data is how you build confidence in a model.
