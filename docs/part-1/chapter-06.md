**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 6 of 6** · [← Chapter 5](chapter-05.md)

---

## Wagstaff landings

Ring: $`\mathbb{Z}`$. Wagstaff numbers $`W(p)=(2^p+1)/3`$ for odd $`p`$; Mersenne is the minus side. The product $`W(p)\cdot M(p)=(4^p-1)/3`$ is algebra for every odd $`p`$ (same grade as Correction <a href="chapter-03.md#cor:f81" data-reference-type="ref" data-reference="cor:f81">100</a>).

<div id="res:waghead" class="computation">

**Computational Result 174** (Registry 118: the head). *$`W(3)=3`$, $`W(5)=11`$, $`W(7)=43`$. These are Rabinowitsch $`3`$, the $`11`$-cell, and the disc of $`11`$. The same integers as $`\lvert d\rvert(p)=4p-1`$ starting at $`3`$: $`4\cdot3-1=11`$, $`4\cdot11-1=43`$, $`4\cdot43-1=171=9\cdot19`$ (chain stops). $`43`$ is both the value $`W(7)`$ and a Wagstaff exponent.*

</div>

<div id="res:bothsides" class="computation">

**Computational Result 175** (Registry 119: both sides at $`p=5`$ and $`p=7`$).

<div class="center">

| *$`p`$* | *$`W(p)`$*              | *$`M(p)=2^p-1`$*                 | *already on this ring* |
|:------|:----------------------|:-------------------------------|:-----------------------|
| *$`5`$* | *$`11`$ (cell)*         | *$`31`$ (SS; $`f_{11}(4)`$)*       | *both*                 |
| *$`7`$* | *$`43`$ (disc of $`11`$)* | *$`127`$ (2-power $`t_0`$ freeze)* | *both*                 |

</div>

*$`W(5)\cdot M(5)=341`$, $`W(7)\cdot M(7)=5461`$. The product is algebra; the landings are not. $`41`$ produces no Wagstaff prime.*

</div>

<div id="res:thirtyone" class="computation">

**Computational Result 176** (Registry 112: $`31`$). *$`31`$ is $`M_5`$, a full NMC triple, and a Wagstaff exponent. Further:*

- *$`f_{11}(4)=31`$, the skipped even $`n`$ between corner $`n=3`$ ($`23`$) and $`n=5`$ ($`41`$);*

- *$`S(2\cdot7!)=S(10080)`$ adjoins *only* $`31`$ (needs the extra $`2`$ so that $`32\mid N`$);*

- *$`W(11)-1=682=2\cdot11\cdot31`$.*

*Not a cell vertex: corner $`n`$ are $`\{0,3,5,6\}`$.*

</div>

<div id="res:eulerspine" class="computation">

**Computational Result 177** (Registry 127: Euler-$`11`$ spine). *$`f_{11}(n)=n^2+n+11`$ at $`n=0,\dots,9`$ (the Rabinowitsch range $`0..p-2`$) is $`\displaystyle 11,13,17,23,31,41,53,67,83,101,`$ all prime. This is cells, NMC triples, W-only, the $`17`$-disc, $`\mathrm{SG}(41)`$, and the last value $`101`$ a Wagstaff exponent. $`31`$ is $`n=4`$ of this list.*

</div>

<div id="log:167wag" class="logged">

**Logged Observation 178** (Registry 125: $`167`$ third construction). *$`41\to83\to167`$ is the Sophie Germain chain through the $`41`$-cell’s own SG ray. $`167`$ is also a Wagstaff exponent (condition (c) of NMC, not (a) or (b)). Registry <a href="#sec:cells" data-reference-type="ref" data-reference="sec:cells">4</a> Entry 6 already refused to merge $`167`$ as SG terminus with twin-admissibility. This is a third construction. Not merged.*

</div>

## New Mersenne Conjecture

<div id="cited:nmc" class="citedtheorem">

