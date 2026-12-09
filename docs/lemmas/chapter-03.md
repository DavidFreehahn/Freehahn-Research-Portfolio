**[Research record](../README.md) › [Lemmas](README.md) › Chapter 3 of 4** · [← Chapter 2](chapter-02.md) · [Chapter 4 →](chapter-04.md)

---

## 9. Identities on 5040 used by the instrument

These are definitions or direct computations, not Brocard lemmas.

**Identity 9.1.** $`7! = 5040 = 2^4\cdot 3^2\cdot 5\cdot 7`$. $`\varphi(5040)=1152`$. $`\lambda(5040)=12`$. $`5040 = 16\cdot 9\cdot 5\cdot 7`$ (pairwise coprime). By CRT,

```math
\mathbb{Z}/5040\mathbb{Z} \cong \mathbb{Z}/16\mathbb{Z} \times \mathbb{Z}/9\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z} \times \mathbb{Z}/7\mathbb{Z}.
```

Carmichael $`\lambda`$ is the exponent of $`(\mathbb{Z}/n\mathbb{Z})^\times`$: $`\lambda(p^k)=\varphi(p^k)`$ except $`\lambda(2^k)=2^{k-2}`$ for $`k\ge 3`$, and $`\lambda`$ of a product is the lcm of the pieces. Thus

```math
\lambda(5040)=\mathrm{lcm}\bigl(\lambda(16),\lambda(9),\lambda(5),\lambda(7)\bigr)=\mathrm{lcm}(4,6,4,6)=12.
```

Every $`a`$ coprime to $`5040`$ satisfies $`a^{12}\equiv 1\pmod{5040}`$. Distinct from Carmichael *numbers* (composite $`n`$ with $`\lambda(n)\mid n-1`$).

**Proposition 9.1.1.** If $`n\mid 5040`$ then $`\lambda(n)\mid 12`$. If $`2^5\mid n`$ then $`8\mid\lambda(n)`$. If $`3^3\mid n`$ then $`18\mid\lambda(n)`$.

*Proof.* $`\lambda`$ of a divisor divides $`\lambda`$ of the integer for this prime-power shape, or directly: the prime-power parts of $`n`$ are among $`2^{\le 4},3^{\le 2},5,7`$, whose $`\lambda`$-values divide $`4`$ or $`6`$. For $`2^5`$, $`\lambda(32)=8`$. For $`3^3`$, $`\lambda(27)=18`$. □

Hence $`\lambda(720)=\lambda(1008)=\lambda(2520)=\lambda(5040)=12`$, while $`\lambda(1440)=24`$ ($`2^5\mid 1440=S_{12}`$) and $`\lambda(1080)=36`$ ($`3^3\mid 1080`$, and $`1080\nmid 5040`$).

**Computation 9.1.2.** $`\lambda(n!)=12`$ if and only if $`n=6`$ or $`n=7`$, among $`1\le n\le 12`$. At $`n=8`$, $`\nu_2(8!)=7`$, so $`\lambda(2^7)=32`$ and $`\lambda(8!)=96`$. The exponent $`12`$ on the torus is therefore last at $`7!`$.

**Correction 9.1.3.** Registry 157 of the master file states $`\lambda(720720)=5!=120`$. Directly: $`720720=2^4\cdot 3^2\cdot 5\cdot 7\cdot 11\cdot 13=7!\cdot 11\cdot 13`$, so $`\lambda(720720)=\mathrm{lcm}(12,10,12)=60`$. Also $`\lambda(9017)=\lambda(71\cdot 127)=\mathrm{lcm}(70,126)=630=7!/8`$, which is correct.

**Identity 9.1.4.** $`71^2\equiv 1\pmod{5040}`$, so the order of $`71`$ in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ is $`2`$, which divides $`\lambda(5040)=12`$. The order of $`127`$ is $`4`$. The units $`11,13,17,19,23,29,37,43`$ have order $`12`$ (maximal).

**Identity 9.2.** $`71^2 = 5041 = 5040+1`$.

**Identity 9.3 (71-walk).** On any identification of $`\mathbb{Z}/5040\mathbb{Z}`$ with a $`w\times h`$ rectangle, $`wh=5040`$, the walk of 71 steps of residue-stride 71 has total displacement $`71^2 \equiv 1 \pmod{5040}`$.

**Identity 9.4 (sandwich).** $`p`$ is a sandwich prime of $`N`$ when $`p-1 \mid N`$ and $`p+1 \mid N`$. For $`N=5040`$:

```math
S(5040) = \{2,3,5,7,11,13,17,19,29,41,71\}.
```

Equivalently, odd $`p`$ is sandwich of $`N`$ iff $`(p^2-1)/2 \mid N`$ (since $`\gcd(p-1,p+1)=2`$). If $`d\mid N`$ then $`S(d)\subseteq S(N)`$.

**Computation 9.4.1 (sandwich × NMC × richness).** On $`S(5040)`$, with richness excluding partitions and base-10 kinds:

