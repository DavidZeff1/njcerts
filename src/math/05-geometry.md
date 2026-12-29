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

The converses are also true: if corresponding angles are equal, the lines must be parallel. That's how you *prove* lines are parallel.

### Angle sums

A triangle's angles add to 180°. Draw a line through the top vertex parallel to the base, and alternate interior angles bring all three angles together on a straight line.

An $n$-sided polygon splits into $n-2$ triangles from one vertex, so its interior angles add to

$$(n-2)\cdot180^\circ$$

The **exterior** angles, one at each corner, always add to **360°**, because walking once around the shape turns you through one full circle. For a regular polygon that is the quick route: each exterior angle is $\frac{360}{n}$, and the interior angle is 180° minus that.

!!! ex "How many sides?"
    A regular polygon has interior angles of 156°. The exterior angle is 24°, and $360\div24=15$ sides.

### Tessellation

Shapes tile the plane when the angles meeting at each point add to 360°. Regular hexagons work ($3\times120$), and regular pentagons don't, because 108 doesn't divide 360.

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

### Pythagorean theorem

$a^2+b^2=c^2$, where $c$ is the hypotenuse, opposite the right angle. One proof fits in a picture. Put four copies of the triangle in a square of side $a+b$ and the empty middle is a square of side $c$.

```fig (a + b)² = 4(½ab) + c², which simplifies to a² + b² = c²
view(-.7,7.4,-.6,7.4,300)
for t in ([(0,0),(3,0),(0,4)],[(3,0),(7,0),(7,3)],[(7,3),(7,7),(4,7)],[(4,7),(0,7),(0,4)]): poly(t,"c2")
poly([(3,0),(7,3),(4,7),(0,4)],"acc"); label(3.5,3.5,"c²",b=True,s=18); label(1.5,-.35,"a"); label(5,-.35,"b"); label(-.35,2,"b"); label(-.35,5.5,"a")
```

It works both ways. If $a^2+b^2=c^2$, there's a right angle. If $a^2+b^2>c^2$ the triangle is acute, and if it is less, obtuse.

Triples worth knowing: 3-4-5, 5-12-13, 8-15-17, 7-24-25, and their multiples.

### Two special right triangles

| Triangle | Sides | Where it comes from |
|---|---|---|
| 45-45-90 | $x,\ x,\ x\sqrt2$ | half of a square |
| 30-60-90 | $x,\ x\sqrt3,\ 2x$ | half of an equilateral triangle |

In a 30-60-90, $x$ is opposite the 30° angle, and the hypotenuse is twice that side.

### Special segments

| Segment | From a vertex to | They meet at |
|---|---|---|
| median | the midpoint of the opposite side | centroid, two-thirds of the way along each median |
| altitude | the opposite side at a right angle | orthocentre |
| angle bisector | the opposite side, halving the angle | incentre, the centre of the inscribed circle |

Perpendicular bisectors of the sides meet at the circumcentre, which is the same distance from all three vertices. The **midsegment** joins the midpoints of two sides. It is parallel to the third side and half as long.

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
* Incentre
*= Circumcentre
* Orthocentre
E: It is on every perpendicular bisector, and points on a perpendicular bisector are the same distance from both ends. The incentre is the same distance from the *sides*.

=== quadrilaterals | Quadrilaterals
tests: 5165:III, 5164:IV
sum: The names form a family tree. A shape has every property of the groups above it.

