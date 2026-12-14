# Reproduction

Use Python 3.10 or later, assertions enabled. Run from this directory.

~~~sh
sh verify-it-yourself/run_checks.sh
~~~

Expected output

~~~text
planes 43117203 rank 5 12873180741861 rank 6 916673394971142
all pairs 929546575713003 minimum distance 4
PASS
~~~

The [proof](panel/reproduce.md) covers all pairs by rank classes, without sampling. Only the table extract is distributed here.

Packed vectors have coordinate zero least significant in base q. Prime fields use residues. Orders 4, 8 and 9 use polynomial coefficients in increasing degree modulo z²+z+1, z³+z+1 and z²+1. An extension reduction f means u^m equals the packed polynomial f(u). All indices start at zero. The name color identifies the final choices. Left coordinates use the listed W basis, right coordinates use the quartic polynomial basis. The E triples specify left point and two right rows.


The construction follows [Honold and Kiermaier, §§5–6](https://arxiv.org/pdf/1504.06688#page=17). Let $K=\mathbb F_{q^4}$ and $W$ be its trace-zero three-space. The files named color followed by the field order specify $W$ by its basis. Write $\delta(u,x)=ux^q-u^qx$. From the graphs $x\mapsto ax+bx^q$ on $W$, remove every binomial whose kernel on $K$ is a point outside $W$. There are $q^3(q^4-1)$ deletions. In particular all scalar graphs remain and give a disjoint subcode of size $q^4$.

For each normalized right point $r$ take every core row and the single option named by its select index. Points are normalized at the first nonzero coordinate, then sorted by packed value. A row $a,b,x,y,u$ describes $Z=\langle a,b\rangle\le W$ and

$$x=\delta(u,a)/\delta(a,b),\qquad y=\delta(u,b)/\delta(a,b),\qquad u\notin W.$$

For every nonzero base scalar $c$, include the span of $(a,rcx),(b,rcy),(0,r)$. The remaining rows $p,a,b$ in E add $(p,0),(0,a),(0,b)$.

Rebuild from the saved orbit centers and compare the resulting JSON. Python 3.11 was used for this step. The optional search source shiftset.cpp uses GNU C++17 and OpenMP. The saved center lists make a new search unnecessary.

~~~sh
python3 -B how-we-built-it/singer.py 9 how-we-built-it/pack9.dat replay.json
cmp replay.json object/color9.json
~~~

To stream every matrix, run `python3 -B how-we-built-it/expand.py 9 object/color9.json`. Each line gives three length-seven rows. The output may be large.
