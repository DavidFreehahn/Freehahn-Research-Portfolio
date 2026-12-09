**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 12 of 18** · [← Chapter 11](chapter-11.md) · [Chapter 13 →](chapter-13.md)

---

## 47. Supplement, 15 October 2026: the class groups behind Open 45.8

Open 45.8 has a class-number reading (45.8, third bullet). After Supplement 46 the question was put from a higher viewpoint: is there a link to the zeta function that the record is missing? There is one, and it is classical. Dirichlet's class number formula, which computes the residue of a zeta function at $`s=1`$, ties the kernel unit to the class group, and Cohen–Lenstra predicts that class groups are small. That prediction is what makes 45.8 plausible, so this supplement tests it. In short:
- **The class groups, exactly.** For $`4\le n\le52`$, every reduced form of discriminant $`4K_n`$ is enumerated and the narrow class group is sorted into genera (47.1). PARI's subexponential algorithm agrees there, and extends the data to $`n=170`$, conditionally.
- **They are almost all genus.** $`h^+=2^{\mu_n-1}g_n`$. The factor $`2^{\mu_n-1}`$ is forced by genus theory. The principal genus $`g_n`$ is small: it is $`1`$ for 76 of the 156 distinct $`K_n`$, and at most $`158`$ throughout.
- **The rest looks random.** The odd part and the 4-rank match the Cohen–Lenstra and Fouvry–Klüners frequencies within sampling error (47.3).
- **Open 45.8 restated.** For $`n\ge7`$ it says $`g_n<G_n`$, an explicit ceiling (47.2). The ceiling is thinnest at $`n=33`$, where $`g_{33}=6`$ and $`G_{33}=6.83`$. From $`n=46`$ on it is at least $`18`$ times $`g_n`$, and $`\ln G_n`$ grows by about $`0.22`$ per unit of $`n`$.
- **What it does not do.** It does not prove 45.8. The zeta function sees only the product $`h^+R^+`$; Brocard needs to know how that product is split (47.4). No theorem bounds the principal genus of a real quadratic order.
- **A correction.** 45.8's status line said the inequality fails at all 21 exact-power values $`n\le28`$. It fails at 20 of them; at $`n=8`$ it holds (47.5).

Program: `scripts/brocard_class.py` (standard library; `--selftest`, 23 checks, about 6 s; `--table N` prints the exact table for $`4\le n\le N`$, about 100 s to $`52`$). Log: `research/brocard/class_table_52.out`. PARI data, outside CI: `research/brocard/class_pari_4_170.json`, written by `research/brocard/class_pari_scan.py`.

### Part A. The method

**Notation.** $`K=K_n`$ and $`D=4K`$. The order is $`\mathcal O=\mathbb Z[\sqrt K]`$, with fundamental unit $`\varepsilon=x+y\sqrt K`$ and fundamental unit of norm $`+1`$ $`\eta`$; $`R^+=\ln\eta`$. $`\mathrm{Cl}^+(D)`$ is the narrow class group: primitive forms of discriminant $`D`$ up to proper equivalence, of order $`h^+`$; $`h`$ is the ordinary class number. $`T_n=\ln(2\lfloor\sqrt{n!}\rfloor+2)`$, as in 45.8.

**Lemma 47.0 (the norm of the kernel unit).** For $`n\ge7`$, $`N(\varepsilon_{K_n})=+1`$. Hence $`\eta=\varepsilon`$, $`R^+=\ln\varepsilon`$ and $`h^+=2h`$.

*Proof.* If a prime $`p\equiv3\pmod4`$ divides $`K`$, then $`x^2-Ky^2=-1`$ has no solution modulo $`p`$. For $`7\le n\le13`$ take $`p=7`$, since $`\nu_7(n!)=1`$. For $`n\ge14`$, Breusch (*Math. Z.* 34, 1932) gives a prime $`p\equiv3\pmod4`$ with $`n/2<p<n`$, and $`\nu_p(n!)=1`$. When no unit has norm $`-1`$, the narrow class group maps onto the ordinary one with kernel of order $`2`$. □
- **Checked.** The prime exists for every $`14\le n\le10^6`$. Among $`4\le n\le52`$, $`N(\varepsilon)=-1`$ only at $`n=6`$ ($`K_6=5`$).

