**[Research record](../README.md) › [Lemmas](README.md) › Chapter 4 of 4** · [← Chapter 3](chapter-03.md)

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

**Still open.** (1) Why the Brown partner of $`7!`$ is the largest supersingular prime. The race is not a mechanism. (2) Why the stabilizer is required to contain $`-I`$. Uniqueness given that criterion is already proved. (3) A generating set for $`\mathrm{Co}_0`$ from two-constant maps. (4) Which of the $`1344`$ Fano dictionaries carries Wilson's basis. (5) A map from $`7!`$ to the NMC split between the $`11`$-ray and the silent $`41`$-hub. (6) Why the square distance in 16.3 stops being a pure power of $`3`$ between $`n=24`$ and $`n=32`$.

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

**Open 17.6.** Why the square distance stops is not identified. The stop at $`37`$ is a computed fact inside the limit. No local rule at the prime $`37`$ is claimed.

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

## 24. Supplement, 1 October 2026 (record only; statements in master Supplement 24)

| Item | Grade | Statement |
|---|---|---|
| 24.A1 | Identity | $`M_{11}=23\cdot89`$; the two order-23 irreducibles of degree 11 are the Golay generators |
| 24.A3 | Theorem (cited, Gross–Zagier 1985) | $`p\mid J(d_1,d_2)`$ only if $`p\le D/4`$ and $`p`$ non-split; exponent computed in advance |
| 24.A4 | Computation | first appearances of 1361, 4159; cell primes not enriched (1.30 vs 4.56) |
| 24.1 | Computation | GS density $`40/144`$ is fixed by the choice of $`S_{210}`$ (13 of 14 residues $`\equiv1\bmod3`$) |
| 24.2 | Correction | GS classes are depleted for twins (0.66) and Sophie Germain primes (0.06), not enriched |
| 24.3 | Correction | 71 and 83 are not GS; 71 is not Sophie Germain |
| 24.5 | Correction / Logged | $`(84+\ln2)\varphi=137.036391`$, 2.86 ppm off; near miss only |
| 24.8 | Lemma | $`p,p+16,p+40,p+56`$ all prime forces $`p=3`$ |

## 25. Supplement, 1 October 2026 (record only; statements in master Supplement 25)

Naming: GS$`_+`$ $`=-`$GS (first kind, $`2p+1`$); GS$`_-`$ $`=`$ the original GS (second kind, $`2p-1`$). Unsigned "GS" after this date means GS$`_+`$.

| Item | Grade | Statement |
|---|---|---|
| 25.1 | Lemma | $`r\mapsto-r`$ is an automorphism of $`(\mathbb Z/630)^\times`$; both sets have 40 classes, density $`5/18`$ |
| 25.3 | Identity | primes below 100 in GS$`_+`$: 11, 23, 41, 53, 71, 83 |
| 25.4 | Lemma | 45 classes mod 630 admit $`(p,2p+1)`$; GS$`_+`$ holds 30, GS$`_-`$ holds 1 |
| 25.5 | Prediction (Hardy–Littlewood) | SG ratio GS$`_+`$ $`=26/5`$; share $`2/3`$ |
| 25.6 | Computation | to $`10^7`$: 5.24, share 0.669 |
| 25.8 | Lemma | $`2(-r)+1=-(2r-1)`$: the half-turn swaps the kinds; GS$`_-`$ holds 30 of 45 classes for $`(p,2p-1)`$, observed ratio 5.17 |
| 25.9 | Lemma | doubling depth mod 210 splits 33/7/4/4; chains of length $`\ge4`$ lie in $`\{89,149,179,209\}`$ mod 210, outside both sets |

---

**[Research record](../README.md) › [Lemmas](README.md) › Chapter 4 of 4** · [← Chapter 3](chapter-03.md)
