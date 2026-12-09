**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 4 of 18** · [← Chapter 3](chapter-03.md) · [Chapter 5 →](chapter-05.md)

---

## 16. Supplement, 23 September 2026

Session ledger. Grades as in the master. Not merged into Master 11. The floor is restated at the end so the next pass does not start from the last picture.

**Refuted 16.1 (full-height lanes are the sieve).** On a grid whose width $`W`$ is divisible by $`6`$, a column $`x`$ is composite in every row once the entry exceeds $`3`$, if and only if $`\gcd(x,W)>1`$. For $`W=72`$ that is $`48`$ columns. The $`24`$ live columns are the residues coprime to $`6`$, and $`\varphi(72)=24`$. The repeating block dead, live, dead, dead, dead, live is the sieve of $`2`$ and $`3`$. A prime cannot fall inside a packed composite block, because the block is built only from composite cells. The eighteen $`5\times 5`$ squares seen before packing each crossed a $`3`$-wide lane; largest-first packing gives the lane the space, and those squares do not survive. Not a prime law.

**Computation 16.2 (pairs in the live classes, modulo $`72`$).** Up to $`10^6`$, $`\mathrm{li}(x)/24=3276`$ and the $`24`$ class counts run from $`3234`$ to $`3294`$ (mean $`3271`$). On the $`72\times 70`$ sheet the expectation is $`28.7`$ and the counts run from $`25`$ to $`32`$. Prime pairs at distance $`72g`$, to $`10^6`$, match the Hardy–Littlewood series $`\mathfrak{S}(\{0,72g\})`$:

| $`g`$ | distance | series | observed | predicted |
|---|---|---|---|---|
| $`1`$ | $`72`$ | $`2.641`$ | $`16443`$ | $`16490`$ |
| $`2`$ | $`144`$ | $`2.641`$ | $`16338`$ | $`16490`$ |
| $`3`$ | $`216`$ | $`2.641`$ | $`16431`$ | $`16490`$ |
| $`4`$ | $`288`$ | $`2.641`$ | $`16413`$ | $`16490`$ |
| $`5`$ | $`360`$ | $`3.521`$ | $`21838`$ | $`21987`$ |
| $`6`$ | $`432`$ | $`2.641`$ | $`16305`$ | $`16490`$ |

The jump at $`g=5`$ is $`(5-1)/(5-2)=4/3`$, because $`5\mid 360`$. A model that only uses $`3/\log n`$ misses it ($`18679`$ against $`16443`$ at $`g=1`$). The short vertical runs on the sheet are this series, read too low. Classical. Not a new bias.