**Cited Theorem 179** (Registry 121; Bateman–Selfridge–Wagstaff 1989). *For any odd natural number $`p`$, if two of the following hold, then so does the third: (a) $`p=2^k\pm1`$ or $`p=4^k\pm3`$ for some integer $`k\ge1`$; (b) $`2^p-1`$ is prime; (c) $`(2^p+1)/3`$ is prime. If $`p`$ is odd composite then (b) and (c) are both false, so the conjecture holds vacuously. The nine known (and expected terminal) triples are $`\{3,5,7,13,17,19,31,61,127\}`$.*

</div>

<div id="res:nmccensus" class="computation">

**Computational Result 180** (Registry 120: census on this ring). *No scanned framework prime has exactly two of (a)(b)(c). Census:*

<div class="center">

|   *$`p`$* | *$`\#`$* | *which* | *job*                                          |
|--------:|:-------|:--------|:-----------------------------------------------|
| *$`3,5`$* | *$`3`$*  | *a b c* | *Rabinowitsch, divide $`7!`$*                    |
|   *$`7`$* | *$`3`$*  | *a b c* | *last factorial prime; $`W=43`$, $`M=127`$*        |
|  *$`11`$* | *$`1`$*  | *c*     | *cell/Heegner, W-only*                         |
|  *$`13`$* | *$`3`$*  | *a b c* | *$`S(7!)`$; $`W(13)-1=13\#/11`$*                   |
|  *$`17`$* | *$`3`$*  | *a b c* | ***only cell in the nine triples**; $`F_2`$*     |
|  *$`19`$* | *$`3`$*  | *a b c* | *$`S(7!)`$*                                      |
|  *$`23`$* | *$`1`$*  | *c*     | *$`\mathrm{SG}(11)`$, W-only*                    |
|  *$`29`$* | *$`0`$*  | *—*     | *$`29`$-corner, silent*                          |
|  *$`31`$* | *$`3`$*  | *a b c* | *$`M_5`$; $`f_{11}(4)`$; $`S(2\cdot7!)`$*            |
|  *$`41`$* | *$`0`$*  | *—*     | *hub / Heegner $`-163`$, silent*                 |
|  *$`43`$* | *$`1`$*  | *c*     | *disc of $`11`$, W-only, and $`W(7)`$*             |
|  *$`53`$* | *$`0`$*  | *—*     | *tell, silent*                                 |
|  *$`59`$* | *$`0`$*  | *—*     | *$`\mathrm{SG}(29)`$, silent*                    |
|  *$`61`$* | *$`3`$*  | *a b c* | *triple off the $`7!`$-ring*                     |
|  *$`67`$* | *$`1`$*  | *a*     | *disc of $`17`$; form-only (Mersenne’s $`67`$)*    |
|  *$`71`$* | *$`0`$*  | *—*     | *Brocard, silent*                              |
|  *$`83`$* | *$`0`$*  | *—*     | *$`\mathrm{SG}(41)`$, silent*                    |
|  *$`89`$* | *$`1`$*  | *b*     | *$`11`$-step / $`F_{11}`$, M-only*                 |
| *$`127`$* | *$`3`$*  | *a b c* | *$`2`$-power $`t_0`$ freeze $`=M_7`$, not $`t_0(80)`$* |
| *$`163`$* | *$`0`$*  | *—*     | *disc of $`41`$, silent*                         |
| *$`167`$* | *$`1`$*  | *c*     | *$`\mathrm{SG}^2(41)`$, W-only exponent*         |

</div>

*Impact, not a derivation of NMC from $`7!`$: the $`11`$-ray is the Wagstaff-only cluster $`\{11,23,43,167\}`$; $`17`$ is the only cell among the nine triples; the hub $`41`$ and Brocard $`71`$ are NMC-silent; $`89`$ is Mersenne-only on the $`11`$-step; $`67`$ is the form-only disc of $`17`$ (original Mersenne false positive). Last expected triple is $`127=M_7`$, the $`2`$-power freeze, not $`t_0(80)`$.*

</div>

<div id="rem:core2" class="remark">

