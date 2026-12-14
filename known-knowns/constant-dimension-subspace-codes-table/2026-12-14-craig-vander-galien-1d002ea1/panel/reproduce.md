context: fresh native Codex subagent, internal reproduction review

# Reproduction of $A_5(7,4;3)\ge 394983$

The saved object specifies **394983 distinct planes with minimum subspace distance 4**. The proof and exact counts below cover all 78005587653 unordered pairs. The claim level is candidate.

Object **color5.json** has SHA-256 `1d002ea16c6021297665dfc7398e3d5e1a1ea0c0537779a99dab72969fe7387c`.

## Criterion and arithmetic

The geometric criterion in the claim reads

> Bring each generator matrix to reduced row echelon form over F_q (q prime: integers mod q; q = 4, 8, 9: an explicit field table), assert rank k and distinctness, and for every pair compute dim(U cap W) = 2k - rank([U;W]) <= k - d/2.

Here $n=7$, $k=3$, $d=4$ and $q=5$. Thus two different planes may share a point (vector dimension one) but cannot share a line (vector dimension two). The stacked rank must be 5 or 6. I wrote and ran a checker from this definition and the saved construction before reading the supplied checker. It works with formulas for the reduced matrices and finite sets of projective points.

Write $F=\mathbb F_q$ and $Q=q^4=625$. I used residues modulo 5. I tabulated addition and multiplication, verifying that every nonzero multiplier permutes $F$. For the right coordinates I used the quartic quotient with $t^4=f(t)$, where the packed value of $f$ is 2. Base-$q$ digit $i$ is the coefficient of $t^i$, starting at zero. Successive multiplication by packed element 30 from 1 visited all 624 nonzero residues once and returned to 1. Every nonzero residue therefore has an inverse, proving that the quotient is a field $K$. The elements fixed by $v\mapsto v^q$ were precisely $F$.

The 125 linear combinations of the listed basis [5, 25, 125] were distinct and exactly the zeros of $v+v^q+v^{q^2}+v^{q^3}$ in $K$. Call this three-space $W$. I used the listed basis to convert left coordinates into $W$ for multiplication. A point is represented by scaling the first nonzero coordinate to 1. This gave 31 left and 156 right points. Right points in increasing packed order index the zero-based selections.

## Three families and their reduced matrices

The construction uses the extension of Honold and Kiermaier, §§5–6, arXiv 1504.06688. Work in $W\oplus K$ with left coordinates first. All spans and dimensions are over $F$.

**G, retained graphs.** Each map $v\mapsto Av+Bv^q$ for $A,B\in K$ gives a reduced matrix with left block $I_3$ and right rows given by its values on the basis. A nonzero such map has kernel dimension at most one. If $B=0$ it is injective. If $B\ne0$, every nonzero root satisfies $v^q/v=-A/B$, so the ratio of any two such roots is fixed by the $q$-power map and belongs to $F$. In particular distinct maps agree on at most a point of $W$. This proves the G–G bound and uniqueness of extension from a line in $W$ whenever an extension of this form exists.

A point $\langle u\rangle$ outside $W$ is a kernel exactly for $B\ne0$ and $A/B=-u^q/u$. The 156 right points include 31 in $W$, leaving $q^3=125$ external points. Their computed ratios were distinct and nonzero. Removing $q^3(Q-1)=78000$ graphs leaves $|G|=Q^2-q^3(Q-1)=312625$. All $Q$ scalar graphs with $B=0$ remain and intersect one another only at zero.

**H, planes meeting the right space in a point.** I checked all 130 core rows and 25 option rows. For each $(a,b,x,y,u)$ the left pair was in reduced echelon form, $u\notin W$, and, writing $Z=\langle a,b\rangle$ and $\delta(u,v)=uv^q-u^qv$, the following identities held in $K$.

$$D=\delta(a,b)\ne0,\qquad Dx=\delta(u,a),\qquad Dy=\delta(u,b).$$

For each normalized right $r$ use the core and exactly one option. All 156 indices were in range and used 12 different options. Put $h(v)=\delta(u,v)/D$ on $Z$. For each $c\in F^\times$ the rows are $(a,rcx),(b,rcy),(0,r)$. With $j$ the leading coordinate of $r$, replace each of the first two right blocks $v$ by $v-v_jr$. This clears the third pivot while retaining the two left pivots, giving rank three in reduced form for every $r,c$. I checked this linear operation on the quartic basis for every $r$. Thus the proposed H count is $(Q-1)(130+1)=81744$.

**E, planes meeting the right space in a line.** The 614 triples $(p,a,b)$ gave normalized left $p$ and reduced right pairs $(a,b)$. The rows $(p,0),(0,a),(0,b)$ are already reduced with three pivots. Write $L=\langle a,b\rangle$. A graph contains no right point, so its intersection with E projects injectively into $\langle p\rangle$. This settles G–E.

## Exhausting the remaining possible shared lines

**G–H and H–H with different right points.** A line also contained in a graph must project injectively onto $Z$, since the graph contains no right point. Every such line in an H plane has a unique graph basis over $a,b$ with right values $r(cx+i),r(cy+j)$ for $i,j\in F$. By alternation and bilinearity the corresponding map is

$$v\longmapsto (r/D)\delta(w,v),\qquad w=cu+ja-ib.$$