| $`p`$ | $`R`$ | NMC | job |
|--:|--:|---|---|
| 5 | 36 | abc | triple |
| 7 | 36 | abc | triple |
| 3 | 33 | abc | triple |
| 17 | 31 | abc | triple, only cell among the nine triples |
| 13 | 29 | abc | triple |
| 11 | 28 | c | W-only |
| 2 | 25 | ab | form+M |
| 19 | 24 | abc | triple |
| 29 | 20 | — | silent |
| 41 | 19 | — | silent, hub |
| 71 | 16 | — | silent, Brocard |

$`S(5040)\subseteq\{\text{supersingular primes}\}`$. The four supersingular primes missing from $`S(5040)`$ are $`23,31,47,59`$. Silent sandwich primes: $`\{29,41,71\}`$. NMC triples in $`S(5040)`$: $`\{3,5,7,13,17,19\}`$; the other triples $`31,61,127`$ fail $`(p^2-1)/2\mid 5040`$ (for $`31`$, $`(31^2-1)/2=480=2^5\cdot 3\cdot 5`$, and $`\nu_2(5040)=4`$). $`17\in S(5040)`$ and $`S(720)`$ but $`17\notin S(2520)`$, because $`144\mid 5040`$, $`144\mid 720`$, $`144\nmid 2520`$. New sandwich primes at $`11\cdot 7!=55440`$: $`23,43,89`$. At $`11\cdot 13\cdot 7!=720720`$: those plus $`79,131,181`$.

**Computation 9.4.2 ($`x^2-y^2=5040`$).** Write $`N=x^2-y^2=(x-y)(x+y)`$. For $`N=5040`$, both factors even (odd divisors pair with an odd cofactor of odd $`N`$ only). Eighteen solutions $`x>y\ge 0`$:

| $`x`$ | $`y`$ | $`d=x-y`$ | $`e=x+y`$ | class |
|--:|--:|--:|--:|---|
| 71 | 1 | 70 | 72 | unit-prime |
| 72 | 12 | 60 | 84 | composite |
| 73 | 17 | 56 | 90 | prime-prime |
| 81 | 39 | 42 | 120 | composite |
| 83 | 43 | 40 | 126 | prime-prime |
| 88 | 52 | 36 | 140 | composite |
| 99 | 69 | 30 | 168 | composite |
| 104 | 76 | 28 | 180 | composite |
| 117 | 93 | 24 | 210 | composite |
| 136 | 116 | 20 | 252 | composite |
| 149 | 131 | 18 | 280 | prime-prime |
| 187 | 173 | 14 | 360 | composite-prime |
| 216 | 204 | 12 | 420 | composite |
| 257 | 247 | 10 | 504 | prime-composite ($`257=F_3`$) |
| 319 | 311 | 8 | 630 | composite-prime |
| 423 | 417 | 6 | 840 | composite |
| 632 | 628 | 4 | 1260 | composite |
| 1261 | 1259 | 2 | 2520 | composite-prime |

Unique unit-prime: Brocard $`71^2-1=5040`$, so $`\times 71`$ is an involution on $`\mathbb{Z}/5040\mathbb{Z}`$. Prime-prime rows, three: $`(73,17)`$, $`(83,43)`$, $`(149,131)`$. The 73-cutoff note recorded only the first; $`73^2\equiv 17^2\pmod{5040}`$ (not an involution). $`83`$ is the Sophie Germain image of $`41`$; $`43`$ is the Heegner disc attached to $`11`$. $`x`$ prime also at $`257=2^8+1`$, with $`y=247=13\cdot 19`$. The even-even divisor count is $`36`$, hence $`18`$ pairs.

**Computation 9.24 (sum of first $`\varphi(5040)`$ primes).** $`\varphi(5040)=1152`$. The 1152nd prime is $`9311`$. The sum of the first 1152 primes is
```math
4994061 = 3\cdot 29\cdot 137\cdot 419.
```
Recorded in Plato_5040 (Drive `09`). Regenerated here.

**Computation 9.25 (factorial offset channels, $`7\le n\le 16`$).** For $`n\ge 7`$, $`n!\equiv 0\pmod{210}`$, so $`n!+k`$ is composite whenever $`\gcd(k,210)>1`$ and $`|n!+k|`$ exceeds that factor (Dec 28 Theorems 1 and 3: Wilson on the primorial). Coprime offsets with at least one prime in $`7\le n\le 16`$:

| $`k`$ | $`n`$ with $`n!+k`$ prime |
|--:|---|
| 181 | 9, 13 |
| 187 | 7, 8, 9, 10 |
| 191 | 7, 10, 11, 12 |
| 193 | 7, 12, 14 |
| 197 | 7, 12, 16 |
| 199 | 8, 13, 16 |
| 209 | 8 |
| 211 | 8, 11 |
| −199 | 11, 14 |

Digital root of $`n!+k`$ equals digital root of $`k`$ for $`n\ge 7`$ because $`7!\equiv 0\pmod 9`$. That is residue arithmetic, not a new lock. Drive listed further $`n`$ (e.g. $`96`$ for $`+199`$, $`74`$ for $`-199`$); those lie past this census.

