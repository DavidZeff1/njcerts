=== lines-angles-polygons | Lines, angles, and polygons
tests: 5165:III, 5164:IV, 5733:III
sum: Parallel lines copy angles, and every polygon can be cut into triangles.

When a line crosses two **parallel** lines, only two sizes of angle appear, and the two sizes add to 180°.

```fig Every angle marked a is equal, every angle marked b is equal, and a + b = 180°
view(0,10,0,6,400)
seg(.5,1.6,9.5,1.6); seg(.5,4.4,9.5,4.4); seg(2.6,.2,7.4,5.8,"acc")
for x,y in ((3.8,1.6),(6.2,4.4)):
    label(x+.85,y+.4,"a",c="acc",b=True); label(x-.85,y-.4,"a",c="acc",b=True); label(x-.35,y+.45,"b",c="c2",b=True); label(x+.35,y-.45,"b",c="c2",b=True)
```

- **Corresponding** angles are in the same position at each crossing. Equal.
- **Alternate interior** angles are between the lines on opposite sides. Equal.
- **Same-side interior** angles are between the lines on the same side. They add to 180°.
- **Vertical** angles are opposite each other at any crossing. Always equal, parallel or not.

```fig Name the pair by where the two angles sit
view(0,10,0,7.6)
th=61.7
for X,Y,t,u,L in ((0,4,"Corresponding","same corner: equal",((0,0,th,"acc"),(1,0,th,"acc"))),(5.2,4,"Alternate interior","inside, opposite sides: equal",((0,0,th,"c3"),(1,180,180+th,"c3"))),(0,0,"Same-side interior","inside, same side: 180° in all",((0,0,th,"acc"),(1,180+th,360,"c2"))),(5.2,0,"Vertical","across the crossing: equal",((0,0,th,"c5"),(0,180,180+th,"c5")))):
    seg(X+.3,Y+1.1,X+4.5,Y+1.1); seg(X+.3,Y+2.4,X+4.5,Y+2.4); seg(X+1.7,Y+.55,X+2.99,Y+2.95,"ink")
    for k,a,b,c in L: wedge(X+1.996+.7*k,Y+1.1+1.3*k,.52,a,b,c,tint=False)
    label(X+2.4,Y+3.3,t,b=True,s=15); label(X+2.4,Y+.2,u,"muted",s=13)
```

The converses are also true: if corresponding angles are equal, the lines must be parallel. That's how you *prove* lines are parallel.

### Angle sums

A triangle's angles add to 180°. Draw a line through the top vertex parallel to the base, and alternate interior angles bring all three angles together on a straight line.

```fig Slide the two bottom corners up to the top, and the three angles make a straight line
view(0,10,0,5)
A,B,C=(1,.6),(9,.6),(3.8,4); seg(.3,4,9.7,4,"muted",True); poly([A,B,C],"ink",False)
ang(A,B,C,.95,"acc","a",.6); ang(B,A,C,1.15,"c2","b",.65); ang(C,A,B,.9,"c5","c",.6)
ang(C,(.3,4),A,.95,"acc","a",.6); ang(C,(9.7,4),B,1.15,"c2","b",.65); par((.3,4),(9.7,4),1,at=.85); par(A,B,1); label(5,4.6,"a + b + c = 180°",b=True,s=16)
```

An $n$-sided polygon splits into $n-2$ triangles from one vertex, so its interior angles add to

$$(n-2)\cdot180^\circ$$

```fig One corner, as many triangles as it can reach: always two fewer than the number of sides
view(0,12,0,5,500)
for i,n in enumerate((4,5,6)):
    R=reg(2+4*i,3.1,1.65,n,45 if n==4 else 90)
    for k in range(1,n-1): poly([R[0],R[k],R[k+1]],("acc","c2","c5","c3")[k-1])
    disc(*R[0],.13,"ink"); lines(2+4*i,.55,[f"{n} sides, {n-2} triangles",f"{n-2} × 180° = {(n-2)*180}°"],b=True,s=14)
```

The **exterior** angles, one at each corner, always add to **360°**, because walking once around the shape turns you through one full circle. For a regular polygon that is the quick route: each exterior angle is $\frac{360}{n}$, and the interior angle is 180° minus that.

!!! ex "How many sides?"
    A regular polygon has interior angles of 156°. The exterior angle is 24°, and $360\div24=15$ sides.

### Tessellation

Shapes tile the plane when the angles meeting at each point add to 360°. Regular hexagons work ($3\times120$), and regular pentagons don't, because 108 doesn't divide 360.

```fig Hexagons fill the full turn. Three pentagons leave a gap too thin for a fourth.
view(0,10,0,5.6)
def grow(x,y,d,n,s):
    L=[(x,y)]
    for i in range(n-1): L.append((L[-1][0]+s*cos(radians(d+360*i/n)),L[-1][1]+s*sin(radians(d+360*i/n))))
    return L
for k in range(3): poly(grow(2.5,3.1,-30+120*k,6,1.15),("acc","c2","c5")[k]); m=radians(30+120*k); label(2.5+.7*cos(m),3.1+.7*sin(m),"120°",b=True,s=13)
for k in range(3): poly(grow(7.5,2.9,108+108*k,5,1.3),("acc","c2","c5")[k]); m=radians(162+108*k); label(7.5+.75*cos(m),2.9+.75*sin(m),"108°",b=True,s=13)
wedge(7.5,2.9,1.25,72,108,"bad",tint=False); label(7.5,4.55,"36° gap",c="bad",b=True); label(2.5,.3,"3 × 120° = 360°",b=True,s=15); label(7.5,.3,"3 × 108° = 324°",b=True,s=15)
```

!!! trap "Not drawn to scale"
    Use only what is stated or marked. Two lines that look parallel may not be.
---quiz
Q: Each interior angle of a regular polygon is $150^\circ$. How many sides does it have?
N: 12
E: The exterior angle is 30°, and $360\div30=12$.
V: 360/(180-150)==12
Q: Two parallel lines are cut by a transversal. Same-side interior angles measure $(3x+10)^\circ$ and $(2x+20)^\circ$. What is $x$?
N: 30
E: They add to 180: $5x+30=180$, so $x=30$. Setting them equal gives $x=10$, which would be right for alternate interior angles.
V: 3*30+10+2*30+20==180
Q: What is the sum of the interior angles of a heptagon (7 sides), in degrees?
N: 900
E: $(7-2)\cdot180=900$.
V: 5*180==900
Q: In triangle $ABC$, the exterior angle at $C$ is $115^\circ$ and angle $A$ is $48^\circ$. What is angle $B$, in degrees?
N: 67
E: An exterior angle equals the sum of the two far interior angles, so $B=115-48=67$.
V: 180-48-(180-115)==67
Q: Which single regular polygon can't tile the plane by itself?
* Equilateral triangle
* Square
*= Regular octagon
* Regular hexagon
E: An octagon's interior angle is 135°, which doesn't divide 360 evenly. Octagons need squares to fill the gaps.
Q: A student claims that the exterior angles of a polygon add up to more when there are more sides. Which demonstration best corrects this?
* Adding the interior angles of several polygons
*= Walking around the outside of several polygons and noting the total turn each time
* Measuring one exterior angle of a regular hexagon
* Showing the formula $(n-2)180$
E: The total turn is one full circle for every polygon. The formula in the last option is for interior angles, which do grow with $n$.

=== triangles | Triangles and the Pythagorean theorem
tests: 5165:III, 5164:IV, 5733:III
sum: Sides and angles limit each other, and in a right triangle the squares on the two legs equal the square on the longest side.

**Triangle inequality:** any two sides must add to *more* than the third. With sides 5 and 9, the third side must be between 4 and 14. If they add to exactly the third side, the triangle flattens into a line.

**Order:** the largest angle is opposite the longest side. In an isosceles triangle, equal sides face equal angles.

```fig Each side is the color of the angle it faces. Longest faces largest, shortest faces smallest.
view(-.6,9,-.9,4.5)
A,B,C=(0,0),(8.4,0),(2.5,3.6)
ang(C,A,B,.75,"c2"); ang(A,B,C,.9,"acc"); ang(B,A,C,1.4,"c5"); seg(*A,*B,"c2",w=5); seg(*B,*C,"acc",w=5); seg(*A,*C,"c5",w=5)
label(4.2,-.45,"longest",c="c2",b=True); label(6.1,2.2,"middle",c="acc",b=True,a="start"); label(.9,2.1,"shortest",c="c5",b=True,a="end"); label(2.5,4.05,"largest angle",c="c2",b=True)
```

### Pythagorean theorem

$a^2+b^2=c^2$, where $c$ is the hypotenuse, opposite the right angle. One proof fits in a picture. Put four copies of the triangle in a square of side $a+b$ and the empty middle is a square of side $c$.

```fig (a + b)² = 4(½ab) + c², which simplifies to a² + b² = c²
view(-.7,7.4,-.6,7.4,300)
for t in ([(0,0),(3,0),(0,4)],[(3,0),(7,0),(7,3)],[(7,3),(7,7),(4,7)],[(4,7),(0,7),(0,4)]): poly(t,"c2")
poly([(3,0),(7,3),(4,7),(0,4)],"acc"); label(3.5,3.5,"c²",b=True,s=18); label(1.5,-.35,"a"); label(5,-.35,"b"); label(-.35,2,"b"); label(-.35,5.5,"a")
```

It works both ways. If $a^2+b^2=c^2$, there's a right angle. If $a^2+b^2>c^2$ the triangle is acute, and if it is less, obtuse.

```fig Compare the squares of the two short sides with the square of the longest
view(0,12,0,4.6,500)
for X,a,b,c,t,u,k in ((.3,4,5,6,"Acute","16 + 25 > 36","c5"),(4.4,3,4,5,"Right","9 + 16 = 25","acc"),(8.2,3,4,6,"Obtuse","9 + 16 < 36","c2")):
    z=.56; x=(c*c+a*a-b*b)/(2*c); y=sqrt(a*a-x*x); A,B,C=(X,1.5),(X+c*z,1.5),(X+x*z,1.5+y*z)
    poly([A,B,C],k); label(X+c*z/2,1.2,c,b=True); label(X+x*z/2-.22,1.5+y*z/2+.15,a,b=True); label((B[0]+C[0])/2+.22,(B[1]+C[1])/2+.15,b,b=True)
    if k=="acc": sq(C,A,B)
    else: ang(C,A,B,.38,k)
    label(X+c*z/2,.7,t,c=k,b=True,s=15); label(X+c*z/2,.25,u,s=14)
```