**Logged 16.3 ($`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ under a square, then it stops).** For $`n\in\{8,16,24,32\}`$, $`\mathop{\mathrm{lcm}}\nolimits (1..n)=m^2-k^2`$ with $`k^2`$ the distance to the next square.

| $`n`$ | $`m`$ | $`k`$ | reading |
|---|---|---|---|
| $`8`$ | $`29`$ | $`1`$ | $`\mathop{\mathrm{lcm}}\nolimits (1..8)=840`$ |
| $`16`$ | $`849`$ | $`9`$ | $`849=840+9=3\cdot 283`$, and $`283`$ is prime |
| $`24`$ | $`73173`$ | $`243`$ | $`243=3^5`$, so the distance is $`3^{10}`$ |
| $`32`$ | $`12016803`$ | $`1203`$ | $`1203=3\cdot 401`$, and $`401`$ is prime |

The only step with a mechanism is $`8\to 16`$:
```math
(840+9)^2-9^2=840\cdot 858=\mathop{\mathrm{lcm}}\nolimits (1..16),\qquad 858=2\cdot 3\cdot 11\cdot 13.
```
At $`n=48`$ and $`n=64`$ the distance to the nearest square is not a square. Finite run. Not promoted. Why the pure power of $`3`$ breaks between $`24`$ and $`32`$ is open.

**Computation 16.4 (where $`849^2`$ sits).** $`849^2=720801=\mathop{\mathrm{lcm}}\nolimits (1..16)+81`$. Also $`720720=720\cdot 1001=72\cdot 10010`$ and $`10010=10\cdot 1001`$, so the row count $`10010`$ is the side $`1001`$ scaled by the choice of width $`72`$. On the $`720\times 1001`$ rectangle the block covers $`0`$ through $`720719`$; $`849^2`$ is the next row, column $`81`$. $`\gcd(81,720)=9`$, a dead column, because $`849^2=9\cdot 283^2`$. Same fact on width $`72`$: row $`10011`$, column $`9`$.

**Computation 16.5 (Registry 80, exact).** Primes below $`10^7`$ in the $`1152`$ classes coprime to $`5040`$: mean $`576.89`$, minimum $`537`$, maximum $`616`$, spread $`79`$. The seven anchors, off that mean:

| lane | count | off the mean | first prime |
|---|---|---|---|
| $`11`$ | $`603`$ | $`+26.1`$ | $`11`$ |
| $`71`$ | $`590`$ | $`+13.1`$ | $`71`$ |
| $`83`$ | $`584`$ | $`+7.1`$ | $`83`$ |
| $`41`$ | $`572`$ | $`-4.9`$ | $`41`$ |
| $`29`$ | $`567`$ | $`-9.9`$ | $`29`$ |
| $`53`$ | $`556`$ | $`-20.9`$ | $`53`$ |
| $`17`$ | $`552`$ | $`-24.9`$ | $`17`$ |

The lead group $`11,71,83`$ matches the master. The anchor spread is $`51`$, which is the master's "$`\sim 50`$". $`41`$ is only five under the mean. The latest class opens at $`75539`$ (residue $`4979`$). Counted here, a non-residue among $`\{3,5,7,16\}`$ (odd squares modulo $`16`$ are $`1`$ and $`9`$) averages $`1.98`$ on the top $`100`$ classes and $`1.83`$ on the bottom $`100`$. The master recorded $`2.08`$ and $`1.88`$; the direction agrees, and the figure depends on the character. Pearson correlation of that count with the class size is $`0.034`$ over all $`1152`$ classes and $`-0.09`$ on the seven anchors. The master's $`r=-0.49`$ was a different score and is not recomputed here.

$`83`$ is third and is not supersingular. $`11`$ is first and is not the Brown partner of $`7!`$. The race does not feed Open Problem 71. Logged census, sharpened. The open problem stays open.

**Correction 16.6 (the parenthetical in Computation 15.2).** $`41\equiv 9\pmod{16}`$, and $`9`$ has order $`2`$, not $`1`$. $`41\equiv 1\pmod 5`$ only. The idle order-$`4`$ clock is the mod-$`5`$ gear, not both. $`1361\equiv 1`$ modulo $`16`$ and modulo $`5`$. Both residues still have order $`6`$: an order-$`2`$ reading on the mod-$`16`$ clock adds no new prime to $`\mathop{\mathrm{lcm}}\nolimits (2,6,1,2)`$.

**Computation 16.7 (four clocks).** The order in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ is the lcm of the orders on the four gears. Readings $`(\mathrm{mod}\,16,\mathrm{mod}\,9,\mathrm{mod}\,5,\mathrm{mod}\,7)`$, then the order:

| residue | gears | order |
|---|---|---|
| $`11`$ | $`11/4,\ 2/6,\ 1/1,\ 4/3`$ | $`12`$ |
| $`17`$ | $`1/1,\ 8/2,\ 2/4,\ 3/6`$ | $`12`$ |
| $`29`$ | $`13/4,\ 2/6,\ 4/2,\ 1/1`$ | $`12`$ |
| $`41`$ | $`9/2,\ 5/6,\ 1/1,\ 6/2`$ | $`6`$ |
| $`53`$ | $`5/4,\ 8/2,\ 3/4,\ 4/3`$ | $`12`$ |
| $`71`$ | $`7/2,\ 8/2,\ 1/1,\ 1/1`$ | $`2`$ |
| $`83`$ | $`3/4,\ 2/6,\ 3/4,\ 6/2`$ | $`12`$ |
| $`w=1361`$ | $`1/1,\ 2/6,\ 1/1,\ 3/6`$ | $`6`$ |
| $`w^3=881`$ | $`1/1,\ 8/2,\ 1/1,\ 6/2`$ | $`2`$ |
| $`t_0=4159`$ | $`15/2,\ 1/1,\ 4/2,\ 1/1`$ | $`2`$ |
| $`-1=5039`$ | $`15/2,\ 8/2,\ 4/2,\ 6/2`$ | $`2`$ |

$`71`$ squares to $`1`$ on every clock, so $`71^2\equiv 1\pmod{5040}`$. Up to $`10^6`$, after removing $`2,3,5,7`$, the remaining $`78494`$ primes are flat across the legal residues modulo $`9`$, $`5`$, and $`7`$. On modulo $`16`$ the tilt is the ordinary one: residue $`1`$ is $`51`$ short of $`9812`$, and residues $`3`$ and $`15`$ are $`25`$ long. Not a framework deviation.

**Already computed, now pointed at from this ledger.** Lemke Oliver–Soundararajan hour offsets live in the CF lab and in `arith.test.ts`: offset $`0`$ is suppressed, and the three odd offsets exceed the two even ones. Classical, 2016. Identity 15.3, Computation 15.4, Computation 15.5, and Correction 9.1.3 ($`\lambda(720720)=60`$) stand.

**Still open.** (1) Why the Brown partner of $`7!`$ is the largest supersingular prime. The race is not a mechanism. (2) Why the stabilizer is required to contain $`-I`$. Uniqueness given that criterion is already proved. (3) A generating set for $`\mathrm{Co}_0`$ from two-constant maps. (4) Which of the $`1344`$ Fano dictionaries carries Wilson's basis. *(Answered in 20.4: the $`192`$ in one coset.)* (5) A map from $`7!`$ to the NMC split between the $`11`$-ray and the silent $`41`$-hub. (6) Why the square distance in 16.3 stops being a pure power of $`3`$ between $`n=24`$ and $`n=32`$.

**Floor, for the next pass.** Four clocks, exponent $`12`$, $`1152`$ legal readings. Live columns are the sieve of $`2`$ and $`3`$. Pair counts are the Hardy–Littlewood series. Deviations still without a full reason: $`71^2=7!+1`$ as an Ogg fact; the cell offsets past Computation 15.5; the criterion $`-I`$; the lcm run in 16.3.

---

## 17. Supplement, 23 September 2026, floor ledger

Filed from the floor benches the same day. Each row was regenerated before it was written. Grades as in that ledger.

**Theorem 17.1 (seven-smooth neighbors, Størmer–Lehmer).** The primes $`p`$ with $`p^2-1`$ seven-smooth are exactly
```math
2,3,5,7,11,13,17,19,29,31,41,71,97,127,251,449,4801.
```
Lehmer’s form of Størmer’s theorem puts every consecutive $`\{2,3,5,7\}`$-smooth pair among the first $`M=4`$ solutions of the $`15`$ equations $`x^2-2qy^2=1`$, $`q`$ square-free and $`7`$-smooth, $`q\neq 2`$. An odd prime $`p`$ has $`p^2-1`$ seven-smooth exactly when $`p`$ equals such an $`x`$ and both $`(x\pm 1)/2`$ are $`7`$-smooth. That search, rerun here through `lehmerConsecutivePairs(7)`, returns these sixteen odd primes. The even prime is the check $`2^2-1=3`$.

**Identity 17.2.** $`S(5040)`$ is that list with prime powers capped by $`2^4\cdot 3^2\cdot 5\cdot 7`$:
```math
2,3,5,7,11,13,17,19,29,41,71.
```
The six that fail the cap are $`31`$ (excess $`2^5`$), $`97`$ (excess $`2^5\cdot 7^2`$), $`127`$ (excess $`2^7`$), $`251`$ (excess $`5^3`$), $`449`$ (excess $`2^6\cdot 5^2`$), $`4801`$ (excess $`2^6\cdot 5^2\cdot 7^4`$). Nothing outside the seventeen can be added by raising a power of $`2`$, $`3`$, $`5`$, or $`7`$: a higher power is still $`7`$-smooth, and every $`7`$-smooth neighbor is already on the list.

**Logged 17.3.** A named residue lies on the list only when the largest prime factor of $`p^2-1`$ allows it. Bound $`7`$ contains $`41`$ and $`71`$, and does not contain $`53`$, $`83`$, $`881`$, $`1361`$, or $`4159`$. Bound $`11`$ adds $`881`$. Bound $`13`$ adds $`53`$ and $`4159`$. The same factor sends $`83`$ to smoothness $`41`$ and $`1361`$ to smoothness $`227`$. No Pell search is required at those two bounds, and no map from the cell offsets is claimed.

**Correction 17.4 (of Computation 16.3).** The square distance from $`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ up to the next square is not a pure power of $`3`$. The sample $`n=8,16,24,32`$ read $`k=1,9,243,1203`$. On the full jump list the pure powers of $`3`$ are only $`n=8`$ ($`k=1`$), $`n=9`$ ($`k=9`$), $`n=16`$ ($`k=9`$), and $`n=23`$ ($`k=243`$). Other jumps where the distance is nevertheless a square: $`n=4,5`$ ($`k=2`$); $`n=11`$ ($`k=13`$); $`n=13`$ ($`k=29`$); $`n=17`$ ($`k=69=3\cdot 23`$); $`n=25`$ ($`k=181`$); $`n=27`$ ($`k=653`$); $`n=29`$ ($`k=1236=2^2\cdot 3\cdot 103`$); $`n=31`$ ($`k=1613`$); $`n=32`$ ($`k=1203=3\cdot 401`$). The $`8\to 16`$ shift by $`9`$ stands. The $`3`$-power reading was the sample. Open item (6) of Supplement 16 is retired.

**Census 17.5.** The square distance stops at $`n=36`$, through the limit $`n=4000`$. From $`n=37`$ through $`4000`$ it is not a square. $`\mathop{\mathrm{lcm}}\nolimits `$ is constant between prime powers, so $`n=33,34,35,36`$ repeat the gap at $`n=32`$, and $`37`$ is the first prime that moves it. This does not say the gap never returns past $`4000`$.

**Open 17.6.** Why the square distance stops is not identified. The stop at $`37`$ is a computed fact inside the limit. No local rule at the prime $`37`$ is claimed. (Logged 49.1 gives a heuristic explanation: it is a Brocard-type problem, and no local rule is expected.)

**Theorem 17.7.** Two primes in $`(n/2,n]`$ make the kernel $`K_n`$ composite. Such a prime has valuation $`1`$ in $`n!`$, so it divides $`K_n`$. Two of them divide the square-free kernel. A prime kernel can occur only for those $`n`$ where $`(n/2,n]`$ contains at most one prime, and even then only if every smaller valuation is even.

**Theorem 17.8.** $`K_n`$ is prime if and only if $`n\in\{2,6,10\}`$, with $`K_2=2`$, $`K_6=5`$, $`K_{10}=7`$. For $`n\ge 50`$, Nagura (1952) gives a prime in $`(x,6x/5)`$ whenever $`x\ge 25`$; at $`x=n/2`$ and at $`x=3n/5`$ the two primes are distinct and both lie in $`(n/2,n]`$. Nagura is cited, not reproved. For $`11\le n\le 49`$ the same count was checked by sieve: every such $`n`$ has two primes in the half-interval. Among $`n\le 10`$ the half-interval is thin only at $`1,2,4,6,10`$, and the valuations leave a prime kernel only at $`2,6,10`$.

**Theorem 17.9.** A prime $`x`$-coordinate of $`x^2-5040 y^2=1`$ can occur only at a power-of-two index. Write $`x_k+y_k\sqrt{5040}=(71+\sqrt{5040})^k`$, so $`x_0=1`$, $`x_1=71`$, and $`x_{k+1}=142 x_k-x_{k-1}`$. Then $`x_d\mid x_n`$ whenever $`d\mid n`$ and $`n/d`$ is odd. If $`k=2^a\cdot m`$ with $`m>1`$ odd, $`d=2^a`$ gives $`1<x_d<x_k`$, so $`x_k`$ is composite. If $`k>1`$ is odd, $`71\mid x_k`$.

**Census 17.10.** The only prime $`x`$-coordinate through $`k=256`$ is $`x_1=71`$. Checked factors: $`k=2`$ is $`17\cdot 593`$; $`k=4`$ is $`97\cdot 383\cdot 5471`$; $`k=8`$ is $`641\cdot 32833\cdot 3925869377`$; $`k=32`$ is divisible by $`257`$ (cofactor $`67`$ digits); $`k=64`$ by $`348671`$ (cofactor $`132`$ digits); $`k=128`$ by $`73727`$ (cofactor $`271`$ digits). A base-$`2`$ Miller–Rabin witness proves $`x_{16}`$ and $`x_{256}`$ composite. These are Pell solutions with $`y_k>1`$ for $`k>1`$. They are not further solutions of $`7!+1=m^2`$, which is the case $`y=1`$, index $`k=1`$.

---

## 18. Supplement, 24 September 2026

The two counts were already in the explorer. The quotient was not. The square-distance census was already Census 17.5. The factor-pair form was not.

**Identity 18.1.** Let $`A(N)`$ be the number of residues modulo $`N`$ coprime to $`N`$ at both $`x`$ and $`x+2`$. For $`7\le n\le 10`$ the primes dividing $`n!`$ are exactly $`\{2,3,5,7\}`$, so the ratios do not depend on the exponents:
```math
\frac{\varphi(n!)}{n!}=\frac{8}{35},\qquad \frac{A(n!)}{n!}=\frac{1}{14}.
```
Hence $`n!\cdot 4!/\varphi(n!)=7\#/2=105`$ and $`10\bigl(\varphi(n!)+A(n!)\bigr)=3\cdot n!`$. On $`11\le n\le 12`$ the extra prime is $`11`$ and $`(\varphi+A)/n!=41/154`$. At $`n=13`$ the ratio is $`69/286`$.

**Identity 18.2.** $`72=3\times 4!`$. Then $`16\times 72=1152=\varphi(5040)`$ and $`5\times 72=360=A(5040)`$. Also $`7\times 71=497`$, $`7\times 72=504`$, $`7\times 73=511`$, and $`10\times 504=5040`$. And $`111=3\times 37`$, so $`7\times 111=777`$. These are products. No map is claimed.

**Identity 18.3.** Let $`L=\mathop{\mathrm{lcm}}\nolimits (1..n)`$ for $`n\ge 4`$, so $`4\mid L`$, and let $`c=\lceil\sqrt{L}\rceil`$. Write $`M=L/4`$. Then $`c^2-L`$ is a square if and only if some positive integers $`a,b`$ satisfy $`ab=M`$ and $`a+b=c`$. In that case $`c^2-L=(b-a)^2`$, and the $`k`$ of Census 17.5 is $`\lvert b-a\rvert`$.

*Proof.* If $`a+b=c`$ and $`ab=L/4`$, then $`(b-a)^2=(a+b)^2-4ab=c^2-L`$. Conversely if $`c^2-L=y^2`$, squares modulo $`4`$ force $`c`$ and $`y`$ both even or both odd, so $`a=(c-y)/2`$ and $`b=(c+y)/2`$ are integers, $`a+b=c`$, and $`ab=L/4`$.

**Computation 18.4.** On $`4\le n\le 40`$ the distance is a square exactly when the closest factor pair sums to $`c`$. At $`n=37`$, $`L=5342931457063200`$, $`c=73095359`$, and the closest pair is $`36538425+36556936=c+2`$. The miss is $`+2`$. The same $`L`$ runs through $`n=40`$. This is the factor-pair form of Open 17.6. It does not say why the miss is $`2`$, and it does not extend Census 17.5 past $`4000`$. Open 17.6 stays open.




---

## 19. Supplement, 29 September 2026

Independent regeneration of the Master 10 certificates that the explorer does not recompute (§14: "Golay, Steiner, Leech, octavian $`E_8`$, MOG, transfer"), and of Supplements 16–18. Everything below was rebuilt from definitions in Python (exact rational arithmetic for the octonions). No registry status is regraded; where a statement needs widening it is filed as a Correction.

**Correction 19.1 (front matter, PARI one-liners).** The front matter called `quadunit(4*core(n!))` a unit of the maximal order and recommended `contfrac(sqrt(n!))` for the period. Discriminant $`4K_n`$ gives the order $`\mathbb{Z}[\sqrt{K_n}]`$, which is not maximal when $`K_n\equiv 1\pmod 4`$ (Remark 3.3), and `contfrac(sqrt(n!))` is floating (Appendix P, item 1). The front matter now agrees with Appendix P.

**Computation 19.2 (Supplements 16 and 18, regenerated).** Lane race below $`10^7`$: mean $`576.89`$, minimum $`537`$, maximum $`616`$, anchors $`603,590,584,572,567,556,552`$, latest class opens at $`75539`$ (residue $`4979`$). Pairs at distance $`72g`$ below $`10^6`$: $`16443,16338,16431,16413,21838,16305`$. Identity 18.1: $`\varphi/n!=8/35`$, $`A/n!=1/14`$ and $`10(\varphi+A)=3\,n!`$ exactly on $`7\le n\le 10`$; $`41/154`$ at $`n=11,12`$; $`69/286`$ at $`n=13`$; $`A(5040)=360`$. Identity 18.3 matches the square-gap census at every $`4\le n\le 40`$; the miss at $`n=37`$ is $`+2`$. All exact.

**Remark 19.3 (Identity 18.3, "closest").** Any factor pair $`ab=L/4`$ has $`a+b\ge 2\sqrt{L/4}=\sqrt L`$, so $`a+b\ge c`$. A pair with $`a+b=c`$ is therefore automatically the closest pair. The word "closest" in Computation 18.4 needs no separate check.

**Computation 19.4 (octavian ring, Registry 18–20).** Basis $`1=i_\infty,i_0,\ldots,i_6`$, $`i_ti_{t+1}=i_{t+3}`$ (Wilson). $`L`$ spanned by the $`112`$ vectors $`\pm i_t\pm i_u`$ and the $`128`$ vectors $`\tfrac12(\pm1\pm i_0\pm\cdots\pm i_6)`$ with an odd number of minus signs; $`A=\tfrac12(1+i_0)L`$. Then $`A`$ has $`240`$ units, all of norm $`1`$, and all $`57600`$ products of units are units (zero closure failures). Unit orders: $`1`$ (one), $`2`$ (one, $`-1`$), $`3`$ ($`56`$), $`4`$ ($`126`$), $`6`$ ($`56`$). No order $`12`$: Registry 20 stands. Right multiplication by each of the $`56`$ order-$`6`$ units splits the $`240`$ units into forty $`6`$-cycles: Registry 19 stands.

Note for the record: the naive assignment of the $`240`$ $`E_8`$ roots as octonions, without the twist by $`\tfrac12(1+i_0)`$, is not closed (Kirmse's mistake, Coxeter 1946; Conway–Smith 2003). The registry's construction is the twisted one and is closed.

**Computation 19.5 (Registry 21).** Over all $`57600`$ pairs $`(a,b)`$ of units, $`x\mapsto (xa)b`$ has order $`1,2,3,4,6`$ with counts $`240,240,13440,30240,13440`$. Never $`12`$. Registry 21 stands.

**Correction 19.6 (Registry 22, widened).** Bimultiplication $`x\mapsto axb`$ reaches order $`12`$ on $`34272`$ of the $`57600`$ pairs (the same count for $`(ax)b`$ and $`a(xb)`$). The characteristic polynomials of the order-$`12`$ maps fall in five classes, not one:

| characteristic polynomial | pairs |
|---|--:|
| $`\Phi_4^2\Phi_{12}`$ | $`16128`$ |
| $`\Phi_3^2\Phi_{12}`$ | $`6048`$ |
| $`\Phi_6^2\Phi_{12}`$ | $`6048`$ |
| $`\Phi_1^2\Phi_4^2\Phi_3`$ | $`3024`$ |
| $`\Phi_2^2\Phi_4^2\Phi_6`$ | $`3024`$ |

The class named in Registry 22 is real. It is not the only one, and not the largest. The largest is $`\Phi_4^2\Phi_{12}`$.

**Computation 19.7 (Registry 23).** For all $`56`$ order-$`6`$ units $`h`$, $`R_h`$ has characteristic polynomial $`\Phi_6^4`$, the characteristic polynomial of $`c^5`$ for a Coxeter element $`c`$ of $`W(E_8)`$ ($`h=30`$, exponents $`1,7,11,13,17,19,23,29`$). Each $`R_h`$ has a $`\zeta_6`$-eigenvector orthogonal to none of the $`240`$ roots, so $`R_h`$ is $`\zeta_6`$-regular. $`R_h`$ preserves $`A`$, hence lies in $`\mathrm{Aut}(E_8)=W(E_8)`$. Springer: regular elements of the same order are conjugate. Registry 23 stands.

**Not regenerated.** Registry 24 (the title does not fix a checkable statement). Registry 32 (the invalid matrix is not in this file). Registry 63–66 (Wilson's dictionary and the $`1344`$ transfer count).

**Computation 19.8 (Registry 27–28, 45–46).** Hexacode $`\{(a,b,c,\varphi(1),\varphi(\omega),\varphi(\bar\omega))\}`$ with $`\varphi(x)=ax^2+bx+c`$ over $`\mathbb{F}_4`$: $`64`$ words, linear, weights $`0^1\,4^{45}\,6^{18}`$, minimum weight $`4`$. MOG: $`4\times 6`$ array, rows labelled $`0,1,\omega,\bar\omega`$; a set is a Golay word iff every column and the top row have one common parity and the column scores form a hexacode word. That rule gives $`4096`$ words, $`\mathrm{GF}(2)`$-rank $`12`$, weight enumerator $`1+759x^8+2576x^{12}+759x^{16}+x^{24}`$. The cyclic construction (generator $`x^{11}+x^{10}+x^6+x^5+x^4+x^2+1`$, extended by parity) gives the same enumerator. The $`759`$ octads cover each of the $`\binom{24}{5}=42504`$ five-sets exactly once: $`S(5,8,24)`$.

**Computation 19.9 (Registry 44).** In the Hurwitz order, $`0,1,\omega,\bar\omega`$ with $`\omega=\tfrac12(-1+i+j+k)`$ are distinct modulo $`(1+i)`$. $`\omega^2\equiv\bar\omega`$, $`\omega\bar\omega\equiv 1`$, $`\omega+\bar\omega\equiv 1`$, $`\omega^3\equiv 1`$. The $`24`$ Hurwitz units fall $`8,8,8`$ on $`1,\omega,\bar\omega`$. So $`H/(1+i)H\cong\mathbb{F}_4`$ with generator $`\omega`$.

**Computation 19.10 (Registry 30, 47).** Minimal vectors of the Leech lattice (scaled by $`\sqrt8`$, norm $`32`$), built from the MOG code: $`97152`$ of shape $`(\pm2^8,0^{16})`$, $`98304`$ of shape $`(\mp3,\pm1^{23})`$, $`1104`$ of shape $`(\pm4^2,0^{22})`$. Total $`196560=39\cdot 7!`$, all distinct, all norm $`32`$, all pass the Conway–Sloane membership test. Sampled inner products lie in $`\{0,\pm8,\pm16\}`$; sampled sums lie in the lattice. On $`20000`$ random pairs, two minimal vectors are congruent modulo $`2\Lambda`$ only when $`w=\pm v`$, consistent with the $`98280`$ classes of $`\Lambda/2\Lambda`$ that carry minimal vectors.

**Computation 19.11 (Registry 25, 26, 31).** Direct count of $`E_8`$ vectors of norm $`2,4,6`$: $`240,2160,6720=240\sigma_3(n)`$. $`D_4`$ vectors of norm $`2n`$, $`n=1..5`$: $`24,24,96,24,144=24\,\sigma(\text{odd part of }n)`$. $`E_4^3-720\Delta=1+0q+196560q^2+16773120q^3+398034000q^4`$. $`j=E_4^3/\Delta=q^{-1}+744+196884q+21493760q^2`$, and $`196884=196560+324=196883+1`$. Registry 29, $`\lvert M_{24}\rvert=2^{10}3^3\cdot5\cdot7\cdot11\cdot23`$, is cited, not computed.

**Floor, for the next pass.** The Master 10 certificates 18–23, 25–31, 44–47 regenerate. One widening (19.6). Still not regenerated: 24, 32, 63–66.
---

## 20. Supplement, 29 September 2026, second pass

Continuation of Supplement 19. Every row below was rebuilt from definitions. Master 11 statuses in §R are copied, not regraded; the new column in §R points each tested entry to the row here or in Supplement 19.

**Correction 20.1 (Registry 32, scope; superseded by 22.1.2).** A pure double circulant $`[I_{12}\mid C]`$, with $`C`$ the $`12\times 12`$ circulant of one row, *can* generate the Golay code. Among all $`12`$-bit first rows, $`24`$ give minimum weight $`8`$ and hence the Golay code (all of row weight $`7`$; for example $`000101111011`$). The bordered circulant $`\left(\begin{smallmatrix}0&\mathbf 1^T\\ \mathbf 1&A\end{smallmatrix}\right)`$, $`A`$ the $`11\times 11`$ circulant of $`\{0\}\cup\mathrm{QR}(11)`$ (row $`11011100010`$), gives the Golay enumerator; the same border on $`J-A`$ does not (minimum weight $`7`$). Registry 32 holds for the specific matrix it names. It does not hold as a claim that no circulating systematic form exists. The matrix behind "(179)" is not in this file and was not regenerated.

**Correction 20.2 (Registry 10, 24, 158: the $`1152`$ coincidence).** $`W(F_4)`$ was generated from the $`48`$ root reflections: $`1152`$ elements, non-abelian. Element orders:

| order | 1 | 2 | 3 | 4 | 6 | 8 | 12 |
|---|--:|--:|--:|--:|--:|--:|--:|
| $`W(F_4)`$ | 1 | 139 | 80 | 228 | 464 | 144 | 96 |
| $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ | 1 | 31 | 8 | 96 | 248 | — | 768 |

The integer equality $`\varphi(5040)=\lvert W(F_4)\rvert=1152`$ is a theorem (Registry 10 stands as an identity of integers). The groups are not isomorphic: one is abelian of exponent $`12`$, the other is non-abelian with elements of order $`8`$. Registry 158's "equality open" is closed in the negative for any group isomorphism; what could remain open is a non-isomorphic map, and none is proposed. Registry 24 ("does not lift to $`E_8`$") is moot at the group level, since the identification already fails at $`F_4`$.

**Computation 20.3 (Registry 12).** Right multiplication by $`q_H=\tfrac12(1+i+j+k)`$ has order $`6`$, lies in the generated $`W(F_4)`$, maps the $`48`$ $`F_4`$ roots to themselves, and splits them into eight $`6`$-cycles. Stands.

**Computation 20.4 (Registry 54, 63–65; Open item (4) of Supplement 16).** The Cayley–Dickson table $`(a,b)(c,d)=(ac-\bar d b,\ da+b\bar c)`$ has triples $`\{123,145,167,246,257,347,356\}`$. Signed permutations of the seven imaginary units carrying it onto Wilson's $`i_ti_{t+1}=i_{t+3}`$: exactly $`1344=2^6\cdot 21=8\cdot 168`$ (Registry 63, 64 stand). Wilson's table has the same number of signed-permutation automorphisms, so the dictionaries form one coset of a group of order $`1344`$. All $`1344`$ preserve the lattice $`L`$. Only $`192`$ preserve the ring $`A=\tfrac12(1+i_0)L`$. The $`1344`$ carry $`A`$ to exactly $`7`$ distinct images, each a closed ring: the seven maximal integral octonion orders. So a dictionary picked at random carries the ring, and anything defined through it, with probability $`1/7`$. That is the content of Registry 65, now quantified, and it answers Open item (4): the dictionaries that carry Wilson's basis *as a ring* are one coset of $`192`$, not one dictionary. Registry 54: $`(x\bar u)u=x`$ holds for all $`240`$ units $`u`$ against a random sample of $`x`$.

**Computation 20.5 (Registry 52, 53).** Octonionic Leech lattice, $`N(x,y,z)=\tfrac12(x\bar x+y\bar y+z\bar z)`$, $`x,y,z\in L`$. The conjugation bars matter:

| pair sums $`x+y,\ldots`$ in | triple $`x+y+z`$ in | norm 2 | norm 3 | norm 4 | norm 6 |
|---|---|--:|--:|--:|--:|
| $`Ls`$ | $`L\bar s`$ | 0 | 0 | 196560 | 16773120 |
| $`L\bar s`$ | $`Ls`$ | 0 | 0 | 196560 | 16773120 |
| $`Ls`$ | $`Ls`$ | 720 | 0 | 179280 | 16954560 |
| $`L\bar s`$ | $`L\bar s`$ | 720 | 0 | 179280 | 16954560 |

Only opposite conjugates on the two conditions give the Leech lattice (theta $`1+196560q^2+16773120q^3`$, Computation 19.11). A transcription with the same bar on both is $`E_8\oplus E_8\oplus E_8`$, with $`720`$ vectors of norm $`2`$ (Proposition 26.8). The $`196560`$ minimal vectors were materialized. Diagonal maps $`(x,y,z)\mapsto(xu,yu,zu)`$ and $`(ux,uy,uz)`$, over all $`1136`$ integral unit candidates ($`\pm1,\pm i_t`$, and every $`\tfrac12(\pm e_a\pm e_b\pm e_c\pm e_d)`$): only $`u=\pm1`$ preserves $`\Lambda_{\mathbb O}`$, on either side. Registry 53 stands. Registry 66 (native generators) was not regenerated: the generators are not in this file.

**Computation 20.6 (Registry 55).** Icosian ring: $`120`$ units, $`\mathbb{Z}`$-rank $`8`$. Write $`N(x)=a+b\varphi`$. The forms $`a+b`$ (which is $`x+y`$ for $`N=x+y\sqrt5`$, the standard golden form) and its Galois twin $`a`$ ($`=x-y`$) are both positive definite, even and unimodular on the icosian ring, hence $`E_8`$. The field trace $`2a+b`$ is even and positive definite but has determinant $`625`$: not $`E_8`$. The forms $`b`$ and $`a-b`$ are unimodular but indefinite. Registry 55 stands.

**Computation 20.7 (Registry 41–43, 57, 62).** $`\pi(5040)=240`$. On $`2\le n\le 3100`$, $`\pi(n)=n`$ exactly at $`24,120,600,3000`$, and $`\pi(15000)=15000`$. No Wall–Sun–Sun prime below $`10^6`$ ($`F_{p-(p/5)}\bmod p^2`$ by fast doubling). $`\varphi(720720)=138240`$. $`196884=2^2\cdot 3^3\cdot 1823`$, $`1823`$ prime. All stand.

**Computation 20.8 (Registry 17, 33, 38, 48–50, 89).** Genus of $`X_0(p)^+`$ from $`g=\tfrac12(g_0+1)-\tfrac14\nu`$, $`\nu=h(-4p)`$ (plus $`h(-p)`$ when $`p\equiv 3\pmod 4`$), class numbers by reduced forms. Genus $`0`$ on $`p<300`$: exactly the $`15`$ supersingular primes. Genus $`1`$: $`37,43,53,61,79,83,89,101,131`$, so $`53`$ and $`83`$ have genus $`1`$ (Registry 49). Genus $`2`$: $`67,73,103,107,167,191`$. $`X_0(97)^+`$ has genus $`3`$ (Registry 50's refutation stands). Euler-lucky primes $`x^2+x+p`$, $`0\le x\le p-2`$: exactly $`2,3,5,11,17,41`$ below $`200`$; $`4p-1`$ runs through the Heegner numbers $`7,11,19,43,67,163`$, and the three largest belong to $`11,17,41`$ (Registry 38). $`196883=47\cdot 59\cdot 71`$; $`e^{\pi\sqrt{163}}=640320^3+744-7.4999\ldots\times10^{-13}`$ to $`50`$ digits.

**Still not regenerated at this pass.** Registry 16, 60, 61, 35, 37 and the scope of 32 and 66: all taken up in Supplement 21 once the working notes were supplied.

**Floor, for the next pass.** Of the Master 10 certificates, every entry whose statement can be read off its title now regenerates, with two widenings (19.6, 20.1) and one closure (20.2: $`1152`$ is an integer coincidence, not a group identification).

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 4 of 18** · [← Chapter 3](chapter-03.md) · [Chapter 5 →](chapter-05.md)