**Remark 181** (the surviving core after September 10). *Promoted additions: the walk theorem (Registry <a href="chapter-04.md#thm:walk" data-reference-type="ref" data-reference="thm:walk">130</a>), the $`S(N)`$ census and disc-sandwich steps, the Heegner split, the Wagstaff head and the $`p=5,7`$ landings including $`31`$, the Euler-$`11`$ spine, the NMC census, and the Fermat/$`w`$ integer identities. Logged and not promoted: $`j`$-root $`23\cdot29`$, Ramanujan remainder $`24`$, Mills $`P_3=w`$, $`167`$ as third construction, NMC as a theorem about $`7!`$. Failed: occupancy tilings $`16\times72`$ and $`160\times72`$; $`f(81)`$ as $`163`$-discovery; Mills $`P_1`$ and $`P_4`$ as ring structure. The sharpest open question of Remark <a href="chapter-03.md#rem:core" data-reference-type="ref" data-reference="rem:core">104</a> is unchanged: why the Brown partner of $`7!`$ is the largest supersingular prime. A new well-posed open item sits next to it: why the $`11`$-ray is the Wagstaff-only NMC cluster while the $`41`$-hub is silent.*

</div>

# Computational certificates

The following are verbatim outputs of exact-arithmetic recomputations, each reproducing a load-bearing figure from the text. Integer and rational arithmetic throughout (Python `int`/`Fraction`; sympy for factorization, Hermite normal form, and determinants).

## Totient anchor and cap (Theorems <a href="chapter-01.md#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a>, <a href="chapter-01.md#thm:cap" data-reference-type="ref" data-reference="thm:cap">35</a>)

    [A] phi(5040) = 1152 = |W(F4)| = 2^7*3^2 = 1152
        |W(E8)| = 696729600 = {2: 14, 3: 5, 5: 2, 7: 1}
        696729600 a totient of any k! (k<=15): False

## Admissible box (Theorem <a href="chapter-01.md#thm:box" data-reference-type="ref" data-reference="thm:box">21</a>)

    [B] admissible(5040,{0,2}): product formula = 360 ; direct enumeration = 360
        axes = {2: 8, 3: 3, 5: 3, 7: 5}

## Filter collapse (Lemma <a href="chapter-02.md#lem:vac" data-reference-type="ref" data-reference="lem:vac">71</a>)

    [F] twin-admissible: 360 ; GS-DR survivors: 120 ; all == 8 mod 9: True

## Signed character (Correction <a href="chapter-02.md#cor:char" data-reference-type="ref" data-reference="cor:char">72</a>)

    [S] mod-23 symbols on core set: [1, -1, 1, -1, 1] ; sum = 1