**Correction 9.26 (53 in a 14-residue set).** Drive `09` (“Framework Findings”) isolates $`\{13,19,37,53,67,79,97,109,127,139,157,169,187,199\}`$ and notes that only $`53`$ satisfies $`\gcd(2r+1,210)=1`$. Thirteen of those fourteen residues are $`\equiv 1\pmod 6`$; for such $`r>3`$, $`2r+1\equiv 3\pmod 6`$ is divisible by $`3`$. The uniqueness is the selection of the set. Among all $`\varphi(210)=48`$ coprime residues, fifteen are Sophie-coprime: $`11,23,29,41,53,71,83,89,113,131,149,173,179,191,209`$. That list includes the cell $`\{41,53,71,83\}`$.

**Remark 9.27 (digital roots of primes).** Every prime $`p>3`$ has digital root in $`\{1,2,4,5,7,8\}`$. Equivalently $`p\not\equiv 0\pmod 3`$. Binary-insertion experiments in Drive `09` that report DR $`6`$ and $`9`$ “extinct” on 140598 primes are this fact; the uniform-12.5% null is the wrong baseline.

**Identity 9.5 (cells).** Offsets $`\{0,12,30,42\}`$ from the four Euler-polynomial corners give the quadruples

```math
\begin{align*}
(11,23,41,53),&\quad
(17,29,47,59),\\
(29,41,59,71),&\quad
(41,53,71,83).
\end{align*}
```

Hub $`41`$. These are prime by direct check. Heegner discs of class number 1 among them: $`11 \mapsto -43`$, $`17 \mapsto -67`$, $`41 \mapsto -163`$.

**Identity 9.6.** Operators used as CRT labels (not theorems): $`w=1361 \equiv (1,2,1,3) \pmod{(16,9,5,7)}`$, order 6 in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$.

```math
t_0=4159 \equiv (15,1,4,1)\pmod{(16,9,5,7)}.
```

Identities (direct):

```math
4159 = 2^{12}+2^6-1 = \frac{M_7+M_{13}}{2} = \frac{127+8191}{2} = 28\cdot144+127 = N(57,13).
```

$`4159 \equiv 127 \pmod{1008}`$. $`4159`$ is prime, twin with $`4157`$, triplet $`(4153,4157,4159)`$. $`4159 \equiv 3 \pmod 4`$ (inert in $`\mathbb{Z}[i]`$), $`4159 \equiv 1 \pmod 3`$ (not an Eisenstein prime). Not Mersenne: $`4159+1=2^6\cdot 65`$. Binary $`1\,0^6\,1^6`$. Cunningham type 2: $`2\cdot4159-1=8317`$ prime.

**Identity 9.7 (Cayley).** For any integers $`a,b,n`$ with $`n>0`$,

```math
(n-a)(n-b) \equiv ab \pmod n.
```

The multiplication table of $`\mathbb{Z}/n\mathbb{Z}`$ is invariant under $`180^\circ`$ rotation about the centre. This is the identity drawn as the “vortex” in the Matrices view. It holds for every $`n`$, independent of primality.

**Identity 9.8.** Euler polynomial $`n^2+n+41`$ is prime for $`0 \le n \le 39`$. Direct check; classical.

**Computation 9.1.5 (unit-order census).** On $`(\mathbb{Z}/5040\mathbb{Z})^\times`$, $`\varphi=1152`$ units, orders dividing $`12`$:

| order | 1 | 2 | 3 | 4 | 6 | 12 |
|--:|--:|--:|--:|--:|--:|--:|
| count | 1 | 31 | 8 | 96 | 248 | 768 |

The $`768`$ units of order $`12`$ include $`11,13,17,19,23,29,37,43`$ (Registry 157, verified). Order of $`71`$ is $`2`$; of $`127`$ is $`4`$.

**Identity 9.9 (CRT midpoint).** Let $`m`$ be even, $`M`$ odd, $`\gcd(m,M)=1`$, $`N=mM`$. The unique class with $`x\equiv m/2\pmod m`$ and $`x\equiv 0\pmod M`$ is $`x\equiv N/2\pmod N`$. Instance: $`m=16`$, $`M=315=9\cdot5\cdot7`$, $`N=5040`$, $`x=2520=7!/2`$.

**Identity 9.10 (Leech kissing, cited).** Conway: the Leech lattice has $`196560`$ minima, and $`196560=39\cdot 7!=3\cdot 13\cdot 5040`$ (master Registry 26 / 30). Rank $`24`$. This identity puts $`13`$ next to $`24`$ and $`7!`$. It does not identify adic $`k=16`$ or cond $`k=48`$ with Leech rank.

**Identity 9.11 ($`1001`$, two jobs).** $`F_{13}=7\cdot 11\cdot 13=1001`$ is A055773, algebraic (Proposition 1.8). Independently, $`1001\mid b^6-1`$ holds at $`b=10`$ and fails for $`b=2,\ldots,6`$ (master T7). Same integer, two rings. The second job is base $`10`$; the first is not.

**Identity 9.12.** In $`(\mathbb{Z}/71\mathbb{Z})^\times`$: $`\mathrm{ord}(16)=35=\varphi(71)/2`$, $`16^{-1}=40`$; $`\mathrm{ord}(70)=2`$ because $`70\equiv -1`$. These are order computations, not maps onto $`\lambda(5040)=12`$.