**Computation 47.1 (exact narrow class groups, $`4\le n\le52`$).**
- **Forms.** A form $`(a,b,c)`$ of discriminant $`D`$ is reduced if $`0<b<\sqrt D`$ and $`\sqrt D-b<2|a|<\sqrt D+b`$. The program finds every primitive one. For each $`a<2\sqrt K`$ it solves $`\beta^2\equiv K\pmod a`$ prime power by prime power, combines the roots by the Chinese remainder theorem, and sets $`b=2\beta`$.
- **Classes.** The reduction operator permutes the reduced forms. Its cycles are the narrow classes (Gauss), so $`h^+`$ is the number of cycles.
- **Two internal checks.**
  - *The regulator.* The distances along each cycle, $`\sum\ln\bigl((b+\sqrt D)/2|a|\bigr)`$, add up to $`R^+`$. Every cycle gives the continued-fraction value of $`\ln\varepsilon`$, to relative error below $`10^{-9}`$.
  - *Genus theory.* Each cycle is sorted by the assigned characters, evaluated at a represented value $`m`$ prime to $`2K`$. These are the Legendre symbols $`(m/p)`$ for the odd $`p\mid K`$, and one 2-adic character: none if $`K\equiv1\pmod 4`$, $`\delta`$ if $`K\equiv3\pmod4`$, $`\epsilon`$ if $`K\equiv2\pmod8`$, and $`\delta\epsilon`$ if $`K\equiv6\pmod8`$ (Cox, *Primes of the form $`x^2+ny^2`$*, Theorem 3.15, with $`n=-K`$). So $`\mu=\omega(K)`$ if $`K`$ is even or $`K\equiv1\pmod4`$, and $`\mu=\omega(K)+1`$ if $`K\equiv3\pmod4`$. At every $`n`$, exactly $`2^{\mu-1}`$ genera occur, each with the same number of classes. That number is $`g_n`$.
- **The class number formula.** $`h^+R^+=\sqrt D\,L(1,\chi_D)`$ holds to relative error $`10^{-9}`$ for $`4\le n\le32`$, with $`L(1,\chi)`$ summed by the theta-function series (the $`\mathop{\mathrm{erfc}}\nolimits `$ and $`E_1`$ terms).
- **Agreement.** $`h^+`$ agrees with PARI/GP 2.17.2 (`quadclassunit`) at every $`n\le52`$. It also agrees on seven small orders with classical tables ($`K=3,5,6,10,34,79,82`$).
- **Time.** 4 s to $`n=40`$ and 100 s to $`n=52`$. The number of reduced forms grows like $`\sqrt{K_n}`$, which ends the exact range in pure Python near $`n=55`$.

### Part B. The data

**Table 47.1 (selected rows).** Exact for $`n\le52`$; PARI beyond (conditional, see the grade). $`G_n`$ is the ceiling of 47.2, and 45.8 holds at $`n`$ iff $`g_n<G_n`$.

| $`n`$ | $`\mu`$ | $`h^+`$ | $`2^{\mu-1}`$ | $`g_n`$ | $`R^+`$ | $`T_n`$ | $`G_n`$ |
|---|--:|--:|--:|--:|--:|--:|--:|
| 28 | 5 | 16 | 16 | 1 | 31.70 | 34.64 | 0.915 |
| 29 | 6 | 32 | 32 | 1 | 105.73 | 36.32 | 2.91 |
| 31 | 7 | 256 | 64 | 4 | 66.97 | 39.74 | 6.74 |
| 33 | 9 | 1536 | 256 | 6 | 49.21 | 43.22 | 6.83 |
| 34 | 8 | 384 | 128 | 3 | 62.08 | 44.98 | 4.14 |
| 40 | 8 | 1536 | 128 | 12 | 133.22 | 55.85 | 28.6 |
| 41 | 9 | 5376 | 256 | 21 | 125.45 | 57.71 | 45.7 |
| 46 | 8 | 128 | 128 | 1 | 1244.3 | 67.17 | 18.5 |
| 60 | 12 | 2048 | 2048 | 1 | $`1.85\times10^{5}`$ | 95.01 | $`1.94\times10^{3}`$ |
| 100 | 17 | 65536 | 65536 | 1 | $`5.36\times10^{8}`$ | 182.6 | $`2.94\times10^{6}`$ |
| 127 | 21 | 165675008 | 1048576 | 158 | $`7.66\times10^{8}`$ | 246.5 | $`4.91\times10^{8}`$ |
| 150 | 21 | 1048576 | 1048576 | 1 | $`4.04\times10^{13}`$ | 303.2 | $`1.33\times10^{11}`$ |
| 170 | 25 | 251658240 | 16777216 | 15 | $`1.18\times10^{14}`$ | 354.0 | $`4.98\times10^{12}`$ |