```fig The quadrilateral family. Each shape has every property of the shapes it hangs from.
view(0,10,0,7,480)
box(3.2,5.9,3.6,.9,"Quadrilateral","muted"); box(.2,4.1,2.6,.9,"Trapezoid","c3"); box(3.7,4.1,2.6,.9,"Parallelogram"); box(7.2,4.1,2.4,.9,"Kite","c3")
box(1.7,2.2,2.6,.9,"Rectangle"); box(5.7,2.2,2.6,.9,"Rhombus"); box(3.7,.3,2.6,.9,"Square","c2")
for a in ((4.2,5.9,1.6,5),(5,5.9,5,5),(5.8,5.9,8.3,5),(4.5,4.1,3.2,3.1),(5.5,4.1,6.9,3.1),(3.2,2.2,4.5,1.2),(6.8,2.2,5.5,1.2),(8.3,4.1,7.6,3.1)): seg(*a,"muted",w=1.5)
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

The diagonals tell you a lot. If they bisect each other it's a parallelogram. If they are also equal it's a rectangle, and if they are also perpendicular it's a rhombus.

In an **isosceles trapezoid** the legs are equal, base angles are equal, and the diagonals are equal. A **kite** has two pairs of equal *neighbouring* sides and perpendicular diagonals.

### Proving a quadrilateral is a parallelogram

Any one of these is enough: both pairs of opposite sides parallel, both pairs equal, both pairs of opposite angles equal, diagonals that bisect each other, or **one** pair of sides that is both parallel and equal.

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
E: Neighbouring angles add to 180: $9x=180$, $x=20$. $C=A=80$.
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

### Symmetry

A figure has **line symmetry** if a reflection leaves it looking the same, and **rotational symmetry** if a turn of less than 360° does. A regular $n$-gon has $n$ lines of symmetry and turns onto itself every $\frac{360}{n}$ degrees. A parallelogram that isn't a rectangle or rhombus has 180° rotational symmetry and *no* lines of symmetry. Students often think the diagonal is one. Folding a paper parallelogram shows that it isn't.

!!! trap "Dilation of area"
    A dilation by $k$ multiplies lengths by $k$, areas by $k^2$, and volumes by $k^3$.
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

In SAS the angle must be *between* the two sides. SSA fails because the third side can swing to two positions.

```fig Why SSA fails: the same angle and two sides fit both triangles
view(-.4,9,-.6,4.4,420)
seg(0,0,8.4,0); seg(0,0,4,3.6,"acc"); seg(4,3.6,2.2,0,"c2"); seg(4,3.6,5.8,0,"c2"); arc(0,0,.9,0,42)
label(1.7,2.1,"same"); label(2.55,1.5,"same",c="c2",s=12); label(5.6,1.7,"same",c="c2",s=12); label(1.35,.4,"same",s=12)
```

Once triangles are congruent, all their remaining parts match too. Proofs shorten this to **CPCTC**: corresponding parts of congruent triangles are congruent.

### Similarity

**Similar** means equal angles and sides in the same ratio. To show it: AA, SAS with proportional sides, or SSS with proportional sides. AA is the most common, since the third angle is then forced.

!!! ex "Shadow problem"
    A 6-foot person casts a 4-foot shadow at the same time that a tree casts a 22-foot shadow. The Sun's rays are parallel, so the triangles are similar: $\frac{h}{22}=\frac64$ and $h=33$ feet.

Look for similar triangles when a line inside a triangle is **parallel to a side**. That line divides the other two sides in the same ratio. Be careful: for the similar triangles, compare the small side with the *whole* side, not with the leftover piece.

### Writing a proof

Every step needs a reason: given, a definition, a theorem already proved, or something visible such as a shared side.

!!! ex "The base angles of an isosceles triangle are equal"
    Let $AB=AC$, and let $AD$ bisect angle $A$. Then $AB=AC$ (given), $\angle BAD=\angle CAD$ (definition of bisector), and $AD=AD$ (shared). So $\triangle ABD\cong\triangle ACD$ by SAS, and $\angle B=\angle C$ by CPCTC.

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

All right triangles with a 35° angle are similar by AA. So opposite ÷ hypotenuse is the same number in all of them, and that number is $\sin35^\circ$.

$$\sin\theta=\frac{\text{opposite}}{\text{hypotenuse}}\qquad\cos\theta=\frac{\text{adjacent}}{\text{hypotenuse}}\qquad\tan\theta=\frac{\text{opposite}}{\text{adjacent}}$$

The two acute angles add to 90°, and what is opposite one is adjacent to the other. So $\sin\theta=\cos(90^\circ-\theta)$. If $\sin(2x)^\circ=\cos(x+15)^\circ$ with acute angles, then $2x+x+15=90$ and $x=25$.

!!! ex "Angle of elevation"
    From a point 50 m from the base of a building, you look up at 38° to the top. You know the adjacent side and want the opposite, so use tangent: $h=50\tan38^\circ\approx39.1$ m. If your eyes are 1.6 m above the ground, add that.

An angle of **depression** is measured down from the horizontal. It equals the angle of elevation from the other end, because the two horizontals are parallel.

### Triangles without a right angle

These formulas are on the test's help screen. You need to know which to use.

| You know | Use |
|---|---|
| an angle and its opposite side, plus one more part | Law of Sines: $\dfrac{\sin A}{a}=\dfrac{\sin B}{b}$ |
| two sides and the angle between them, or all three sides | Law of Cosines: $c^2=a^2+b^2-2ab\cos C$ |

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
sum: Arcs and sectors are fractions of the whole circle, and an angle on the circle is half the angle at the centre.

$C=2\pi r$ and $A=\pi r^2$. The area formula makes sense if you cut the circle into thin wedges and lay them alternately up and down. They form a near-rectangle with height $r$ and width $\pi r$, half the circumference.

A central angle of $\theta$ degrees takes $\frac{\theta}{360}$ of the circle:

$$\text{arc length}=\frac{\theta}{360}\cdot2\pi r\qquad\text{sector area}=\frac{\theta}{360}\cdot\pi r^2$$

### Angles

```fig The inscribed angle is half the central angle on the same arc
view(-3.6,3.6,-3.4,3.5,300)
circ(0,0,3); P1=(3*cos(radians(-35)),3*sin(radians(-35))); P2=(3*cos(radians(-145)),3*sin(radians(-145)))
seg(0,0,*P1,"c2"); seg(0,0,*P2,"c2"); seg(0,3,*P1); seg(0,3,*P2); pt(0,0); pt(0,3)
label(0,-.7,"110°",c="c2"); label(0,1.9,"55°")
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