**Identity 9.13 (Goldberg).** $`T(m,n)=m^2+mn+n^2`$. $`T(12,6)=252`$, $`V=20T=5040`$. Direct.

**Identity 9.14 ($`12^2`$ and base 12).** $`\nu_{12}(7!)=2`$, so $`12^2\mid 5040`$ and $`12^3\nmid 5040`$. Hence $`5040=35\cdot 144`$ with $`35=6^2-1`$. For any $`N`$ divisible by 4,
```math
\bigl(\tfrac{N}{2}-1\bigr)^2\equiv 1\pmod N.
```
At $`N=144=12^2`$, this is $`71^2\equiv 1\pmod{144}`$, and $`71=12^2/2-1`$. Then $`71^2-1=35\cdot 144=5040`$, which is Brocard at $`n=7`$. Place notation in base 12 is the same statement:
```math
35=2\mathrm{B}_{12},\quad 71=5\mathrm{B}_{12},\quad 5040=2\mathrm{B}00_{12},\quad 5041=2\mathrm{B}01_{12},
```
because $`35\equiv 71\equiv -1\pmod{12}`$ (digit $`\mathrm{B}=11`$) and two trailing zeros are $`\nu_{12}=2`$. Binary-coded duodecimal is a 4-bit encoding of those digits (packed values $`91`$, $`11008`$, $`11009`$); it is not an element of $`\mathbb{Z}/5040\mathbb{Z}`$.

The same trailing zeros occur at $`n=6`$: $`\nu_{12}(6!)=2`$, $`720=500_{12}`$, but $`720+1=721`$ is not square. Trailing zeros in base 12 do not close Brocard. Digit $`\mathrm{B}=11=(2^5+1)/3`$ is Wagstaff because eleven is Wagstaff, and base 12 writes eleven as one digit. Euclid–Euler even perfect $`6`$ and $`28`$ divide $`7!`$ because $`p=2,3`$ Mersenne factors sit in $`7!`$; $`496=16\cdot 31`$ does not. None of these is a map from Mersenne/Wagstaff onto the unit $`71+\sqrt{5040}`$.

**Identity 9.15 (Wagstaff/Mersenne pair).** For odd $`p`$, $`W_p=(2^p+1)/3=J_p`$ (Jacobsthal) and $`M_p=2^p-1=j_p`$ (Jacobsthal–Lucas). Then $`3W_p-2=M_p`$ and $`\gcd(M_p,W_p)=1`$ except the improper $`3=M_2=W_3`$. Fermat $`F_n=2^{2^n}+1`$ has even exponent for $`n\ge 1`$ and is not this $`+1`$ track. Euclid–Euler: $`\frac{(3W_p-1)(3W_p-2)}{2}=2^{p-1}(2^p-1)`$, even perfect iff $`M_p`$ is prime.

**Identity 9.16 (four residues).** For every odd $`p`$, $`M_p\bmod 5040`$ depends only on $`p\bmod 12`$:
```math
\begin{align*}
p\equiv 1\pmod{12}&\colon& 3151,\\
p\equiv 5\pmod{12}&\colon& 31,\\
p\equiv 7\pmod{12}&\colon& 127,\\
p\equiv 11\pmod{12}&\colon& 2047.
\end{align*}
```
These are $`M_{13},M_5,M_7,M_{11}`$ as residues, prime or composite. Not a primality test. Only $`M_2=3`$ and $`M_3=7`$ divide $`5040`$.

**Census 9.17 (NMC, cited).** If-two-then-three (A107360): known triples $`3,5,7,13,17,19,31,61,127`$. $`17`$ is the only cell among them. $`11`$-ray is W-only; $`41,71`$ silent. $`89`$ is M-only. $`167=\mathrm{SG}^2(41)`$ is a Wagstaff exponent, not merged. $`31`$ is the only new sandwich prime at $`2\cdot 7!`$. Not a $`7!`$ theorem.

**Identity 9.18 (Pisano).** $`\pi(5040)=240`$. Fixed points $`\{24,120,600,3000\}=24\cdot 5^k`$ (Registry 41–42).

**Identity 9.19 (period spectrum).** For prime $`p`$, $`\{\mathrm{ord}_p(b):\gcd(b,p)=1\}=\{d:d\mid p-1\}`$ (Registry 67). Anchors $`\{11,17,29,41,53,71,83\}`$ all have $`p\equiv 2\pmod 3`$, so $`3\nmid(p-1)`$ (Registry 69).

**Identity 9.20 (admissible box / Carmichael 561).** Twin-admissible count at $`5040`$ is $`360=8\cdot 3\cdot 3\cdot 5`$ (Registry 14). $`5040/9+1=561=3\cdot 11\cdot 17`$ is the unique Carmichael number of the form $`d+1`$ among the $`60`$ divisors of $`5040`$ (Registry 98, Logged).