- **Genus dominates.** On $`4\le n\le170`$ there are 156 distinct $`K_n`$ ($`K_n=K_{n+1}`$ when $`n+1`$ is a square). $`g_n=1`$ for 76 of them and $`g_n\le6`$ for 142. The largest values are $`158`$ ($`n=127`$), $`154`$ ($`n=112`$), $`98`$ ($`n=132`$) and $`54`$ ($`n=83`$). The genus factor reaches $`2^{26}`$ ($`n=163`$).
- **The logarithmic budget.** Taking logarithms in $`h^+R^+=2\sqrt K\,L(1,\chi)`$ splits $`\ln(2\sqrt K\,L)`$ into three shares: the genus, $`\ln g_n`$ and $`\ln R^+`$. At $`n=33`$ the genus takes 49%, $`g_n`$ 16% and the regulator 35%. At $`n=100`$ and $`150`$ the genus takes 36% and 31% and the regulator the rest, since $`g_n=1`$. The genus share falls like $`1/\ln n`$, because $`\mu_n=O(n/\ln n)`$ while $`\ln K_n\sim n\ln2`$ (above $`\sqrt n`$, the primes with odd exponent in $`n!`$ are those in the intervals $`(n/2k,\,n/(2k-1)]`$).
- **$`L(1,\chi)`$.** It lies between $`0.49`$ ($`n=18`$) and $`2.76`$ ($`n=112`$).

**Comparison 47.3 (Cohen–Lenstra and Fouvry–Klüners).** For $`K\equiv1\pmod4`$ the order $`\mathbb Z[\sqrt K]`$ has conductor $`2`$. Its class number can then carry an extra factor $`3`$, when $`2`$ is inert and no unit is lost; that happens at $`n=37,41,90,93,106,126`$. So the odd parts below are those of the fields $`\mathbb Q(\sqrt{K_n})`$, and the 4-rank is taken over the 110 values with $`4K_n`$ fundamental.

| Statistic (156 fields) | observed | predicted |
|---|--:|--:|
| odd part of $`h`$ is $`1`$ | 0.788 | 0.7545 (Cohen–Lenstra) |
| $`3\mid h`$ | 0.167 | 0.160 |
| $`5\mid h`$ | 0.026 | 0.050 |
| $`7\mid h`$ | 0.019 | 0.024 |
| narrow 4-rank $`0`$ (110 fields) | 0.655 | 0.578 (Fouvry–Klüners) |

- **The predictions.** Cohen–Lenstra (LNM 1068, 1984) for real quadratic fields: the odd part is trivial with probability $`\prod_{p\ \mathrm{odd}}\prod_{k\ge2}(1-p^{-k})`$, and $`p\mid h`$ with probability $`1-\prod_{k\ge2}(1-p^{-k})`$. Fouvry–Klüners (*Invent. Math.* 167, 2007) proved Gerth's distribution for the narrow 4-rank of real quadratic fields: rank $`0`$ with density $`2\prod_{k\ge1}(1-2^{-k})`$.
- **Reading.** Each observed frequency is within 1.7 standard errors of its prediction. The predictions are averages over all real quadratic fields, and $`K_n`$ is a thin family, so this is consistency, not confirmation. Within that limit, the class groups of $`\mathbb Z[\sqrt{K_n}]`$ look like those of random real quadratic fields: a 2-part forced by genus theory, and a remainder that is usually trivial.

### Part C. Open 45.8 as a bound on the principal genus

**Proposition 47.2.** Let $`n\ge7`$. Then $`\varepsilon_{K_n}>2\lfloor\sqrt{n!}\rfloor+2`$ if and only if
```math
g_n<G_n:=\frac{2\sqrt{K_n}\;L(1,\chi_{4K_n})}{2^{\mu_n-1}\,T_n}.
```

*Proof.* Dirichlet's class number formula for the order of discriminant $`D=4K`$, in narrow form, reads $`h^+R^+=\sqrt D\,L(1,\chi_D)=2\sqrt K\,L(1,\chi_D)`$. Genus theory (Gauss) gives $`h^+=2^{\mu-1}g_n`$, where $`g_n=|\mathrm{Cl}^+(D)^2|`$ is the principal genus. By Lemma 47.0, $`R^+=\ln\varepsilon`$. So $`\ln\varepsilon>T_n`$ if and only if $`g_n<2\sqrt K\,L/(2^{\mu-1}T_n)`$. □