## Golay code and Steiner system (Results <a href="chapter-02.md#res:golay" data-reference-type="ref" data-reference="res:golay">39</a>, <a href="chapter-02.md#res:steiner" data-reference-type="ref" data-reference="res:steiner">40</a>)

    [G] Golay weight enumerator: {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
    [G] octads: 759 ; 5-subsets covered once: True ; count 42504 = C(24,5) = 42504
    [G] octad intersection sizes: {0: 11385, 2: 170016, 4: 106260}

## Octonionic Leech certificate (Theorem <a href="chapter-02.md#thm:octleech" data-reference-type="ref" data-reference="thm:octleech">60</a>)

    [L] octonionic Leech: stored basis rank 24 ; parametrization determinant 4096
    [L] Wilson-norm Gram integral: True ; even diagonal: True ; det(Gram) = 1
        2L subset of Ls cap L-sbar: True ; norm-2 shell cap ideals: 0 (rootless)

The full membership sweeps (the $`196560`$-vector census in both lattice realizations, the $`57{,}600`$-pair order bound, the $`2160`$-vector norm-$`2`$ shell exclusion, the $`384`$-dictionary refutation, and the $`1344`$ transfer-dictionary count) were executed exhaustively in the sessions of record; the summary certificates above reproduce their load-bearing outputs.

## Base-free period spectra (Theorem <a href="chapter-02.md#thm:spectrum" data-reference-type="ref" data-reference="thm:spectrum">80</a>, Registry 69)

    [T1] period spectrum = divisors(p-1), verified over all bases:
      p=11: divisors[1,2,5,10]     p=17: [1,2,4,8,16]
      p=29: [1,2,4,7,14,28]        p=41: [1,2,4,5,8,10,20,40]
      p=53: [1,2,4,13,26,52]       p=71: [1,2,5,7,10,14,35,70]
      p=83: [1,2,41,82]            all empirical-match = True
    [T3/69] hexagon test 3|(p-1): FALSE for all 7 anchors (none carry C3/C6)
            p mod 3 = 2 for every anchor
    [T2/70] divisor common to all 7 anchors: {1,2} (the -1 involution)
    [T4] period-3 prime | b^2+b+1: b=2 ->7, b=3 ->13, b=5 ->31, b=10 ->37
    [T5] base-2 repunits 2^n-1 = Mersenne (3,7,31,127,8191,... all prime)
    [T7] 1001=7*11*13 | b^6-1: TRUE only at b=10 (base-dependent), FALSE b=2..6

# August 19 independent recomputation

Exact integer arithmetic except Registry 93 (Decimal, $`80`$ digits). Carmichael generation by Korselt on squarefree odd composites; $`43`$ numbers below $`10^6`$, matching the known census.

    [93] e^(pi*e) = 5113.98499975193...
         floor-5041 = 72 ; round-5041 = 73
         e^(pi*e-5040) = 7.321004... x 10^{-2186}
         (reported 7.282 x 10^{-2186} is false)
    [94] 73^2 - 5040 = 289 = 17^2  (exact, and a different object)
    [96] k=6 => p=5; 5+30=35=5*7 composite. offsets {12,30,42}
         factor as {2^2*3, 2*3*5, 2*3*7}; any p dividing an offset dies.
    [97] n=71..88 with n^2-5040 square:
         (71,1), (72,144=12^2), (73,289=17^2), (81,1521=39^2),
         (83,1849=43^2), (88,2704=52^2)   --- 6/18
    [98] d(5040)=60; unique Carmichael among {d+1}: 560+1=561=3*11*17
    [99] 43 Carmichaels < 10^6; prime-factor frequency:
         13: 22/43 = 51.2%   7: 17/43 = 39.5%   17: 10/43 = 23.3%
    [100] U={6,12,18,24,30,36,42}; |S cap G|=3; P(X=3)=12/35
    [101] p==8 (mod 9): 17, 53, 71  (not unique to 53)
    [102] 17-cell {17,29,47,59} all prime
         coprime-to-210 primes in [11,200]: 42
         fully-prime cells: 13 (31.0%)
         P(three specific among 13 of 42)=C(39,10)/C(42,13)=2.49%
    [103] non-anchor members {23,53,59,71,83}
         53: C11-dies + C41-surv  (unique span)
         71: C29-surv + C41-surv  (dual, both surviving)
    [104] alpha(13)=7 = F_7; (5/13)=-1; 7 | 14  holds

# September 10 independent recomputation

Exact integer arithmetic. Sandwich by divisor-pair scan; primality by trial division. NMC flags from the classical exponent lists (A000043, A000978, A122834).

    [106] T = 12^2 + 12*6 + 6^2 = 252 ; V = 20*T = 5040
          3-valent: 2E=3V=15120, E=7560, F=E-V+2=2522 (12 pent + 2510 hex)
          dual geodesic: V*=10T+2=2522, F*=20T=5040 triangles
    [107] 71^2 = 5041 = 5040 + 1
          12x420:  (5041 mod 12, floor(5041/12) mod 420) = (1, 0)
          144x35:  (5041 mod 144, floor(5041/144) mod 35) = (1, 0)
          72x70:   (5041 mod 72,  floor(5041/72)  mod 70) = (1, 0)
    [108] 4159 = 28*144 + 127  =>  (127, 28) on 144 x 35
          x-orbit landing on 72 x 70: (0, 1)
    [109] phi(5040) = 1152
          occupancy width 72: 24 x 48
          16 | 5040 ? False     160 | 55440 ? False
    [110] S(5040) = [2, 3, 5, 7, 11, 13, 17, 19, 29, 41, 71]
    [111] 43 in S(55440) = True
          67 in S(5040*11*17=942480) = True
          163 needs 3^4 and 41
    [112] 31 in S(5040) = False
          31 in S(10080) = True ; S(10080)\S(5040) = [31]
          f_11(4) = 31 ; W(11)-1 = 682 = 2*11*31
    [113] cellsContaining(41) = [11, 29, 41]
          11 cap 41 = {41, 53} ; 29 cap 41 = {41, 71}
          CELL_17 = {17, 29, 47, 59} ; 47 in S(5040) = False
    [114] 1-4p = -7,-11,-19,-43,-67,-163
          f_41(0,3,5,6) = 41,53,71,83
    [115] 17*80+1 = 1361 ; CRT (1,2,1,3) mod (16,9,5,7) = 1361
          11^3 + 30 = 1361 ; 11^3 + 29 = 17*80
    [116] 65537 - 17 = 65520 = 13*5040
    [117] 7*(89^2 - 1) = 55440 = 11*5040
          (89^2 - 1)/2520 = 22/7
    [118] W(3),W(5),W(7) = 3,11,43
          4*3-1=11 ; 4*11-1=43 ; 4*43-1=171=9*19
    [119] 11*31 = (4^5-1)/3 ; 43*127 = (4^7-1)/3
    [120] NMC triples cap cells = {17}
          count==2 among census: none
    [122] 640320 = 960*23*29
    [123] (960**3 + 744) % 5040 = 24
          (5280**3 + 744) % 5040 = 24
    [127] [n*n+n+11 for n in 0..9] = 11,13,17,23,31,41,53,67,83,101
    [128] 1361 % 71 = 12 ; 83 % 71 = 12

# References

- J. H. Conway, N. J. A. Sloane, *Sphere Packings, Lattices and Groups*, 3rd ed., Springer, 1999.

- R. T. Curtis, A new combinatorial approach to $`M_{24}`$, *Math. Proc. Camb. Phil. Soc.* 79 (1976).

- J. H. Conway, A characterisation of Leech’s lattice, *Invent. Math.* 7 (1969).

- I. Frenkel, J. Lepowsky, A. Meurman, *Vertex Operator Algebras and the Monster*, Academic Press, 1988.

- R. E. Borcherds, Monstrous moonshine and monstrous Lie superalgebras, *Invent. Math.* 109 (1992).

- A. P. Ogg, Automorphismes de courbes modulaires, *Sém. Delange–Pisot–Poitou* (1974).

- T. A. Springer, Regular elements of finite reflection groups, *Invent. Math.* 25 (1974).

- G. Rabinowitsch, Eindeutigkeit der Zerlegung in Primzahlfaktoren in quadratischen Zahlkörpern, *J. Reine Angew. Math.* 142 (1913).

- R. A. Wilson, Octonions and the Leech lattice, *J. Algebra* 322 (2009).

- D. D. Wall, Fibonacci series modulo $`m`$, *Amer. Math. Monthly* 67 (1960).

- Z.-H. Sun, Z.-W. Sun, Fibonacci numbers and Fermat’s last theorem, *Acta Arith.* 60 (1992).

- F. G. Dorais, D. Klyve, A Wieferich prime search up to $`6.7\times10^{15}`$, *J. Integer Seq.* 14 (2011).

- L. J. Mordell, The definite quadratic forms in eight variables with determinant unity, *J. Math. Pures Appl.* (1938).

- P. T. Bateman, J. L. Selfridge, S. S. Wagstaff, Jr., The new Mersenne conjecture, *Amer. Math. Monthly* 96 (1989).

- W. H. Mills, A prime-representing function, *Bull. Amer. Math. Soc.* 53 (1947).

- M. Goldberg, A class of multi-symmetric polyhedra, *Tohoku Math. J.* 43 (1937).

- H. Coxeter, Regular Polytopes, 3rd ed., Dover, 1973.

---

**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 6 of 6** · [← Chapter 5](chapter-05.md)