!!! ex "Distance from the centre to a chord"
    In a circle of radius 13, a chord is 24 long. The perpendicular from the centre cuts it into two 12s, so the distance is $\sqrt{13^2-12^2}=5$.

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
Q: From a point 17 cm from the centre of a circle of radius 8 cm, a tangent is drawn. How long is it, in cm?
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

To split a segment in the ratio $2:3$ from $A$ to $B$, go $\frac{2}{5}$ of the way: add $\frac25$ of the change in $x$ and $\frac25$ of the change in $y$.

### Equation of a circle

Every point on the circle is $r$ from the centre $(h,k)$. Square the distance formula:

$$(x-h)^2+(y-k)^2=r^2$$

If it is expanded, complete the square to get it back. For $x^2+y^2-6x+4y-12=0$: $(x-3)^2-9+(y+2)^2-4-12=0$, so $(x-3)^2+(y+2)^2=25$. The centre is $(3,-2)$ and the radius is 5.

```fig (x − 3)² + (y + 2)² = 25
view(-3.5,9.5,-8,4.5,340)
axes(2); circ(3,-2,5); pt(3,-2,"(3, −2)",dx=-10,dy=30); seg(3,-2,7,1,"c2"); label(5.4,-1.2,"5",c="c2")
```

### Parabola from focus and directrix

A parabola is the set of points equally far from a point (the focus) and a line (the directrix). With vertex $(0,0)$ and focus $(0,p)$, the equation is $y=\frac{1}{4p}x^2$ and the directrix is $y=-p$.

### Proving things

To show a quadrilateral is a rectangle, compute four slopes: opposite pairs equal, and neighbours multiplying to $-1$. To show it's a rhombus, compute four lengths. In a general proof, place one corner at the origin and one side on the $x$-axis, and use letters: a parallelogram can be $(0,0),(a,0),(a+b,c),(b,c)$.

**Area of a polygon on a grid:** draw a box around it and subtract the corner triangles.

!!! trap "Signs in the circle equation"
    $(x+4)^2+(y-1)^2=9$ has centre $(-4,1)$ and radius **3**, not 9.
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

| Shape | Area |
|---|---|
| Parallelogram | $bh$ |
| Triangle | $\frac12bh$ |
| Trapezoid | $\frac12(b_1+b_2)h$ |
| Rhombus or kite | $\frac12d_1d_2$ |
| Regular polygon | $\frac12\times\text{apothem}\times\text{perimeter}$ |

The height is always perpendicular to the base, not along the slanted side.

### Solids

| Solid | Volume | Idea |
|---|---|---|
| Prism, cylinder | $Bh$ | stack copies of the base, whose area is $B$ |
| Pyramid, cone | $\frac13Bh$ | three pyramids fill the matching prism |
| Sphere | $\frac43\pi r^3$ | |

A cylinder's surface area is two circles plus a rectangle: unroll the side and its width is the circumference. $2\pi r^2+2\pi rh$. A sphere's is $4\pi r^2$.

```fig Unrolling a cylinder: the side becomes a rectangle 2πr wide
view(0,12,0,6,440)
circ(1.6,4.8,1); poly([(3.6,.9),(9.88,.9),(9.88,4.9),(3.6,4.9)]); circ(1.6,1,1); label(6.7,.4,"2πr"); label(10.4,2.9,"h"); label(6.7,2.9,"2πrh"); label(1.6,4.8,"πr²"); label(1.6,1,"πr²")
```

**Slant height** and height are different. In a cone, $r^2+h^2=l^2$. Volume uses $h$, and the side area $\pi rl$ uses $l$.

### Slices and spins

Cutting a cylinder parallel to its base gives a circle, and cutting it straight down gives a rectangle. Spinning a right triangle about one leg makes a cone, and spinning a rectangle about a side makes a cylinder.

**Cavalieri's principle:** two solids with the same height and the same cross-sectional area at every level have the same volume. That's why a leaning stack of coins has the same volume as a straight one.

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
