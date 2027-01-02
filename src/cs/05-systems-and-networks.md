=== hardware-and-operating-systems | Hardware, the processor, and operating systems
tests: 5652:V
sum: The processor repeats one simple cycle billions of times a second, and the operating system decides whose turn it is.

| Part | Job |
|---|---|
| CPU | runs instructions. The **ALU** does arithmetic and logic, and the **control unit** directs traffic |
| Registers | a few tiny, extremely fast stores inside the CPU |
| Cache | small fast memory for recently used data |
| RAM | the programs and data in use now. **Volatile**: lost when the power is off |
| Storage (SSD, hard drive) | keeps files without power. Much slower than RAM |
| ROM | permanent start-up instructions |

Going down from registers to storage, each level is slower, cheaper, and larger.

```fig Close to the processor is fast and tiny. Far away is slow and roomy.
view(0,10,0,5)
for i,(t,c) in enumerate((("Registers","c2"),("Cache","c4"),("RAM","c5"),("SSD or hard drive","acc"))):
    y=3.75-1.2*i; 
    w1=1.05+.75*i; w2=1.05+.75*(i+.85); solid([(5-w1,y+1.05),(5+w1,y+1.05),(5+w2,y),(5-w2,y)],c); label(5,y+.5,t,c="on4" if c=="c4" else "on",b=True)
arrow(1,.5,1,4.5,"c2",3); label(1.2,4.3,"faster",c="c2",b=True,a="start")
arrow(9,4.5,9,.5,"acc",3); label(8.8,4.3,"larger",c="acc",b=True,a="end")
```

Think of a cook. The registers are their hands, the cache is the counter, RAM is the fridge, and storage is the supermarket. They work only with what is in their hands. Things used often stay on the counter. A trip to the supermarket takes so long that you do it as seldom as possible and bring back a lot at once.

Why not make all memory as fast as the cache? Fast memory costs far more for each byte and takes more room on the chip. A little fast memory works almost as well, because programs tend to use the same few things again and again.

### Fetch, decode, execute

1. **Fetch** the next instruction from memory. The **program counter** holds its address.
2. **Decode** it: what operation, on what data?
3. **Execute** it, and store any result.

Then the counter moves on and it starts again. Programs and data share the same memory, which is the **von Neumann** design. More cores let several instruction streams run at once, but only if the task can be split.

```fig Three steps, billions of times a second
view(0,12,0,4.8,500)
K=((6,3.9,"1 Fetch","get the next instruction","acc"),(9.3,1.2,"2 Decode","work out what it asks","c2"),(2.7,1.2,"3 Execute","do it, store the result","c5"))
for x,y,t,u,c in K: rect(x-2.1,y-.6,4.2,1.3,c,solid=False); label(x,y+.3,t,c,b=True,s=16); label(x,y-.2,u,s=13)
curve([(8.2,3.7),(9.3,3.1),(9.5,2.05)],"ink",3,head=True); arrow(7.1,1.2,4.9,1.2,"ink",3); curve([(2.5,2.05),(2.7,3.1),(3.8,3.7)],"ink",3,head=True); label(6,2.3,"counter moves on",b=True,s=13)
```

!!! ex "One instruction, step by step"
    The instruction at address 100 says, "Add the number at address 200 to register A."

    1. **Fetch:** the program counter says 100, so the CPU reads that address. The counter moves on to 101.
    2. **Decode:** the control unit sees that it's an addition, and that one number is at 200.
    3. **Execute:** the number is read, the ALU adds it, and the result goes into register A.

    A jump, such as the end of a loop, works by putting a different address into the program counter.

The CPU can't tell an instruction from data by looking, because both are just bits in memory. It treats whatever the program counter points to as an instruction.

### What slows a computer down

If you have too many programs open, RAM fills up and the system uses storage as **virtual memory**. That is far slower, so more RAM helps. A faster CPU wouldn't.

```fig When RAM is full, programs spill onto the much slower drive
view(0,12,0,4.4,500)
rect(.5,1,5.2,2.5,"acc",solid=False); label(3.1,3.9,"RAM (fast)","acc",b=True,s=15); rect(7.2,1,4.3,2.5,"muted",solid=False); label(9.35,3.9,"storage (slow)",b=True,s=15)
for k,(t,c) in enumerate((("browser","acc"),("game","c2"),("music","c5"),("video","c3"))): x,y=.7+2.5*(k%2),2.3-1.15*(k//2); rect(x,y,2.3,1,c); label(x+1.15,y+.5,t,"on",b=True)
rect(7.5,2.3,2.3,1,"bad"); label(8.65,2.8,"editor","on",b=True); curve([(5.9,2.6),(6.5,3),(7.3,2.8)],"bad",3,head=True); label(9.35,1.6,"virtual memory","bad",b=True); label(6,.4,"more RAM fixes this, and a faster CPU doesn't",b=True)
```