Triples worth knowing: 3-4-5, 5-12-13, 8-15-17, 7-24-25, and their multiples.

### Two special right triangles

```fig Cut a square along its diagonal, or an equilateral triangle down the middle
view(0,10,-.1,5)
A,B,C,D=(.5,.8),(3.8,.8),(3.8,4.1),(.5,4.1); poly([A,C,D],"muted",True,True); poly([A,B,C],"acc"); sq(B,A,C); wedge(*A,.75,0,45,"acc","45°",1.5); wedge(*C,.75,225,270,"acc")
label(2.15,.4,"x",b=True,s=16); label(4.05,2.4,"x",b=True,s=16); label(1.85,2.8,"x√2",b=True,s=16)
A,B,T,M=(5.4,.8),(9.6,.8),(7.5,.8+2.1*sqrt(3)),(7.5,.8); poly([M,B,T],"muted",True,True); poly([A,M,T],"c2"); sq(M,A,T); wedge(*A,.6,0,60,"c2","60°",1.5); wedge(*T,1.05,240,270,"c2","30°",1.3,13)
label(6.45,.4,"x",b=True,s=16); label(6,2.9,"2x",b=True,s=16); label(7.95,2,"x√3",b=True,s=16)
```

| Triangle | Sides | Where it comes from |
|---|---|---|
| 45-45-90 | $x,\ x,\ x\sqrt2$ | half of a square |
| 30-60-90 | $x,\ x\sqrt3,\ 2x$ | half of an equilateral triangle |

In a 30-60-90, $x$ is opposite the 30° angle, and the hypotenuse is twice that side.

### Special segments

| Segment | From a vertex to | They meet at |
|---|---|---|
| median | the midpoint of the opposite side | centroid, two-thirds of the way along each median |
| altitude | the opposite side at a right angle | orthocenter |
| angle bisector | the opposite side, halving the angle | incenter, the center of the inscribed circle |

```fig Four sets of lines, four centers. The same triangle each time.
view(0,10,0,8,480)
def nm(p,q): return (p[0]+q[0])/2,(p[1]+q[1])/2
def foot(p,a,b): t=((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2); return a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])
def ds(p,q): return sqrt((p[0]-q[0])**2+(p[1]-q[1])**2)
for X,Y,t,u,k in ((.3,4.9,"Medians","centroid","acc"),(5.5,4.9,"Altitudes","orthocenter","c2"),(.3,.8,"Angle bisectors","incenter","c5"),(5.5,.8,"Perpendicular bisectors","circumcenter","c3")):
    V=[(X,Y),(X+4.2,Y),(X+1.5,Y+2.8)]; poly(V,"ink",False); a,b,c=ds(V[1],V[2]),ds(V[0],V[2]),ds(V[0],V[1])
    for i in range(3):
        p,q,r=V[i],V[(i+1)%3],V[(i+2)%3]
        if k=="acc": m=nm(q,r); seg(*p,*m,k); tick(q,m,i+1); tick(m,r,i+1); O=(sum(v[0] for v in V)/3,sum(v[1] for v in V)/3)
        if k=="c2": m=foot(p,q,r); seg(*p,*m,k); sq(m,p,q,k,8)
        if k=="c5": w=ds(p,q)/(ds(p,q)+ds(p,r)); m=(q[0]+w*(r[0]-q[0]),q[1]+w*(r[1]-q[1])); seg(*p,*m,k)
    if k=="c2": A,B,C=V; x=C[0]; O=(x,Y+(x-A[0])*(B[0]-x)/2.8)
    if k=="c5": O=((a*V[0][0]+b*V[1][0]+c*V[2][0])/(a+b+c),(a*V[0][1]+b*V[1][1]+c*V[2][1])/(a+b+c)); circ(*O,O[1]-Y,k)
    if k=="c3":
        O=(X+2.1,Y+(1.5**2+2.8**2-4.2*1.5)/5.6)
        for i in range(3): m=nm(V[i],V[(i+1)%3]); seg(*m,*O,k); sq(m,O,V[i],k,8); seg(*V[i],*O,"muted",True,1.5)
    disc(*O,.14,"ink"); label(X+2.1,Y-.38,t+":",b=True,s=13); label(X+2.1,Y-.72,u,c=k,b=True,s=14)
```

Perpendicular bisectors of the sides meet at the circumcenter, which is the same distance from all three vertices. The **midsegment** joins the midpoints of two sides. It is parallel to the third side and half as long.

```fig The midsegment is parallel to the base and half as long
view(0,10,0,4.6)
A,B,C=(1,.7),(9,.7),(3.4,4.2); M,N=((A[0]+C[0])/2,2.45),((B[0]+C[0])/2,2.45); poly([A,B,C],"acc"); seg(*M,*N,"c2",w=4)
tick(A,M); tick(M,C); tick(B,N,2); tick(N,C,2); par(M,N,1,"c2",.25); par(A,B,1,at=.25); label(4.3,2.1,"5",c="c2",b=True,s=17); label(5,.3,"10",b=True,s=17)
```

!!! trap "Which side is the hypotenuse?"
    If a right triangle has sides 5 and 13, the third isn't automatically $\sqrt{25+169}$. If 13 is the hypotenuse, the third side is 12.
---quiz
Q: Two sides of a triangle are 7 and 12. Which could be the third side?
* 5
*= 6
* 19
* 20
E: It must be more than $12-7=5$ and less than $12+7=19$. The endpoints don't work.
Q: A ladder 13 feet long rests against a wall with its base 5 feet from the wall. How high does it reach, in feet?
N: 12
E: $13^2-5^2=144$, so 12 feet. The ladder is the hypotenuse.
V: sqrt(169-25)==12
Q: An equilateral triangle has sides of length 10. What is its area?
* $50$
*= $25\sqrt3$
* $50\sqrt3$
* $25$
E: The height is $5\sqrt3$ from the 30-60-90 triangle, and $\frac12\cdot10\cdot5\sqrt3=25\sqrt3$.
Q: A triangle has sides 7, 9, and 11. What kind of triangle is it?
* Right
*= Acute
* Obtuse
* It can't exist
E: $49+81=130$, which is greater than $11^2=121$, so the largest angle is less than 90°. If the sum had been less than 121, the triangle would be obtuse.
V: 49+81>121
Q: In triangle $PQR$, $M$ and $N$ are the midpoints of $PQ$ and $PR$, and $QR=18$. What is $MN$?
N: 9
E: A midsegment is half of the side it is parallel to.
Q: Which point is the same distance from all three vertices of a triangle?
* Centroid
* Incenter
*= Circumcenter
* Orthocenter
E: It is on every perpendicular bisector, and points on a perpendicular bisector are the same distance from both ends. The incenter is the same distance from the *sides*.

=== quadrilaterals | Quadrilaterals
tests: 5165:III, 5164:IV
sum: The names form a family tree. A shape has every property of the groups above it.

```fig The quadrilateral family. Each shape has every property of the shapes it hangs from.
view(0,10,0,7,480)
box(3.2,5.9,3.6,.9,"Quadrilateral","muted"); box(.2,4.1,2.6,.9,"Trapezoid","c3"); box(3.7,4.1,2.6,.9,"Parallelogram"); box(7.2,4.1,2.4,.9,"Kite","c3")
box(1.7,2.2,2.6,.9,"Rectangle"); box(5.7,2.2,2.6,.9,"Rhombus"); box(3.7,.3,2.6,.9,"Square","c2")
for a in ((4.2,5.9,1.6,5),(5,5.9,5,5),(5.8,5.9,8.3,5),(4.5,4.1,3.2,3.1),(5.5,4.1,6.9,3.1),(3.2,2.2,4.5,1.2),(6.8,2.2,5.5,1.2),(8.3,4.1,7.6,3.1)): seg(*a,"muted",w=1.5)
```

```fig Equal marks mean equal sides. Matching arrowheads mean parallel sides.
view(0,12,0,6.6,500)
G=(("Parallelogram","acc",((.3,0),(2.5,0),(3.2,1.5),(1,1.5))),("Rectangle","acc",((.4,0),(3.1,0),(3.1,1.5),(.4,1.5))),("Rhombus","c5",((1.75,-.2),(3.15,.75),(1.75,1.7),(.35,.75))),("Square","c5",((.95,0),(2.55,0),(2.55,1.6),(.95,1.6))),("Isosceles trapezoid","c3",((.2,0),(3.3,0),(2.5,1.5),(1,1.5))),("Kite","c2",((1.75,-.35),(2.75,1.05),(1.75,1.7),(.75,1.05))))
for i,(t,c,V) in enumerate(G):
    X,Y=.25+4*(i%3),4.4-3.4*(i//3); V=[(X+x,Y+y) for x,y in V]; poly(V,c); E=[(V[k],V[(k+1)%4]) for k in range(4)]; label(X+1.75,Y-.72,t,b=True)
    if i<2: tick(*E[0],at=.3); tick(*E[2],at=.7); tick(*E[1],2,at=.28); tick(*E[3],2,at=.72)
    if i in (2,3):
        for e in E: tick(*e)
    if i==0: par(V[0],V[1],1,at=.65); par(V[3],V[2],1,at=.65); par(V[1],V[2],2,at=.7); par(V[0],V[3],2,at=.7)
    if i in (1,3):
        for k in range(4): sq(V[k],V[k-1],V[(k+1)%4],n=8)
    if i==4: tick(*E[1]); tick(*E[3]); par(V[0],V[1]); par(V[3],V[2])
    if i==5: tick(*E[0],2); tick(*E[3],2); tick(*E[1]); tick(*E[2])
```

A square is a rectangle and also a rhombus. Not every rectangle is a square.

| Property | Parallelogram | Rectangle | Rhombus | Square |
|---|---|---|---|---|
| Opposite sides parallel and equal | ✓ | ✓ | ✓ | ✓ |
| Opposite angles equal | ✓ | ✓ | ✓ | ✓ |
| Diagonals bisect each other | ✓ | ✓ | ✓ | ✓ |
| Diagonals equal | | ✓ | | ✓ |
| Diagonals perpendicular | | | ✓ | ✓ |
| Diagonals bisect the angles | | | ✓ | ✓ |