**Identity 9.21 (Goldberg $`\mathrm{GP}(12,6)`$).** Icosahedral Goldberg: $`T=m^2+mn+n^2`$, $`V=20T`$, $`E=30T`$, $`F=10T+2`$ ($`12`$ pentagons, $`10(T-1)`$ hexagons). Dual geodesic: $`V^*=F`$, $`F^*=V`$ triangles. At $`(m,n)=(12,6)`$:
```math
T=252,\quad V=5040,\quad E=7560,\quad F=2522=12+2510.
```
Euler $`V-E+F=2`$. The pair $`(12,6)`$ is the unique representation of $`252`$ as $`a^2+ab+b^2`$ with $`a\ge b\ge 0`$; $`\mathrm{GP}(6,12)`$ is the enantiomorph. It is the $`6`$-scale of $`\mathrm{GP}(2,1)`$, because $`T(2,1)=7`$ and $`T(km,kn)=k^2T(m,n)`$. Equivalently $`7!=6!\cdot 7=20\cdot 6^2\cdot T(2,1)`$. $`5!`$ is not an icosahedral Goldberg vertex count ($`T=6`$ is not an Eisenstein norm). Octahedral $`V=8T=5040`$ would need $`T=630`$, which has a prime $`5\equiv 2\pmod 3`$ to odd valuation, so no representation. Correction 129: $`F=2522`$, not $`5042`$. Companion norms (Registry 133–134), not maps: $`127=T(6,7)`$, $`1008=T(24,12)=4T(12,6)`$. The torus walk of Theorem 107 is $`\mathbb{Z}/W\times\mathbb{Z}/H`$ with $`WH=5040`$, independent of the pentagon/hexagon mesh.

**Identity 9.22 (geodesic dual).** The geodesic icosahedron $`\{3,5+\}_{m,n}`$ is the dual of $`\mathrm{GP}(m,n)=\{5+,3\}_{m,n}`$ (Goldberg 1937; Caspar–Klug $`T`$-number; Conway). Faces $`\leftrightarrow`$ vertices; edges shared, $`E=30T`$. All geodesic faces are triangles. Exactly $`12`$ geodesic vertices have valence $`5`$, the rest valence $`6`$. Class I ($`n=0`$) is Fuller’s $`\nu=m`$ frequency ($`T=m^2`$). Class II is $`m=n`$. Class III ($`m\neq n`$, $`n>0`$) is chiral. $`\mathrm{GP}(12,6)`$ is Class III, not a $`12`$-frequency dome ($`\{3,5+\}_{12,0}`$ has $`T=144`$).

At $`(12,6)`$: geodesic $`V^*=2522=12+2510`$, $`F^*=5040`$ triangles. Equivalently $`V^*=10T+2=7!/2+2=2520+2`$, where $`2520=7!/2`$ is Identity 9.9 and the $`+2`$ is Euler. Dual of dual returns $`\mathrm{GP}(12,6)`$. Truncation of the geodesic is the Goldberg; kis of the Goldberg is a geodesic (generally a different $`T`$). No map from the $`71`$-walk torus to this spherical mesh is claimed.

---

## 14. Archive map (Master 10 and 11)

Master 10 (20 Aug 2026) is entries 1–105. Master 11 (11 Sep 2026) keeps those and adds 106–159. Statuses in those files are the record. This explorer regenerates the $`\mathbb{Z}`$ layer; it does not recompute Golay/Leech/octonion certificates.

| Cluster | Entries | Explorer | Grade |
|---|---|---|---|
| Cells, SG, totient, CRT, sandwich, 71-walk, Goldberg, $`t_0`$ | 3–5, 8–11, 71, 74–75, 106–113, 129–134 | Cells, Lattice, Lab, Ring | Theorem / Computational |
| Heegner split, Euler-11 spine | 17, 114, 127 | Cells, NMC, Lab | Computational |
| Mersenne / Wagstaff / NMC / Jacobsthal | 112, 118–121, 144–154 | NMC | Computational + Cited |
| Period spectrum, base 2 | 67–70 | Lab | Theorem (67) / Computational |
| Pisano | 41–43 | Lab | Computational |
| Twin-admissible 360; Carmichael 561 | 14–15, 98 | Lab | Theorem / Logged |
| Sandwich $`S(5040)`$; split vs NMC; $`x^2-y^2=5040`$ | 9.4, 9.4.1, 9.4.2 | NMC / Brocard / Lab | Identity / Census |
| $`\sum_{i\le 1152} p_i`$; $`n!+k`$ channels; DR of primes | 9.24–9.27 | Lab / Briefing Archive | Census / Correction |
| $`n!`$ Brocard–Pell | 74, 87, 90–91; Supplement 12 | Brocard | Theorem on $`4\le n\le 14`$; infinite case open |
| Named families, richness | — | Kinds | Instrument, not a theorem |
| $`\varphi(5040)=\lvert W(F_4)\rvert=1152`$ | 10, 158–159 | Ring / Lab | Integer identity; groups not isomorphic (master, Correction 20.2) |
| Golay, Steiner, Leech, octavian $`E_8`$, MOG, transfer | 18–32, 44–55, 63–66 | **not in explorer**; regenerated in master Supplements 19–23 | Master 10 certificates; Golay standard 22.1; $`H\cong2{\cdot}A_8`$ 23.1 |
| Supersingular / Ogg / $`j(-163)`$ | 33–39, 48–50, 89, 122–123 | Inspector tags; not a moonshine proof | Cited / Logged |
| Refuted (kept on file) | 2, 6, 40, 50, 51, 65, 85, 93–96, 105, 124 | not promoted | Refuted |
| Logged, no map | 1, 36, 58, 70, 80, 87, 97–101, 122–125 | shown as Logged where they appear | Logged |

