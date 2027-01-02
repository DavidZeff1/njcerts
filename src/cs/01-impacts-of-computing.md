=== access-and-innovation | How computing changes life, and who gets left out
tests: 5652:I
sum: Most innovations help some people and harm others, and unequal access decides who is on which side.

Questions in this area describe a situation and ask for a likely benefit, harm, or barrier. The right answer is usually specific and balanced. Answers with "always", "never", or "eliminates" are usually wrong.

### The same technology does both

| Innovation | Helps | Harms |
|---|---|---|
| Social media | keeping in touch, organizing, finding an audience | misinformation, harassment, attention-seeking design |
| Automation and AI | fewer errors, less dangerous work, new kinds of jobs | some jobs disappear, and mistakes spread at scale |
| Telemedicine | reaches rural and housebound patients | shuts out people without broadband |
| Navigation apps | faster trips, quicker emergency response | location tracking, heavy traffic on quiet streets |
| E-commerce | choice, low prices, small sellers reach the world | local shops close, more packaging waste |

An effect nobody planned is an **unintended consequence**. It can be good: GPS was built for the military. It can be bad: "recommended for you" feeds can push people toward more extreme content.

Why does one technology do both? A computer makes an action *cheaper and faster* without judging whether the action is good. Sending a message to a million people costs about the same whether it is a flood warning or a rumor. So when a question asks for an effect, ask two things: what has become easier, and who will use that?

!!! ex "Finding an unintended consequence"
    A city adds an app for reporting potholes. Repairs speed up, as planned. But most reports come from neighborhoods where people have newer phones and more free time, so those streets get fixed first. Nobody intended that. It came from *who was able to take part*. A fix is to add reports from phone calls and from city trucks that drive every street.

### The digital divide

This is the gap between people who have useful access to computing and people who don't. It isn't only about owning a device.

```fig Owning a device clears only one hurdle
view(0,12,0,4.4,480)
rect(0,0,12,.9,"soft",rx=0); seg(0,.9,12,.9,"ink")
disc(.6,2.3,.28,"acc"); seg(.6,2,.6,1.5,"acc",w=5); seg(.6,1.5,.3,.95,"acc",w=4); seg(.6,1.5,.95,1,"acc",w=4)
for i,t in enumerate(("Infrastructure","Cost","Skills","Design","Representation")):
    x=1.9+1.75*i; seg(x-.45,.9,x-.45,2.1,"c2",w=3); seg(x+.45,.9,x+.45,2.1,"c2",w=3); rect(x-.6,1.7,1.2,.4,"c2",rx=2); label(x,2.6 if i%2==0 else .42,t,b=True,s=13)
curve([(.75,2.75),(3.4,3.85),(8,3.9),(10.9,2.65)],"acc",2.5,True,True); rect(10.35,.9,1.5,1.6,"c5"); lines(11.1,1.7,["Useful","access"],"on",b=True,s=13)
```

- **Infrastructure:** no broadband in the area
- **Cost:** a data plan or device is too expensive
- **Skills:** nobody has shown you how
- **Design:** the site doesn't work with a screen reader, or is in only one language
- **Representation:** few people like you in the field, so your needs are missed

Having access on paper isn't the same as being able to use it. A student with a phone and a small data plan can read a page, but try writing a five-page essay that way. So ask what the person needs to *do*, and then check each hurdle in turn: is there a connection, can they afford it, do they know how, and does the design work for them?

!!! ex "What solves which barrier?"
    A school moves homework online. Some students have only a phone, and others have no internet at home. Lending laptops helps the first group but not the second. Letting work be downloaded at school and done offline helps both. Read what the barrier is before you choose the fix.

### Accessibility

**Assistive technology** includes screen readers, captions, switch controls, and voice input. Good design supports it: text descriptions for images, captions on video, enough contrast, full keyboard control, and never using color alone to carry meaning. Accessible design often helps everyone, like captions in a noisy room. That idea is called **universal design**.