```fig Read the diagonals and you can name the shape
view(0,12,0,4.3,520)
for i,(t,u,V,c) in enumerate((("Parallelogram","bisect",((.1,0),(1.9,0),(2.6,1.6),(.8,1.6)),"acc"),("Rectangle","and equal",((.1,0),(2.6,0),(2.6,1.6),(.1,1.6)),"acc"),("Rhombus","and perpendicular",((1.35,-.1),(2.6,.8),(1.35,1.7),(.1,.8)),"c5"),("Square","all three",((.45,-.1),(2.25,-.1),(2.25,1.7),(.45,1.7)),"c5"))):
    X=.15+3*i; V=[(X+x,1.9+y) for x,y in V]; poly(V,c); O=((V[0][0]+V[2][0])/2,(V[0][1]+V[2][1])/2)
    for k in range(4): seg(*V[k],*O,"c2",w=2.5); tick(V[k],O,1 if i in (1,3) or k%2==0 else 2)
    if i>1: sq(O,V[1],V[2],"ink",9)
    label(X+1.35,1.25,t,b=True); label(X+1.35,.8,u,c="c2",b=True,s=13)
```

The diagonals tell you a lot. If they bisect each other it's a parallelogram. If they are also equal it's a rectangle, and if they are also perpendicular it's a rhombus.

In an **isosceles trapezoid** the legs are equal, base angles are equal, and the diagonals are equal. A **kite** has two pairs of equal *neighboring* sides and perpendicular diagonals.

### Proving a quadrilateral is a parallelogram

Any one of these is enough: both pairs of opposite sides parallel, both pairs equal, both pairs of opposite angles equal, diagonals that bisect each other, or **one** pair of sides that is both parallel and equal.

```fig Five tests. Passing any single one proves it's a parallelogram.
view(0,12,0,5.6,500)
for i,t in enumerate(("both pairs parallel","both pairs equal","opposite angles equal","diagonals bisect","one pair parallel and equal")):
    X,Y=(.3+4*i,3.5) if i<3 else (2.3+4*(i-3),.7); V=[(X,Y),(X+2.5,Y),(X+3.2,Y+1.5),(X+.7,Y+1.5)]; poly(V,"acc"); A,B,C,D=V; label(X+1.6,Y-.38,t,b=True,s=13)
    if i==0: par(A,B,1,"c2"); par(D,C,1,"c2"); par(B,C,2,"c2"); par(A,D,2,"c2")
    if i==1: tick(A,B,1,"c2"); tick(D,C,1,"c2"); tick(B,C,2,"c2"); tick(A,D,2,"c2")
    if i==2: ang(A,B,D,.45,"c2"); ang(C,B,D,.45,"c2"); ang(B,A,C,.35,"c5"); ang(D,A,C,.35,"c5")
    if i==3: O=(X+1.6,Y+.75); [(seg(*v,*O,"c2"),tick(v,O,1+k%2,"c2")) for k,v in enumerate(V)]
    if i==4: seg(*A,*B,"c2",w=4); seg(*D,*C,"c2",w=4); par(A,B,1,at=.35); par(D,C,1,at=.35); tick(A,B,at=.65); tick(D,C,at=.65)
```

### Definitions

A good definition has exactly what is needed to pin the shape down. "A rectangle is a parallelogram with one right angle" is enough, because the other three right angles follow. "A rectangle has two long sides and two short sides" is wrong, because it leaves out squares.

!!! trap "Trapezoids"
    Some books define a trapezoid as having *exactly* one pair of parallel sides, and others say *at least* one. Under "at least one", every parallelogram is a trapezoid. If a question depends on this, it will give the definition.
---quiz
Q: The diagonals of a quadrilateral bisect each other and are perpendicular, but have different lengths. What is the most specific name?
* Kite
*= Rhombus
* Rectangle
* Square
E: Bisecting makes it a parallelogram, and perpendicular makes it a rhombus. Unequal diagonals rule out a square.
Q: Which statements are always true?
*= Every square is a rhombus
*= Every rectangle is a parallelogram
* Every rhombus is a square
* Every parallelogram is a rectangle
E: Read down the family tree. A shape belongs to every group above it, but not to the groups below.
Q: A rhombus has diagonals of length 10 and 24. What is its perimeter?
N: 52
E: The diagonals bisect at right angles, making four right triangles with legs 5 and 12. The side is 13, and $4\times13=52$.
V: 4*sqrt(25+144)==52
Q: In parallelogram $ABCD$, angle $A=(4x)^\circ$ and angle $B=(5x)^\circ$. What is angle $C$, in degrees?
N: 80
E: Neighboring angles add to 180: $9x=180$, $x=20$. $C=A=80$.
V: 4*20==80 and 9*20==180
Q: A student defines a square as "a shape with four equal sides." Which shape shows that the definition isn't sufficient?
* A rectangle that is 3 by 5
*= A rhombus with a 60° angle
* A regular pentagon
* An isosceles trapezoid
E: The counterexample must satisfy the student's definition and not be a square. The rhombus has four equal sides and no right angles.
Q: Which piece of information, by itself, proves that $ABCD$ is a parallelogram?
* $AB\parallel CD$
* $AB\parallel CD$ and $AD=BC$
*= $AB\parallel CD$ and $AB=CD$
* $AC\perp BD$
E: One pair that is both parallel and equal is enough. The second option also describes an isosceles trapezoid.

=== transformations | Transformations and symmetry
tests: 5165:III, 5164:IV
sum: Slides, flips, and turns keep size and shape. Dilations keep only shape.

```fig Slide, flip, turn, and resize. The pale flag is the start.
view(0,12,0,7,480)
F=((0,0),(.22,0),(.22,.9),(1.1,1.35),(.22,1.8),(0,1.8))
def fl(g,c,start=False): (poly if start else solid)([g(x,y) for x,y in F],c)
fl(lambda x,y:(.6+x,4.5+y),"muted",1); fl(lambda x,y:(3.3+x,5+y),"acc"); arrow(1.8,5.7,3.1,5.95,"ink",2.5); label(2.5,4,"Translation",b=True)
fl(lambda x,y:(7.3+x,4.7+y),"muted",1); seg(9,4.5,9,6.8,"c2",True,2.5); fl(lambda x,y:(10.7-x,4.7+y),"c2"); label(9,4,"Reflection",b=True)
O=(2.5,.9); fl(lambda x,y:(O[0]+x,O[1]+y),"muted",1); fl(lambda x,y:(O[0]-y,O[1]+x),"c5"); curve([(3.8,2.4),(3.2,3.2),(1.8,3.2),(1.1,2.3)],"ink",2.5,head=True); disc(*O,.12,"ink"); label(1.75,2.5,"90°",b=True,s=13); label(2.5,.2,"Rotation",b=True)
O=(7.1,.7)
for x,y in ((1,.25),(1,1.42),(1.715,1.128)): seg(*O,O[0]+2*x,O[1]+2*y,"muted",True,1.3)
fl(lambda x,y:(O[0]+1+x*.65,O[1]+.25+y*.65),"muted",1); fl(lambda x,y:(O[0]+2+x*1.3,O[1]+.5+y*1.3),"c3"); disc(*O,.12,"ink"); label(9,.2,"Dilation, k = 2",b=True)
```

| Transformation | Rule for $(x,y)$ | Keeps lengths? |
|---|---|---|
| Translation by $\langle a,b\rangle$ | $(x+a,\ y+b)$ | yes |
| Reflection across the $x$-axis | $(x,-y)$ | yes |
| Reflection across the $y$-axis | $(-x,y)$ | yes |
| Reflection across $y=x$ | $(y,x)$ | yes |
| Rotation 90° counterclockwise about the origin | $(-y,x)$ | yes |
| Rotation 180° | $(-x,-y)$ | yes |
| Rotation 270° counterclockwise (90° clockwise) | $(y,-x)$ | yes |
| Dilation by $k$ from the origin | $(kx,ky)$ | no, unless $k=\pm1$ |

You don't have to memorize the rotations. Test one easy point: $(1,0)$ turned 90° counterclockwise lands on $(0,1)$, and only $(-y,x)$ does that.

```fig Triangle A, its reflection across the y-axis (B), and its rotation by 180° (C)
view(-5.4,5.4,-4.4,4.4,400)
axes(1,nums=False)
poly([(1,1),(4,1),(4,3)]); poly([(-1,1),(-4,1),(-4,3)],"c2"); poly([(-1,-1),(-4,-1),(-4,-3)],"c3")
label(3.1,1.6,"A",b=True); label(-3.1,1.6,"B",b=True); label(-3.1,-1.6,"C",b=True)
```

The first three kinds are **rigid motions**. Two figures are *congruent* exactly when a sequence of rigid motions takes one to the other. They are *similar* when you also need a dilation. Those are the definitions modern courses use.

Reflections reverse orientation: if $A,B,C$ run clockwise, their images run counterclockwise. Translations and rotations don't. So two reflections together make a rotation (if the mirror lines cross) or a translation (if the lines are parallel).

### Order can matter

Reflect $(2,1)$ across the $x$-axis and then rotate 90° counterclockwise: $(2,-1)\to(1,2)$. In the other order: $(-1,2)\to(-1,-2)$.

```fig Same start, same two moves, different order, different finish
view(-3.4,4.4,-3.2,3.2,420)
axes(1,nums=False)
for a,b,c in (((2,1),(2,-1),"acc"),((2,-1),(1,2),"acc"),((2,1),(-1,2),"c2"),((-1,2),(-1,-2),"c2")): seg(*a,*b,c,True,2)
pt(2,1,c="ink"); label(2.25,1.1,"start (2, 1)",a="start",b=True); pt(2,-1,c="acc",hollow=True); label(2.2,-1.25,"flip",c="acc",a="start",b=True); pt(1,2,c="acc"); label(1.2,2.35,"flip, then turn",c="acc",a="start",b=True)
pt(-1,2,c="c2",hollow=True); label(-1.2,2.3,"turn",c="c2",a="end",b=True); pt(-1,-2,c="c2"); label(-1.2,-2.4,"turn, then flip",c="c2",a="end",b=True)
```

### Symmetry

A figure has **line symmetry** if a reflection leaves it looking the same, and **rotational symmetry** if a turn of less than 360° does. A regular $n$-gon has $n$ lines of symmetry and turns onto itself every $\frac{360}{n}$ degrees. A parallelogram that isn't a rectangle or rhombus has 180° rotational symmetry and *no* lines of symmetry. Students often think the diagonal is one. Folding a paper parallelogram shows that it isn't.