This extends to a binomial on $K$ with kernel $\langle w\rangle$ outside $W$, so uniqueness of extension excludes every retained graph. As a finite check I enumerated $u+Z$ for every row, verifying both basis identities and obtaining 3875 distinct pairs $(Z,\langle w\rangle)$ at $c=1$. Scaling by $c$ permutes the offsets after projective normalization.

A line shared by H planes with different right points has no right point. Its projection must equal both left lines $Z$. If the other basis has determinant $\lambda\in F^\times$ relative to the first, then $D'=\lambda D$. Both extensions must agree, hence $w'=\mu w$ for $\mu\in F^\times$ by equality of kernels. Equality of the $v^q$ coefficients gives $rw/D=r'w'/D'$, forcing $r'/r=\lambda/\mu\in F^\times$. This contradicts distinct normalized right points.

**H–H with the same right point.** A second common point would give a shared line through $(0,r)$ projecting to some normalized $p\in Z$. Over $p$ the right values divided by $r$ form $c h(p)+F$. I represented $T_p=\langle 1,h(p)\rangle$ by its complete set of points. For any proposed basis $s,t$ this set is obtained by normalizing $t$ and all $s+\alpha t$ for $\alpha\in F$ and requiring $q+1$ distinct nonzero results. Every $T_p$ passed, so $h(p)\notin F$ and distinct $c$ give disjoint cosets. Different rows could share a coset only if their $(p,T_p)$ agreed. The 780 core pairs were all distinct. All 936 selected pairs, checked at their respective $r$, avoided the core. Only one option occurs at any given $r$.

**E–E and H–E.** The right lines $L$ were all distinct. All 3684 incidences $(p,r)$ for $r\in L$ were distinct too. Thus two E planes cannot share a right line or a line projecting to the same $p$, since the latter would include a common right point. A line shared by H and E must contain the H right point $r\in L$ and project onto the E point $p\in Z$. It exists exactly when $rc h(p)\in L$, equivalently $r^{-1}L=T_p$. At every E incidence I divided all points of $L$ by $r$, normalized them, and checked the resulting set with $p$ against the core and the option selected at $r$. There were zero matches.

This excludes shared lines in every case, including repeated planes. The size is $312625+81744+614=394983$.

## Exact stacked ranks

Every pair meeting in dimension one contributes once at its unique shared point. At a point with counts $g,h,e$ of planes in the three families, the contributions in table order are $\binom g2,gh,ge,\binom h2,he,\binom e2$. The remainder of each family pair total has intersection zero. I used the following partition of all projective points.

* At $(0,r)$ the counts are $0$, $(q-1)(130+1)$ and the number of E lines containing $r$.
* At $(p,0)$ they are $Q$, zero and the number of E triples with left point $p$. Every graph through this point survives, since its kernel includes $p$.
* At $(p,v)$ with $v\ne0$, each of $Q$ choices of $B$ determines $A$. For each external ratio exactly one $B$ attains $v$ because $p$ is outside that kernel. Hence $g=Q-q^3$. Each core row containing $p$ contributes $q$ to $h$. Indeed $v=r(c h(p)+i)$ picks out a unique normalized $r$ and $c\ne0$ for each of the $q$ possible ratios $i/c$, by normalizing $v/(h(p)+i/c)$. For an option selected at $r$, add one when $p\in Z$ and $\langle v\rangle$ is one of the $q$ points of $rT_p$ other than $\langle r\rangle$. The coefficients of $v/r$ in $1,h(p)$ then determine $i,c$ uniquely. Finally $e$ is the indicator of the incidence $(p,\langle v\rangle)$. Each right direction represents $q-1$ nonzero values with the same counts.

The incidence sums for G, H and E were 9691375, 2534064 and 19034, respectively, each equal to 31 times the corresponding family size.

| Families | Rank 5 | Rank 6 | All pairs |
|---|---:|---:|---:|
| G–G | 2419209000 | 46447830000 | 48867039000 |
| G–H | 1226160000 | 24329058000 | 25555218000 |
| G–E | 7751750 | 184200000 | 191951750 |
| H–H | 175782564 | 3165217332 | 3340999896 |
| H–E | 3801332 | 46389484 | 50190816 |
| E–E | 47813 | 140378 | 188191 |
| **Total** | **3832752459** | **74172835194** | **78005587653** |

The total equals $\binom{394983}{2}$. Since rank 5 occurs and no rank is smaller, $6-2\dim(U\cap V)$ has minimum 4.

## Cross-check and comparison

The submitted checker returned PASS and agreed on size, both rank totals and the pair total. In a copy I changed only the left point of the second E triple from 51 to 61. Its right line shares point 5 with the first triple, so these planes now share the line generated by $(61,0)$ and $(0,5)$. My checker detected the repeated incidence. I also verified a collision with an H plane at right point 5. The submitted checker returned FAIL at its H–E line test before checking the digest.

The supplied [Bayreuth snapshot dated 2025-10-07](https://web.archive.org/web/20251007000145id_/http://subspacecodes.uni-bayreuth.de/table/5/7/4/3/) matched the recorded digest. Its largest lower bound was 394395 and smallest upper bound was 410151. The witness exceeds that lower bound by 588 and the earlier size 394815 cited in the record by 168, within the upper bound. This verdict covers the saved witness. Current table status and publication priority require separate review.

pass: true