```fig Color alone fails some readers. Labels and symbols work for everyone.
view(0,12,0,5,500)
for X,ok in ((.4,0),(6.4,1)):
    rect(X,1,5.2,3.6,"muted",solid=False)
    for k,(t,c) in enumerate((("Maria","c5"),("Devon","bad"),("Priya","c5"))):
        y=3.95-1.05*k; label(X+.4,y,t,a="start",b=True,s=15)
        if ok: (yes if c=="c5" else no)(X+2.6,y); label(X+3.1,y,"paid" if c=="c5" else "overdue",c,a="start",b=True,s=15)
        else: disc(X+4.3,y,.25,"muted" if k!=1 else "muted")
label(3,.5,"seen without color: who paid?","bad",b=True); label(9,.5,"clear without color","c5",b=True)
```

Why does universal design help people it wasn't planned for? A disability and a *situation* can create the same need. Someone who can't hear and someone on a noisy train both need captions. Someone with one arm and a parent holding a baby both need one-handed controls. Building the option in from the start also costs far less than adding it later.

### Bias in computing

A program that learns from past data repeats the patterns in that data. If a company mostly hired men, a model trained on its hiring records may score women lower, even when "gender" is removed, because other details stand in for it. The best remedies are to use data that represents everyone, test the results for each group, and keep people responsible for the decision.

```fig Yesterday's pattern becomes tomorrow's data, unless someone breaks the circle
view(0,12,0,5.4,500)
box(4.3,4,3.4,1.1,"past hiring data","acc",sub="mostly men"); box(8.3,2.1,3.3,1.1,"trained model","c3",sub="learns the pattern"); box(4.3,.3,3.4,1.1,"who gets hired","c2",sub="mostly men again"); box(.4,2.1,3.3,1.1,"new records","acc",sub="added to the data")
curve([(7.8,4.5),(9.3,4.2),(9.9,3.3)],"ink",2.5,head=True); curve([(9.9,2),(9.3,1),(7.8,.8)],"ink",2.5,head=True); curve([(4.2,.8),(2.7,1),(2.1,2)],"ink",2.5,head=True); curve([(2.1,3.3),(2.7,4.2),(4.2,4.5)],"ink",2.5,head=True); lines(6,2.65,["test each group,","keep people in charge"],"c5",b=True,s=14)
```

Here is how the details "stand in" for something you removed. Suppose the records don't list gender but do list a women's soccer team. A model that finds that past hires seldom played for one will lower that applicant's score. It has no idea what gender is. It has only found a pattern that matches past decisions. A detail like this is called a **proxy**.

That's why "the computer decided, so it's fair" is a weak argument. People chose the data, the goal, and what counts as success. The math in between can be perfect and still carry their choices forward.

### Computing as a creative and collaborative tool

Digital art, music software, 3D printing, crowdsourcing (many people each doing a little, as with Wikipedia), and **citizen science** (volunteers classifying galaxies or counting birds) are all examples ETS lists or implies. **Crowdfunding** is raising money the same way.

!!! trap "Benefit to whom?"
    An option may be a true benefit, but to the company and not to the users the question asks about. Reread who the question names.
---quiz
Q: A city replaces its paper bus schedule with a phone app. Which group is most likely to be harmed by the change?
* Commuters who travel at the same time each day
*= Older residents who don't own smartphones
* Tourists who use maps on their phones
* Bus drivers
E: The change removes the only version they could use. This is an access barrier, so keeping printed copies would address it.
Q: A company trains a program to screen job applicants using ten years of its own hiring decisions. What is the main concern?
* The program will be slower than a person
* The program can't store ten years of data
*= The program may repeat any bias in the past decisions
* The program will always choose the most qualified person
E: A model learns whatever pattern is in its data, including unfair ones.
Q: Which change best improves a website for people who use screen readers?
* Using larger images
* Adding background music
*= Adding text descriptions to images
* Using red text for required fields
E: A screen reader reads text aloud, so it needs a text version of each image. Red text carries meaning by color alone, which creates a new barrier.
Q: Thousands of volunteers go online to label animals in photos from wildlife cameras, and scientists use the labels. What is this an example of?
*= Crowdsourcing
* Cloud computing
* Phishing
* Machine learning
E: Many people each contribute a small amount of work. The labels might later be used to train a model, but the labeling itself is crowdsourcing.
Q: Which are examples of the digital divide?
*= A rural area has no broadband service
*= A government form is available only online, and some residents don't know how to use a computer
* A user forgets a password
* Two apps can't open each other's files
E: Both leave a group of people without useful access. A forgotten password is an individual problem, and the last is a compatibility issue.
Q: Which is the best example of an unintended negative consequence of a computing innovation?
* A video platform charges a monthly fee
*= A fitness app's public activity map reveals the location of a military base
* A virus is written to steal bank details
* A spreadsheet speeds up a company's accounting
E: The map was meant to show popular running routes. The virus is harmful, but on purpose. The spreadsheet's effect is intended and positive.