- **What is explicit.** $`\mu_n`$ is read off from the primes with odd exponent in $`n!`$, and $`T_n`$ is explicit. In $`L(1,\chi)`$, the Euler factor at each $`p\le n`$ is fixed by $`n`$: it is $`1`$ for $`p\mid K_n`$, and $`\chi(p)=(K_n/p)`$ otherwise.
- **The thin spot.** On $`29\le n\le170`$ the ratio $`G_n/g_n=R^+/T_n`$ is smallest at $`n=33`$ ($`1.139`$), then at $`34`$ ($`1.38`$), $`31`$ ($`1.69`$) and $`41`$ ($`2.17`$). It is at least $`18.5`$ from $`n=46`$, at least $`127`$ from $`n=64`$, and at least $`1.39\times10^{6}`$ from $`n=102`$. At $`n=33`$, a principal genus of $`7`$ classes instead of $`6`$, with the same $`L(1,\chi)`$, would have broken 45.8.
- **What a counterexample needs.** A failure at $`n`$ needs $`g_n\ge G_n`$. Over $`60\le n\le170`$, $`\ln G_n`$ grows by about $`0.22`$ per unit of $`n`$, and $`G_{170}\approx5\times10^{12}`$. Under Cohen–Lenstra, the chance that the odd part exceeds $`x`$ decays like $`1/x`$, since cyclic groups dominate. So the heuristic chance of a failure at $`n`$ is of order $`1/G_n`$. That is the conclusion of Remark 45.7, reached through a different model.
- **What a proof needs.** An upper bound for $`g_n`$. Its 2-part begins with the 4-rank, which Rédei's matrix computes from Legendre symbols among the primes dividing $`K_n`$; that part is elementary in principle. The odd part is the part Cohen–Lenstra models, and no theorem bounds it for one given field. The only general bound comes from the formula itself with the trivial regulator bound $`R^+>\ln(2\sqrt K)`$: it gives $`g_n<G_n\cdot T_n/\ln(2\sqrt{K_n})`$, which misses by a factor of about $`\ln n/\ln 2`$. That is the gap 45.8 already named. Class groups do not shorten it; they show where it sits.

**Remark 47.4 (where the zeta function enters).**
- **Residues.** When $`\mathbb Z[\sqrt{K_n}]`$ is the full ring of integers ($`K_n\not\equiv1\pmod4`$), the Dedekind zeta function $`\zeta(s)L(s,\chi_D)`$ is the sum of $`h^+`$ partial zeta functions, one for each narrow class. Each has residue $`R^+/\sqrt D`$ at $`s=1`$, the same for every class (Hecke). Their sum is $`L(1,\chi_D)`$; that is the class number formula. So 45.8 says the residue is shared among so few classes that each share exceeds $`T_n/\sqrt D`$.
- **The product, not the split.** The zeta function determines $`h^+R^+`$ and nothing finer. Brocard, through 45.8, needs the split between $`h^+`$ and $`R^+`$. This is the precise form of the zeta-function link asked about after Supplement 46: it is real, it is classical, and it carries the problem without solving it.
- **Kronecker's limit formula.** Zagier's real-quadratic Kronecker limit formula (*Math. Ann.* 213, 1975) gives the constant term of each partial zeta function at $`s=1`$ as a finite sum over a cycle of reduced forms of the class. His reduction is a variant of Gauss's, which 47.1 uses; the classes are the same, the cycles differ.
- **Geodesics.** Each narrow class gives a primitive closed geodesic on $`\mathrm{SL}_2(\mathbb Z)\backslash\mathbb H`$ of length $`2R^+`$, so 45.8 says the $`h^+`$ geodesics of discriminant $`4K_n`$ are longer than $`2T_n`$. Duke's theorem (*Invent. Math.* 92, 1988) makes the geodesics of one fundamental discriminant equidistribute as $`D\to\infty`$. It constrains where they go, not how their total length $`2h^+R^+`$ is split between number and length. Counts over regulators, such as Sarnak's, average over discriminants.

**Correction 47.5 (Open 45.8 at $`n=8`$).** 45.8's status line said the inequality is "false at the 21 exact-power values $`n\le28`$". Those are the $`n`$ at which the convergent test 45.4(2) does not decide, so that 45.4(3) is used.
- **At $`n=8`$ the inequality holds.** $`\varepsilon_{70}=251+30\sqrt{70}\approx502`$ exceeds $`2\lfloor\sqrt{8!}\rfloor+2=402`$, checked in integers. The convergent test misses it because it compares the numerator $`p=251`$, about $`\varepsilon/2`$, with the bound.
- **So.** The inequality of 45.8 fails at exactly 20 values: $`n=4`$–$`7`$, $`9`$–$`19`$, $`22`$, $`23`$, $`26`$, $`27`$, $`28`$. Nothing else changes. Computation 45.4.1 is unaffected, and $`n=8`$ is excluded by 45.4(1) as well as by (3).