```fig Dashed lines are mirror lines. The parallelogram has none, but a half turn fits it.
view(0,12,0,4,520)
for i,n in enumerate((3,4,6)):
    X=1.5+3*i; R=reg(X,2.3,1.15,n,90 if n!=4 else 45); poly(R,("acc","c5","c3")[i])
    for k in range(n): t=radians(90+180*k/n); seg(X-1.38*cos(t),2.3-1.38*sin(t),X+1.38*cos(t),2.3+1.38*sin(t),"c2",True,1.8)
    lines(X,.35,[f"{n} mirror lines",f"turns every {360//n}°"],b=True,s=13)
poly([(9.2,1.6),(11,1.6),(11.8,3),(10,3)],"c2"); disc(10.5,2.3,.09,"ink"); curve([(11.05,2.3),(10.85,2.7),(10.4,2.8),(10,2.5)],"ink",2,head=True); lines(10.5,.35,["0 mirror lines","turns every 180°"],b=True,s=13)
```

!!! trap "Dilation of area"
    A dilation by $k$ multiplies lengths by $k$, areas by $k^2$, and volumes by $k^3$.

```fig Double every length and you need 4 small squares, or 8 small cubes, to fill the result
view(0,12,0,5.2,500)
def cube(x,y,s,n,c):
    u=s/n; q=.45
    for i in range(n):
        for j in range(n):
            poly([(x+i*u,y+j*u),(x+(i+1)*u,y+j*u),(x+(i+1)*u,y+(j+1)*u),(x+i*u,y+(j+1)*u)],c)
            poly([(x+i*u+j*u*q,y+s+j*u*q),(x+(i+1)*u+j*u*q,y+s+j*u*q),(x+(i+1)*u+(j+1)*u*q,y+s+(j+1)*u*q),(x+i*u+(j+1)*u*q,y+s+(j+1)*u*q)],"c4")
            poly([(x+s+i*u*q,y+j*u+i*u*q),(x+s+(i+1)*u*q,y+j*u+(i+1)*u*q),(x+s+(i+1)*u*q,y+(j+1)*u+(i+1)*u*q),(x+s+i*u*q,y+(j+1)*u+i*u*q)],"c2")
seg(.3,1.6,1.1,1.6,"acc",w=5); seg(.3,3,1.9,3,"acc",w=5); tick((.3,3),(1.9,3)); lines(1.1,.5,["length × 2"],b=True)
poly([(2.9,1.5),(3.9,1.5),(3.9,2.5),(2.9,2.5)],"c5"); [poly([(4.3+i,1.5+j),(5.3+i,1.5+j),(5.3+i,2.5+j),(4.3+i,2.5+j)],"c5") for i in (0,1) for j in (0,1)]; label(4.6,.5,"area × 4",b=True)
cube(7.1,1.5,.9,1,"acc"); cube(8.9,1.5,1.8,2,"acc"); label(9.4,.5,"volume × 8",b=True)
```
---quiz
Q: The point $(3,-5)$ is rotated 90° counterclockwise about the origin. Where does it land?
*= $(5,3)$
* $(-5,-3)$
* $(-3,5)$
* $(-5,3)$
E: $(x,y)\to(-y,x)$ gives $(5,3)$. The point starts in quadrant IV and moves to quadrant I.
Q: Which transformation doesn't always produce a congruent figure?
* Rotation
* Translation
* Reflection
*= Dilation
E: A dilation changes lengths unless the scale factor is 1 or $-1$.
Q: How many lines of symmetry does a rectangle that isn't a square have?
N: 2
E: They go through the midpoints of opposite sides. The diagonals are not lines of symmetry, because folding along one doesn't match the corners.
Q: A triangle with area 10 is dilated by a scale factor of 3. What is the area of the image?
N: 90
E: Area scales by $3^2=9$.
V: 10*3**2==90
Q: Triangle $ABC$ is reflected across a line, and the image is reflected across a second line that crosses the first. What single transformation gives the same result?
* A translation
*= A rotation
* A reflection
* A dilation
E: Two reflections restore the orientation. If the mirror lines cross, the crossing point stays fixed, so the result is a rotation about that point, through twice the angle between the lines.
Q: The segment from $(1,2)$ to $(4,6)$ is dilated by $\frac12$ about the origin. How long is the image?
N: 2.5
E: The original length is $\sqrt{9+16}=5$, and half is 2.5.
V: sqrt(9+16)/2==R(5,2)

=== congruence-similarity-proof | Congruence, similarity, and proof
tests: 5165:III, 5164:IV, 5733:III
sum: You need only three matching parts to know that two triangles are congruent, and two matching angles to know they're similar.

**Congruent** means same shape and size. Checking all six parts is more than you need:

| Enough | Not enough |
|---|---|
| SSS, SAS, ASA, AAS | AAA: same shape, any size |
| HL for right triangles | SSA: two different triangles can fit |

```fig Three matching parts, in the right places, leave only one possible triangle
view(0,12,0,7,500)
for i,(t,sd,an) in enumerate((("SSS",(0,1,2),()),("SAS",(0,2),(0,)),("ASA",(0,),(0,1)),("AAS",(1,),(0,1)))):
    X,Y=6.2*(i%2),4.2-3.6*(i//2); label(X+2.85,Y+2.45,t,b=True,s=17)
    for g in (0,1):
        V=[(X+.2+2.95*g+x,Y+y) for x,y in ((0,0),(2.3,0),(.8,1.8))]; poly(V,"acc" if g==0 else "c5"); E=[(V[0],V[1]),(V[1],V[2]),(V[2],V[0])]
        for k in an: ang(V[k],V[k-1],V[(k+1)%3],.42+.1*k,"c2")
        for n,k in enumerate(sd): seg(*E[k][0],*E[k][1],"c2",w=3.5); tick(*E[k],n+1)
```

In SAS the angle must be *between* the two sides. SSA fails because the third side can swing to two positions.

```fig Why SSA fails: the same angle and two sides fit both triangles
view(-.4,9,-.6,4.4,420)
seg(0,0,8.4,0); seg(0,0,4,3.6,"acc"); seg(4,3.6,2.2,0,"c2"); seg(4,3.6,5.8,0,"c2"); arc(0,0,.9,0,42)
label(1.45,2.1,"same"); label(2.35,1.5,"same",c="c2",s=12); label(5.6,1.7,"same",c="c2",s=12); label(1.35,.4,"same",s=12)
```

Once triangles are congruent, all their remaining parts match too. Proofs shorten this to **CPCTC**: corresponding parts of congruent triangles are congruent.

### Similarity

**Similar** means equal angles and sides in the same ratio. To show it: AA, SAS with proportional sides, or SSS with proportional sides. AA is the most common, since the third angle is then forced.

!!! ex "Shadow problem"
    A 6-foot person casts a 4-foot shadow at the same time that a tree casts a 22-foot shadow. The Sun's rays are parallel, so the triangles are similar: $\frac{h}{22}=\frac64$ and $h=33$ feet.

```fig Parallel sunrays make two similar triangles
view(0,12,0,5.6,500)
seg(0,1,12,1,"ink"); solid([(6.6,1),(7.1,1),(7,3),(6.7,3)],"c2"); disc(6.85,3.9,.95,"c5"); disc(6.2,3.3,.65,"c5"); disc(7.5,3.3,.65,"c5")
seg(6.85,4.9,1.2,1,"c4",w=3); seg(1.2,1,6.85,1,"muted",w=6); label(4,.5,"22 ft shadow",b=True); label(8.4,2.8,"h = 33 ft",b=True,a="start",s=16)
k=5.65/22*4; seg(10.9,1.55,10.9,2.05,"acc",w=6); disc(10.9,2.3,.2,"acc"); seg(10.9,1.5,10.75,1.05,"acc",w=3); seg(10.9,1.5,11.05,1.05,"acc",w=3); seg(10.9,2.55,10.9-k,1,"c4",w=3); seg(10.9-k,1,10.9,1,"muted",w=6); label(10.35,.5,"4 ft",b=True); label(11.2,2,"6 ft",b=True,a="start")
ang((1.2,1),(6.85,1),(6.85,4.9),1,"c4"); ang((10.9-k,1),(10.9,1),(10.9,2.55),.4,"c4")
```

Look for similar triangles when a line inside a triangle is **parallel to a side**. That line divides the other two sides in the same ratio. Be careful: for the similar triangles, compare the small side with the *whole* side, not with the leftover piece.

```fig Small side over whole side: 4/10 = 6/15. Don't compare 4 with the leftover 6.
view(0,10,0,4.9)
A,B,C=(.8,.6),(9.2,.6),(3.4,4.4); D=(C[0]+.4*(A[0]-C[0]),C[1]+.4*(A[1]-C[1])); E=(C[0]+.4*(B[0]-C[0]),C[1]+.4*(B[1]-C[1]))
poly([A,B,C],"acc"); poly([D,E,C],"c2"); par(D,E,1); par(A,B,1); label(2.6,3.75,"4",c="c2",b=True,s=16); label(1.35,2,"6",b=True,s=16); label(4.85,3.95,"6",c="c2",b=True,s=16); label(7.7,2.1,"9",b=True,s=16)
ang(A,B,C,.6,"c5"); ang(D,E,C,.45,"c5")
```

### Writing a proof

Every step needs a reason: given, a definition, a theorem already proved, or something visible such as a shared side.

!!! ex "The base angles of an isosceles triangle are equal"
    Let $AB=AC$, and let $AD$ bisect angle $A$. Then $AB=AC$ (given), $\angle BAD=\angle CAD$ (definition of bisector), and $AD=AD$ (shared). So $\triangle ABD\cong\triangle ACD$ by SAS, and $\angle B=\angle C$ by CPCTC.

```fig The bisector AD makes two triangles. Side, angle, side match, so the whole triangles match.
view(0,10,0,5)
A,B,C,D=(5,4.3),(2,.7),(8,.7),(5,.7); poly([A,B,D],"acc"); poly([A,D,C],"c5"); tick(A,B); tick(A,C); ang(A,B,D,.9,"c2"); ang(A,D,C,.9,"c2"); seg(*A,*D,"c2",w=4)
for p,t,dx,dy in ((A,"A",0,.35),(B,"B",-.3,-.1),(C,"C",.3,-.1),(D,"D",0,-.4)): label(p[0]+dx,p[1]+dy,t,b=True,s=17)
label(7.2,3.1,"S: AC = AB",b=True,a="start",s=13); label(6,4.2,"A: bisected angle",c="c2",b=True,a="start",s=13); label(5.15,1.7,"S: shared",c="c2",b=True,a="start",s=13)
```

**Contrapositive:** "if not Q, then not P" is always equivalent to "if P, then Q". The **converse**, "if Q, then P", is not. "If a shape is a square, it has four right angles" is true, but its converse is false.

!!! trap "Circular reasoning"
    You can't use what you are trying to prove. A student who says "the base angles are equal because the triangle is isosceles, and isosceles triangles have equal base angles" has proved nothing.