!!! ex "What should you upgrade?"
    | Symptom | Likely limit |
    |---|---|
    | slow only when many programs are open | RAM |
    | slow to start up and to open large files | storage (a hard drive in place of an SSD) |
    | slow on long calculations, with nothing else open | CPU |
    | web pages are slow, and everything else is fine | network |
    | "Cannot save: disk full" | storage space |

    Replacing a part that isn't the limit changes nothing. Find what the computer is *waiting for*.

### The operating system

It sits between programs and hardware, and:

- shares CPU time among programs (**multitasking**)
- gives each program its own memory
- manages files and folders
- talks to devices through **drivers**
- handles users, passwords, and permissions
- provides the interface, either graphical (**GUI**) or typed commands (**CLI**)

How can one core run ten programs at once? It doesn't, really. The operating system gives each one a few thousandths of a second and then moves to the next. It switches so quickly that they all seem to run together.

Why keep each program in its own memory? So that a mistake in your game can't overwrite your essay, and so that a harmful program can't simply read your passwords. Drivers solve a different problem: programs say "print this page", and the driver turns that into what your particular printer understands.

### Types of computing systems

- **Embedded system:** a computer inside another product with one job, such as a microwave or anti-lock brakes. Small, cheap, and reliable.
- **Internet of Things (IoT):** everyday objects with sensors and a network connection. Convenient, but often poorly protected and rarely updated.
- **Supercomputer:** huge parallel calculations, such as weather.
- **Server:** provides services to other computers.
- **Distributed system:** many computers working together on one task.

!!! trap "Memory and storage"
    In these questions "memory" usually means RAM. Buying a larger drive gives you room for more files, not for more open programs.

An easy test is to ask what happens when the power goes off. What was in memory is gone, and what was in storage is still there. That's why you lose unsaved work in a power cut: it was only in RAM. Saving copies it to storage.

---quiz
Q: What is the correct order of the steps a CPU repeats?
* Decode, fetch, execute
*= Fetch, decode, execute
* Execute, fetch, decode
* Fetch, execute, decode
E: It must get the instruction before working out what it means, and it must know what it means before doing it.
Q: A laptop becomes very slow when many programs are open, and its drive is constantly busy. What would help most?
* A larger hard drive
* A better monitor
*= More RAM
* A faster internet connection
E: The system is swapping between RAM and storage. More RAM keeps the programs in fast memory.
Q: Which is an embedded system?
* A desktop computer in an office
* A web server
*= The controller inside a washing machine
* A tablet
E: It is a computer dedicated to one task inside a larger product.
Q: Which are jobs of the operating system?
*= Deciding which program uses the CPU next
*= Controlling which users can open a file
* Checking the spelling in a document
* Designing web pages
E: The last two are done by application software.
Q: Which lists memory from fastest to slowest?
*= Registers, cache, RAM, SSD
* RAM, cache, registers, SSD
* Cache, registers, SSD, RAM
* SSD, RAM, cache, registers
E: The closer to the CPU, the faster and smaller.
Q: What does a device driver do?
* Supplies electricity to a device
*= Lets the operating system communicate with a particular piece of hardware
* Stores files when the power is off
* Protects a computer from viruses
E: Each device has its own commands. The driver translates between them and the operating system.

=== networks | Networks and how they're connected
tests: 5652:V
sum: A network moves data in small packets. How well it works depends on bandwidth, delay, and the weakest link.

| Type | Covers |
|---|---|
| PAN | a few meters, such as Bluetooth headphones |
| LAN | one building or campus |
| WAN | a wide area. The internet is the largest |

### Devices

- **Network card (NIC):** connects a computer to a network. It has a **MAC address** set by the manufacturer.
- **Switch:** connects devices *inside* a network and sends data only to the right one.
- **Router:** connects *different* networks and chooses where each packet goes next.
- **Access point:** connects wireless devices to the wired network.
- **Modem:** connects a home to the internet provider's line.

!!! ex "Follow a message across the building and out"
    Your laptop prints to a printer in the same office. The laptop talks to the **access point** over Wi-Fi, which passes it to the **switch**, which sends it to the printer. It never leaves the building, so no router had to choose a route.

    Now you open a website. The same first steps, but the switch passes it to the **router**, which sends it out through the **modem** to the provider. From there, other routers pass it on.

There are two addresses because there are two jobs. A **MAC address** identifies the *device*, like a person's name. An **IP address** says *where* it is on the network, like a street address. When you take your laptop to a café, the MAC address stays the same, and the IP address changes.

### Wired or wireless

| | Wired | Wireless |
|---|---|---|
| Speed and reliability | higher and steadier | drops with distance, walls, and interference |
| Security | needs physical access | anyone in range can try |
| Flexibility | fixed | move freely, easy to add devices |

**Fiber** uses light: very fast over long distances. **Bluetooth** is short range and low power. **NFC** works within a few centimeters, for tap-to-pay. **Cellular** covers wide areas.

To choose, ask what moves and what must not fail. A desktop computer that never moves and carries large files should have a cable. Phones and tablets need wireless. Many buildings use both: cables between the floors, and Wi-Fi in the rooms.

