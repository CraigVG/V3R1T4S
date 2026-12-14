context: fresh native Codex subagent, internal reproduction review

# Reproduction of $A_4(7,4;3)\ge 67088$

The saved object specifies **67088 distinct planes with minimum subspace distance 4**. The proof and exact counts below cover all 2250366328 unordered pairs. The claim level is candidate.

Object **color4.json** has SHA-256 `d9a1e2da1d932f547ad6b4734ee77a9f2dcdeb2167b043ff299da7ef04452e26`.

## Criterion and arithmetic

The geometric criterion in the claim reads

> Bring each generator matrix to reduced row echelon form over F_q (q prime: integers mod q; q = 4, 8, 9: an explicit field table), assert rank k and distinctness, and for every pair compute dim(U cap W) = 2k - rank([U;W]) <= k - d/2.

Here $n=7$, $k=3$, $d=4$ and $q=4$. Thus two different planes may share a point (vector dimension one) but cannot share a line (vector dimension two). The stacked rank must be 5 or 6. I wrote and ran a checker from this definition and the saved construction before reading the supplied checker. It works with formulas for the reduced matrices and finite sets of projective points.

Write $F=\mathbb F_q$ and $Q=q^4=256$. I used $\mathbb F_2[z]/(z^2+z+1)$ with the low coefficient first. I tabulated addition and multiplication, verifying that every nonzero multiplier permutes $F$. For the right coordinates I used the quartic quotient with $t^4=f(t)$, where the packed value of $f$ is 25. Base-$q$ digit $i$ is the coefficient of $t^i$, starting at zero. Successive multiplication by packed element 5 from 1 visited all 255 nonzero residues once and returned to 1. Every nonzero residue therefore has an inverse, proving that the quotient is a field $K$. The elements fixed by $v\mapsto v^q$ were precisely $F$.

The 64 linear combinations of the listed basis [1, 4, 16] were distinct and exactly the zeros of $v+v^q+v^{q^2}+v^{q^3}$ in $K$. Call this three-space $W$. I used the listed basis to convert left coordinates into $W$ for multiplication. A point is represented by scaling the first nonzero coordinate to 1. This gave 21 left and 85 right points. Right points in increasing packed order index the zero-based selections.

## Three families and their reduced matrices

The construction uses the extension of Honold and Kiermaier, §§5–6, arXiv 1504.06688. Work in $W\oplus K$ with left coordinates first. All spans and dimensions are over $F$.

**G, retained graphs.** Each map $v\mapsto Av+Bv^q$ for $A,B\in K$ gives a reduced matrix with left block $I_3$ and right rows given by its values on the basis. A nonzero such map has kernel dimension at most one. If $B=0$ it is injective. If $B\ne0$, every nonzero root satisfies $v^q/v=-A/B$, so the ratio of any two such roots is fixed by the $q$-power map and belongs to $F$. In particular distinct maps agree on at most a point of $W$. This proves the G–G bound and uniqueness of extension from a line in $W$ whenever an extension of this form exists.

A point $\langle u\rangle$ outside $W$ is a kernel exactly for $B\ne0$ and $A/B=-u^q/u$. The 85 right points include 21 in $W$, leaving $q^3=64$ external points. Their computed ratios were distinct and nonzero. Removing $q^3(Q-1)=16320$ graphs leaves $|G|=Q^2-q^3(Q-1)=49216$. All $Q$ scalar graphs with $B=0$ remain and intersect one another only at zero.

**H, planes meeting the right space in a point.** I checked all 68 core rows and 16 option rows. For each $(a,b,x,y,u)$ the left pair was in reduced echelon form, $u\notin W$, and, writing $Z=\langle a,b\rangle$ and $\delta(u,v)=uv^q-u^qv$, the following identities held in $K$.

$$D=\delta(a,b)\ne0,\qquad Dx=\delta(u,a),\qquad Dy=\delta(u,b).$$

For each normalized right $r$ use the core and exactly one option. All 85 indices were in range and used 10 different options. Put $h(v)=\delta(u,v)/D$ on $Z$. For each $c\in F^\times$ the rows are $(a,rcx),(b,rcy),(0,r)$. With $j$ the leading coordinate of $r$, replace each of the first two right blocks $v$ by $v-v_jr$. This clears the third pivot while retaining the two left pivots, giving rank three in reduced form for every $r,c$. I checked this linear operation on the quartic basis for every $r$. Thus the proposed H count is $(Q-1)(68+1)=17595$.

**E, planes meeting the right space in a line.** The 277 triples $(p,a,b)$ gave normalized left $p$ and reduced right pairs $(a,b)$. The rows $(p,0),(0,a),(0,b)$ are already reduced with three pivots. Write $L=\langle a,b\rangle$. A graph contains no right point, so its intersection with E projects injectively into $\langle p\rangle$. This settles G–E.

## Exhausting the remaining possible shared lines

**G–H and H–H with different right points.** A line also contained in a graph must project injectively onto $Z$, since the graph contains no right point. Every such line in an H plane has a unique graph basis over $a,b$ with right values $r(cx+i),r(cy+j)$ for $i,j\in F$. By alternation and bilinearity the corresponding map is

$$v\longmapsto (r/D)\delta(w,v),\qquad w=cu+ja-ib.$$