---quiz
Q: In triangles $ABC$ and $DEF$, $AB=DE$, $\angle B=\angle E$, and $BC=EF$. Which criterion proves they are congruent?
* SSS
*= SAS
* ASA
* SSA
E: The angle at $B$ is between sides $AB$ and $BC$, so it is SAS.
Q: In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE\parallel BC$. If $AD=4$, $DB=6$, and $DE=5$, what is $BC$?
N: 12.5
E: $\frac{DE}{BC}=\frac{AD}{AB}=\frac{4}{10}$, so $BC=12.5$. Using $\frac46$ compares with a piece, not the whole side, and gives 7.5.
V: 5*R(10,4)==R(25,2)
Q: Two similar triangles have areas 16 and 36. The shortest side of the smaller is 6. What is the shortest side of the larger?
N: 9
E: The area ratio is $\frac{36}{16}$, so the side ratio is $\frac64$. $6\times\frac64=9$.
V: 6*sqrt(R(36,16))==9
Q: Which statement is the contrapositive of "If a number is a multiple of 6, then it is even"?
* If a number is even, then it is a multiple of 6
* If a number is not a multiple of 6, then it is not even
*= If a number is not even, then it is not a multiple of 6
* A number is a multiple of 6 if and only if it is even
E: Switch the parts and negate both. The first option is the converse, which is false (4 is even).
Q: A student says that two triangles with all three pairs of angles equal must be congruent. Which is the best response?
* Agree, because AAA is a congruence criterion
*= Ask the student to compare an equilateral triangle with side 2 and one with side 5
* Ask the student to measure the angles again
* Tell the student that ASA is the correct criterion
E: The two equilateral triangles have equal angles but different sizes. A counterexample lets the student see why AAA gives only similarity.
Q: Segments $AC$ and $BD$ cross at $M$, the midpoint of both. Why is $\triangle AMB\cong\triangle CMD$?
* SSS, because all the sides are equal
*= SAS, using vertical angles at $M$
* ASA, using alternate interior angles
* AAA, because the angles match
E: $AM=CM$ and $BM=DM$ from the midpoint, and the angles between them are vertical angles. Using alternate interior angles would assume $AB\parallel CD$, which hasn't been proved.

=== right-triangle-trig | Trigonometry in triangles
tests: 5165:III
sum: For a given acute angle, every right triangle has the same side ratios, so knowing the angle gives you the ratios.

```fig The names depend on which angle you stand at. Here it's θ.
view(0,10,0,4.9)
A,B,C=(1,.9),(7.2,.9),(7.2,4.3); poly([A,B,C],"muted"); seg(*A,*B,"acc",w=5); seg(*B,*C,"c2",w=5); seg(*A,*C,"c5",w=5); sq(B,A,C); ang(A,B,C,1.1,"c3","θ",1.35,18)
label(4.1,.4,"adjacent: touches θ",c="acc",b=True,s=15); lines(8.5,2.6,["opposite:","across from θ"],"c2",b=True,s=14); label(3.5,3.1,"hypotenuse",c="c5",b=True,s=15)
```

All right triangles with a 35° angle are similar by AA. So opposite ÷ hypotenuse is the same number in all of them, and that number is $\sin35^\circ$.

```fig Three sizes, one angle. Opposite ÷ hypotenuse is 0.574 in all of them.
view(0,10,0,6.6)
T=tan(radians(35)); A=(.5,.7)
for w,c in ((8,"acc"),(5.4,"c3"),(2.9,"c2")): poly([A,(A[0]+w,.7),(A[0]+w,.7+w*T)],c); sq((A[0]+w,.7),A,(A[0]+w,4),n=9)
wedge(*A,1.1,0,35,"ink","35°",1.5,15)
for w,c in ((8,"acc"),(5.4,"c3"),(2.9,"c2")): label(A[0]+w+.1,.7+w*T/2,f"{w*T:.1f}",b=True,a="start",c=c)
label(4.5,.25,"Hypotenuses: "+", ".join(f"{w/cos(radians(35)):.1f}" for w in (2.9,5.4,8)),s=14)
```

$$\sin\theta=\frac{\text{opposite}}{\text{hypotenuse}}\qquad\cos\theta=\frac{\text{adjacent}}{\text{hypotenuse}}\qquad\tan\theta=\frac{\text{opposite}}{\text{adjacent}}$$

The two acute angles add to 90°, and what is opposite one is adjacent to the other. So $\sin\theta=\cos(90^\circ-\theta)$. If $\sin(2x)^\circ=\cos(x+15)^\circ$ with acute angles, then $2x+x+15=90$ and $x=25$.

!!! ex "Angle of elevation"
    From a point 50 m from the base of a building, you look up at 38° to the top. You know the adjacent side and want the opposite, so use tangent: $h=50\tan38^\circ\approx39.1$ m. If your eyes are 1.6 m above the ground, add that.

An angle of **depression** is measured down from the horizontal. It equals the angle of elevation from the other end, because the two horizontals are parallel.

```fig Looking up and looking down: the two horizontals are parallel, so the angles are equal
view(0,10,0,5)
rect(7.6,.7,1.6,3.5,"acc",rx=2); [rect(7.85+.6*i,1.1+.75*j,.35,.45,"c4",rx=1) for i in (0,1) for j in range(4)]
seg(0,.7,10,.7,"ink"); seg(1,.7,7.6,4.2,"c2",w=3); seg(1.5,4.2,7.6,4.2,"muted",True); wedge(1,.7,1.5,0,27.9,"c5"); wedge(7.6,4.2,1.5,180,207.9,"c5"); disc(1,.7,.14,"ink"); disc(7.6,4.2,.14,"ink")
label(2.7,1.1,"elevation",c="c5",b=True,a="start"); label(5.9,3.85,"depression",c="c5",b=True,a="end"); label(2.9,2.85,"line of sight",c="c2",b=True)
```

### Triangles without a right angle

These formulas are on the test's help screen. You need to know which to use.

| You know | Use |
|---|---|
| an angle and its opposite side, plus one more part | Law of Sines: $\dfrac{\sin A}{a}=\dfrac{\sin B}{b}$ |
| two sides and the angle between them, or all three sides | Law of Cosines: $c^2=a^2+b^2-2ab\cos C$ |

```fig Look at where your known parts are (orange), then choose the law
view(0,12,0,4.8,500)
V=[(.5,1.3),(5.2,1.3),(1.9,4.2)]; poly(V,"muted"); ang(V[0],V[1],V[2],.8,"c2","A",1.45,16); seg(*V[1],*V[2],"c2",w=5); ang(V[1],V[0],V[2],1,"c2","B",1.35,16); label(3.9,3,"a",c="c2",b=True,s=17); label(.72,3.1,"b = ?",b=True,s=15); lines(2.85,.5,["Law of Sines:","an angle and the side across from it"],b=True,s=13)
V=[(6.9,1.3),(11.6,1.3),(8.3,4.2)]; poly(V,"muted"); ang(V[0],V[1],V[2],.8,"c2","C",1.45,16); seg(*V[0],*V[1],"c2",w=5); seg(*V[0],*V[2],"c2",w=5); label(9.3,1.6,"a",c="c2",b=True,s=17); label(7.25,2.9,"b",c="c2",b=True,s=17); label(10.6,3,"c = ?",b=True,s=15); lines(9.25,.5,["Law of Cosines:","two sides and the angle between them"],b=True,s=13)
```

The Law of Cosines is the Pythagorean theorem with a correction. When $C=90^\circ$, $\cos C=0$ and the correction vanishes. If $C$ is obtuse, $\cos C$ is negative, so $c$ comes out longer.

**Area** from two sides and the included angle: $\frac12ab\sin C$. This one isn't always listed, so memorize it. It is $\frac12$ base × height, with $b\sin C$ as the height.

```fig The height is b sin C, so the area is ½ab sin C
view(-.5,8.5,-.8,4.6,380)
poly([(0,0),(8,0),(3,4)]); seg(3,0,3,4,"c2",True,1.5); right(3,0,1,1); arc(0,0,.9,0,53)
label(4,-.45,"a"); label(1.1,2.3,"b"); label(3.3,1.6,"b sin C",c="c2",a="start"); label(1.3,.45,"C")
```

!!! trap "The ambiguous case"
    With SSA the Law of Sines can give two triangles, because $\sin\theta=\sin(180^\circ-\theta)$. If the known angle is acute and the side opposite it is shorter than the other known side, check whether the obtuse version also fits.
---quiz
Q: A right triangle has legs 9 and 40. What is the sine of its smallest angle?
* $\frac{9}{40}$
*= $\frac{9}{41}$
* $\frac{40}{41}$
* $\frac{41}{9}$
E: The hypotenuse is 41. The smallest angle is opposite the shortest side, 9.
V: sqrt(81+1600)==41
Q: A kite string 80 m long makes a 52° angle with the ground. About how high is the kite?
* 49 m
*= 63 m
* 102 m
* 41 m
E: The string is the hypotenuse and the height is opposite: $80\sin52^\circ\approx63$.
V: abs(80*sin(52*pi/180)-63)<0.1
Q: Two sides of a triangle are 7 and 8, and the angle between them is 60°. How long is the third side?
* $\sqrt{113}$
*= $\sqrt{57}$
* $13$
* $\sqrt{85}$
E: $49+64-2(56)(\frac12)=57$.
V: 49+64-2*56*cos(pi/3)==57
Q: A triangle has sides 10 and 12 with an included angle of 30°. What is its area?
N: 30
E: $\frac12(10)(12)\sin30^\circ=30$.
V: R(1,2)*120*sin(pi/6)==30
Q: You know all three sides of a triangle and want an angle. What should you use first?
* Law of Sines
*= Law of Cosines
* Pythagorean theorem
* $\frac12ab\sin C$
E: The Law of Sines needs at least one angle. The Law of Cosines can be solved for $\cos C$ from the sides alone.
Q: If $\tan\theta=\frac{5}{12}$ and $\theta$ is acute, what is $\cos\theta$?
N: 12/13
E: Draw a triangle with opposite 5 and adjacent 12. The hypotenuse is 13.
V: 12/sqrt(25+144)==R(12,13)

=== circles | Circles
tests: 5165:III, 5164:IV, 5733:III
sum: Arcs and sectors are fractions of the whole circle, and an angle on the circle is half the angle at the center.

$C=2\pi r$ and $A=\pi r^2$. The area formula makes sense if you cut the circle into thin wedges and lay them alternately up and down. They form a near-rectangle with height $r$ and width $\pi r$, half the circumference.