Wireless signals also share the air. If thirty people in a room are on one access point, they take turns. A switch gives each cable its own path.

### Performance

- **Bandwidth:** the most data that can be sent per second, like the width of a pipe.
- **Latency:** the delay before data arrives. A video call needs low latency. A big download needs bandwidth.
- **Packet loss** and **congestion:** too much traffic, so packets are dropped and sent again.

A satellite link can have high bandwidth and still feel bad in a video call because of the long trip up and back.

```fig A wide pipe carries more at once. A short pipe delivers sooner.
view(0,12,0,4.8,500)
rect(.5,2.9,11,1.5,"acc",solid=False); [disc(.9+.75*i+(.3 if j%2 else 0),3.15+.33*j,.11,"acc") for i in range(14) for j in range(4)]; label(6,2.5,"satellite: high bandwidth, long trip","acc",b=True)
rect(.5,1.1,4,.55,"c2",solid=False); [disc(.9+.75*i,1.37,.11,"c2") for i in range(5)]; label(4.8,1.37,"short cable: less at once, quick to arrive","c2",a="start",b=True,s=13); label(6,.4,"download: want wide. video call: want short.",b=True)
```

!!! ex "Bandwidth or latency?"
    Picture a truck full of hard drives crossing the country. It carries a huge amount, so its *bandwidth* is enormous. But the first byte arrives after three days, so its *latency* is terrible.

    - **Online game:** each message is tiny, but it has to arrive at once. Latency matters.
    - **Downloading a film:** nobody minds a half-second delay at the start. Bandwidth matters.
    - **Streaming a film:** it can store some ahead, so bandwidth matters most.
    - **Video call:** both, but a delay hurts more, because people start talking over each other.

### Layout

In a **star**, every device connects to a central switch. If one cable fails, only that device is lost, but if the switch fails, everything stops. In a **mesh**, there are many paths between devices. If one breaks, data goes another way. That is **redundancy**, and it's why the internet keeps working when parts of it fail.

```fig In a star, losing the center stops everyone. In a mesh, data finds another way around.
view(0,10,0,5.2)
label(2.3,.2,"Star",b=True,s=15); label(7.7,.2,"Mesh",b=True,s=15)
p=[(2.3+1.8*cos(radians(90+60*i)),2.8+1.8*sin(radians(90+60*i))) for i in range(6)]
for a in p: seg(2.3,2.8,*a,"muted",w=2.5)
for a in p: disc(*a,.32,"acc")
rect(1.65,2.4,1.3,.8,"c2"); label(2.3,2.8,"switch",c="on",b=True,s=13)
m=[(7.7+1.8*cos(radians(90+72*i)),2.7+1.8*sin(radians(90+72*i))) for i in range(5)]
for i in range(5):
    for j in range(i): seg(*m[i],*m[j],"c2" if (i,j)==(1,0) else "c5" if (i,j) in ((4,0),(4,1)) else "muted",d=(i,j)==(1,0),w=4 if (i,j) in ((4,0),(4,1)) else 2)
for a in m: disc(*a,.32,"acc")
label(6.55,4.25,"✗",c="c2",b=True,s=20)
```

Why don't we use a full mesh everywhere? Count the cables. Joining every pair of 5 devices takes $\frac{5\cdot4}{2}=10$ cables, and for 50 devices it takes $\frac{50\cdot49}{2}=1225$. A star needs only one for each device. So small networks are usually stars, and the internet is a *partial* mesh, with several paths between important points.

**Client–server:** clients ask a central server, which is easier to manage and secure, but one failure affects everyone. **Peer-to-peer:** devices share directly with one another. No central cost, but harder to control.

```fig The switch connects devices inside one network. The router connects that network to others.
view(0,12,0,4.8,500)
rect(.2,.3,6.7,4.3,"acc",solid=False,rx=12); label(3.5,4.2,"home network","acc",b=True); screen(.6,2.6,1.3,1,"acc"); screen(.6,.8,1.3,1,"acc"); rect(2.3,.9,.6,1,"acc",solid=False)
chip(4.1,2.4,"switch","c5",14); chip(6.6,2.4,"router","c2",14); cloud(10.3,2.4,3,1.7,"muted","internet")
seg(2,3.1,3.45,2.6,"ink"); seg(2,1.5,3.4,2.2,"ink") ; seg(4.8,2.4,5.9,2.4,"ink"); seg(7.3,2.4,8.8,2.4,"ink"); curve([(3,1.9),(3.5,1.9),(4.1,2.1)],"ink",2)
```

!!! trap "Switch or router"
    Inside one network: switch. Between networks: router. A home "router" box is usually a router, switch, access point, and sometimes modem in one.