=== intellectual-property | Copyright, licenses, and open source
tests: 5652:I
sum: If you didn't make it, you need permission. A license is that permission given in advance, with conditions.

**Copyright** is automatic. The moment you write code, take a photo, or record a song, it's protected, with no © symbol or registration needed. Being able to download something doesn't mean that you may reuse it.

| Protection | Covers | Example |
|---|---|---|
| Copyright | the *expression*: code, text, images, music | the source code of an app |
| Patent | an *invention* or process, after an application | a new compression method |
| Trademark | names and logos that identify a brand | an app's name and icon |
| Trade secret | valuable information kept private | a search ranking formula |

Copyright protects the way you wrote it, not the idea. Anyone can write their own to-do app.

```fig Same idea, two separately written apps. Copyright covers the writing, so both are legal.
view(0,12,0,4.8,500)
cloud(6,4,4.4,1.3,"c4","idea: a to-do app"); arrow(4.6,3.3,3.2,2.75,"ink"); arrow(7.4,3.3,8.8,2.75,"ink"); page(1.9,.7,1.9,2,"acc",5); page(8.2,.7,1.9,2,"c2",5); label(2.85,.3,"Ana's code ©","acc",b=True); label(9.15,.3,"Ben's code ©","c2",b=True); lines(6,1.75,["copying Ana's code","is not allowed"],"bad",b=True,s=13); arrow(4,1.1,8,1.1,"muted"); no(6,1.1)
```

Why protect the expression and not the idea? If one person could own "an app that lists tasks", nobody else could ever improve on it. If nobody could protect their own code, there would be less reason to spend a year writing it. The law draws the line between them: take the idea freely, but do your own writing.

!!! ex "Which protection?"
    - A rival copies 300 lines of your source code. **Copyright**: it's your expression.
    - A rival sells an app with a name and icon that look like yours. **Trademark**: customers could be misled about who made it.
    - A rival builds the same feature with entirely new code. Usually **nothing** stops this, unless you hold a patent on the method.
    - An employee gives your private formula to another company. **Trade secret**.

### Creative Commons

These licenses let creators share while keeping some control. Learn the four parts and combine them:

- **BY:** credit the creator
- **SA** (ShareAlike): share your version under the same license
- **NC** (NonCommercial): no making money from it
- **ND** (NoDerivatives): don't change it

```fig The more parts a license has, the less others may do. The taller the bar, the more freedom you have.
view(0,12,0,5,480)
for i,(t,n,c) in enumerate((("All rights\nreserved","ask first","c2"),("BY-NC-ND","share as is","c2"),("BY-NC","change, not sell","c4"),("BY-SA","same license","c4"),("BY","just credit","c5"),("CC0","anything","c5"))):
    h=.5+.55*i; rect(.1+2*i,1.3,1.8,h,c,rx=3); lines(1+2*i,.8,t.split("\n"),b=True,s=12); lines(1+2*i,1.3+h+(.45 if " " in n and len(n)>12 else .3),n.split(", ") if ", " in n else [n],"muted",s=12)
```

So **CC BY-NC** means that you may use it and change it, with credit, but not commercially. **CC0** gives up all rights, which puts the work as close to the **public domain** as possible.

!!! ex "Reading a license"
    A photo is marked **CC BY-SA**. May you crop it and use it on a poster that you sell?

    1. Is changing allowed? There's no ND, so yes.
    2. Is selling allowed? There's no NC, so yes.
    3. What must you do? Credit the photographer (BY), and release your poster under the same license (SA).

    Read a license as a list of *conditions*. If a letter pair is missing, that restriction isn't there.