This extends to a binomial on $K$ with kernel $\langle w\rangle$ outside $W$, so uniqueness of extension excludes every retained graph. As a finite check I enumerated $u+Z$ for every row, verifying both basis identities and obtaining 1344 distinct pairs $(Z,\langle w\rangle)$ at $c=1$. Scaling by $c$ permutes the offsets after projective normalization.

A line shared by H planes with different right points has no right point. Its projection must equal both left lines $Z$. If the other basis has determinant $\lambda\in F^\times$ relative to the first, then $D'=\lambda D$. Both extensions must agree, hence $w'=\mu w$ for $\mu\in F^\times$ by equality of kernels. Equality of the $v^q$ coefficients gives $rw/D=r'w'/D'$, forcing $r'/r=\lambda/\mu\in F^\times$. This contradicts distinct normalized right points.

**H–H with the same right point.** A second common point would give a shared line through $(0,r)$ projecting to some normalized $p\in Z$. Over $p$ the right values divided by $r$ form $c h(p)+F$. I represented $T_p=\langle 1,h(p)\rangle$ by its complete set of points. For any proposed basis $s,t$ this set is obtained by normalizing $t$ and all $s+\alpha t$ for $\alpha\in F$ and requiring $q+1$ distinct nonzero results. Every $T_p$ passed, so $h(p)\notin F$ and distinct $c$ give disjoint cosets. Different rows could share a coset only if their $(p,T_p)$ agreed. The 340 core pairs were all distinct. All 425 selected pairs, checked at their respective $r$, avoided the core. Only one option occurs at any given $r$.

**E–E and H–E.** The right lines $L$ were all distinct. All 1385 incidences $(p,r)$ for $r\in L$ were distinct too. Thus two E planes cannot share a right line or a line projecting to the same $p$, since the latter would include a common right point. A line shared by H and E must contain the H right point $r\in L$ and project onto the E point $p\in Z$. It exists exactly when $rc h(p)\in L$, equivalently $r^{-1}L=T_p$. At every E incidence I divided all points of $L$ by $r$, normalized them, and checked the resulting set with $p$ against the core and the option selected at $r$. There were zero matches.

This excludes shared lines in every case, including repeated planes. The size is $49216+17595+277=67088$.

## Exact stacked ranks

Every pair meeting in dimension one contributes once at its unique shared point. At a point with counts $g,h,e$ of planes in the three families, the contributions in table order are $\binom g2,gh,ge,\binom h2,he,\binom e2$. The remainder of each family pair total has intersection zero. I used the following partition of all projective points.

* At $(0,r)$ the counts are $0$, $(q-1)(68+1)$ and the number of E lines containing $r$.
* At $(p,0)$ they are $Q$, zero and the number of E triples with left point $p$. Every graph through this point survives, since its kernel includes $p$.
* At $(p,v)$ with $v\ne0$, each of $Q$ choices of $B$ determines $A$. For each external ratio exactly one $B$ attains $v$ because $p$ is outside that kernel. Hence $g=Q-q^3$. Each core row containing $p$ contributes $q$ to $h$. Indeed $v=r(c h(p)+i)$ picks out a unique normalized $r$ and $c\ne0$ for each of the $q$ possible ratios $i/c$, by normalizing $v/(h(p)+i/c)$. For an option selected at $r$, add one when $p\in Z$ and $\langle v\rangle$ is one of the $q$ points of $rT_p$ other than $\langle r\rangle$. The coefficients of $v/r$ in $1,h(p)$ then determine $i,c$ uniquely. Finally $e$ is the indicator of the incidence $(p,\langle v\rangle)$. Each right direction represents $q-1$ nonzero values with the same counts.

The incidence sums for G, H and E were 1033536, 369495 and 5817, respectively, each equal to 21 times the corresponding family size.

| Families | Rank 5 | Rank 6 | All pairs |
|---|---:|---:|---:|
| G–G | 98874720 | 1112208000 | 1211082720 |
| G–H | 67564800 | 798390720 | 865955520 |
| G–E | 868672 | 12764160 | 13632832 |
| H–H | 13229154 | 141554061 | 154783215 |
| H–E | 560403 | 4313412 | 4873815 |
| E–E | 12423 | 25803 | 38226 |
| **Total** | **181110172** | **2069256156** | **2250366328** |

The total equals $\binom{67088}{2}$. Since rank 5 occurs and no rank is smaller, $6-2\dim(U\cap V)$ has minimum 4.

## Cross-check and comparison

The submitted checker returned PASS and agreed on size, both rank totals and the pair total. In a copy I changed only the left point of the second E triple from 49 to 53. Its right line shares point 4 with the first triple, so these planes now share the line generated by $(53,0)$ and $(0,4)$. My checker detected the repeated incidence. I also verified a collision with an H plane at right point 4. The submitted checker returned FAIL at its H–E line test before checking the digest.

The supplied [Bayreuth snapshot dated 2026-03-15](https://web.archive.org/web/20260315055242id_/https://subspacecodes.uni-bayreuth.de/table/4/7/4/3/) matched the recorded digest. Its largest lower bound was 66828 and smallest upper bound was 70993. The witness exceeds that lower bound by 260 and the earlier size 67034 cited in the record by 54, within the upper bound. This verdict covers the saved witness. Current table status and publication priority require separate review.

pass: true