**Review 47.6 (a journal note, 16 October 2026).** A working note proposed that the thin spot at $`n=33`$ comes from $`33=2^5+1`$, and gave a table for $`53\le n\le64`$ that pointed to powers of two. Both were checked against the data of this supplement.
- **Why $`n=33`$ is thin.** $`\nu_3(32!)=14`$ and $`\nu_{11}(32!)=2`$ are even, so $`33=3\cdot11`$ puts both primes into the kernel at once: $`K_{33}=33K_{32}`$. Then $`\mu`$ rises from $`7`$ to $`9`$, and the genus factor $`2^{\mu-1}`$ quadruples while $`\sqrt{K_{33}}`$ is still only about $`4.7\times10^4`$. That is the genus share of 49% in Part B.
- **Powers of two play no role.** $`n=65=2^6+1=5\cdot13`$ makes the same double jump ($`\mu`$ from $`11`$ to $`13`$), but its margin $`R^+/T_n`$ is $`356`$, because $`\sqrt{K_{65}}`$ is far larger. $`n=9`$ and $`n=17`$ fail 45.8, like every $`n\le28`$ except $`8`$ and $`20,21,24,25`$. At $`n=129`$ the margin is $`2.7\times10^9`$. Among $`29\le n\le60`$, $`\mu`$ rises by $`2`$ at $`31`$ and $`33`$, two of the three thinnest margins.
- **The table was not a computation.** It matches the PARI data in no row, and four internal tests fail.
  - No row satisfies $`h^+=2^{\mu-1}g`$; each is off by a factor $`2`$ or $`4`$.
  - It gives $`n=63`$ and $`n=64`$ different class groups. But $`K_n=K_{n+1}`$ exactly when $`n+1`$ is a square, so $`K_{63}=K_{64}`$ and the two groups are the same ($`h^+=9216`$, $`g=9`$).
  - It takes $`K_n=n!/2^{\nu_2(n!)}`$, the odd part of $`n!`$. $`K_n`$ is the square-free part; $`\nu_2(64!)=63`$ is odd, so $`K_{64}`$ is even.
  - It calls $`g`$ the number of genera. That number is $`2^{\mu-1}`$; $`g`$ is the number of classes in each.
- **And one statement is false.** The note says $`R^+/T_n`$ stays in a bounded envelope. It grows exponentially: it is at least $`1.39\times10^6`$ from $`n=102`$.
- **The rest.** The identity $`2^5+1=3\cdot11`$, the constructible 32-gon and the 32-dimensional Cayley–Dickson algebra are correct, but none of them enters $`K_n`$ or its class group. The Cayley–Dickson algebras already have zero divisors in dimension 16.
- **Kept.** The two facts above ($`K_{33}=33K_{32}`$ with the jump in $`\mu`$, and $`K_{63}=K_{64}`$) are now checks in `brocard_class.py`. The true rows for $`53\le n\le64`$ are in `research/brocard/class_pari_4_170.json`.

**Remark 47.7 (the window $`n=209,210,211`$, and the Wilson primes).** $`210=2\cdot3\cdot5\cdot7`$ is the modulus of the GS work, and $`211=210+1`$ is prime. This remark records what happens to Brocard there.
- **The kernels.**
  - $`209=11\cdot19`$. $`11`$ had odd exponent in $`208!`$ and $`19`$ even, so $`11`$ leaves the kernel and $`19`$ enters.
  - $`210`$ flips the parity of all four of its primes: $`2`$, $`3`$ and $`7`$ leave and $`5`$ enters. So $`\omega`$ falls from $`32`$ to $`30`$, and $`K_{210}=5K_{209}/42\equiv1\pmod8`$.
  - $`211`$ enters: $`K_{211}=211\,K_{210}\equiv3\pmod8`$, and $`\mu=32`$.
  - A primorial $`n=q\#`$ flips every prime up to $`q`$ at once, the largest turnover for its size. It is not the only way to lose several primes: three leave together at $`78`$, $`120`$, $`130`$ and $`190`$, and four at $`390`$.
- **Open 45.8.** It holds exactly at all three. A convergent of $`\sqrt{K_n}`$ passes $`2\lfloor\sqrt{n!}\rfloor+2`$, a number of 199 to 201 digits, after 333 to 339 steps (45.4(2)).
- **One prime decides two of them.** By Wilson's theorem, $`209!\equiv1`$ and $`210!\equiv-1\pmod{211}`$.
  - $`209!+1\equiv2\pmod{211}`$, a non-residue because $`211\equiv3\pmod8`$. This is the hunter's witness at $`209`$ (Supplement 44).
  - $`211`$ divides $`210!+1`$, but $`211^2`$ does not, because $`211`$ is not a Wilson prime. A square divisible by $`211`$ is divisible by $`211^2`$, so $`210!+1`$ is not a square. The hunter does not use this valuation test, since residue $`0`$ is not a non-residue; its witness at $`210`$ is $`223`$.
  - At $`211`$ the prime says nothing ($`211!+1\equiv1`$). The witness is $`229`$.