---quiz
Q: Which device chooses the path for data traveling from a school's network to the internet?
* Switch
*= Router
* Network card
* Access point
E: Routers connect different networks. The switch handles traffic inside the school.
Q: A gamer has a very fast download speed, but the game responds late to every command. What is the likely problem?
* Low bandwidth
*= High latency
* Not enough storage
* A slow monitor
E: Games send little data but need it quickly. Bandwidth and delay are different things.
Q: In a star network, one computer's cable is cut. What happens?
* The whole network stops
*= Only that computer loses its connection
* Every computer slows to half speed
* The other computers must be restarted
E: Each device has its own link to the center. The central switch is the single point of failure.
Q: What makes the internet able to keep working when some connections fail?
* Every message goes through one central computer
* All data travels by satellite
*= There are many paths, and routers can send packets another way
* Each computer stores a copy of the whole internet
E: This is redundancy. Fault tolerance comes from not depending on any one path.
Q: Which is the best choice for a tap-to-pay card reader?
* Wi-Fi
* Fiber
*= NFC
* Satellite
E: A range of a few centimeters is a safety feature, since you must hold the card or phone right next to the reader.

=== protocols-and-the-web | Internet protocols and the Web
tests: 5652:V
sum: Protocols are agreed rules, stacked in layers, that let any two devices exchange data even if their makers never met.

The **internet** is the network of networks. The **World Wide Web** is one service that runs on it: pages linked together and viewed with a browser. Email and video calls use the internet but aren't the Web.

### Layers

| Layer | Job | Protocols |
|---|---|---|
| Application | what the program needs | HTTP, HTTPS, DNS, SMTP, FTP |
| Transport | delivery between programs | TCP, UDP |
| Internet | addresses and routing | IP |
| Link | moving bits across one connection | Ethernet, Wi-Fi |

Each layer uses only the one below. You can change from Wi-Fi to a cable and your browser doesn't notice.

What is a protocol? It's an agreement about how to talk. When you phone someone, you say hello, take turns, and say goodbye. If one of you didn't know the rules, it would fail. Computers from different makers can communicate because they follow the same published rules.

The layers work like sending a letter. You write it (application). You ask for a receipt (transport). The post office works out the route (internet). A truck drives one stretch of road (link). You don't need to know about the trucks, and the driver doesn't read your letter.

### Packets

A message is cut into **packets**. Each has a source address, a destination address, and a sequence number. Packets may take different routes and arrive out of order.

```fig Packets can take different roads and arrive out of order. TCP puts them back in order.
view(0,10,0,4.8)
box(0,1.6,1.7,1.6,"Sender","acc",s=13); box(8.3,1.6,1.7,1.6,"Receiver","acc",s=13)
R=dict(a=(3.5,4),b=(5,2.4),c=(3.5,.8),d=(6.6,4),e=(6.6,.8))
for s in (((1.7,2.7),R["a"],"c2"),(R["a"],R["d"],"c2"),(R["d"],(8.3,2.8),"c2"),((1.7,2.4),R["b"],"c3"),(R["b"],(8.3,2.4),"c3"),((1.7,2.1),R["c"],"c5"),(R["c"],R["e"],"c5"),(R["e"],(8.3,2),"c5"),(R["a"],R["b"],"grid"),(R["c"],R["b"],"grid"),(R["b"],R["d"],"grid"),(R["b"],R["e"],"grid")): seg(*s[0],*s[1],s[2],w=3)
for v in R.values(): disc(*v,.24,"ink")
for x,y,t,c in ((5.05,4,"1","c2"),(3.6,2.4,"2","c3"),(5.05,.8,"3","c5")): rect(x-.3,y-.3,.6,.6,c,line="bg"); label(x,y,t,c="on",b=True,s=15)
label(5,4.6,"routers pass each packet along",c="muted",s=13)
```

Why cut messages up? There are three reasons. If one packet is damaged, you send only that one again and not the whole film. If a line breaks halfway, the remaining packets can go another way. And many people can share the same line, with their packets mixed together, so one large download doesn't block everybody else.

- **IP** gets each packet to the right address, but doesn't promise that it arrives.
- **TCP** numbers the packets, asks again for missing ones, and puts them in order. Reliable. Used for web pages, email, and files.
- **UDP** just sends. Faster, with no guarantee. Used for live video and games, where a late packet is useless anyway.

**IPv4** addresses have 32 bits (about 4.3 billion), which has run short. **IPv6** has 128.

!!! ex "TCP or UDP?"
    Ask: *would a late piece still be useful?*

    - **A bank statement:** every digit matters, and a short wait is fine. TCP.
    - **A live voice call:** if a syllable arrives two seconds late, it's too late to play it. Better to skip it. UDP.
    - **An email:** a missing line would be a serious problem. TCP.

    TCP isn't "better". Its checking costs time, and it pays for itself only when nothing may be missing.

### Loading a page

1. You type `www.example.org`.
2. **DNS** looks up the name and returns an IP address. It works like a phone book.
3. The browser opens a TCP connection, and for HTTPS sets up encryption.
4. It sends an HTTP request: `GET /index.html`.
5. The server replies with the page and a status code. 200 means OK, 404 means not found, and 500 means that the server had an error.
6. The browser reads the HTML, requests the images and other files, and draws the page.