Correction to Registry 157: $`\lambda(720720)=60`$, not $`5!=120`$.

---

## 10. Classification instrument

The explorer attaches named prime families to an integer (91 families in `prime-kinds.ts`). Richness is the count of *intrinsic* families, excluding:

- residue partitions that split the odd primes evenly ($`4k\pm 1`$, $`3k+2`$);
- with an optional toggle, purely decimal properties (emirp, palindrome, truncatable), tagged base 10.

This is a lookup and a counting function. It is not a theorem about the distribution of primes and does not enter §§1–8.

Worked point: $`71`$ is prime, Brocard $`m`$, Chen, Eisenstein, Gaussian, lucky, Pillai, Ramanujan, safe (Sophie parent $`35`$ is not prime — $`71`$ is not Sophie Germain), sandwich of $`5040`$, supersingular, in cells $`29`$ and $`41`$. It is not a sexy prime ($`71\pm 6 = 65, 77`$, both composite).

---

## 11. What this document is not

- Not a substitute for the master reference `part-1/foundations.tex`.
- Not a proof of Brocard–Ramanujan for all $`n \ge 8`$.
- Not a derivation of physical constants.
- Not an assertion that high classification-richness detects a generative process.

Verified infinite statements are Theorems 2.1, 4.1 (with Proposition 3.1, proved in 43.2), Lemma 5.1 as corrected (43.4), Propositions 6.1 (every order, 43.3), 6.3, 7.1. Everything in §§1–8 that is labelled Census is a finite exact computation.

---

## 12. File map (kernel)

```
src/lib/framework/brocard-field.ts        CF, Pell, kernels, V_k, 2-adic, kernelStep
src/lib/framework/brocard-field.test.ts   Theorems 2.1, 4.1, Lemma 5.1, A055204, Prop 2.5
src/lib/framework/arith.ts                φ, λ, CRT, Legendre ν_p, sandwich
src/lib/framework/arith.test.ts           λ(5040)=12, λ(720720)=60, Legendre parity
src/lib/framework/lll.ts                  LLL / integer relations (dim 2 = Gauss)
src/lib/framework/catalog.ts              5040 constants
src/lib/framework/prime-kinds.ts          named families
src/lib/framework/inspect.ts              integer notes
src/components/explorer/brocard-lab.tsx   census UI
src/components/explorer/lab-bench.tsx     λ, Legendre, CRT, LLL, Goldberg, order
```

All factorial identities above are regenerated by `brocardRow(n)`, not stored as literals except class numbers.

---

## 13. Session record (2026-09-17/18)

Master file `part-1/foundations.tex` is a $`\mathbb{Z}/5040\mathbb{Z}`$ document. This lemma file is the $`n!`$ supplement. Reduce-mod-$`5040`$ sees only $`n=7`$. Until a generating map is written, they stay two documents.

**Theorems added this session (not in the master).** Pell dictionary (2.1). Kernel recurrence (1.7). Square-free part $`K_n=`$ A055204 (1.8). Legendre parity $`\Leftrightarrow p\mid K_n`$ (1.2). Wall $`V_k=S_n`$ (4.1). $`Z`$-quadratic (5.1), a tautology with Brocard. Divisibility lemma (2.5). $`\lambda`$-family (9.1.1). $`n=7`$ unit identity (3.2).

**Finite censuses.** No Brocard for $`8\le n\le 14`$. $`\lambda(n!)=12`$ only at $`n=6,7`$. Unit orders on $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ (9.1.5). Kernel $`F_n,L_n`$ through $`n=16`$. Adic versus conductor $`k`$ through $`n=14`$.

**Correction to the master.** Registry 157: $`\lambda(55440)=\lambda(720720)=60`$ is true; $`60=5!`$ is false ($`60=5!/2`$). $`\lambda(9017)=630=7!/8`$ stands. Brocard search bound in Registry 87 is $`10^9`$; literature is $`10^{15}`$ (briefing §2). Theorem 2.1’s earlier fourth equivalent (bare period 2) is Correction 2.1.1.

**Logged, not promoted** (same grade as the master). Digit length $`127`$ of $`y`$ at $`n=13`$. $`71\mid y`$ at $`n=13`$ as a special $`n`$ (the equivalence $`71\mid y\Leftrightarrow x\equiv 1\pmod{71}`$ is proved; the landing is not). Cell offset $`12`$ versus $`\lambda=12`$. Leech $`196560=3\cdot13\cdot 7!`$ versus cond $`k=48`$. $`\varphi(5040)=|W(F_4)|`$ (Registry 158). Coxeter $`h(F_4)=12`$ versus $`\lambda=12`$. $`1001\mid 10^6-1`$ (T7) versus $`F_{13}=1001`$ (1.8): two jobs.