- **Why $`211`$ can do both.** $`211=7\#+1`$ is a Euclid prime, so $`210`$ is a primorial, and $`211\equiv3\pmod8`$. Of the Euclid primes $`3,7,31,211,2311,31\#+1=200560490131`$, only $`3`$, $`211`$ and $`200560490131`$ are $`\equiv3\pmod8`$; $`3=2\#+1`$ reaches only $`n=1,2`$. (Review 48.6: the list first omitted $`3`$.) The second settles $`n=31\#`$ and $`31\#-1`$ in the same way, given that it is not a Wilson prime (below). Both $`n`$ lie under $`10^{15}`$, already searched.
- **The Wilson primes.** For a prime $`p`$, $`n=p-1`$ is excluded by $`p`$ alone unless $`p`$ is a Wilson prime, and $`n=p-2`$ is excluded by $`p`$ when $`p\equiv\pm3\pmod8`$. The only Wilson primes below $`2\times10^{13}`$ are $`5`$, $`13`$ and $`563`$ (Costa–Gerbicz–Harvey, *Math. Comp.* 83, 2014).
  - At each, $`p^2`$ exactly divides $`(p-1)!+1`$.
  - The cofactor is $`1`$ at $`p=5`$: that is the solution $`4!+1=5^2`$.
  - It is $`2834329`$ at $`p=13`$, and a 1298-digit number at $`p=563`$; neither is a square. So $`n=562`$ is a place where the Wilson test is silent, and $`562!+1=563^2\cdot C`$ fails only because $`C`$ is not a square. The sieve's witness at $`562`$ is $`569`$.
  - Next door, $`561=3\cdot11\cdot17`$, the first Carmichael number, is excluded by $`563`$, since $`563\equiv3\pmod8`$.
- **Class groups.** PARI's `quadclassunit` takes about two minutes at $`n=170`$, but it did not finish at $`n=208`$ or $`211`$ within an hour (discriminants of about 60 digits, 2-rank above 30). At $`n=210`$ it finished in 39 minutes (conditional, as in 47.3): the class group is pure genus, $`h^+=2^{29}=2^{\mu-1}`$ with $`g_{210}=1`$, every class of order $`2`$, and $`R^+\approx3.83\times10^{20}`$, so $`R^+/T_n\approx8.4\times10^{17}`$ (`research/brocard/class_pari_210.json`). Nothing here depends on it: 45.8 is settled exactly at all three $`n`$.
- **What this is.** Every fact here is classical: Wilson's theorem, and the valuation test, which is the $`k=1`$ case of the reflection formula in Supplement 44. Together they show why $`209`$ and $`210`$ fall to a single prime. They reach no new $`n`$: everything here lies far inside the searched range. The Wilson-prime facts and the window are checks in `brocard_class.py`.

**Review 47.8 (a second journal note, 16 October 2026: the Euclid primes past $`211`$).** The note took $`211`$ as a pattern and looked for the next primes of the form $`p\#+1`$ that do the same double duty.
- **What holds.** $`31\#+1=200560490131`$ is prime, $`\equiv3\pmod8`$, and not a Wilson prime (Costa–Gerbicz–Harvey). So it settles $`n=31\#-1`$ and $`n=31\#`$, as 47.7 says. Both lie below $`10^{15}`$.
- **The list was not a list of primes.** It labelled $`p\#+1`$ for $`p=13,17,19,23,29`$ as "mirrors" or "candidate workers". All five are composite: $`59\mid13\#+1`$, $`19\mid17\#+1`$, $`347\mid19\#+1`$, $`317\mid23\#+1`$ and $`331\mid29\#+1`$. Wilson's theorem needs a prime, so these do nothing.
- **The residue is not 2-adic.** $`\nu_2(p\#)=1`$ for every $`p`$. What decides $`p\#\bmod 8`$ is the odd part: $`\prod_{3\le q\le p}q\equiv(-1)^{c(p)}\pmod4`$, where $`c(p)`$ counts the primes $`q\le p`$ with $`q\equiv3\pmod4`$. So $`p\#+1\equiv3\pmod8`$ exactly when $`c(p)`$ is even. That parity flips at every prime $`\equiv3\pmod4`$; it has no period.
- **Not sparse.** Eleven primes $`p\le3229`$ make $`p\#+1`$ prime: $`2,3,5,7,11,31,379,1019,1021,2657,3229`$. Each is proved prime here by Pocklington's test, which applies because $`p\#+1-1=p\#`$ is fully factored. Seven of the eleven are $`\equiv3\pmod8`$. What is rare is a prime of the form $`p\#+1`$, not the residue.
- **The next ones.** After $`31`$, the next, $`379\#+1`$ (154 digits), is $`\equiv7\pmod8`$ and does not settle its neighbour. The next that do are $`1019\#+1`$ and $`1021\#+1`$ (425 and 428 digits), then $`2657\#+1`$ and $`3229\#+1`$.
- **What they give Brocard.** For such a prime $`p`$, $`n=p-2`$ is excluded unconditionally. For instance $`n=1019\#-1`$, a number of 425 digits, is not a solution. $`n=p-1=p\#`$ is excluded only if $`p`$ is not a Wilson prime, which cannot be checked at this size. Nothing here needs the primorial: every $`n`$ with $`n+2`$ a prime $`\equiv\pm3\pmod8`$ is excluded the same way, and those are about one $`n`$ in $`2\ln n`$. Each such exclusion settles a single $`n`$ and says nothing about the $`n`$ between them.
- **Kept.** The residue rule, and the Euclid primes with $`p\le400`$, are checks in `brocard_class.py`. The run to $`3229`$ is `research/brocard/euclid_primes.out`, from `research/brocard/euclid_primes.py`.