```fig Cut 12 wedges and lay them head to tail. The circle becomes almost a rectangle.
view(0,12,0,4.4,500)
r=1.6; O=(1.9,2.3)
for k in range(12): wedge(*O,r,30*k,30*k+30,"acc" if k%2 else "c2")
arrow(3.8,2.3,4.8,2.3,"ink",3); w=2*r*sin(radians(15)); h=r*cos(radians(15))
def cap(x,y,up,c):
    b=[(x+r*sin(radians(t)),y+(1 if up else -1)*(h-r*cos(radians(t)))) for t in range(-15,16,3)]; poly([(x,y+(h if up else -h))]+b,c)
for k in range(6): cap(5.7+w*k,1.55,True,"acc"); cap(5.7+w*(k+.5),1.55+h,False,"c2")
label(8.1,.9,"width ≈ half the circumference = πr",b=True,s=14); label(11.05,2.35,"r",b=True,s=17); label(8.1,3.7,"area = πr × r = πr²",b=True,s=15); label(1.9,.3,"radius r",b=True)
```

A central angle of $\theta$ degrees takes $\frac{\theta}{360}$ of the circle:

$$\text{arc length}=\frac{\theta}{360}\cdot2\pi r\qquad\text{sector area}=\frac{\theta}{360}\cdot\pi r^2$$

```fig A slice takes the same fraction of the edge as it takes of the area
view(0,12,0,4.4,500)
for i,(a,t,c) in enumerate(((90,"1/4","acc"),(120,"1/3","c5"),(45,"1/8","c3"))):
    X=2+4*i; circ(X,2.7,1.45,"muted"); wedge(X,2.7,1.45,0,a,c); ell(X,2.7,1.45,1.45,"c2",0,a,w=6); label(X+.72*cos(radians(a/2)),2.7+.72*sin(radians(a/2)),f"{a}°",b=True,s=14); lines(X,.5,[f"{a}/360 = {t}",t+" of 2πr and of πr²"],b=True,s=13)
```

### Angles

```fig The inscribed angle is half the central angle on the same arc
view(-3.6,3.6,-3.4,3.5,300)
circ(0,0,3); P1=(3*cos(radians(-35)),3*sin(radians(-35))); P2=(3*cos(radians(-145)),3*sin(radians(-145)))
seg(0,0,*P1,"c2"); seg(0,0,*P2,"c2"); seg(0,3,*P1); seg(0,3,*P2); pt(0,0); pt(0,3)
label(0,-.7,"110°",c="c2"); label(0,1.9,"55°")
```

```fig Six angle facts to recognize on sight. The colored arcs are the ones each angle depends on.
view(0,12,-.3,8.2,500)
def q(O,t,r=1.35): return O[0]+r*cos(radians(t)),O[1]+r*sin(radians(t))
def R(i): return (2+4*(i%3),6.1-4.2*(i//3))
T=(("Central = its arc",""),("In a semicircle: 90°",""),("Same arc, same angle",""),("Opposite corners: 180°",""),("Inside: half the sum","(100 + 60) ÷ 2 = 80"),("Outside: half the difference","(100 − 30) ÷ 2 = 35"))
for i in range(6): O=R(i); (circ(*O,1.35,"ink") if i<5 else circ(O[0]+.55,O[1],1.1,"ink")); label(O[0],O[1]-1.75,T[i][0],b=True,s=13); label(O[0],O[1]-2.1,T[i][1],"muted",s=13)
O=R(0); ell(*O,1.35,1.35,"c2",20,100,w=6); wedge(*O,.45,20,100,"acc","80°",1.7); seg(*O,*q(O,20)); seg(*O,*q(O,100))
O=R(1); A,B,C=q(O,180),q(O,0),q(O,65); ell(*O,1.35,1.35,"c2",180,360,w=6); seg(*A,*B); seg(*A,*C); seg(*B,*C); sq(C,A,B); disc(*O,.08,"ink")
O=R(2); A,B=q(O,215),q(O,325); ell(*O,1.35,1.35,"c2",215,325,w=6); [(seg(*A,*q(O,t)),seg(*B,*q(O,t)),ang(q(O,t),A,B,.42,"acc")) for t in (65,120)]
O=R(3); V=[q(O,t) for t in (20,110,200,300)]; poly(V,"ink",False); [ang(V[k],V[k-1],V[(k+1)%4],.42,"acc" if k%2 else "c2") for k in range(4)]
O=R(4); ell(*O,1.35,1.35,"c2",-50,50,w=6); ell(*O,1.35,1.35,"c2",150,210,w=6); seg(*q(O,-50),*q(O,150)); seg(*q(O,50),*q(O,210)); y=q(O,50); z=q(O,210); k=(O[1]-z[1])/(y[1]-z[1]); X=(z[0]+k*(y[0]-z[0]),O[1]); ang(X,q(O,-50),y,.4,"acc","80°",1.75,13); label(O[0]+1.83,O[1],"100°",c="c2",b=True,s=12); label(O[0]-1.8,O[1],"60°",c="c2",b=True,s=12)
O=R(5); O=(O[0]+.55,O[1]); a,b=q(O,50,1.1),q(O,165,1.1); k=(a[1]-O[1])/(a[1]-b[1]); X=(a[0]+k*(b[0]-a[0]),O[1]); ell(*O,1.1,1.1,"c2",-50,50,w=6); ell(*O,1.1,1.1,"c2",165,195,w=6); seg(*X,*a); seg(*X,*q(O,-50,1.1)); ang(X,a,q(O,-50,1.1),.5,"acc"); label(X[0]-.1,O[1]+.62,"35°",c="acc",b=True,s=13)
```

- An **inscribed angle** (vertex on the circle) is half its arc. A **central angle** equals its arc.
- So an angle in a semicircle is 90°, and inscribed angles on the same arc are equal.
- Opposite angles of a quadrilateral inscribed in a circle add to 180°.
- Two chords crossing inside: the angle is *half the sum* of the two arcs. Two secants meeting outside: *half the difference*.

### Lengths

- A **tangent** is perpendicular to the radius at the point where it touches. This makes a right triangle.
- Two tangents from the same outside point are equal.
- A radius perpendicular to a chord bisects it.
- Chords crossing inside: the products of the pieces are equal, $a\cdot b=c\cdot d$.
- From an outside point: $(\text{tangent})^2=(\text{outside part})\times(\text{whole secant})$.

```fig Six length facts. Each one hides a right triangle, an equal pair, or an equal product.
view(0,12,-.3,8.2,500)
def q(O,t,r=1.3): return O[0]+r*cos(radians(t)),O[1]+r*sin(radians(t))
def R(i): return (2+4*(i%3),6.1-4.2*(i//3))
T=(("Tangent ⊥ radius",""),("Two tangents are equal",""),("Radius ⊥ chord bisects it",""),("Chords crossing","a · b = c · d"),("Tangent and secant","t² = m × whole"),("Radius 13, chord 24","5² + 12² = 13²"))
for i in range(6): O=R(i); label(O[0],O[1]-1.75,T[i][0],b=True,s=13); label(O[0],O[1]-2.1,T[i][1],"muted",s=13); (circ(*O,1.3,"ink") if i not in (1,4) else circ(O[0]+.6,O[1],.95,"ink"))
O=R(0); A=q(O,50); seg(*O,*A,"acc",w=3); d=(-sin(radians(50)),cos(radians(50))); seg(A[0]-1.3*d[0],A[1]-1.3*d[1],A[0]+1.1*d[0],A[1]+1.1*d[1],"c2",w=3); sq(A,O,(A[0]+d[0],A[1]+d[1])); disc(*O,.08,"ink")
O=R(1); O=(O[0]+.6,O[1]); P0=(O[0]-2.3,O[1]); t=180-65.6; A,B=q(O,t,.95),q(O,-t,.95); seg(*P0,*A,"c2",w=3); seg(*P0,*B,"c2",w=3); tick(P0,A); tick(P0,B); seg(*O,*A,"acc",True); seg(*O,*B,"acc",True); sq(A,O,P0,n=9); sq(B,O,P0,n=9)
O=R(2); A,B=q(O,215),q(O,325); M=(O[0],A[1]); seg(*A,*B,"c2",w=3); seg(*O,O[0],O[1]-1.3,"acc",w=3); sq(M,O,B,n=9); tick(A,M); tick(M,B); disc(*O,.08,"ink")
O=R(3); a,b,c,d=q(O,30),q(O,200),q(O,110),q(O,290); seg(*a,*b,"acc",w=3); seg(*c,*d,"c2",w=3); label(O[0]+.55,O[1]+.72,"a",c="acc",b=True); label(O[0]-.7,O[1]-.55,"b",c="acc",b=True); label(O[0]-.5,O[1]+.7,"c",c="c2",b=True); label(O[0]+.52,O[1]-.55,"d",c="c2",b=True)
O=R(4); O=(O[0]+.6,O[1]); P0=(O[0]-2.3,O[1]); A=q(O,t,.95); seg(*P0,*A,"c2",w=3); seg(*P0,O[0]+.95,O[1],"acc",w=3); disc(O[0]-.95,O[1],.09,"ink"); label(P0[0]+.75,O[1]+.65,"t",c="c2",b=True); label(P0[0]+.75,O[1]-.3,"m",c="acc",b=True)
O=R(5); u=1.3/13; A,B=(O[0]-12*u,O[1]-5*u),(O[0]+12*u,O[1]-5*u); seg(*A,*B,"c2",w=3); seg(*O,*B,"acc",w=3); seg(*O,O[0],A[1],"c5",w=3); sq((O[0],A[1]),O,B,n=8); label(O[0]-.22,O[1]-.25,"5",c="c5",b=True); label(O[0]+.6,O[1]-.78,"12",c="c2",b=True); label(O[0]+.72,O[1]+.02,"13",c="acc",b=True)
```

!!! ex "Distance from the center to a chord"
    In a circle of radius 13, a chord is 24 long. The perpendicular from the center cuts it into two 12s, so the distance is $\sqrt{13^2-12^2}=5$.

!!! trap "Diameter given, radius needed"
    A pizza listed as 16 inches has radius 8 and area $64\pi$. Using 16 in $\pi r^2$ gives four times too much.