**Refuted as identifications.** Degree/radian substitution for $`S_n`$. Replacing the hex torus $`1008`$ by $`1080`$. Equating adic $`k=16`$ with the cell $`12`$-step. Equating cond $`k`$ with adic $`k`$. Treating $`4159`$ as Mersenne (Correction 81 stands). Four routes to $`71`$ growing a fifth: $`71+\sqrt{5040}=(6+\sqrt{35})^2`$ *is* Registry 74 in $`\mathbb{Q}(\sqrt{35})`$.

**Open, reduced not closed.** (1) Why the Brown partner of $`7!`$ is the largest supersingular prime. (2) A map from $`7!`$ to the NMC flags of the $`11`$-ray versus the silent $`41`$-hub (flags themselves are Registry 120). (3) Brocard for all $`n\ge 8`$: Open 7.3 is now Type C only (Proposition 7.13); Types A and B on $`8\le n\le 10^{15}`$ are empty. Not a proof for Type C.

**Instrument (this session, Lab / Brocard).** Carmichael $`\lambda`$ card with presets. Legendre $`\nu_p(n!)`$ table. Kernel sequence $`K,F,L`$ (A055204 / A055773). LLL integer-relation card (not a Brocard test). CRT reduced residues and the $`N/2`$ identity. Conductor versus adic column labels. Tests: `arith.test.ts` (λ, Legendre), `brocard-field.test.ts` (A055204, kernelStep, Prop 2.5). Independent check: `scripts/verify.gp` (PARI/GP) and `scripts/verify_pari.py` (stdlib Python).

---

## 15. PARI/GP verification

PARI/GP (Bordeaux, $`\ge 2.11`$) is the intended independent check. It is not installed in the explorer sandbox. Run locally:

```
gp -q scripts/verify.gp
```

A stdlib Python twin, `scripts/verify_pari.py`, regenerates the same census and exits 0. It was run 18 September 2026, 0 failures. Both files were missing from the working branch until October 2026, when they were restored; the twin now runs in CI (Supplement 42.7).

**Map (lemma $`\leftrightarrow`$ GP).**

| Lemma | GP | Notes |
|---|---|---|
| Brocard $`n!+1=m^2`$ | `issquare(n!+1)` | Exact. |
| $`K_n,S_n`$ | `core(n!, 1)` $`= [K,S]`$ | Square-free part, A055204. Not `rad`. |
| $`\nu_p(n!)`$ | `valuation(n!, p)` | Equals $`(n-s_p(n))/(p-1)`$. |
| Period of $`\sqrt{n!}`$ | integer $`(m,d,a)`$-loop | **Not** `contfrac(sqrt(n!))`. |
| Pell of $`\mathbb{Z}[\sqrt{N}]`$ | `u=quadunit(4*N); if(norm(u)<0,u=u^2)` | Disc of $`\mathbb{Z}[\sqrt{N}]`$ is $`4N`$ (Belabas, pari-users 18 Dec 2023). |
| $`\lambda(n)`$ | `lcm` of `znstar(n).cyc` | No built-in Carmichael. Not `eulerphi`. |
| $`\varphi(5040)`$ | `eulerphi(5040)` | 1152. |
| $`\mathrm{ord}_{5040}(71)`$ | `znorder(Mod(71,5040))` | 2. |
| CRT $`2520`$ | `chinese(Mod(8,16), Mod(0,315))` | Identity 9.9. |

**What not to call.**

1. `contfrac(sqrt(n!))` is a *floating* continued fraction. At $`n=13`$, $`y`$ has 127 digits; default precision is not a proof. Use `quadunit(4*n!)` or the integer CF in `verify.gp`.
2. `quadunit(K)` is the unit of the order of discriminant $`K`$ (or the maximal order when $`K`$ is a fundamental discriminant). For $`K=5\equiv 1\pmod 4`$ this is $`\varphi=(1+\sqrt5)/2`$, not the unit of $`\mathbb{Z}[\sqrt5]`$. The explorer uses $`\mathbb{Z}[\sqrt{K_n}]`$, discriminant $`4K_n`$: call `quadunit(4*K)`. Remark 3.3: `quadunit(20)` is $`2+\sqrt5=\varphi^3`$.
3. `bnfinit` / `quadclassunit` for class numbers assume GRH once $`D`$ is large. This document does not compute $`h(\mathbb{Q}(\sqrt{K}))`$ in-app; it cites OEIS A003649 for the small kernels. `qfbclassno` on a positive discriminant uses $`L(1,\chi)`$ and is the ordinary class number, not the narrow one.
4. `qfbsolve(Qfb(1,0,-N), 1)` solves a norm equation up to units; it is not simpler than `quadunit(4*N)` for Pell $`+1`$.

**Complexity.** `quadunit(D)` is $`\tilde O(\sqrt D)`$ via CF of the quadratic. For $`N=13!`$ one has $`D=4\cdot13!\approx 2.5\cdot 10^{10}`$, $`\sqrt D\sim 1.6\cdot 10^5`$, feasible. The Python twin computed the $`n=13`$ unit (127-digit $`y`$) in well under a second.

**Expected output (load-bearing).** `issquare` true only at $`n=4,5,7`$; those periods equal 2. `core(13!,1)=[3003,1440]`. `lambda(5040)=12`, `lambda(720720)=60`. Order counts on $`(\mathbb{Z}/5040\mathbb{Z})^\times`$: $`1,31,8,96,248,768`$. At $`n=13`$: $`y\equiv 0\pmod{71}`$, $`x\equiv 1\pmod{71}`$, $`x\equiv 1\pmod{1440}`$, $`\gcd(y,13!)=1`$, $`127\nmid y`$.