**Remark 47.9 (the factorial analogue, and working back from $`1019`$).** The question: measure $`7!`$ against the Euclid forms, run the same process with factorials in place of primorials, and use $`1019`$ as a reference point to work backwards.
- **The distance is the composites.** $`n!=C_n\cdot n\#`$, where $`C_n`$ is the product of the composite numbers up to $`n`$. So every Brocard number is a scaled Euclid number, $`n!+1=C_n\cdot n\#+1`$. For the three solutions, $`C_4=C_5=4`$ and $`C_7=4\cdot6=24`$, so $`7!+1=24\cdot7\#+1=71^2`$. Brocard asks when $`C_n\cdot n\#+1`$ is a square; Euclid asks when $`n\#+1`$ is prime.
- **The factorial version of the process.** Replace the prime $`p\#+1`$ by a factorial prime $`q=m!+1`$.
  - Wilson still gives $`q\mid(q-1)!+1`$, so $`n=m!`$ is excluded by $`q`$ unless $`q`$ is a Wilson prime.
  - But $`q\equiv1\pmod8`$ for $`m\ge4`$, since $`8\mid m!`$. So $`2`$ is a residue and the $`n=q-2`$ test never fires. Here the obstruction really is 2-adic.
  - The factorial primes with $`m\le160`$ are $`m=1,2,3,11,27,37,41,73,77,116,154`$, each proved here by Pocklington's test ($`q-1=m!`$ is fully factored). Only $`11!+1=39916801`$ lies inside the Wilson-prime search, so only $`n=11!`$ is settled this way, and it is below $`10^9`$ anyway.
- **Working back from $`1019`$.** The $`p`$ with $`p\#+1`$ prime follow no growth law that can be inverted. Caldwell and Gallot's heuristic (*Math. Comp.* 71, 2002) predicts only a count, about $`e^\gamma\ln x`$ such $`p\le x`$. Between $`7`$ and $`1019`$ that is about $`9`$; there are $`4`$ ($`11,31,379,1019`$). Starting from $`1019`$, nothing recovers $`31`$ or $`379`$.
- **For Brocard.** Each prime found this way settles one or two $`n`$ next to it. None of it reaches the $`n`$ in between, which is where the open problem lives. The identity and the factorial primes are checks in `brocard_class.py`.

**Review 47.10 (an external "verification and audit summary", 16 October 2026).** It called the framework "mathematically sound, self-consistent, and structurally rigorous". It verified three facts and then gave a blueprint.
- **The three facts.**
  - $`\mathbb Z/5040\cong\mathbb Z/16\times\mathbb Z/9\times\mathbb Z/5\times\mathbb Z/7`$ is correct.
  - $`196560=39\cdot7!`$ is correct, and it is already Identity 9.10, where it is cited without being made to identify anything. The 196560 minimal vectors have norm $`4`$ in the even unimodular scaling, not $`2`$.
  - $`26861`$ is correct as the first prime at which primes $`\equiv1\pmod4`$ outnumber those $`\equiv3\pmod4`$ (Leech, 1957). It is not a threshold: the lead returns at $`26863`$, changes again at $`616841`$, and changes 106 times below $`7\times10^5`$, and infinitely often (Littlewood, 1914). The bias does come from prime squares lying in the class $`1\bmod 4`$ (Rubinstein–Sarnak, 1994, under GRH and a linear-independence hypothesis), but that is the fact that odd squares are $`1\bmod 8`$, not Fermat's little theorem.