---quiz
Q: In a circle of radius 6, what is the area of a sector with a 120° central angle?
* $4\pi$
*= $12\pi$
* $24\pi$
* $36\pi$
E: $\frac{120}{360}\cdot36\pi=12\pi$. The value $4\pi$ is the arc length.
V: R(120,360)*36==12
Q: $AB$ is a diameter of a circle and $C$ is another point on it. If angle $A$ is 34°, what is angle $B$, in degrees?
N: 56
E: Angle $C$ is inscribed in a semicircle, so it is 90°. $B=90-34=56$.
V: 180-90-34==56
Q: From a point 17 cm from the center of a circle of radius 8 cm, a tangent is drawn. How long is it, in cm?
N: 15
E: The tangent meets the radius at 90°, so its length is $\sqrt{17^2-8^2}=15$.
V: sqrt(289-64)==15
Q: Two chords cross inside a circle. One is cut into pieces of 4 and 9. The other has a piece of length 3. How long is its other piece?
N: 12
E: $4\cdot9=3\cdot x$, so $x=12$.
V: 4*9/3==12
Q: A circular garden's radius is doubled. What happens to its circumference and area?
* Both double
*= The circumference doubles and the area becomes 4 times as large
* The circumference becomes 4 times as large and the area doubles
* Both become 4 times as large
E: Lengths scale by 2 and areas by $2^2$.
Q: A quadrilateral is inscribed in a circle. Three of its angles, in order, are 85°, 110°, and 95°. What is the fourth, in degrees?
N: 70
E: Opposite angles add to 180: $180-110=70$. Check: $85+95=180$ as well.
V: 85+110+95+70==360

=== coordinate-geometry | Coordinate geometry
tests: 5165:III, 5164:IV
sum: Put a figure on a grid and geometry turns into arithmetic.

| To find | Use |
|---|---|
| length | $\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$, which is the Pythagorean theorem |
| midpoint | the average of the $x$'s and the average of the $y$'s |
| parallel or perpendicular | slopes equal, or slopes multiplying to $-1$ |

```fig The distance is a hypotenuse: 4 across and 3 up, so 5. The midpoint is the average of the ends.
view(-.5,7.5,-.5,5.2,420)
axes(1); poly([(1,1),(5,1),(5,4)],"acc"); seg(1,1,5,4,"c2",w=4); right(5,1,-1,1); pt(1,1,c="ink"); pt(5,4,c="ink"); pt(3,2.5,c="c5"); label(1.25,1.95,"(1, 1)",b=True,s=13); label(5.2,4.3,"(5, 4)",b=True,a="start"); label(3.45,1.35,"4",c="acc",b=True,s=16); label(5.3,2.5,"3",c="acc",b=True,s=16); label(3.9,3.65,"5",c="c2",b=True,s=18); label(2.85,2.85,"(3, 2.5)",c="c5",b=True,a="end")
```

To split a segment in the ratio $2:3$ from $A$ to $B$, go $\frac{2}{5}$ of the way: add $\frac25$ of the change in $x$ and $\frac25$ of the change in $y$.

```fig Cut it into 2 + 3 = 5 equal steps and take 2 of them
view(-.8,11,-.6,6.4)
axes(1,nums=False); seg(0,1,4,3,"c2",w=5); seg(4,3,10,6,"acc",w=5); [pt(2*i,1+i,c="c5" if i==2 else "ink") for i in range(6)]
label(.35,.6,"A (0, 1)",b=True,a="start"); label(9.9,5.3,"B (10, 6)",b=True); label(4.2,2.5,"(4, 3)",c="c5",b=True,a="start"); label(1.6,2.6,"2 parts",c="c2",b=True); label(6.4,5,"3 parts",c="acc",b=True)
```

### Equation of a circle

Every point on the circle is $r$ from the center $(h,k)$. Square the distance formula:

$$(x-h)^2+(y-k)^2=r^2$$

If it is expanded, complete the square to get it back. For $x^2+y^2-6x+4y-12=0$: $(x-3)^2-9+(y+2)^2-4-12=0$, so $(x-3)^2+(y+2)^2=25$. The center is $(3,-2)$ and the radius is 5.

```fig (x − 3)² + (y + 2)² = 25
view(-3.5,9.5,-8,4.5,340)
axes(2); circ(3,-2,5); pt(3,-2,"(3, −2)",dx=-10,dy=30); seg(3,-2,7,1,"c2"); label(5.4,-1.2,"5",c="c2")
```

### Parabola from focus and directrix

A parabola is the set of points equally far from a point (the focus) and a line (the directrix). With vertex $(0,0)$ and focus $(0,p)$, the equation is $y=\frac{1}{4p}x^2$ and the directrix is $y=-p$.

```fig Every point of the parabola is as far from the focus as from the directrix. Here p = 1.
view(-5,5,-1.8,5,460)
axes(1,nums=False); fn(lambda x:x*x/4,w=3.5); seg(-5,-1,5,-1,"c2",w=3)
for x,c in ((-4,"c5"),(3,"c3")): seg(0,1,x,x*x/4,c,True,2.5); seg(x,x*x/4,x,-1,c,True,2.5); pt(x,x*x/4,c=c); tick((0,1),(x,x*x/4),1 if x<0 else 2); tick((x,x*x/4),(x,-1),1 if x<0 else 2)
pt(0,1,c="ink"); label(.25,.72,"focus",b=True,a="start"); label(1.6,-1.4,"directrix y = −1",c="c2",b=True)
```

### Proving things

To show a quadrilateral is a rectangle, compute four slopes: opposite pairs equal, and neighbors multiplying to $-1$. To show it's a rhombus, compute four lengths. In a general proof, place one corner at the origin and one side on the $x$-axis, and use letters: a parallelogram can be $(0,0),(a,0),(a+b,c),(b,c)$.

```fig Slopes 1/2 and −2 multiply to −1, so every corner is a right angle
view(-1,7,-.5,5.8,400)
axes(1,nums=False); V=[(1,1),(5,3),(4,5),(0,3)]; poly(V,"acc"); [sq(V[k],V[k-1],V[(k+1)%4]) for k in range(4)]; [pt(*v,c="ink") for v in V]
label(3.3,1.6,"slope 1/2",c="c2",b=True,a="start"); label(1.6,4.45,"slope 1/2",c="c2",b=True); label(4.8,4.2,"slope −2",c="c5",b=True,a="start"); label(1.05,2.15,"slope −2",c="c5",b=True,a="start")
```

**Area of a polygon on a grid:** draw a box around it and subtract the corner triangles.

```fig Box minus corners: 20 − 2.5 − 4.5 − 4 = 9
view(-.5,7.5,-.5,6,400)
axes(1); poly([(1,1),(6,1),(6,5),(1,5)],"ink",False,True); poly([(1,1),(6,1),(6,2)],"c2"); poly([(6,2),(6,5),(3,5)],"c2"); poly([(1,1),(1,5),(3,5)],"c2"); poly([(1,1),(6,2),(3,5)],"c5")
label(3.3,2.8,"9",c="c5",b=True,s=22); label(4.9,1.35,"2.5",b=True); label(5.1,4,"4.5",b=True); label(1.55,3.9,"4",b=True); label(3.5,5.4,"5 × 4 = 20",b=True)
```

!!! trap "Signs in the circle equation"
    $(x+4)^2+(y-1)^2=9$ has center $(-4,1)$ and radius **3**, not 9.
---quiz
Q: What is the distance between $(-3,4)$ and $(5,-2)$?
N: 10
E: $\sqrt{8^2+6^2}=10$.
V: sqrt(64+36)==10
Q: What is the radius of the circle $x^2+y^2+8x-10y+5=0$?
N: 6
E: $(x+4)^2+(y-5)^2=16+25-5=36$, so $r=6$.
V: 16+25-5==36
Q: $M(2,-1)$ is the midpoint of $AB$, and $A$ is $(-4,3)$. What is $B$?
* $(-1,1)$
*= $(8,-5)$
* $(-10,7)$
* $(6,-4)$
E: From $A$ to $M$ is $+6,-4$. Do it again from $M$: $(8,-5)$.
V: (R(-4+8,2),R(3-5,2))==(2,-1)
Q: What point is $\frac14$ of the way from $(1,2)$ to $(9,14)$?
*= $(3,5)$
* $(2,3)$
* $(5,8)$
* $(7,11)$
E: Add $\frac14$ of $(8,12)$, which is $(2,3)$, to $(1,2)$.
V: (1+R(8,4),2+R(12,4))==(3,5)
Q: The vertices of a quadrilateral are $(0,0),(4,2),(3,4),(-1,2)$. What is the most specific name?
* Parallelogram
*= Rectangle
* Rhombus
* Square
E: The slopes are $\frac12,-2,\frac12,-2$, so there are four right angles. The side lengths are $\sqrt{20}$ and $\sqrt5$, so it isn't a square.
Q: What is the area of the triangle with vertices $(0,0)$, $(6,0)$, and $(2,5)$?
N: 15
E: The base is 6 along the $x$-axis and the height is 5, so the area is 15.
V: R(6*5,2)==15

=== area-volume | Perimeter, area, surface area, and volume
tests: 5165:III, 5164:IV, 5733:III
sum: Cut a shape into pieces you know, and match the units: length, square units, or cubic units.

Every flat area formula comes from the rectangle. A parallelogram can be cut and slid into one. A triangle is half a parallelogram. Two copies of a trapezoid make a parallelogram with base $b_1+b_2$, so you use the *average* of the bases.

```fig Cut, slide, and double: every formula leads back to a rectangle
view(0,12,0,8.4,500)
poly([(.3,6),(3.8,6),(5,7.8),(1.5,7.8)],"acc"); poly([(.3,6),(1.5,6),(1.5,7.8)],"c2"); seg(1.5,6,1.5,7.8,"ink",True); arrow(5.1,6.9,6.3,6.9,"ink",3); poly([(6.9,6),(10.4,6),(10.4,7.8),(6.9,7.8)],"acc"); poly([(9.2,6),(10.4,6),(10.4,7.8)],"c2")
label(2.05,5.65,"b",b=True,s=16); label(1.75,6.9,"h",b=True,s=16); label(8.65,5.65,"b",b=True,s=16); label(10.65,6.9,"h",b=True,s=16); label(8.3,6.9,"bh",b=True,s=17)
poly([(.3,3.3),(3.5,3.3),(1.5,5)],"acc"); poly([(3.5,3.3),(4.7,5),(1.5,5)],"muted",True,True); label(1.8,3.85,"½bh",b=True,s=16); label(6,4.15,"Two equal triangles make a parallelogram.",a="start",b=True,s=13)
poly([(.3,.8),(3.3,.8),(2.4,2.4),(1,2.4)],"acc"); poly([(3.3,.8),(4.7,.8),(5.4,2.4),(2.4,2.4)],"muted",True,True); label(1.8,.45,"b₁",b=True); label(4,.45,"b₂",b=True); label(1.75,2.7,"b₂",b=True); label(3.9,2.7,"b₁",b=True); lines(6,1.6,["Two equal trapezoids make a","parallelogram with base b₁ + b₂."],a="start",b=True,s=13)
```