```fig First ask DNS where the site is, then ask the site for the page
view(0,12,0,5.8,500)
for x,t,c in ((1.7,"browser","acc"),(6,"DNS","c3"),(10.3,"web server","c2")): chip(x,5.3,t,c,14,2.5); seg(x,4.9,x,.2,"muted",True,1.5)
for y,a,b,t,c in ((4.2,1.7,6,"where is example.org?","acc"),(3.4,6,1.7,"203.0.113.10","c3"),(2.5,1.7,10.3,"GET /index.html","acc"),(1.6,10.3,1.7,"200 OK, here is the HTML","c2"),(.7,1.7,10.3,"images and styles, please","acc")): arrow(a+(.1 if b>a else -.1),y,b-(.1 if b>a else -.1),y,c,2.5); label((a+b)/2 if abs(a-b)<5 else 3.9,y+.3,t,b=True,s=13)
```

This list also helps you find what's broken:

| What you see | Which step failed |
|---|---|
| "Server not found", but typing the IP address works | step 2, DNS |
| a warning about the certificate | step 3, encryption |
| 404 | step 5: the server answered, but has no such page |
| 500 | step 5: the server's own program failed |
| the text appears without pictures | step 6, the other files |

A 404 is good news in one way. DNS, the connection, and the server all work. Only the path is wrong.

### Parts of the Web

- **URL:** `https://www.example.org/news/today.html` is the protocol, the domain, and the path.
- **HTML:** the content and structure.
- **CSS:** the appearance.
- **JavaScript:** behavior in the browser.
- **Server-side** code and a database: accounts, orders, search.

!!! ex "Whose job is it?"
    - A heading is now blue: **CSS**.
    - A new paragraph was added: **HTML**.
    - A menu opens when you tap it: **JavaScript**.
    - The site remembers last week's order: **server** and database.

    Keeping these apart is useful. You can change the whole look of 500 pages by editing one CSS file.

Open standards, set by groups such as the W3C and IETF, are what let anybody build a browser or a site.

!!! trap "HTTPS means private, not honest"
    The padlock shows that the connection is encrypted and that you reached the domain in the address bar. A scammer can have a padlock on a look-alike domain.

```fig Read the domain just before the first single slash. That's who you are really talking to.
view(0,12,0,4.2,500)
x=.2
for t,w,c,u in (("https://",1.9,"c5","protocol"),("www.example.org",3.8,"acc","domain"),("/news/today.html",3.9,"c2","path")): rect(x,2.8,w,.85,c,solid=False,rx=0); label(x+w/2,3.22,t,b=True,s=16); label(x+w/2,2.4,u,c,b=True); x+=w+.05
rect(.2,.9,1.9,.85,"c5",solid=False,rx=0); label(1.15,1.32,"https://",b=True,s=16); rect(2.15,.9,6.3,.85,"bad",solid=False,rx=0); label(5.3,1.32,"example.org.login-help.net",b=True,s=16); label(8.7,1.32,"a look-alike","bad",a="start",b=True); label(5.3,.45,"the real domain here is login-help.net","bad",b=True,s=13)
```
---quiz
Q: What does DNS do?
* Encrypts web pages
*= Finds the IP address for a domain name
* Puts packets back in order
* Blocks harmful websites
E: People use names and routers use numbers. DNS connects the two.
Q: Which protocol is the better choice for a live video call, and why?
* TCP, because every packet must arrive
*= UDP, because it's better to skip a lost packet than to wait for it
* DNS, because calls need an address
* FTP, because video files are large
E: Resending a lost moment of sound would only delay the rest.
Q: Packets of a file arrive in the order 3, 1, 2. What happens?
* The file is damaged and must be sent again
* The packets are joined in the order they arrived
*= TCP uses the sequence numbers to put them in order
* IP refuses the packets
E: Different routes make this normal.
Q: Which is responsible for a web page's fonts and colors?
* HTML
*= CSS
* HTTP
* DNS
E: HTML holds the content and structure, and CSS describes how it looks.
Q: Which statement is correct?
* The internet and the Web are the same thing
* The Web is the hardware that the internet runs on
*= The Web is a service that uses the internet
* Email is part of the Web's HTML
E: The internet is the network. The Web, email, and streaming are services on it.
Q: Why are network protocols organized in layers?
* So that data is encrypted several times
*= So that one layer can be changed without changing the others
* So that only one company can make network devices
* So that packets always take the same route
E: It's another case of abstraction. Each layer depends only on what the one below provides.

=== cybersecurity | Security threats and defenses
tests: 5652:V
sum: Security protects five things, and people are attacked more often than the mathematics.

### The five pillars

| Pillar | Question it answers | Broken when |
|---|---|---|
| **Confidentiality** | Can only the right people see it? | records are leaked |
| **Integrity** | Is it unchanged? | a grade is altered |
| **Availability** | Can people use it when they need it? | a site is knocked offline |
| **Authentication** | Are you who you say you are? | someone uses a stolen password |
| **Non-repudiation** | Can the sender deny having sent it? | there's no signature or log |

ETS names this list, so expect to match a situation to a pillar.