SA and ND never appear together. SA tells you how to share your changed version, and ND says there can't be one.

### Software licenses

| Type | May you see and change the code? | Cost |
|---|---|---|
| Proprietary | no | usually paid |
| Freeware | no | free |
| Shareware | no | free to try |
| Open source, permissive (MIT, BSD, Apache) | yes, and you may use it in a closed product | free |
| Open source, copyleft (GPL) | yes, but if you distribute your version it must also be open | free |

"Free" has two meanings here. Freeware costs nothing but you can't see inside. Open source is about freedom to read, change, and share.

```fig Two separate questions: does it cost money, and can you see inside?
view(0,12,0,5.6,500)
for c,t in enumerate(("code is hidden","code is open")):
    label(4.5+4.8*c,5.2,t,b=True,s=15)
    for r,u in enumerate(("costs money","costs nothing")):
        X,Y=2.3+4.8*c,2.8-2.3*r; rect(X,Y,4.4,2,"c5" if c else "muted",solid=False); lines(X+2.9,Y+1,(("Proprietary",),("Paid support for","open source")) [c] if r==0 else (("Freeware","Shareware (trial)"),("MIT, BSD","GPL"))[c],b=True,s=13)
        if c: page(X+.3,Y+.45,.8,1.1,"c5",4)
        else: rect(X+.35,Y+.45,.8,.7,"ink"); arc(X+.75,Y+1.15,.25,0,180,"ink",3.5)
for r,u in enumerate(("costs money","costs nothing")): lines(1.1,3.8-2.3*r,u.split(),b=True,s=14)
```

Why would anyone choose copyleft? The author worries that a company will take the free code, improve it, and lock the improvements away. Copyleft says that you may build on this only if others may build on yours. A permissive license makes the opposite choice: use it anywhere, even in a closed product, so that as many people as possible will adopt it.

### Fair use

In the US, limited use without permission can be allowed for purposes such as teaching, criticism, news, and parody. Courts weigh four things: the purpose, the kind of work, how much you used, and the effect on its market. "It's for school" helps but doesn't settle it. Copying a whole textbook for a class isn't fair use.

**DRM** (digital rights management) is technology that limits copying, such as an e-book that opens on only one account.

!!! ex "Weighing the four factors"
    A teacher shows a two-minute clip from a film to discuss camera angles. Purpose: teaching, and it comments on the clip. Amount: small. Effect on the market: nobody skips buying the film because of two minutes. This looks like fair use.

    A teacher posts the whole film on a public site for the class. The purpose is still teaching, but the amount is everything, and it replaces buying or renting. This doesn't. The purpose was the same both times, which shows why one factor can't decide the answer.

!!! trap "Credit isn't permission"
    Naming the artist avoids **plagiarism**, but it doesn't give you the right to use a copyrighted work. They're separate problems. You can plagiarize something in the public domain, and you can infringe copyright while giving full credit.
---quiz
Q: A student wants to use a photo licensed CC BY-NC-ND in a slideshow for class. Which action breaks the license?
* Showing the photo with the photographer's name
* Posting the slideshow on a free class website, with credit
*= Cropping the photo and adding text over it
* Linking to the original photo
E: ND means no changed versions. Credit is given and the use isn't commercial, so the others are fine.
Q: A company wants to include open-source code in a product it will sell without releasing its own source code. Which license fits best?
*= MIT
* GPL
* CC BY-NC
* CC BY-SA
E: MIT is permissive. GPL would require the distributed product's code to be open. NC forbids commercial use.
Q: When does copyright protection begin for a program you write?
* When you register it
* When you add a © notice
* When you publish it
*= When you create it in a fixed form, such as saving the file
E: Protection is automatic. Registration helps if you ever need to sue, but it isn't required for protection.
Q: Which statement about freeware is true?
* Its source code is always available
*= It costs nothing to use, but its creator keeps the rights
* It is in the public domain
* It stops working after a trial period
E: Free of charge isn't the same as open. The trial version describes shareware.
Q: A student copies two paragraphs from a public domain book into an essay without mentioning the source. What is the problem?
* Copyright infringement
*= Plagiarism
* A patent violation
* There is no problem
E: Nobody owns the copyright, so it isn't infringement. But presenting someone else's words as your own is still plagiarism.
Q: Which would be protected by a patent and not by copyright?
* The text of a user manual
* The sound effects in a game
*= A new method for reducing battery use in a processor
* The name of an app
E: A patent covers inventions and processes. The name would be a trademark, and the first two are copyright.