| Shape | Area |
|---|---|
| Parallelogram | $bh$ |
| Triangle | $\frac12bh$ |
| Trapezoid | $\frac12(b_1+b_2)h$ |
| Rhombus or kite | $\frac12d_1d_2$ |
| Regular polygon | $\frac12\times\text{apothem}\times\text{perimeter}$ |

The height is always perpendicular to the base, not along the slanted side.

### Solids

```fig The top row ends flat, so volume is Bh. The cone and pyramid come to a point, so it's ⅓Bh.
view(0,12,0,7.8,500)
def lab(x,y,t,u): label(x,y,t,b=True); label(x,y-.38,u,"c2",b=True,s=14)
solid([(1.3,5),(3.7,5),(4.5,5.6),(2.1,5.6)],"c4"); poly([(1.3,5),(3.7,5),(3.7,6.9),(1.3,6.9)],"acc"); poly([(1.3,6.9),(3.7,6.9),(4.5,7.5),(2.1,7.5)],"acc"); poly([(3.7,5),(4.5,5.6),(4.5,7.5),(3.7,6.9)],"acc"); lab(2.8,4.6,"Prism","Bh")
ell(9,5.2,1.3,.35,"c4",fill=True); ell(9,5.2,1.3,.35,"acc",180,360); ell(9,5.2,1.3,.35,"acc",0,180,d=True); ell(9,7.1,1.3,.35,"acc",fill=True); seg(7.7,5.2,7.7,7.1,"acc"); seg(10.3,5.2,10.3,7.1,"acc"); lab(9,4.4,"Cylinder","Bh")
solid([(.5,1.3),(2.5,1),(3.4,1.5),(1.4,1.8)],"c4"); A=(1.95,3.4); poly([(.5,1.3),(2.5,1),A],"c5"); poly([(2.5,1),(3.4,1.5),A],"c5"); seg(.5,1.3,1.4,1.8,"c5",True,1.5); seg(1.4,1.8,3.4,1.5,"c5",True,1.5); seg(1.4,1.8,*A,"c5",True,1.5); lab(1.95,.55,"Pyramid","⅓Bh")
ell(6,1.35,1.25,.33,"c4",fill=True); ell(6,1.35,1.25,.33,"c5",180,360); ell(6,1.35,1.25,.33,"c5",0,180,d=True); seg(4.75,1.35,6,3.4,"c5"); seg(7.25,1.35,6,3.4,"c5"); lab(6,.55,"Cone","⅓Bh")
circ(10,2.2,1.2,"c3",True); ell(10,2.2,1.2,.33,"c3",180,360); ell(10,2.2,1.2,.33,"c3",0,180,d=True); seg(10,2.2,11.2,2.2,"c2",w=3); label(10.6,2.78,"r",c="c2",b=True); lab(10,.55,"Sphere","4/3 πr³")
```

| Solid | Volume | Idea |
|---|---|---|
| Prism, cylinder | $Bh$ | stack copies of the base, whose area is $B$ |
| Pyramid, cone | $\frac13Bh$ | three pyramids fill the matching prism |
| Sphere | $\frac43\pi r^3$ | |

A cylinder's surface area is two circles plus a rectangle: unroll the side and its width is the circumference. $2\pi r^2+2\pi rh$. A sphere's is $4\pi r^2$.

```fig Unrolling a cylinder: two circles and a rectangle. The yellow line is the circumference both times.
view(0,12,-.2,5.2,500)
ell(1.7,1.4,1.1,.3,"c4",180,360,w=5); ell(1.7,3.7,1.1,.3,"acc",fill=True); seg(.6,1.4,.6,3.7,"acc"); seg(2.8,1.4,2.8,3.7,"acc"); ell(1.7,1.4,1.1,.3,"acc",0,180,d=True); label(1.7,2.45,"h",b=True,s=16); label(1.7,.7,"2πr",b=True,s=16)
arrow(3.1,2.5,3.9,2.5,"ink",3); poly([(4.4,1.4),(11.3,1.4),(11.3,3.7),(4.4,3.7)],"acc"); seg(4.4,1.4,11.3,1.4,"c4",w=5); label(7.85,2.55,"2πr × h",b=True,s=17); label(11.6,2.55,"h",b=True,s=16); label(9.6,1,"2πr",b=True,s=16)
circ(6.5,4.45,.72,"c2",True); circ(6.5,.62,.72,"c2",True); label(6.5,4.45,"πr²",b=True); label(6.5,.62,"πr²",b=True)
```

**Slant height** and height are different. In a cone, $r^2+h^2=l^2$. Volume uses $h$, and the side area $\pi rl$ uses $l$.

```fig The height drops straight down. The slant height runs along the outside.
view(0,10,0,4.7)
ell(4.5,1,2.1,.5,"acc",180,360); ell(4.5,1,2.1,.5,"acc",0,180,d=True); poly([(4.5,1),(6.6,1),(4.5,4.2)],"c4"); seg(2.4,1,4.5,4.2,"acc"); seg(4.5,1,4.5,4.2,"c2",w=4); seg(4.5,1,6.6,1,"c5",w=4); seg(6.6,1,4.5,4.2,"c3",w=4); sq((4.5,1),(6.6,1),(4.5,4))
label(4.2,2.5,"h",c="c2",b=True,s=18); label(5.6,.22,"r",c="c5",b=True,s=18); label(5.95,2.8,"l",c="c3",b=True,s=18); lines(8.1,2.9,["r² + h² = l²","volume uses h","side area uses l"],b=True,s=14)
```

### Slices and spins

Cutting a cylinder parallel to its base gives a circle, and cutting it straight down gives a rectangle. Spinning a right triangle about one leg makes a cone, and spinning a rectangle about a side makes a cylinder.

```fig Left: what a flat cut shows. Right: what a spinning shape sweeps out.
view(0,12,0,4.6,520)
def cyl(x,y,r,h,c="acc"): ell(x,y,r,.25*r,c,180,360); ell(x,y,r,.25*r,c,0,180,d=True); ell(x,y+h,r,.25*r,c); seg(x-r,y,x-r,y+h,c); seg(x+r,y,x+r,y+h,c)
cyl(1.4,1.4,1,2.4); ell(1.4,2.6,1,.25,"c2",fill=True,w=3); lines(1.4,.5,["level cut:","circle"],b=True,s=13)
cyl(4.4,1.4,1,2.4); poly([(3.4,1.4),(5.4,1.4),(5.4,3.8),(3.4,3.8)],"c2"); lines(4.4,.5,["upright cut:","rectangle"],b=True,s=13)
def spin(x): seg(x,1,x,4.4,"ink",True,1.5); curve([(x-.35,4.2),(x,4.05),(x+.4,4.25)],"ink",2,head=True)
x=7.7; ell(x,1.4,1,.25,"acc",180,360); ell(x,1.4,1,.25,"acc",0,180,d=True); seg(x-1,1.4,x,3.8,"acc"); poly([(x,1.4),(x+1,1.4),(x,3.8)],"c2"); spin(x); lines(x,.5,["right triangle","makes a cone"],b=True,s=13)
x=10.7; cyl(x,1.4,1,2.4); poly([(x,1.4),(x+1,1.4),(x+1,3.8),(x,3.8)],"c2"); spin(x); lines(x,.5,["rectangle makes","a cylinder"],b=True,s=13)
```

**Cavalieri's principle:** two solids with the same height and the same cross-sectional area at every level have the same volume. That's why a leaning stack of coins has the same volume as a straight one.

```fig Same coins, same height, same volume
view(0,10,0,4)
for k in range(9):
    for x,c in ((2.6,"acc"),(7.2+.55*sin(k*.8),"c2")): y=.9+.3*k; rect(x-1.1,y,2.2,.26,c,rx=5)
seg(.3,.88,9.7,.88,"ink"); [seg(4.6,y,5.2,y,"ink") for y in (.9,3.56)]; seg(4.9,.9,4.9,3.56,"ink"); label(5.25,2.2,"h",b=True,a="start",s=17); label(2.6,.4,"straight",b=True); label(7.2,.4,"leaning",b=True)
```

!!! ex "Water level"
    A cylindrical tank of radius 3 ft holds $72\pi$ cubic feet of water. The depth is $72\pi\div9\pi=8$ ft. Work backwards from the volume formula.

!!! trap "Perimeter and area don't move together"
    Rectangles 1 × 9 and 5 × 5 both have perimeter 20, but their areas are 9 and 25. The misconception that a larger perimeter means a larger area is common in teaching questions. For a fixed perimeter, the square has the greatest area.
---quiz
Q: A trapezoid has bases of 8 and 14 and a height of 5. What is its area?
N: 55
E: The average base is 11, and $11\times5=55$.
V: R(8+14,2)*5==55
Q: A cone and a cylinder have the same radius and height. The cylinder holds 48 cubic inches. How much does the cone hold, in cubic inches?
N: 16
E: A cone is one third of the matching cylinder.
V: R(48,3)==16
Q: A cone has radius 5 and slant height 13. What is its volume?
* $\frac{325\pi}{3}$
*= $100\pi$
* $300\pi$
* $65\pi$
E: The height is $\sqrt{169-25}=12$, so $V=\frac13\pi(25)(12)=100\pi$. The first option uses the slant height.
V: R(1,3)*25*sqrt(169-25)==100
Q: A cube has surface area 150 square cm. What is its volume, in cubic cm?
N: 125
E: Each face is 25, so the edge is 5 and the volume is $5^3=125$.
V: sqrt(R(150,6))**3==125
Q: A rectangular pool 20 ft by 10 ft is surrounded by a walkway 3 ft wide. What is the area of the walkway, in square feet?
N: 216
E: The outside rectangle is $26\times16=416$, and $416-200=216$. The walkway adds 3 ft on *both* sides.
V: 26*16-200==216
Q: A student claims that any two rectangles with the same area have the same perimeter. Which pair of rectangles is the best counterexample?
* 2 × 6 and 3 × 5
*= 2 × 6 and 3 × 4
* 3 × 4 and 4 × 3
* 2 × 8 and 4 × 8
E: Both have area 12, with perimeters 16 and 14. The first pair has equal perimeters and different areas, which is a counterexample to a different claim.