```fig Take away any pillar and the roof comes down
view(0,10,0,5.4,540)
solid([(0,3.9),(5,5.3),(10,3.9)],"acc"); label(5,4.35,"Security",c="on",b=True,s=18); rect(0,3.5,10,.3,"acc",rx=0); rect(0,.1,10,.3,"ink",rx=0)
for i,(t,a,b) in enumerate((("Confidentiality","Who can","see it?"),("Integrity","Is it","unchanged?"),("Availability","Is it there","when needed?"),("Authentication","Is it","really you?"),("Non-repudiation","Can you","deny it?"))): x=.08+2*i; rect(x,.4,1.84,3.1,("c5","c2","c3","c5","c2")[i],False,0); label(x+.92,2.9,t,b=True,s=12); lines(x+.92,1.7,[a,b],s=13)
```

!!! ex "Match the event to the pillar"
    - A nurse sees the records of a patient they don't treat: **confidentiality**.
    - A virus changes numbers in a spreadsheet: **integrity**.
    - The registration site crashes on the first day: **availability**.
    - Someone signs in with your stolen password: **authentication**.
    - A customer claims that they never placed an order, and there's no record: **non-repudiation**.

    One event can hit more than one. Ransomware blocks your files (availability) and may also copy them (confidentiality). Choose the pillar that the question's *main* detail points to.

### Threats

- **Phishing:** a fake message that tricks you into giving information or clicking. **Social engineering** is the general name for attacks that work on people.
- **Virus:** attaches to a file and spreads when it is opened. **Worm:** spreads by itself through a network. **Trojan:** pretends to be something useful.
- **Ransomware:** encrypts your files and demands payment. **Spyware** and **keyloggers** watch what you do.
- **DDoS:** many computers (often a **botnet** of infected ones) flood a server until it can't answer.
- **Man in the middle:** someone secretly between you and the site, for example on open Wi-Fi.
- **SQL injection:** typing database commands into a form. Prevented by checking and safely handling input.
- **Brute force:** trying every password.

```fig A botnet: thousands of infected computers ask at once, and the real visitor can't get through
view(0,12,0,5,500)
for k in range(5): screen(.5,.3+.95*k,.95,.75,"bad"); arrow(1.7,.7+.95*k,7.4,1.9+.35*k,"bad",1.8)
rect(7.7,1.1,2,3,"muted",solid=False); [(seg(7.9,1.6+.6*i,9.5,1.6+.6*i,"muted"),disc(9.3,1.35+.6*i,.07,"bad")) for i in range(5)]; label(8.7,.6,"server",b=True); person(11.2,1.7,1.6,"acc"); arrow(10.9,2.6,10.1,2.6,"acc",2.5); no(10.05,3.3); label(11.2,1.2,"visitor","acc",b=True)
```

Why does phishing work so well? It attacks the person, who can be rushed or frightened, and not the lock. The message says that your account will be closed *today*, so you act before you think. Signs to look for: pressure to hurry, a request for a password or a code, a sender's address that is slightly wrong, and a link whose real address doesn't match its text. The safe habit is never to use the link. Type the site's address yourself.

!!! ex "Virus, worm, or Trojan?"
    Ask how it gets around. *Someone opened an infected document*: a virus, which needs a person to run it. *Every computer in the office got it overnight, and nobody clicked anything*: a worm. *A free game also stole passwords*: a Trojan, which was invited in because it looked useful.

### Defenses

| Digital | Physical |
|---|---|
| encryption | locks and key cards |
| firewall: controls what traffic may pass | cameras and guards |
| updates, which close known holes | cables that hold down laptops |
| antivirus software | shredding documents |
| least privilege: only the access you need | screens that can't be read from the side |
| backups, including one kept offline | |

No single defense is enough, so good security has layers. If a phishing email gets past the filter, a careful person may notice it. If they don't, a second factor stops the thief. If that fails too, least privilege limits what the stolen account can reach, and a backup puts back what was damaged.

Why update quickly? An update that closes a hole also tells every attacker where the hole was. Computers that haven't been updated become easy targets.

**Multi-factor authentication** combines different *kinds* of proof: something you **know** (password), something you **have** (phone), or something you **are** (fingerprint). A password plus a security question is two of the same kind.

Long passwords beat complicated ones. Going from 8 to 12 lowercase letters multiplies the possibilities by $26^4$, which is about 457,000.

```fig Two factors means two different kinds. A password and a security question are both things you know.
view(0,12,0,4.4,500)
for X,t,u,c in ((2,"know","password, PIN","acc"),(6,"have","phone, key card","c2"),(10,"are","fingerprint, face","c5")): rect(X-1.7,1.2,3.4,2.9,c,solid=False); label(X,.75,"something you "+t,c,b=True); label(X,.3,u,"muted",s=13)
rect(.7,2.3,2.6,.8,"bg",line="acc"); label(2,2.62,"••••••",b=True,s=20); rect(5.4,1.6,1.2,2.1,"c2",rx=6); rect(5.55,1.95,.9,1.4,"bg",rx=1); label(6,2.65,"492","ink",b=True,s=13)
for r in (.3,.6,.9): ell(10,2.5,r*.75,r*1.05,"c5",-40,220,w=3)
seg(10,2.1,10,2.6,"c5",w=3)
```