=== privacy-and-ethics | Privacy, data collection, and ethics
tests: 5652:I
sum: Services collect more than you type in. Small, harmless-looking pieces can be combined to identify you.

### What is collected

You **give** some data on purpose: your name, posts, and photos. Much more is collected as you go: location, pages visited, how long you paused, your device, and your contacts. Data about data is **metadata**. A photo's metadata can hold the time and GPS position even if the picture shows only a wall.

```fig Three unrelated sites carry the same ad company's cookie, so it sees all three visits
view(0,12,0,5.2,500)
for k,(t,c) in enumerate((("shoe store","acc"),("news","c5"),("health advice","c3"))):
    X=.5+4*k; rect(X,2.9,3,2,"muted",solid=False); rect(X,4.5,3,.4,c,rx=3); label(X+1.5,3.85,t,b=True); chip(X+1.5,3.25,"ad","c4",12); arrow(X+1.5,2.8,6+(k-1)*.9,1.55,"c2",2.5)
box(3.2,.4,5.6,1.1,"one advertiser's profile of you","c2",sub="shoes + news + health worries")
```

- **Cookies** are small files a site stores in your browser. First-party cookies keep you signed in or remember a cart. Third-party cookies let an advertiser follow you across different sites.
- **Digital footprint:** everything about you online. The active part is what you post, and the passive part is what's recorded.
- **Aggregation:** combining sources. A birth date, a zip code, and a gender are enough to identify a large share of people, even with no name.
- **PII** (personally identifiable information): anything that can identify you, such as a Social Security number, an address, or fingerprints.

```fig Three harmless facts can point to one person
view(0,10,0,5.6,440)
circ(3.9,3.5,1.75,"acc",True); circ(6.1,3.5,1.75,"c2",True); circ(5,1.9,1.75,"c3",True)
label(3.12,4.1,"birth date",b=True); label(6.95,4.1,"zip code",b=True); label(5,.75,"gender",b=True)
disc(5,2.9,.5,"ink"); label(5,2.9,"you",c="bg",b=True,s=15)
```

```fig The picture shows a wall. The file says where and when.
view(0,12,0,4.6,500)
rect(.5,.6,4.6,3.5,"muted",solid=False,rx=2)
for r in range(6):
    for k in range(5):
        x=.7+.9*k-(.45 if r%2 else 0); w=.84; a=max(.7,x); b=min(4.9,x+w)
        if b-a>.1: rect(a,.8+.52*r,b-a,.46,"c2",rx=1)
label(2.8,.25,"what you see",b=True); arrow(5.4,2.4,6.3,2.4,"ink",3)
for k,(a,b) in enumerate((("Taken","May 4, 7:52 am"),("Place","40.22° N, 74.76° W"),("Device","Ana's phone"))): y=3.7-.95*k; rect(6.6,y-.38,5,.76,"acc",solid=False); label(6.8,y,a,"muted",a="start",s=13); label(11.4,y,b,a="end",b=True,s=13)
label(9.1,.25,"metadata inside the file",b=True)
```

Why does combining matter so much? Each fact cuts down the crowd. Millions of people share your birth year. Far fewer also share your zip code. Add your exact birth date and gender, and often only one person is left. So "we removed the names" doesn't make data anonymous. Ask whether what remains could be matched against another list.

!!! ex "Active or passive?"
    - You post a photo of your lunch. **Active**: you chose to.
    - The photo file records where you took it. **Passive**: it was added for you.
    - A shop's website notes that you looked at the same shoes four times. **Passive**.

    Passive data is easy to forget because nothing on the screen tells you it was recorded.