## 15. Supplement, 22 September 2026

Not a rewrite of Master 10 or Master 11. Those files stay the archive. The statements below are what the explorer now computes and Master 12 (18 September) did not record.

**Identity 15.1 (the exponent is already at $`7\#`$).** $`\lambda(210)=\lambda(720)=\lambda(5040)=12`$. Passing from $`7\#`$ to $`7!=7\#\times 24`$ raises the powers of $`2`$ and $`3`$ and does not raise the exponent:
```math
\lambda(5040)=\mathop{\mathrm{lcm}}\nolimits (\lambda(16),\lambda(9),\lambda(5),\lambda(7))=\mathop{\mathrm{lcm}}\nolimits (4,6)=4\cdot 3=12,
```
because $`\gcd(4,6)=2`$. The lane step $`12`$ and the exponent $`12`$ are the same integer. There is no map from units to cell offsets.

**Computation 15.2 (orders, extending 9.1.5).** The least unit of order $`12`$ is $`11`$. Also $`\mathop{\mathrm{ord}}\nolimits (83)=12`$. $`\mathop{\mathrm{ord}}\nolimits (41)=\mathop{\mathrm{ord}}\nolimits (1361)=6`$: both residues are $`1`$ on the $`C_4`$ gears (modulo $`16`$ and modulo $`5`$), so the factor $`4`$ in $`\mathop{\mathrm{lcm}}\nolimits (4,6)`$ is missing. $`\mathop{\mathrm{ord}}\nolimits (71)=2`$, hence $`71^2\equiv 1\pmod{5040}`$. A divisor of $`5040`$ satisfies $`\lambda=12`$ if and only if it is divisible by $`5`$ or $`16`$, and by $`7`$ or $`9`$: $`24`$ of the $`60`$ divisors.

**Identity 15.3 ($`w^3`$ and the fixed set).** $`w=1361`$ has order $`6`$. Then $`w^3=881\equiv -1\pmod 9`$, $`881\equiv -1\pmod 7`$, and $`881\equiv 1`$ modulo $`16`$ and modulo $`5`$. The fixed points of multiplication by $`w`$ on $`\mathbb{Z}/5040\mathbb{Z}`$ are exactly the multiples of $`63`$: $`80`$ residues. The nontrivial powers are $`1361,2641,881,4561,3281`$. The prime ones are $`1361,881,4561`$. Factorizations: $`2641=19\cdot 139`$, $`3281=17\cdot 193`$.

**Computation 15.4 (the gap $`12`$ is a diameter, not $`\lambda`$).** Gaps are unbounded: for $`n\ge 2`$ the integers $`n!+2,\ldots,n!+n`$ are composite. The liminf is a different claim. The left-to-right admissible fill of $`[0,12]`$ is exactly $`\{0,2,6,8,12\}`$, and $`H(5)=12`$. Maynard’s symmetric test function
```math
F=70\,P_1 P_2-49\,P_1^2-75\,P_2+83\,P_1-34
```
on the $`5`$-simplex has ratio $`\rho=1417255/708216=2+823/708216`$. The Elliott–Halberstam conjecture, at any level past $`1416432/1417255`$, puts two primes in this tuple for infinitely many $`n`$. Bombieri–Vinogradov, which is proved, reaches only levels below $`1/2`$, and that needs $`\rho>4`$, hence $`k=50`$ rather than $`k=5`$. $`\lambda`$ and $`w`$ do not evaluate $`\rho`$.

**Computation 15.5 (the cell does not beat $`240`$).** $`\{0,12,30,42\}`$ sits inside the greedy tuples of diameters $`42`$ ($`k=12`$), $`210`$ ($`k=44`$), and $`246`$ ($`k=50`$). At diameter $`240`$ that greedy set has $`48`$ points. It first reaches $`49`$ at diameter $`242`$. Keeping only the cell and appending after $`42`$ reaches $`49`$ at diameter $`284`$.

**Remark 15.6 ($`360`$ is not a sieve integral).** Twin-admissible residues modulo $`5040`$ number $`360=8\cdot 3\cdot 3\cdot 5`$, the product of the local counts modulo $`16,9,5,7`$. No Maynard weight is stored on those residues, and no integral is evaluated there. $`196560=39\cdot 7!`$ does not convert the Leech minima into sieve weights.

**Identity 15.7 (hexagonal, classical).** $`H_n=n(2n-1)`$ is never prime for $`n\ge 2`$. The centered hexagonal numbers $`3n(n-1)+1=n^3-(n-1)^3`$ sum to $`n^3`$; the prime values are the cuban primes. $`71`$ and $`83`$ are $`2\pmod 3`$, hence inert in the Eisenstein integers, and neither is centered hexagonal.

---

---

**[Research record](../README.md) › [Lemmas](README.md) › Chapter 3 of 4** · [← Chapter 2](chapter-02.md) · [Chapter 4 →](chapter-04.md)