Here is the arithmetic. With 26 letters, 8 characters give $26^8$, about 209 billion, possibilities. Add digits and uppercase, and 8 characters give $62^8$, about 218 trillion. But 12 *lowercase* letters give $26^{12}$, about 95 thousand trillion, which is over 400 times more. Length wins because every extra character multiplies the total. Several random words in a row are both long and easy to remember.

Two things undo all of this: using the same password on many sites, since one leak opens them all, and choosing a common phrase, since attackers try those first.

**Backups** are the best answer to ransomware, because you can restore without paying. They have to be separate, or they get encrypted too.

!!! trap "Security and convenience pull apart"
    Forcing a new password every week leads people to write them down. A good answer usually balances protection against how people really behave.

Security that gets in people's way creates its own holes. Lock a door that staff need fifty times a day, and somebody will prop it open. So ask of each measure, "What will people do to get around this?" One long password with a second factor is usually safer than a complicated one that changes every month.

---quiz
Q: A hospital's system is flooded with fake traffic, and doctors can't open patient records. Which pillar is affected?
* Confidentiality
* Integrity
*= Availability
* Non-repudiation
E: Nothing was read or changed, but the people who need the records can't reach them.
Q: Which combination is true multi-factor authentication?
* A password and a PIN
* A password and the name of your first pet
*= A password and a code sent to your phone
* A fingerprint and a face scan
E: The factors must be different kinds. A phone is something you have. The first two pairs are both things you know, and the last are both things you are.
Q: An employee gets an urgent email "from the director" asking for gift card numbers. What kind of attack is it?
* Brute force
* SQL injection
*= Phishing, a kind of social engineering
* Denial of service
E: It uses authority and urgency to make a person act without checking.
Q: What is the best protection against losing files to ransomware?
* A longer password
* Paying quickly
*= Regular backups stored separately from the main system
* Encrypting the files yourself
E: You can restore clean copies. Files that you encrypted can still be encrypted again by the attacker.
Q: How does a worm differ from a virus?
* A worm is harmless
*= A worm spreads through a network by itself, without a person opening a file
* A worm affects only phones
* A worm must be installed by the owner
E: A virus needs a host file and usually someone to run it.
Q: A student changes a grade in the school's database without permission. Which pillar is broken?
* Availability
*= Integrity
* Confidentiality
* Authentication
E: The data was altered. Viewing it without permission would break confidentiality.

=== cloud-and-local | Cloud, network, or local computing
tests: 5652:V
sum: The cloud rents you someone else's computers. You gain flexibility and give up some control.

| | Local | Local network server | Cloud |
|---|---|---|---|
| Works offline | yes | inside the building | no |
| Starting cost | the device | servers and staff | low, then a monthly fee |
| Growing | buy more | buy more | add capacity in minutes |
| Who maintains it | you | your IT staff | the provider |
| Who controls the data | you | your organization | shared with the provider |
| Working together | hard | good on site | good from anywhere |

!!! ex "Which one fits?"
    - *A clinic in an area with an unreliable connection needs patient records all day.* Local or a network server: work can't stop when the connection does.
    - *A new company doesn't know whether it will have 100 users or 100,000.* Cloud: start small, and add more as needed.
    - *Students in five towns write a report together.* Cloud: everyone sees the same copy.
    - *A film editor works with enormous files.* Local: sending them back and forth would take hours.

    Underline the detail that rules something out. Here it's *unreliable*, *doesn't know*, *five towns*, and *enormous*.

### Kinds of cloud service

- **Software (SaaS):** use a finished app in a browser, such as Google Docs.
- **Platform (PaaS):** run your own code without managing servers.
- **Infrastructure (IaaS):** rent virtual machines and storage.

```fig The further right you go, the more the provider looks after
view(0,11,0,5,480)
for i,(t,n) in enumerate((("Local",0),("IaaS",2),("PaaS",3),("SaaS",4))):
    for j,l in enumerate(("Hardware","Network","System","App")): prov=j<n; rect(.1+2.25*i,.9+.82*j,2.05,.74,"acc" if prov else "c4",rx=4); label(1.125+2.25*i,1.27+.82*j,l,c="on" if prov else "on4",b=True,s=13)
    label(1.125+2.25*i,4.6,t,b=True,s=15)
rect(.4,.15,.4,.4,"c4"); label(.95,.35,"you manage it",a="start",s=13); rect(4.4,.15,.4,.4,"acc"); label(4.95,.35,"the provider manages it",a="start",s=13)
lines(10.05,2.6,["Your","passwords","and sharing","settings are","always yours"],"muted",s=12)
```

Think of ways to have pizza. **Infrastructure** is renting a kitchen: you bring the ingredients and cook. **Platform** is a kitchen with the dough ready: you add your toppings. **Software** is having it delivered. The more the provider does, the less work you have and the less you can change.