### Why companies collect it, and the trade

A map app that knows your location gives you traffic warnings. The same history shows where you live, worship, and see a doctor. Privacy questions usually ask you to weigh the benefit against the risk, not to say that collection is always wrong.

!!! ex "Giving a balanced answer"
    A school wants ID cards that log when students enter each room. *Benefit:* in an emergency, staff know where everyone is. *Risk:* the log also shows who visits the counselor, and a leak would expose every student's routine. *A middle path:* record only entry to the building, delete logs after a week, and limit who can see them.

    Good answers often look like the last part. They keep most of the benefit and collect less.

### Local or cloud storage

| | Local (your device) | Cloud (someone else's servers) |
|---|---|---|
| Access | only from that device, works offline | anywhere with internet |
| Loss | gone if the device breaks and there's no backup | the provider keeps copies |
| Control | you decide who sees it | you trust the provider's rules and security |
| Target | attacker needs your device | a breach can expose millions at once |

Choose by asking what you're afraid of. If the worst case is losing the files, the cloud's extra copies help. If the worst case is a stranger reading them, keeping them off the internet helps. Many people need both, and use a local copy along with an encrypted one in the cloud.

### Good and bad practice

- **Ethical:** collect only what you need, ask for clear consent, say what it's for, protect it, and report vulnerabilities to the owner first (**responsible disclosure**).
- **Unethical:** using someone's account without permission even if the password was easy, selling data without telling people, hiding known flaws, and writing fake reviews.

Laws US teachers should recognize: **COPPA** (data from children under 13 needs a parent's consent), **FERPA** (student education records), **HIPAA** (health records), and the **CFAA** (unauthorized access to computers). In the EU, **GDPR** gives people rights over their data.

Why report a flaw to the owner first? If you publish it straight away, criminals can use it before there is a fix. If you say nothing, the flaw stays open and someone worse may find it. Telling the owner and allowing a reasonable time protects users both ways.

And why is a weak password no excuse? An unlocked door doesn't make a house public. What matters is *permission*, not how hard it was to get in.

!!! trap "Legal, ethical, and possible are different"
    Something can be legal but unethical (burying data-sharing terms on page 40), or possible but illegal (reading a neighbor's unsecured Wi-Fi traffic). Check which word the question uses.
---quiz
Q: A user posts a photo of a new bicycle and gives no location. A stranger works out the user's home address from the image file. What made this possible?
* The image's resolution
*= Location metadata stored in the file
* A third-party cookie
* The file's compression
E: Phones often save GPS coordinates in the image file. Many platforms remove them, but not all do.
Q: A free flashlight app asks for access to contacts and location. What is the best reason to refuse?
* The app will drain the battery
* Free apps are illegal
*= It asks for data it doesn't need for its purpose
* The app's code is not open source
E: Collecting more than the purpose requires is a warning sign, and the data is probably what pays for the app.
Q: Which are advantages of cloud storage over storing files only on a laptop?
*= Files can be reached from another device
*= Files survive if the laptop is lost
* Files are available without an internet connection
* The provider can never read or lose the files
E: The last two are the usual misunderstandings. Local files work offline, and the cloud requires trust in the provider.
Q: A student finds a flaw that lets anyone view other students' grades. What is the most ethical first step?
* Post the flaw on social media so that people know
* Use it to check only their own grade
*= Report it privately to the school
* Ignore it, since the school is responsible
E: Private reporting lets the owner repair it before others abuse it. Posting it publicly exposes everyone's records.
Q: An "anonymous" medical data set has names removed but keeps birth date, zip code, and gender. Why is it still a privacy risk?
* The file is too large to protect
*= Those details can be matched with other data to identify people
* Birth dates are protected by copyright
* It isn't a risk, because the names were removed
E: This is re-identification through aggregation. Few people share the same three values.
Q: What does a third-party cookie allow?
* A site to run programs on your computer
* A site to read any file on your computer
*= A company to recognize the same browser on many different sites
* A site to see your password on other sites
E: Cookies are stored text, not programs. The same advertiser's cookie can be read on every page that carries its ads.