- **The blueprint is not a set of statements.** Sentences such as "Wilson's theorem acts as a self-authenticating passport" or "this guarantees that local statistical waves never corrupt the rigid arithmetic architecture" assert nothing that could be checked. The bound quoted from Proposition 45.2 is missing its formula; it is $`k\le(n+2)/4`$, and Theorem 46.3 sharpens it to $`j\in\{1,2,3,6\}`$ for $`n\ge2\cdot10^6`$. "$`196560=39\cdot7!`$ proves that factorial scaling mirrors optimal packings" is not a proof of anything.
- **Where patterns of primes can and cannot help.** The note, and the question that came with it, ask to combine every known way of grouping primes (CRT, Fermat, Wilson, Dirichlet, the totient, Euclid primes). The record already draws the line.
  - *Alone, they cannot separate large $`n`$ from a solution.* Any such pattern is a congruence condition to some fixed modulus $`M`$, and $`n!+1\equiv1\pmod M`$, a square, as soon as $`M\mid n!`$ (45.1). The only local obstructions come from primes $`p>n`$ that depend on $`n`$: the hunter, one $`n`$ at a time.
  - *With size, they do.* Theorem 46.3 is exactly such a combination: the laws of apparition (Fermat and Euler for Lucas sequences), Dirichlet's theorem in explicit form (Bennett–Martin–O'Bryant–Rechnitzer), the totient bound (Rosser–Schoenfeld) and rank halving. Weighed against the size of the unit, they cut the exponent from about $`n/4`$ values to four, for every $`n\ge2\cdot10^6`$ at once.
  - *What is left is itself a prime-pattern problem.* Open 46.6 asks how the parity of $`\nu_p(n!)`$ is distributed over the primes $`p\le n/2`$ in the classes $`\pm1\bmod 2j`$, weighted by $`\ln p`$. That is the place where Dirichlet- and Chebyshev-type equidistribution, in the intervals $`(n/(k+1),n/k]`$ and for small primes, would have to do the work.

### Grade and scope

- **Grade.**
  - Lemma 47.0 is proved, citing Breusch; the cited step is checked to $`10^6`$.
  - Computation 47.1 is exact and unconditional for $`4\le n\le52`$.
  - The data for $`53\le n\le170`$ come from PARI's `quadclassunit`, which is conditional on GRH and on PARI's default parameters. A rerun with the larger parameter `tech=[0.1,6]` gives the same groups, invariants and regulators for every $`n\le130`$ (`research/brocard/class_pari_tech6.json`). PARI's algorithm is randomized. At $`n=67`$, $`104`$, $`113`$, $`118`$ and $`124`$ a run stopped with an internal error and was repeated; at the last four the repeat used `[0.3,6]`.
  - Proposition 47.2 is proved, from Dirichlet's formula and Gauss's genus theory.
  - Comparison 47.3 is data. Cohen–Lenstra is a conjecture; Fouvry–Klüners is a theorem about averages, not about this family.
  - Remark 47.4 is exposition of classical results. Correction 47.5 is exact. Review 47.6 is checked against the data, and its two facts are in the self-test. Remark 47.7 is exact and classical, with Costa–Gerbicz–Harvey cited for the Wilson primes beyond $`10^4`$. Review 47.8 is exact: the Euclid primes are proved prime, and the factors of the composite cases are given. Remark 47.9 is exact except for the Caldwell–Gallot count, which is a heuristic. Review 47.10 is a reading against the record; its prime-race counts were recomputed to $`7\times10^5`$.
- **New here, as far as we know:**
  - the class groups of $`\mathbb Z[\sqrt{K_n}]`$ as a family, and the observation that they are genus plus a small remainder;
  - 45.8 in the form $`g_n<G_n`$;
  - the thin spot at $`n=33`$;
  - the correction at $`n=8`$.
- **Not new.** Reduction of indefinite forms, genus theory, the class number formula, Cohen–Lenstra, Fouvry–Klüners, Hecke, Zagier.
- **For the framework.** Class numbers are still not a proof ingredient. They explain why 45.8 should be true: the principal genus is small, as for random fields, and the ceiling grows exponentially. They also show where it comes closest to failing, at $`n=33`$. They do not shorten the gap to a proof.
- **For CI.** Add `python3 scripts/brocard_class.py --selftest` to the certificate workflow.

**Floor, 15 October 2026 (after Supplement 47).**
- **Unconditionally.** No solution for $`8\le n\le10^9`$, and none on the window past $`10^{15}`$ (44.4, 44.5). A solution with $`n\ge2\cdot10^6`$ has exponent $`j\in\{1,2,3,6\}`$ (46.3, computer-assisted; independent check pending).
- **Conditionally.** Only $`4,5,7`$ under Baker's explicit abc (45.5).
- **Still open.** Open 7.3. Open 45.8 implies it, and for $`n\ge7`$ Open 45.8 is the bound $`g_n<G_n`$ on the principal genus (47.2), true for $`29\le n\le8000`$. Open 46.6 reduces Open 7.3 to $`j=1`$.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 12 of 18** · [← Chapter 11](chapter-11.md) · [Chapter 13 →](chapter-13.md)