!!! ex "Sort them"
    A school uses web email: SaaS. A student uploads Python code to a service that runs it: PaaS. A company rents 20 virtual machines and installs its own operating system: IaaS.

**Scalability** is the main reason that companies use the cloud. A ticket site can add servers for one hour and then let them go. If they owned the machines, most would sit idle.

```fig Own enough for the busiest hour and most of it sits idle. The cloud follows the demand.
view(0,12,0,4.6,500)
D=(1,1.1,.9,1.2,1,3.6,1.1,1,.9,1.1)
for X,own,t in ((.4,1,"own the machines"),(6.5,0,"rent from the cloud")):
    if own: rect(X,.9,5,3.6,"muted",solid=False,rx=0)
    for i,v in enumerate(D): rect(X+.5*i+.04,.9,.42,v,"c2" if i==5 else "acc",rx=1)
    seg(X,.9,X+5,.9); label(X+2.5,.4,t,b=True,s=15)
label(1.6,3.4,"idle","muted",b=True,s=16); label(4.5,3.4,"idle","muted",b=True,s=16); label(8.9,3.9,"tickets on sale","c2",a="end",b=True,s=13)
```

### Risks

You need a connection. The provider can raise prices, change terms, or have an outage. Moving away can be hard (**vendor lock-in**). Laws may limit where personal data can be stored. The provider protects its data centers, but **you** are responsible for strong passwords and correct sharing settings. Many "cloud leaks" are folders that the owner accidentally made public.

Cost needs care too. Renting is cheaper when your needs go up and down, or when you're just starting. If you need the same amount all day, every day, for years, owning can cost less, in the same way that renting a car every day for five years costs more than buying one.

### Edge computing

Some work must happen near the device. A self-driving car can't wait for a distant server before braking. **Edge** processing cuts latency and the amount of data sent, and the cloud is used later for storage and analysis.

### Parallel and distributed computing

Splitting a job among processors makes it faster, but only the part that can be split. If a task takes 100 seconds, of which 20 must be done in order, then even with unlimited processors it can't go below 20 seconds. **Speedup** is the sequential time divided by the parallel time: from 100 seconds to 25 is a speedup of 4.

```fig The 20 seconds that must happen in order never shrink, however many processors you add
view(0,12,0,4.8,500)
for k,(t,p,n) in enumerate((("1 processor",80,100),("4 processors",20,40),("16 processors",5,25),("no limit",0,20))): y=3.9-1.1*k; label(3,y+.35,t,a="end",b=True); rect(3.3,y,1.5,.7,"c2",rx=0); rect(4.8,y,p*.075,.7,"acc",rx=0); label(4.95+p*.075,y+.35,f"{n} s",a="start",b=True,s=15)
```

!!! ex "How much can more processors help?"
    A job takes 100 seconds. 20 seconds must be done in order, and 80 can be split.

    | Processors | Time | Speedup |
    |---|---|---|
    | 1 | $20+80=100$ | 1 |
    | 2 | $20+40=60$ | 1.67 |
    | 4 | $20+20=40$ | 2.5 |
    | 8 | $20+10=30$ | 3.33 |
    | very many | close to 20 | close to 5 |

    Doubling from 4 to 8 processors saved only 10 seconds. Nine people can't make one cake bake nine times faster: the oven time can't be split.

**Parallel** usually means several processors in one computer. **Distributed** means several computers connected by a network, so the time for sending messages counts as well.

!!! trap "The cloud isn't automatically a backup"
    Syncing copies your *deletions* too. A backup keeps earlier versions that you can go back to.

Ask what would happen if you deleted a file by mistake on Monday and noticed on Friday. With syncing alone, every device has faithfully deleted it. With a real backup, you can open last Sunday's copy.

---quiz
Q: A small business expects 50 times its usual website traffic for one weekend. Why is the cloud a good choice?
* It works without the internet
*= It can add computing power for the weekend and then reduce it
* It gives the business full control of the hardware
* It is always free
E: This is scalability. Buying servers for one weekend would be wasteful.
Q: Which task most needs to be processed on the device and not in the cloud?
* Backing up photos overnight
* Yearly sales analysis
*= Automatic emergency braking in a car
* Sending a newsletter
E: The delay and the chance of losing the connection make the cloud unsafe for split-second decisions.
Q: A job takes 60 minutes on one processor. 12 minutes of it can't be split up. What is the shortest possible time, in minutes, with as many processors as you like?
N: 12
E: The part that can be split approaches 0, but the other 12 minutes always remain.
Q: A teacher keeps files only in a synced cloud folder and accidentally deletes one. What is the likely result?
* The copy on every other device is safe
*= The deletion is copied to every synced device
* The provider refuses to delete it
* The file becomes public
E: Sync mirrors changes, including mistakes. Many services keep deleted files for a limited time, but a real backup is separate.
Q: Google Docs, used in a browser, is an example of which service?
*= Software as a service
* Platform as a service
* Infrastructure as a service
* A local application
E: You use the finished program, and the provider handles everything beneath it.
