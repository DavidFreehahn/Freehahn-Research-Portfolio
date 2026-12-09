**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 1 of 6** · [Chapter 2 →](chapter-02.md)

---

# Research record, Part 1: Foundations

*One record in two parts: [Part 1, Foundations](README.md) and [Part 2, Brocard, Pell and the lattices](../part-2/README.md); start from [the record's start page](../README.md). Part 1 was earlier called Master Reference 11 and Part 2 Master Supplement 12: in the text below, "Master 11" means Part 1 and "Master 12" means Part 2.*

**A Complete Reference: the Reduced Residue System modulo 5040, its Exceptional-Group Structure, the 5041 Geometry, and the Heegner–Wagstaff–NMC Census**

Consolidated archival edition — Foundations 1–6 unified, August 19 audit (Entries 93–105), September 10 session (Entries 106–128). Freehahn Framework working record, 11 September 2026.

> **Reading note (1 October 2026).** This is a Markdown rendering of [`foundations.tex`](foundations.tex), converted with pandoc so that every statement and proof is readable on GitHub. The TeX file is the source; theorem numbers here are pandoc's running numbers, and the registry numbers in each title are the stable references. Later work regrades some entries: Master 12 §R gives each registry row's current status in its last column, and the corrections that touch Master 11 are indexed in Master 12 §22.4 and §24.15 (notably Registry 10/158: φ(5040) = |W(F₄)| as integers only, the groups are not isomorphic; Registry 13: see baseline §8; Registry 22: five order-12 classes; Registry 32 and 66: resolved). The current statements are collected in the [baseline](../CURRENT-RESULTS.md).

## Abstract

This document consolidates the Freehahn Framework into a single reference. The framework studies the reduced residue system of $`\mathbb{Z}/5040\mathbb{Z}`$ ($`5040=7!`$) and the structures it touches: the Weyl group $`W(F_4)`$, the Hurwitz and octavian arithmetic behind $`W(E_8)`$, the Golay–Leech–Conway tower, and the modular-form and complex-multiplication bridges toward the Monster. Every load-bearing statement is classified as a *Theorem* (proved), a *Computational Result* (verified in exact integer or rational arithmetic, exhaustive unless stated), a *Cited Theorem* (external, attributed), a *Correction*, a *Refuted Claim*, or a *Logged Observation* (arithmetically true, mechanism not yet established, retained on file). Corrections layer onto the record rather than erasing it. Computational certificates for the principal results are given inline and collected in the appendix "Computational certificates".

---

# Conventions and standard of evidence

## Classification

Each substantive claim carries one of the following statuses.

- **Theorem / Lemma / Proposition.** Proved, with proof given or cited.

- **Computational Result.** Verified in exact arithmetic. “Exhaustive” means every case in a finite space was checked; “sampled” means a stated random subset, used only for corroboration, never as sole support of a promoted claim.

- **Cited Theorem.** An external result used as input, with attribution.

- **Correction.** A repair of a previously recorded figure or argument. The superseded statement is named, not deleted.

- **Refuted Claim.** A previously entertained statement shown false.

- **Logged Observation.** Two independent constructions hit the same integer and no generating map is yet known. Retained, never promoted without a mechanism, never discarded without disproof. This is *not* a verdict of coincidence: it is an open item on the same evidence standard as a theorem. An occupancy or CRT test that kills a geometric claim is a Refuted Claim, not a shrug.

- **Anomaly (session register).** Session shorthand aligned with the above: *holds* $`=`$ Theorem or Computational Result; *open* $`=`$ Logged Observation; *failed* $`=`$ Refuted Claim or Correction of a tautology.

## Arithmetic

All load-bearing computation is performed in exact integer or rational arithmetic. No floating-point value supports any promoted claim. The single appearance of high-precision floating point (the Ramanujan constant, §<a href="#sec:heegner" data-reference-type="ref" data-reference="sec:heegner">10</a>) is a display of a cited exact identity, not evidence. Octonion arithmetic is carried in *doubled integer coordinates*: a vector $`x\in\tfrac12\mathbb{Z}^8`$ is stored as $`2x\in\mathbb{Z}^8`$, so that products, which introduce at most one factor of $`\tfrac 12`$, remain integral and exact; norms are recovered by $`N(x)=\tfrac14\sum(2x_i)^2`$.

## The base ring discipline

A recurring failure mode in early work was mixing arithmetic regimes. The framework’s core lives in $`\mathbb{Z}`$: the residue system, the totient anchor, the Hurwitz and octavian orders all have integer or half-integer coordinates with inner products in $`\{0,\pm\tfrac 12,\pm1\}`$. The golden ratio $`\varphi`$ does *not* live in this regime; it enters only in the $`\mathbb{Z}[\varphi]`$ coordinatization of $`E_8`$ (§<a href="#sec:icosian" data-reference-type="ref" data-reference="sec:icosian">28</a>) and, in residue form, through the Legendre symbol $`(\tfrac5p)`$ (§<a href="#sec:fibonacci" data-reference-type="ref" data-reference="sec:fibonacci">23</a>). Every section states its ring before its claims.

## A note on provenance

Statements are labelled by how they are known, not by who asserted them. Several results below originate as conjectures or exploratory scripts that were then tested; the label records the outcome of the test. Where a claim arrived wrapped in interpretive language, that language is stripped and only the checkable content is retained.

# The registry

The following table indexes every numbered result. Section references point to the full statement and, where applicable, proof and certificate.

|  \# | Statement                                                                                                               | Status              | §                                                                                                |
|----:|:------------------------------------------------------------------------------------------------------------------------|:--------------------|:-------------------------------------------------------------------------------------------------|
|  \# | Statement                                                                                                               | Status              | §                                                                                                |
|     | $`\log_2 3`$ convergent denominators vs. framework integers                                                               | Logged              | <a href="#sec:diophantine" data-reference-type="ref" data-reference="sec:diophantine">3</a>      |
|   2 | Primitive-root mechanism for Entry 1                                                                                    | Refuted             | <a href="#sec:diophantine" data-reference-type="ref" data-reference="sec:diophantine">3</a>      |
|   3 | Core-cell corner identity $`2\cdot41+1=83=41+42`$                                                                         | Theorem             | <a href="#sec:cells" data-reference-type="ref" data-reference="sec:cells">4</a>                  |
|   4 | (queue, no claim)                                                                                                       | —                   | —                                                                                                |
|   5 | Cell family $`\{11,29,41\}`$ from $`2p+1=p+k`$                                                                              | Theorem             | <a href="#sec:cells" data-reference-type="ref" data-reference="sec:cells">4</a>                  |
|   6 | $`167`$ double-appearance; primitive-root pattern                                                                         | Refuted             | <a href="#sec:cells" data-reference-type="ref" data-reference="sec:cells">4</a>                  |
|   7 | Base-rate correction to Entry 5 (Euler density)                                                                         | Correction          | <a href="#sec:cells" data-reference-type="ref" data-reference="sec:cells">4</a>                  |
|   8 | Mod-5 obstruction for Sophie Germain chains                                                                             | Theorem             | <a href="#sec:sg" data-reference-type="ref" data-reference="sec:sg">5</a>                        |
|   9 | Fixed point $`r\equiv-1`$ of $`r\mapsto2r+1`$ mod $`p`$                                                                       | Theorem             | <a href="#sec:sg" data-reference-type="ref" data-reference="sec:sg">5</a>                        |
|  10 | $`\varphi(5040)=1152=\vert W(F_4)\vert `$                                                                                           | Theorem             | <a href="#sec:totient" data-reference-type="ref" data-reference="sec:totient">7</a>              |
|  11 | CRT decomposition of $`(\mathbb{Z}/5040)^\times`$                                                                         | Theorem             | <a href="#sec:totient" data-reference-type="ref" data-reference="sec:totient">7</a>              |
|  12 | $`W`$ = right mult. by Hurwitz unit $`q_H`$, order 6                                                                        | Theorem             | <a href="#sec:W" data-reference-type="ref" data-reference="sec:W">8</a>                          |
|  13 | Central Dichotomy: cells vs. edges as $`W(F_4)`$-sets                                                                     | Theorem             | <a href="#sec:W" data-reference-type="ref" data-reference="sec:W">8</a>                          |
|  14 | Twin-admissible product grid, $`360`$ on $`5040`$                                                                           | Theorem             | <a href="#sec:box" data-reference-type="ref" data-reference="sec:box">9</a>                      |
|  15 | Admissible box multiplicativity up the ladder                                                                           | Theorem             | <a href="#sec:box" data-reference-type="ref" data-reference="sec:box">9</a>                      |
|  16 | Klein-four character localization of the core orbit                                                                     | Computational       | <a href="#sec:box" data-reference-type="ref" data-reference="sec:box">9</a>                      |
|  17 | Heegner–Euler prime cells $`p\in\{11,17,41\}`$                                                                            | Theorem             | <a href="#sec:heegner" data-reference-type="ref" data-reference="sec:heegner">10</a>             |
|  18 | Octavian $`E_8`$: $`240`$ units, exact root profile                                                                         | Computational       | <a href="#sec:octavian" data-reference-type="ref" data-reference="sec:octavian">11</a>           |
|  19 | $`R_h,R_{h_0}`$ order 6, forty $`6`$-cycles                                                                                 | Computational       | <a href="#sec:octavian" data-reference-type="ref" data-reference="sec:octavian">11</a>           |
|  20 | Order-12 obstruction: octavian units order $`\in\{1,2,3,4,6\}`$                                                           | Theorem             | <a href="#sec:oct12" data-reference-type="ref" data-reference="sec:oct12">12</a>                 |
|  21 | Double right-mult. bound (all $`57{,}600`$ pairs)                                                                         | Computational       | <a href="#sec:oct12" data-reference-type="ref" data-reference="sec:oct12">12</a>                 |
|  22 | Bimultiplication reaches order 12 in class $`\Phi_3^2\Phi_{12}`$                                                          | Computational       | <a href="#sec:oct12" data-reference-type="ref" data-reference="sec:oct12">12</a>                 |
|  23 | Theorem 5.6: $`R_h`$ conjugate to $`c^5`$, $`\zeta_6`$-regular                                                                | Theorem             | <a href="#sec:56" data-reference-type="ref" data-reference="sec:56">13</a>                       |
|  24 | Totient anchor does not lift to $`E_8`$                                                                                   | Theorem             | <a href="#sec:cap" data-reference-type="ref" data-reference="sec:cap">14</a>                     |
|  25 | $`E_8`$ theta $`=E_4`$; $`D_4`$ theta and $`24\sigma`$                                                                          | Cited               | <a href="#sec:modular" data-reference-type="ref" data-reference="sec:modular">15</a>             |
|  26 | Leech theta $`=E_4^3-720\Delta`$; $`196560`$ minima                                                                         | Cited               | <a href="#sec:modular" data-reference-type="ref" data-reference="sec:modular">15</a>             |
|  27 | Golay code $`[24,12,8]`$, weight enumerator                                                                               | Computational       | <a href="#sec:golay" data-reference-type="ref" data-reference="sec:golay">16</a>                 |
|  28 | Steiner system $`S(5,8,24)`$ from the octads                                                                              | Computational       | <a href="#sec:golay" data-reference-type="ref" data-reference="sec:golay">16</a>                 |
|  29 | $`M_{24}=\mathop{\mathrm{Aut}}\nolimits `$(Golay); order factorization                                                                 | Cited               | <a href="#sec:golay" data-reference-type="ref" data-reference="sec:golay">16</a>                 |
|  30 | Octad cut of the $`196560`$ minimal vectors                                                                               | Computational       | <a href="#sec:leechbin" data-reference-type="ref" data-reference="sec:leechbin">18</a>           |
|  31 | $`V_\Lambda`$ vs. $`V^\natural`$: $`196884`$ two ways                                                                         | Cited+Comp.         | <a href="#sec:vertex" data-reference-type="ref" data-reference="sec:vertex">19</a>               |
|  32 | Circulating systematic Golay matrix invalid ($`179`$)                                                                     | Correction          | <a href="#sec:golay" data-reference-type="ref" data-reference="sec:golay">16</a>                 |
|  33 | Supersingular primes $`=`$ primes dividing $`\vert \mathbb{M}\vert `$                                                                 | Cited               | <a href="#sec:supersingular" data-reference-type="ref" data-reference="sec:supersingular">20</a> |
|  34 | $`196883=47\cdot59\cdot71`$; McKay $`+1`$                                                                                   | Computational       | <a href="#sec:supersingular" data-reference-type="ref" data-reference="sec:supersingular">20</a> |
|  35 | Largest-prime ladder $`3\to7\to23\to71`$                                                                                  | Computational       | <a href="#sec:supersingular" data-reference-type="ref" data-reference="sec:supersingular">20</a> |
|  36 | Framework-$`71`$ vs. Monster-$`71`$: the $`53`$ tell                                                                          | Logged              | <a href="#sec:supersingular" data-reference-type="ref" data-reference="sec:supersingular">20</a> |
|  37 | Heegner $`\to j`$-function $`\to`$ Monster chain                                                                            | Cited               | <a href="#sec:heegner2" data-reference-type="ref" data-reference="sec:heegner2">21</a>           |
|  38 | Rabinowitsch primes $`=`$ three largest Heegner numbers                                                                   | Cited               | <a href="#sec:heegner2" data-reference-type="ref" data-reference="sec:heegner2">21</a>           |
|  39 | $`e^{\pi\sqrt{163}}=640320^3+744-\varepsilon`$ (40 digits)                                                                | Computational       | <a href="#sec:heegner2" data-reference-type="ref" data-reference="sec:heegner2">21</a>           |
|  40 | Excluded: fine-structure fit; $`403`$-lock; orbit-unzip                                                                   | Refuted             | <a href="#sec:excluded" data-reference-type="ref" data-reference="sec:excluded">22</a>           |
|  41 | Pisano skeleton; $`\pi(5040)=240`$                                                                                        | Computational       | <a href="#sec:fibonacci" data-reference-type="ref" data-reference="sec:fibonacci">23</a>         |
|  42 | Pisano fixed points $`\{24,120,600,3000\}=24\cdot5^k`$                                                                    | Computational       | <a href="#sec:fibonacci" data-reference-type="ref" data-reference="sec:fibonacci">23</a>         |
|  43 | Wall–Sun–Sun scan empty to $`10^6`$; near-miss null                                                                       | Comp.+Cited         | <a href="#sec:fibonacci" data-reference-type="ref" data-reference="sec:fibonacci">23</a>         |
|  44 | $`\mathbb{H}/(1{+}i)\mathbb{H}\cong\mathbb{F}_4`$, generator $`\omega`$                                                     | Computational       | <a href="#sec:f4" data-reference-type="ref" data-reference="sec:f4">24</a>                       |
|  45 | Hexacode $`[6,3,4]_4`$                                                                                                    | Computational       | <a href="#sec:hexacode" data-reference-type="ref" data-reference="sec:hexacode">25</a>           |
|  46 | Golay in MOG coordinates (Curtis)                                                                                       | Computational       | <a href="#sec:mog" data-reference-type="ref" data-reference="sec:mog">17</a>                     |
|  47 | Binary Leech in MOG coordinates: full certificate                                                                       | Computational       | <a href="#sec:leechbin" data-reference-type="ref" data-reference="sec:leechbin">18</a>           |
|  48 | Genus of $`X_0(p)^+`$: Ogg instance check                                                                                 | Computational       | <a href="#sec:genus" data-reference-type="ref" data-reference="sec:genus">30</a>                 |
|  49 | $`53,83`$ genus 1; anchor genus split                                                                                     | Computational       | <a href="#sec:genus" data-reference-type="ref" data-reference="sec:genus">30</a>                 |
|  50 | Genus-weaving law fails at $`97`$ (genus 3)                                                                               | Refuted             | <a href="#sec:genus" data-reference-type="ref" data-reference="sec:genus">30</a>                 |
|  51 | No blockwise Hurwitz dictionary on binary coords                                                                        | Refuted             | <a href="#sec:mog" data-reference-type="ref" data-reference="sec:mog">17</a>                     |
|  52 | Octonionic Leech over the octavian ring                                                                                 | Theorem             | <a href="#sec:octleech" data-reference-type="ref" data-reference="sec:octleech">26</a>           |
|  53 | One-unit diagonal symmetries of $`\Lambda_\mathbb{O}`$ are $`\{\pm1\}`$                                                     | Computational       | <a href="#sec:octsym" data-reference-type="ref" data-reference="sec:octsym">27</a>               |
|  54 | $`B_u(x)=(x\bar u)u=x`$ (Artin); in-session retraction                                                                    | Correction          | <a href="#sec:octsym" data-reference-type="ref" data-reference="sec:octsym">27</a>               |
|  55 | Icosian ring is $`E_8`$; correct golden form                                                                              | Comp.+Cited         | <a href="#sec:icosian" data-reference-type="ref" data-reference="sec:icosian">28</a>             |
|  56 | $`C_{11}`$ dies at $`13\#`$; $`C_{29},C_{41}`$ survive                                                                        | Computational       | <a href="#sec:ladder" data-reference-type="ref" data-reference="sec:ladder">29</a>               |
|  57 | $`\varphi(720720)=138240`$; wheel sieve validated                                                                         | Computational       | <a href="#sec:ladder" data-reference-type="ref" data-reference="sec:ladder">29</a>               |
|  58 | $`911\to1823\to196884`$ retrodictive; blind criterion                                                                     | Logged              | <a href="#sec:retro" data-reference-type="ref" data-reference="sec:retro">31</a>                 |
|  59 | `AdmissibleBox` fiber double-count ($`8640\to360`$)                                                                       | Correction          | <a href="#sec:tools" data-reference-type="ref" data-reference="sec:tools">32</a>                 |
|  60 | Filter-stack vacuity; GS–DR mod-9 collapse                                                                              | Lemma               | <a href="#sec:tools" data-reference-type="ref" data-reference="sec:tools">32</a>                 |
|  61 | Signed-character repair: core sum $`=+1`$                                                                                 | Correction          | <a href="#sec:tools" data-reference-type="ref" data-reference="sec:tools">32</a>                 |
|  62 | $`196884=2^2\,3^3\,1823`$; $`1823`$ is the $`+1`$ artifact                                                                    | Computational       | <a href="#sec:retro" data-reference-type="ref" data-reference="sec:retro">31</a>                 |
|  63 | Wilson PL(7) table $`\cong`$ our Cayley–Dickson oracle                                                                    | Computational       | <a href="#sec:transfer" data-reference-type="ref" data-reference="sec:transfer">33</a>           |
|  64 | Transfer-dictionary count $`=1344=2^6\cdot21`$                                                                            | Computational       | <a href="#sec:transfer" data-reference-type="ref" data-reference="sec:transfer">33</a>           |
|  65 | Wilson’s generators do not transfer automatically                                                                       | Refuted             | <a href="#sec:transfer" data-reference-type="ref" data-reference="sec:transfer">33</a>           |
|  66 | Native $`3`$-cycle $`+`$ compound generators of $`\Lambda_\mathbb{O}`$                                                        | Computational       | <a href="#sec:transfer" data-reference-type="ref" data-reference="sec:transfer">33</a>           |
|  67 | Period spectrum of $`p`$ $`=`$ divisor lattice of $`p-1`$                                                                     | Theorem             | <a href="#sec:basefree" data-reference-type="ref" data-reference="sec:basefree">35</a>           |
|  68 | Base $`2`$ is the structural base (Mersenne / Fano $`7`$)                                                                   | Computational       | <a href="#sec:basefree" data-reference-type="ref" data-reference="sec:basefree">35</a>           |
|  69 | Anchors carry no $`C_3`$/$`C_6`$ ($`3\nmid p-1`$)                                                                             | Computational       | <a href="#sec:basefree" data-reference-type="ref" data-reference="sec:basefree">35</a>           |
|  70 | Universal involution $`-1`$ on every anchor spectrum                                                                      | Logged              | <a href="#sec:basefree" data-reference-type="ref" data-reference="sec:basefree">35</a>           |
|  71 | Fiber involution $`t_0=4159`$, unique given $`-I`$ criterion                                                                | Computational       | <a href="#sec:open" data-reference-type="ref" data-reference="sec:open">40</a>                   |
|  72 | Totient anchor is the $`24`$-cell symmetry tower                                                                          | Correction          | <a href="#sec:totient" data-reference-type="ref" data-reference="sec:totient">7</a>              |
|  73 | Isoclinic $`60^\circ`$ rotation is generic to $`C_6\times C_6`$                                                             | Computational       | <a href="chapter-03.md#op:c6" data-reference-type="ref" data-reference="op:c6">105</a>                        |
|  74 | Brocard relation $`7!+1=71^2`$                                                                                            | Theorem             | <a href="#sec:brocard" data-reference-type="ref" data-reference="sec:brocard">36</a>             |
|  75 | Multiplication by $`71`$ is the grid transpose                                                                            | Theorem             | <a href="#sec:transpose" data-reference-type="ref" data-reference="sec:transpose">37</a>         |
|  76 | Plane selectors: $`T`$ a half-turn of one hexagonal plane                                                                 | Computational       | <a href="#sec:transpose" data-reference-type="ref" data-reference="sec:transpose">37</a>         |
|  77 | $`w`$ is isoclinic $`\omega`$-multiplication                                                                                | Computational       | <a href="#sec:transpose" data-reference-type="ref" data-reference="sec:transpose">37</a>         |
|  78 | Operator group $`=`$ symplectic $`L`$-function family                                                                       | Computational       | <a href="#sec:symplectic" data-reference-type="ref" data-reference="sec:symplectic">38</a>       |
|  79 | Family primes $`\{2,3,5,7\}`$ disjoint from cell primes                                                                   | Computational       | <a href="#sec:symplectic" data-reference-type="ref" data-reference="sec:symplectic">38</a>       |
|  80 | Lanes race, driven by low-lying zeros                                                                                   | Logged              | <a href="#sec:symplectic" data-reference-type="ref" data-reference="sec:symplectic">38</a>       |
|  81 | $`4159=2^{12}+2^6-1`$ fails forward-blind on $`13\#`$                                                                       | Correction          | <a href="#sec:deflations" data-reference-type="ref" data-reference="sec:deflations">39</a>       |
|  82 | $`f(81)=163\cdot41`$ is the discriminant identity, tautological                                                           | Correction          | <a href="#sec:deflations" data-reference-type="ref" data-reference="sec:deflations">39</a>       |
|  83 | Robin’s theorem is common cause, not a connection                                                                       | Correction          | <a href="#sec:deflations" data-reference-type="ref" data-reference="sec:deflations">39</a>       |
|  84 | $`\omega`$-side and $`\varphi`$-side are $`E_8`$-siblings                                                                     | Computational       | <a href="#sec:deflations" data-reference-type="ref" data-reference="sec:deflations">39</a>       |
|  85 | Fricke class-number bridge to supersingularity                                                                          | Refuted             | <a href="#sec:deflations" data-reference-type="ref" data-reference="sec:deflations">39</a>       |
|  86 | (queue, no claim)                                                                                                       | —                   | —                                                                                                |
|  87 | Factorial-prime sandwich $`7!\pm1`$; Brown lane                                                                           | Logged              | <a href="#sec:brocard" data-reference-type="ref" data-reference="sec:brocard">36</a>             |
|  88 | Complete decomposition of $`5040`$ (structural vs. fishing)                                                               | Computational       | <a href="#sec:decomp" data-reference-type="ref" data-reference="sec:decomp">6</a>                |
|  89 | Genus tabulation: $`g(X_0(p)^+)=0\iff`$ supersingular                                                                     | Computational       | <a href="#sec:open" data-reference-type="ref" data-reference="sec:open">40</a>                   |
|  90 | Twin splitting law in $`\mathbb{Z}[\omega]`$ and $`\mathbb{Z}[i]`$                                                          | Theorem             | <a href="#sec:brocard" data-reference-type="ref" data-reference="sec:brocard">36</a>             |
|  91 | $`72`$ is the unique Brocard twin-pivot among $`11`$ divisors                                                               | Computational       | <a href="#sec:brocard" data-reference-type="ref" data-reference="sec:brocard">36</a>             |
|  92 | Fiber-involution uniqueness is generic given $`-I`$                                                                       | Lemma               | <a href="#sec:open" data-reference-type="ref" data-reference="sec:open">40</a>                   |
|  93 | $`e^{\pi e}`$ floor-lock onto $`72`$; mantissa error                                                                        | Refuted             | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
|  94 | “Route to zero” $`e^{\pi e-5040}`$ vs. $`73^2-5040=17^2`$                                                                   | Refuted             | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
|  95 | Oscillator-$`24`$ bridge to $`V^\natural`$ (reaffirmation)                                                                  | Refuted             | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
|  96 | $`G_2`$ Coxeter $`k=6`$ extends the cell family                                                                             | Refuted             | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
|  97 | $`73^2-5040=17^2`$; base rate $`6/18`$ on $`n=71..88`$                                                                        | Logged              | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
|  98 | $`5040/9+1=561`$, smallest Carmichael; unique among $`60`$ divisors                                                         | Logged              | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
|  99 | $`13`$ divides $`22/43`$ Carmichael numbers below $`10^6`$                                                                    | Logged              | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
| 100 | Cell gaps overlap $`3`$-of-$`4`$ exceptional Coxeter numbers                                                                | Logged              | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
| 101 | Three primes $`17,53,71`$ satisfy $`p\equiv8\pmod9`$                                                                        | Logged              | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
| 102 | $`17`$-cell $`\{17,29,47,59\}`$; base rate $`13/42`$                                                                          | Computational       | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
| 103 | $`53`$ unique non-anchor spanning collapsed $`+`$ surviving cells                                                           | Computational       | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
| 104 | Rank of apparition $`\alpha(13)=7`$ fits existing formula                                                                 | Computational       | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
| 105 | Grid-transpose visualizer used unfloored $`b=r/71`$                                                                       | Correction          | <a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>                 |
| 106 | Goldberg $`\mathrm{GP}(12,6)`$ has $`V=5040`$                                                                               | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 107 | $`71`$-walk of length $`71`$ terminates at $`(1,0)`$ on every $`5040`$-torus                                                    | Theorem             | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 108 | Rectangular coverings $`12\times420`$, $`144\times35`$, $`72\times70`$                                                        | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 109 | Unit occupancy on $`72\times70`$ is $`24\times48`$; $`16\times72`$ tiling fails                                               | Comp.+Refuted       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 110 | Sandwich $`S(N)=\{p:(p-1)\mid N,\ (p+1)\mid N\}`$; $`S(7!)`$ census                                                         | Computational       | <a href="#sec:sandwich2" data-reference-type="ref" data-reference="sec:sandwich2">42.3</a>       |
| 111 | Disc-primes $`43,67,163`$ enter $`S(N)`$ by adjoining the previous cell                                                     | Computational       | <a href="#sec:heegner3" data-reference-type="ref" data-reference="sec:heegner3">42.5</a>         |
| 112 | $`31\in S(2\cdot7!)`$ is the only new sandwich prime at that step                                                         | Computational       | <a href="#sec:wagstaff" data-reference-type="ref" data-reference="sec:wagstaff">42.6</a>         |
| 113 | Cell incidence: hub $`41`$, SG rays, $`17`$-cell breaks at $`47`$                                                             | Computational       | <a href="#sec:incidence" data-reference-type="ref" data-reference="sec:incidence">42.2</a>       |
| 114 | Heegner split: $`\{2,3,5\}`$ divide $`7!`$; $`\{11,17,41\}`$ are unit cells                                                   | Computational       | <a href="#sec:heegner3" data-reference-type="ref" data-reference="sec:heegner3">42.5</a>         |
| 115 | $`w=F_2\cdot80+1=1361`$; $`11^3+30=1361`$                                                                                   | Computational       | <a href="#sec:fermatw" data-reference-type="ref" data-reference="sec:fermatw">42.4</a>           |
| 116 | $`F_4-F_2=13\cdot7!`$; $`F_4\equiv17\pmod{7!}`$                                                                             | Computational       | <a href="#sec:fermatw" data-reference-type="ref" data-reference="sec:fermatw">42.4</a>           |
| 117 | $`7(89^2-1)=11\cdot7!`$; $`89\in S(55440)`$                                                                                 | Computational       | <a href="#sec:fermatw" data-reference-type="ref" data-reference="sec:fermatw">42.4</a>           |
| 118 | Wagstaff $`W(3),W(5),W(7)=3,11,43`$ is the $`\lvert d\rvert`$ walk from $`3`$                                                 | Computational       | <a href="#sec:wagstaff" data-reference-type="ref" data-reference="sec:wagstaff">42.6</a>         |
| 119 | At $`p=5`$ and $`p=7`$ both $`2^p\pm1`$ sides land on this ring                                                               | Computational       | <a href="#sec:wagstaff" data-reference-type="ref" data-reference="sec:wagstaff">42.6</a>         |
| 120 | NMC census: $`17`$ the only cell-triple; $`11`$-ray W-only; $`41,71`$ silent                                                  | Computational       | <a href="#sec:nmc" data-reference-type="ref" data-reference="sec:nmc">42.7</a>                   |
| 121 | New Mersenne Conjecture (if-two-then-three)                                                                             | Cited               | <a href="#sec:nmc" data-reference-type="ref" data-reference="sec:nmc">42.7</a>                   |
| 122 | $`\lvert j(-163)\rvert^{1/3}=640320=960\cdot23\cdot29`$                                                                   | Logged              | <a href="#sec:heegner3" data-reference-type="ref" data-reference="sec:heegner3">42.5</a>         |
| 123 | Ramanujan almost-integers for $`-43,-67`$ are $`\equiv24\pmod{7!}`$                                                         | Logged              | <a href="#sec:heegner3" data-reference-type="ref" data-reference="sec:heegner3">42.5</a>         |
| 124 | Mills $`P_3=w=1361`$; $`P_2=11`$; $`P_4`$ leaves the ring                                                                     | Logged+Refuted      | <a href="#sec:fermatw" data-reference-type="ref" data-reference="sec:fermatw">42.4</a>           |
| 125 | $`167`$ is $`\mathrm{SG}^2(41)`$ and a Wagstaff exponent; not merged                                                        | Logged              | <a href="#sec:wagstaff" data-reference-type="ref" data-reference="sec:wagstaff">42.6</a>         |
| 126 | $`f(81)=163\cdot41`$ remains Correction 82; not $`163`$-discovery                                                           | Correction          | <a href="#sec:heegner3" data-reference-type="ref" data-reference="sec:heegner3">42.5</a>         |
| 127 | Euler-$`11`$ spine $`n=0..9`$ is the Wagstaff/NMC/cell run including $`31`$                                                   | Computational       | <a href="#sec:wagstaff" data-reference-type="ref" data-reference="sec:wagstaff">42.6</a>         |
| 128 | $`w\equiv83\equiv12\pmod{71}`$                                                                                            | Computational       | <a href="#sec:fermatw" data-reference-type="ref" data-reference="sec:fermatw">42.4</a>           |
| 129 | $`\mathrm{GP}(12,6)`$ face count: $`F=2522=12`$ pent $`+2510`$ hex, not $`5042`$                                                | Correction          | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 130 | $`t_0(80)=4159`$ is not a Mersenne prime; $`M_7`$ is the $`2`$-power freeze                                                   | Correction          | <a href="#sec:deflations" data-reference-type="ref" data-reference="sec:deflations">39</a>       |
| 131 | CRT lift $`4159\equiv127\pmod{1008}`$; column lock iff $`W\mid4032`$                                                        | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 132 | Niemeier census: $`A_6^4`$ unique $`h=7`$; kissing $`196560=39\cdot7!`$; cell primes not $`h`$                                  | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 133 | $`6\cdot83-7\cdot71=1`$ reduces to $`6\cdot12=8\cdot9=71+1`$; $`127=T(6,7)`$                                                  | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 134 | $`1008=T(24,12)=4T(12,6)`$; $`w\equiv1\pmod{16}`$, order $`6`$ on $`\mathbb{Z}/1008`$                                           | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 135 | Chaitin $`\Omega`$ excluded; Liouville $`L`$ is the $`n!`$ ladder in base $`10`$                                                | Logged+Refuted      | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 136 | Three jobs of $`n!`$; digit $`5041`$ of $`L`$ is $`0`$; $`\mathrm{ord}_{71}(10)=35`$, $`\mathrm{ord}_{83}(10)=41`$                  | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 137 | Liouville gaps; Euclid–Euler $`1^p0^{p-1}`$; $`t_0`$ binary $`10^61^6`$ inverted                                              | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 138 | $`37\times3=111=M_7-2^4`$; insert bit $`16`$ recovers $`127`$; $`1008+6\cdot17=1110`$                                           | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 139 | $`37=\Phi_3(10)/3`$ spine; $`3\cdot37+2^4=M_7`$; $`9k{+}1`$ contains $`28,37,73`$; $`816\nmid37`$                                 | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 140 | $`37=N(3,4)`$ split hex period; $`N(1,b)=\Phi_3(b)`$; product is $`N(-1,11)`$ not $`N(1,10)`$                                   | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 141 | Eisenstein census: $`5041=N(71,0)`$; $`127=N(6,7)`$; $`w`$ inert; $`P(7)`$ a norm, $`6`$ not                                      | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 142 | Circulation $`(\mathbb{Z}/9)^\times`$; $`816`$ tail for $`p\equiv9,26\pmod{100}`$; $`N(9)`$ not perfect; $`6\cdot28=168`$         | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 143 | Correction: $`N(9)=130816`$ is Euclid–Euler form, not an even perfect number                                              | Correction          | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 144 | $`W_p=(2^p+1)/3`$ for odd $`p`$; $`W_5=11`$, $`W_7=43`$; Fermat not this $`+1`$; NMC not a factory                                | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 145 | Centered $`9`$-gon at $`W_p`$ is Euclid–Euler; $`3W-2=M_p`$; Jacobsthal; NMC last triple $`127`$ cited                          | Cited+Computational | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 146 | Jacobsthal $`J_n`$ and companion $`j_n`$: odd $`n`$ is the $`W/M`$ pair; $`\gcd=J_{\gcd}`$; $`J_{12}=w{+}4`$ logged                 | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 147 | Mersenne census: $`M_p\equiv7\pmod{12}`$; $`MM_3=M_7=127`$; only $`M_2,M_3\mid5040`$; LL at $`7`$                               | Cited+Computational | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 148 | Side quest: no $`5040`$ shortcut for Mersenne; $`M_p\bmod5040`$ has four values by $`p\bmod12`$                               | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 149 | Neighborhood: $`M_{2q-1}-N(q)=M_{q-1}`$; double landings $`(7,13),(31,61)`$; $`M_7-11^2=3!`$                                  | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 150 | Figurate census: $`M_3,M_7`$ centered hex; tri=hex=c9=$`N(q)`$; exponent $`\Delta=\pm1`$ from $`n!`$ at $`3,5,7`$                 | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 151 | Future Mersenne wall: NMC form and $`2q-1`$ die after $`127`$; remaining filter is prime + not SG; no next $`p`$              | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 152 | After $`127\equiv7\pmod8`$ the list prefers $`\equiv1\pmod8`$; $`521\equiv13\pmod{127}`$ does not retrace the small wheel     | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 153 | Leave-$`5040`$ path: $`521=7\cdot71+24`$; $`127+\varphi(5040)=1279\equiv1\pmod{71}`$. Not an AP.                              | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 154 | $`720720\equiv-1\pmod{71}`$ like $`5040`$; $`19\#`$ and $`720720`$ in gap $`216091\to756839`$; $`\Delta r=+12`$                     | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 155 | $`71\times127=9017`$; $`71^2\times127=640207`$; $`9017/(127/71)=5041`$. $`1.789`$ is rounding, not a constant.                  | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 156 | Modular: $`71^2\equiv1\pmod{5040}`$; $`7!\equiv-1\pmod{71}`$ is Brocard=Wilson; $`5041\equiv(1,1,1,1)`$ CRT                   | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 157 | $`\lambda(5040)=12`$; $`71^2-1=5040`$ so involution only for $`M\mid7!`$; $`\lambda(720720)=5!`$; $`\lambda(9017)=7!/8`$          | Computational       | <a href="#sec:goldberg" data-reference-type="ref" data-reference="sec:goldberg">42.1</a>         |
| 158 | $`\varphi(5040)=1152`$ is Euler; $`\vert W(F_4)\vert =1152`$ is Lie theory; equality open. $`127+\varphi`$ does not use $`F_4`$           | Computational       | <a href="#sec:totient" data-reference-type="ref" data-reference="sec:totient">7</a>              |
| 159 | $`F_4`$ degrees $`2,6,8,12`$ vs Euler $`8,6,4,6`$: same product, different parts. Exponents $`1,5,7,11=(\mathbb{Z}/12)^\times`$ | Computational       | <a href="#sec:totient" data-reference-type="ref" data-reference="sec:totient">7</a>              |

<div class="remark">

**Remark 1**. *The registry is renumbered consecutively for this edition; the parenthetical “Entry $`n`$” references in the running text of the source Foundations map onto these numbers through §<a href="#sec:registry" data-reference-type="ref" data-reference="sec:registry">2</a>. Statuses reflect the state at compilation and incorporate all corrections through Entry 159. Entries 67–92 were present in the July 7 body but omitted from this table; they are restored here. Entries 93–105 are the August 19 audit, independently recomputed August 20 (§<a href="#sec:aug19" data-reference-type="ref" data-reference="sec:aug19">41</a>, Appendix <a href="#app:aug19" data-reference-type="ref" data-reference="app:aug19">44</a>). Entries 106–128 are the September 10, 2026 session (§<a href="#sec:sept10" data-reference-type="ref" data-reference="sec:sept10">42</a>, Appendix <a href="#app:sept10" data-reference-type="ref" data-reference="app:sept10">45</a>). Entry 86 is vacant, matching the Entry 4 queue slot.*

</div>

# Diophantine origins

The framework began with an observation about the continued fraction of $`\log_2 3`$ and a discipline about how to treat it. Ring: $`\mathbb{Z}`$ and $`\mathbb{Q}`$.

<div id="res:cf" class="computation">

**Computational Result 2** (Registry 1). *The convergents $`p_k/q_k`$ of $`\log_2 3`$ for $`k=4,\dots,7`$ are $`19/12,\,65/41,\,84/53,\,485/306`$, computed by the integer recurrence $`p_k=a_kp_{k-1}+p_{k-2}`$, $`q_k=a_kq_{k-1}+q_{k-2}`$ (not a floating-point shortcut). The denominators $`12,41,53`$ are independently framework-significant (joint-cell size; Euler-prime anchor; a bridge residue), and $`306=\varphi(3991)/12`$ with $`3991=13\cdot307`$.*

</div>

<div class="logged">

**Logged Observation 3** (Registry 1, connection). *The recurrence of these particular denominators inside the framework is not explained by any shown mechanism. The convergent denominators of $`\log_2 3`$ are exactly the $`q`$ for which $`3^q`$ lies unusually close to a power of $`2`$; this is a statement about $`\log_2 3`$, with no demonstrated tie to $`5040`$. The agreement is retained on file as a coincidence.*

</div>

<div class="refuted">

**Refuted Claim 4** (Registry 2). *The hypothesis that primitive-root structure explains Registry 1 fails. While $`3`$ is a primitive root mod $`53`$ ($`\mathop{\mathrm{ord}}\nolimits _{53}(3)=52=\varphi(53)`$), $`41`$ is not a primitive root of $`3`$ ($`\mathop{\mathrm{ord}}\nolimits =8\neq\varphi(41)=40`$), and the control $`43`$ (not a convergent denominator) *is* a primitive root of $`3`$. Primitive-root status therefore does not discriminate convergent from non-convergent denominators.*

</div>

# The cell family

Ring: $`\mathbb{Z}`$. The Euler polynomial $`f(n)=n^2+n+41`$ takes prime values for $`n=0,\dots,39`$. Its low corners occur at $`n\in\{0,3,5,6\}`$, giving offsets $`\{0,12,30,42\}=\{n^2+n\}`$.

<div id="thm:corner" class="theorem">

**Theorem 5** (Registry 3 and 5: the corner identity). *For an offset $`k`$, the Sophie Germain relation $`2p+1=p+k`$ has the unique solution $`p=k-1`$. Among the corner offsets $`k\in\{12,30,42\}`$ this yields exactly the primes $`p=11,29,41`$, and in each case the Sophie Germain image lands on the corresponding Euler corner: $`\displaystyle 11\mapsto 23=11+12,\qquad 29\mapsto 59=29+30,\qquad 41\mapsto 83=41+42 .`$ Each resulting quadruple is entirely prime: $`\{11,23,41,53\}`$, $`\{29,41,59,71\}`$, $`\{41,53,71,83\}`$, defining the $`11`$-, $`29`$-, and $`41`$-cells. Their pairwise intersections are $`\{41,53\}`$, $`\{41,71\}`$, $`\{41\}`$; all three contain the anchor $`41`$.*

</div>

<div class="proof">

*Proof.* $`2p+1=p+k\iff p=k-1`$ is immediate. Primality of $`k-1`$ for $`k=12,30,42`$ and compositeness for the other corner offsets is checked directly, as is primality of each quadruple member. ◻

</div>

<div id="cor:baserate" class="correction">

**Correction 6** (Registry 7: base rate of the corner identity). *An earlier framing treated the three solutions of Theorem <a href="#thm:corner" data-reference-type="ref" data-reference="thm:corner">5</a> as a rare coincidence. Extending the search to the full Euler run $`n=0,\dots,39`$ and solving $`p=n^2+n-1`$ for each $`n`$, one finds primes for $`23`$ of the $`38`$ values $`n=2,\dots,39`$, a $`60.5\%`$ rate. The polynomial $`n^2+n-1`$ is structurally biased toward primality: it avoids residue $`0`$ modulo $`2,3,7`$ by construction, so a Hardy–Littlewood local-density estimate gives a cumulative multiplier $`\approx3.41`$ over primes $`\le13`$, matching the observed elevation over the naive $`1/\ln x\approx0.158`$. The arithmetic of Theorem <a href="#thm:corner" data-reference-type="ref" data-reference="thm:corner">5</a> stands; the “rarity” claim is withdrawn. This is the first instance of the base-rate discipline applied symmetrically to the framework’s own output.*

</div>

<div class="refuted">

**Refuted Claim 7** (Registry 6). *The double appearance of $`167`$ (as a Sophie Germain chain terminus and as a twin-admissibility threshold) is coincidental: the two arise from independent mechanisms and are not merged. The primitive-root pattern across the core cell is likewise non-discriminating and dropped.*

</div>

# Sophie Germain chains: obstruction theorems

Ring: $`\mathbb{Z}`$ and $`\mathbb{F}_p`$. The doubling map is $`r\mapsto 2r+1`$.

<div id="thm:sgfix" class="theorem">

**Theorem 8** (Registry 9: the fixed point). *For any odd prime $`p`$, the map $`r\mapsto 2r+1`$ on $`\mathbb{Z}/p\mathbb{Z}`$ has the unique fixed point $`r\equiv-1\pmod p`$. Every non-fixed orbit has period exactly $`\mathop{\mathrm{ord}}\nolimits _p(2)`$ and passes through the residue $`\equiv(p-1)/2`$ (the preimage of $`0`$) within that many steps.*

</div>

<div class="proof">

*Proof.* $`2r+1\equiv r\iff r\equiv-1`$. Writing $`s=r+1`$, the map is $`s\mapsto 2s`$, so orbits of $`r\ne-1`$ are the multiplicative orbits of $`s\ne0`$ under multiplication by $`2`$, of length $`\mathop{\mathrm{ord}}\nolimits _p(2)`$; the term with $`s\equiv1`$, i.e. $`r\equiv0`$, is reached, and its predecessor is $`r\equiv(p-1)/2`$. ◻

</div>

<div id="thm:sg5" class="theorem">

**Theorem 9** (Registry 8: the mod-5 clock). *Under $`r\mapsto2r+1`$ modulo $`5`$, the residues form the cycle $`0\to1\to3\to2\to0`$ together with the fixed point $`4\to4`$. Consequently a chain whose start satisfies $`r\not\equiv4\pmod5`$ produces a multiple of $`5`$ within at most four steps, while a chain with $`r\equiv4\pmod5`$ has no mod-5 obstruction.*

</div>

<div class="proof">

*Proof.* Direct evaluation of the four residues and the fixed point. The phase in the $`4`$-cycle fixes the step at which $`0`$ is hit. ◻

</div>

<div id="cor:chainlen" class="corollary">

**Corollary 10**. *The chains from $`11`$ and $`41`$ both have length $`3`$ because both start at $`r\equiv1\pmod5`$ (same phase, hence the same death step): $`11\to23\to47`$, terminated by $`95=5\cdot19`$; $`41\to83\to167`$, terminated by $`335=5\cdot67`$. The chain from $`89\equiv4\pmod5`$ evades the mod-5 sieve and runs to length $`6`$ ($`89,179,359,719,1439,2879`$; terminated by $`5759=13\cdot443`$, not a multiple of $`5`$).*

</div>

<div class="remark">

**Remark 11**. *The general small-prime obstruction for Cunningham chains is classical; the contribution here is the exact accounting of the observed anchor-chain lengths. Attempts to convert Theorem <a href="#thm:sgfix" data-reference-type="ref" data-reference="thm:sgfix">8</a> into a chain-length-maximization recipe by starting at $`r\equiv-1\pmod{210}`$ were only weakly supported: dodging $`2,3,5,7`$ leaves the infinitely many larger obstruction primes in place, and tested starts $`\equiv209\pmod{210}`$ gave lengths $`2,1,2,1,3`$. Recorded as a tested limitation.*

</div>

# Complete decomposition: the ground truth

Ring: $`\mathbb{Z}`$. Before any structural claim, this section records everything that follows from the prime factorization of $`5040`$, so that later results can be checked against a single reference. The central discipline it enforces is the distinction between two kinds of numerical match: *structural* matches, which use the multiplicative group structure or the prime-power tower (these are forced and cannot be arranged), and *divisor-fishing* matches, which use some product of divisors (these are cheap, because $`5040`$ has $`60`$ divisors and any target of moderate size is findable among their products). The operational test for any proposed match is: *does it use the group/prime-power structure, or merely a product of divisors?*

<div id="res:decomp" class="computation">

**Computational Result 12** (Registry 88: the complete decomposition of $`5040`$). *$`5040=7!=2^4\cdot3^2\cdot5\cdot7`$. From this factorization:*

- ***Divisors:** $`d(5040)=5\cdot3\cdot2\cdot2=60`$. This large count is precisely why divisor-fishing always succeeds: with $`60`$ divisors, most moderate targets appear among products (e.g. $`30\times24\times7`$, $`60\times84`$, the Chudnovsky $`126`$ — all divisor-fishing, all deflated).*

- ***Sum of divisors:** $`\sigma(5040)=19344=2^4\cdot3\cdot13\cdot31`$, with $`\sigma(n)/n=3.838`$; $`5040`$ is colossally abundant (the basis of Robin’s theorem, Correction <a href="chapter-03.md#cor:robin" data-reference-type="ref" data-reference="cor:robin">101</a>).*

- ***Totient and group:** $`\varphi(5040)=1152=|W(F_4)|`$ (Theorem <a href="#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a>), with $`(\mathbb{Z}/5040)^\times\cong C_2\times C_4\times C_6\times C_4\times C_6`$ (Theorem <a href="#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>) — structural.*

- ***Factorial/primorial identities:** $`5040=7!=6!\cdot7=720\cdot7`$; $`5040=7\#\cdot24=210\cdot24`$ (primorial $`\times`$ the $`24`$-cell order); $`5040=|W(A_6)|`$ (automatic, since $`|W(A_n)|=(n+1)!`$).*

- ***Neighbours:** $`5040-1=5039`$ is prime (a factorial prime) and $`5040+1=5041=71^2`$ is a Brocard square (Theorem <a href="chapter-02.md#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>, Registry <a href="chapter-02.md#log:sandwich" data-reference-type="ref" data-reference="log:sandwich">87</a>).*

- ***CRT prime-power pieces:** $`(\mathbb{Z}/16)^\times\cong C_2\times C_4`$, $`(\mathbb{Z}/9)^\times\cong C_6`$, $`(\mathbb{Z}/5)^\times\cong C_4`$, $`(\mathbb{Z}/7)^\times\cong C_6`$; the two $`C_6`$ factors (from $`9`$ and $`7`$) carry the hexagonal structure and the operator $`w`$ (Registry <a href="chapter-02.md#res:omega" data-reference-type="ref" data-reference="res:omega">93</a>).*

</div>

<div id="rem:boundaries" class="remark">

**Remark 13** (the boundaries are as load-bearing as the presences). *What $`5040`$ *lacks* determines the framework as much as what it has:*

- *$`11\nmid5040`$: the prime $`11`$ is exactly where the colossal-abundance streak breaks; adding it (to form $`55440`$) ends the run of $`\sigma`$-record holders, which is why $`5040`$ is Robin’s largest violator.*

- *$`5^1`$ exactly: $`(\mathbb{Z}/5)^\times\cong C_4`$, not $`C_5`$. There is no order-$`5`$ element in the modulus, hence no pentagon and no $`\varphi`$ in the arithmetic; the golden ratio lives one level up, at $`E_8`$ (Registry <a href="chapter-03.md#res:e8sib" data-reference-type="ref" data-reference="res:e8sib">102</a>). The appearance of $`5`$ to a higher power would be required for icosahedral symmetry, and it is absent.*

- *Not a perfect square: $`5040`$ is not a square, but $`5040+1`$ is, which is the entire Brocard mechanism. Had $`5040`$ itself been square, the transpose structure of §<a href="#sec:transpose" data-reference-type="ref" data-reference="sec:transpose">37</a> would not arise.*

*Structural matches trace to the prime-power structure ($`2^4\cdot3^2\cdot5\cdot7`$ and its group); divisor-fishing matches trace to the $`60`$ divisors. This test, applied consistently, retroactively classifies $`30\times24\times7`$ (fishing), the Chudnovsky $`126`$ (fishing), and $`60\times84`$ (fishing) on one side, and $`\varphi(5040)=|W(F_4)|`$, the $`C_6\times C_6`$ clocks, and $`\sigma(5040)`$/Robin on the other.*

</div>

# The totient anchor

Ring: $`\mathbb{Z}`$. Here $`5040=7!=2^4\cdot3^2\cdot5\cdot7`$.

<div id="thm:totient" class="theorem">

**Theorem 14** (Registry 10). *$`\varphi(5040)=1152=|W(F_4)|`$.*

</div>

<div class="proof">

*Proof.* $`\varphi(2^4\cdot3^2\cdot5\cdot7)=2^3\cdot(2\cdot3)\cdot4\cdot6=1152`$. The order of the $`F_4`$ Weyl group is $`|W(F_4)|=1152=2^7\cdot3^2`$, the product of its degrees $`2,6,8,12`$. The two values coincide. ◻

</div>

<div id="cor:totient" class="correction">

**Correction 15** (Registry 72: the totient anchor is the $`24`$-cell symmetry tower). *The coincidence $`\varphi(5040)=|W(F_4)|`$ was the framework’s entry point, but it is not isolated: it is one link in the descending symmetry chain of the $`24`$-cell. The $`24`$-cell $`\{3,4,3\}`$ is self-dual with three standard descriptions — as $`\{3,4,3\}`$ ($`F_4`$ symmetry), as the rectified $`16`$-cell $`r\{3,3,4\}`$ ($`B_4`$ symmetry), and as $`\{3^{3,3}\}_{1,1,1}`$ ($`D_4`$ symmetry) — whose Coxeter groups nest as $`W(F_4)\supset W(B_4)\supset W(D_4)`$, of orders $`1152\supset384\supset192`$. Each order is the totient of a small highly composite number: $`\displaystyle \varphi(5040)=1152=|W(F_4)|,\quad \varphi(1680)=384=|W(B_4)|,\quad \varphi(720)=\varphi(840)=192=|W(D_4)|,`$ with $`\varphi(180)=48=|W(B_3)|`$ continuing the chain one rank down and $`\varphi(1152)=384=|W(B_4)|`$ closing it self-referentially. Hence the “several totient coincidences” are not independent accidents but the image of the $`24`$-cell’s subgroup tower under $`\varphi`$; the framework sits at its top ($`F_4`$). This both explains the non-uniqueness *and* places $`5040`$ meaningfully (it is the totient preimage of the full, not a reduced, symmetry). What it does *not* do is single out $`5040`$ as the unique such preimage: $`\varphi`$ is not injective. The genuine, rare, $`5040`$-specific fact remains the Brocard relation of §<a href="#sec:brocard" data-reference-type="ref" data-reference="sec:brocard">36</a>. Theorem <a href="#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a> stands; its status is refined from “isolated anchor” to “top of the $`24`$-cell totient tower.” Also $`5040=7!=|W(A_6)|`$ carries no information, since $`|W(A_n)|=(n+1)!`$ makes every factorial a Weyl order automatically.*

</div>

<div id="thm:crt" class="theorem">

**Theorem 16** (Registry 11: CRT decomposition). *$`(\mathbb{Z}/5040\mathbb{Z})^\times\cong(\mathbb{Z}/16)^\times\times(\mathbb{Z}/9)^\times\times (\mathbb{Z}/5)^\times\times(\mathbb{Z}/7)^\times \cong C_2\times C_4\times C_6\times C_4\times C_6`$, a group of order $`1152`$. The two $`C_6`$ factors, generated by the mod-9 and mod-7 parts, carry the hexagonal structure used in §<a href="#sec:W" data-reference-type="ref" data-reference="sec:W">8</a>.*

</div>

<div class="proof">

*Proof.* $`(\mathbb{Z}/16)^\times\cong C_2\times C_4`$; $`(\mathbb{Z}/9)^\times\cong C_6`$; $`(\mathbb{Z}/5)^\times\cong C_4`$; $`(\mathbb{Z}/7)^\times\cong C_6`$. The product has order $`2\cdot4\cdot6\cdot4\cdot6=1152`$. ◻

</div>

# The operator $`W`$ and the central dichotomy

Ring: the Hurwitz order $`\mathbb{H}_{\mathrm{Hur}}\subset\mathbb{H}`$.

<div class="definition">

**Definition 17**. *The Hurwitz order is $`\mathbb{H}_{\mathrm{Hur}}=\mathbb{Z}\langle1,i,j,k\rangle+\mathbb{Z}\cdot\tfrac 12(1+i+j+k)`$, whose $`24`$ units are the $`8`$ Lipschitz units $`\pm1,\pm i,\pm j,\pm k`$ and the $`16`$ half-integer units $`\tfrac 12(\pm1\pm i\pm j\pm k)`$. These are the vertices of the $`24`$-cell and the root system of $`F_4`$ (short roots) / $`D_4`$.*

</div>

<div id="thm:W" class="theorem">

**Theorem 18** (Registry 12). *Right multiplication by the Hurwitz unit $`q_H=\tfrac 12(1+i+j+k)`$ on $`\mathbb{H}\cong\mathbb{R}^4`$ is an orthogonal map of order $`6`$, realized inside $`W(F_4)`$; it is isoclinic, rotating two orthogonal planes each by $`60^\circ`$. It equals $`c^2`$ for a Coxeter element $`c`$ of $`W(F_4)`$ of order $`12`$.*

</div>

<div class="proof">

*Proof.* $`q_H`$ has $`q_H^2=q_H-1`$ (minimal polynomial $`x^2-x+1=\Phi_6`$), so $`\mathop{\mathrm{ord}}\nolimits (q_H)=6`$; right multiplication by a unit quaternion is orthogonal, and the eigenvalues of $`R_{q_H}`$ on $`\mathbb{R}^4`$ are the primitive sixth roots of unity each with multiplicity $`2`$, giving two $`60^\circ`$ rotation planes (isocliny). The Coxeter element $`c`$ of $`W(F_4)`$ has order $`h=12`$ with eigenvalues $`\zeta_{12}^{\pm1},\zeta_{12}^{\pm5}`$; $`c^2`$ has order $`6`$ with the primitive sixth roots, matching $`R_{q_H}`$ up to conjugacy in $`W(F_4)`$. ◻

</div>

<div id="thm:dichotomy" class="theorem">

**Theorem 19** (Registry 13: central dichotomy). *Under the action of $`W(F_4)`$ on the reduced residue system organized as $`96`$ joint cells and their connecting edges, cells and edges are inequivalent as $`W(F_4)`$-sets: a generic cell has trivial stabilizer, while an edge configuration has a stabilizer of order $`12`$. Hence no element of $`W(F_4)`$ carries the cell system onto the edge system.*

</div>

<div class="proof">

*Proof sketch.* The orbit–stabilizer counts differ: the $`96`$ cells form a free orbit (stabilizer order $`1`$, orbit size $`96`$ dividing $`|W(F_4)|/12`$), whereas the edge structure is fixed by the order-$`12`$ cyclic group generated by a Coxeter element. Distinct stabilizer orders preclude an equivariant bijection. ◻

</div>

# The admissible box

Ring: $`\mathbb{Z}`$. Fix an admissible offset set $`H`$ (for twins, $`H=\{0,2\}`$).

<div class="definition">

**Definition 20**. *A residue $`r\bmod N`$ is *$`H`$-admissible* if $`\gcd(r+h,N)=1`$ for all $`h\in H`$. Write $`\nu_p(H)`$ for the number of residues modulo $`p`$ that $`H`$ occupies.*

</div>

<div id="thm:box" class="theorem">

**Theorem 21** (Registry 14 and 15: the product grid). *For squarefree-supported $`N=\prod p^{a_p}`$ the number of $`H`$-admissible residues modulo $`N`$ is multiplicative: $`\displaystyle A(N)=\prod_{p\mid N}p^{a_p-1}\bigl(p-\nu_p(H)\bigr).`$ For $`N=5040`$ and $`H=\{0,2\}`$ (so $`\nu_2=1,\nu_3=2,\nu_5=2,\nu_7=2`$) this gives $`\displaystyle A(5040)=2^{3}(2-1)\cdot3^{1}(3-2)\cdot5^{0}(5-2)\cdot7^{0}(7-2) =8\cdot3\cdot3\cdot5=360,`$ and the same $`360`$ is obtained by direct enumeration (§<a href="#app:cert" data-reference-type="ref" data-reference="app:cert">43</a>). The count factors through the primorial ladder: passing from $`N`$ to $`Np`$ for a new prime $`p`$ multiplies $`A`$ by $`p-\nu_p(H)`$ while converting $`p`$ into a wall (§<a href="#sec:ladder" data-reference-type="ref" data-reference="sec:ladder">29</a>).*

</div>

<div class="proof">

*Proof.* By CRT the admissibility conditions are independent across prime powers; modulo $`p^{a}`$ exactly $`p^{a-1}(p-\nu_p(H))`$ residues avoid the forbidden classes $`-h \pmod p`$. The product is the stated formula. The $`5040`$ value and its cross-check are certified in Appendix <a href="#app:cert" data-reference-type="ref" data-reference="app:cert">43</a>. ◻

</div>

<div class="remark">

**Remark 22** (relation to the paper grid). *Organizing the $`360`$ admissible residues as (mod $`60`$)$`\times`$(mod $`7`$) gives a $`6\times5`$ array with fibre $`12`$: the mod-$`60`$ axis contributes the six admissible classes $`\{11,17,29,41,47,59\}`$ and the mod-$`7`$ axis the five classes $`\{1,2,3,4,6\}`$, and $`6\cdot5\cdot12=360`$.*

</div>

<div id="res:klein" class="computation">

**Computational Result 23** (Registry 16). *The core orbit $`\{41,53,71,83,3991\}`$ localizes in an index-$`4`$ coset under a Klein four-group of characters of $`(\mathbb{Z}/5040)^\times`$; the localization is exact (character values computed over the group). Here $`3991=13\cdot307`$ is a *residue* intersection point of the Mersenne and Wagstaff lanes, not a prime.*

</div>

# Heegner–Euler cells

Ring: $`\mathbb{Z}`$ and imaginary quadratic orders.

<div id="cited:rab" class="citedtheorem">

**Cited Theorem 24** (Registry 17; Rabinowitsch 1913). *For prime $`p`$, the polynomial $`n^2+n+p`$ is prime for all $`n=0,\dots,p-2`$ if and only if the imaginary quadratic field $`\mathbb{Q}(\sqrt{1-4p})`$ has class number $`1`$. The prime-generating values are $`p\in\{2,3,5,11,17,41\}`$, with discriminants $`\{-7,-11,-19,-43,-67,-163\}`$.*

</div>

<div id="cor:heegcells" class="corollary">

**Corollary 25**. *The framework prime-cells $`\{11,17,41\}`$ are exactly the Rabinowitsch primes with discriminant $`\le-43`$, i.e. the three largest Heegner numbers $`\{-43,-67,-163\}`$. The $`41`$-cell corresponds to $`-163`$, the deepest Heegner number; this is the point of contact with complex multiplication developed in §<a href="#sec:heegner2" data-reference-type="ref" data-reference="sec:heegner2">21</a>.*

</div>

# The octavian order and $`E_8`$

Ring: the octavian (Coxeter) order $`\mathbb{O}_{\mathrm{oct}}\subset\mathbb{O}`$, in doubled integer coordinates.

<div id="def:octavian" class="definition">

**Definition 26**. *Let multiplication on $`\mathbb{O}`$ be the Cayley–Dickson product of two Hurwitz quaternions, $`(a,b)(c,d)=(ac-\bar d b,\;da+b\bar c)`$. The octavian order $`\mathbb{O}_{\mathrm{oct}}`$ is the closure, under this product, of the two Hurwitz blocks together with the glue unit $`h=\tfrac 12(1+e_1+e_4+e_5)`$. Its group of units has order $`240`$ and forms the root system of $`E_8`$.*

</div>

<div id="res:octavian" class="computation">

**Computational Result 27** (Registry 18). *Building $`\mathbb{O}_{\mathrm{oct}}`$ by closure from the stated generators terminates at exactly $`240`$ units, all of norm $`1`$, closed under the product. Their inner-product profile is $`\{2{:}1,\,1{:}56,\,0{:}126,\,-1{:}56,\,-2{:}1\}`$ (values of $`2\langle u,v\rangle`$), the $`E_8`$ root profile. Certificate in Appendix <a href="#app:cert" data-reference-type="ref" data-reference="app:cert">43</a>.*

</div>

<div id="res:Rh" class="computation">

**Computational Result 28** (Registry 19). *Right multiplication $`R_h`$ and $`R_{h_0}`$ (with $`h_0=\tfrac 12(1+e_1+e_2+e_3)`$) act on the $`240`$ units as $`40`$ disjoint $`6`$-cycles; both have order $`6`$.*

</div>

# The order-12 obstruction

Ring: $`\mathbb{O}_{\mathrm{oct}}`$.

<div id="thm:order12" class="theorem">

**Theorem 29** (Registry 20). *Every octavian unit $`u`$ satisfies a real quadratic $`\lambda^2-2\mathop{\mathrm{Re}}\nolimits (u)\lambda+1=0`$ with $`2\mathop{\mathrm{Re}}\nolimits (u)\in\{-2,-1,0,1,2\}`$. Hence right multiplication $`R_u`$, acting on the subalgebra generated by $`x`$ and $`u`$ (associative by Artin), has eigenvalues among the roots of these quadratics and multiplicative order in $`\{1,2,3,4,6\}`$. In particular no single octavian right multiplication has order $`12`$: the $`F_4`$ Coxeter element does not lift octonionically as a one-sided multiplication.*

</div>

<div class="proof">

*Proof.* $`u`$ has norm $`1`$, so its minimal polynomial over $`\mathbb{R}`$ is $`\lambda^2-2\mathop{\mathrm{Re}}\nolimits (u)\lambda+1`$; for a unit of the octavian order $`2\mathop{\mathrm{Re}}\nolimits (u)\in\{-2,-1,0,1,2\}`$, giving minimal polynomials $`\Phi_1^2,\Phi_2^2,\Phi_3,\Phi_4,\Phi_6`$ (up to the listed real forms) and orders $`1,2,3,4,6`$ respectively. By Artin’s theorem the associative subalgebra $`\langle x,u\rangle`$ carries $`R_u`$ as multiplication by $`u`$, so $`\mathop{\mathrm{ord}}\nolimits (R_u)=\mathop{\mathrm{ord}}\nolimits (u)`$. ◻

</div>

<div id="res:doublemul" class="computation">

**Computational Result 30** (Registry 21). *Over all $`240^2=57{,}600`$ ordered pairs, the composite $`R_a\circ R_b`$ has order in $`\{1,2,3,4,6\}`$; the number of order-$`12`$ composites is $`0`$. Random words $`R_{a_1}\cdots R_{a_k}`$ for $`k=3,\dots,8`$ ($`2000`$ samples each) exhibit the same bound. (The $`k=2`$ case is exhaustive; $`k\ge3`$ is sampled and used only to corroborate.)*

</div>

<div id="res:bimul" class="computation">

**Computational Result 31** (Registry 22). *For Hurwitz units $`q,r`$ the two-sided map $`x\mapsto(\bar qx)r`$ attains order $`12`$ octonionically: all $`192`$ quaternion-side order-$`12`$ pairs lift with order preserved. However its characteristic polynomial is $`\Phi_3(\lambda)^2\,\Phi_{12}(\lambda)`$, not $`\Phi_{12}(\lambda)^2`$; the element lies in a *non-regular* order-$`12`$ class of $`W(E_8)`$, not the $`\zeta_{12}`$-regular class occupied by the $`96`$ Coxeter elements of $`W(F_4)`$ under the diagonal embedding.*

</div>

<div id="thm:closure" class="theorem">

**Theorem 32** (three-route closure). *No octonion-native multiplication operator realizes the $`\zeta_{12}`$-regular class of $`W(E_8)`$: single right multiplications are trace-bound (Theorem <a href="#thm:order12" data-reference-type="ref" data-reference="thm:order12">29</a>); all pairs $`R_aR_b`$ obey the same bound (Result <a href="#res:doublemul" data-reference-type="ref" data-reference="res:doublemul">30</a>, exhaustive at length $`2`$); bimultiplication reaches order $`12`$ only in the class $`\Phi_3^2\Phi_{12}`$ (Result <a href="#res:bimul" data-reference-type="ref" data-reference="res:bimul">31</a>). The unique verified route from the $`F_4`$ Coxeter class into the $`\zeta_{12}`$-regular class of $`W(E_8)`$ is the diagonal embedding $`c\mapsto c\oplus c`$.*

</div>

# Theorem 5.6: the octonionic lift is the regular class

Ring: $`\mathbb{O}_{\mathrm{oct}}`$ and $`W(E_8)`$.

<div id="cited:springer" class="citedtheorem">

**Cited Theorem 33** (Springer regularity). *In a Weyl group $`W`$, for each regular number $`d`$ there is a single conjugacy class of $`\zeta_d`$-regular elements, characterized by the dimension $`a(d)`$ of the $`\zeta_d`$-eigenspace of a Coxeter element; two elements with the same regular eigenvalue and eigenspace dimension are conjugate (Springer 1974; Lehrer–Springer).*

</div>

<div id="thm:56" class="theorem">

**Theorem 34** (Registry 23). *The octonionic operator $`R_h`$ (right multiplication by the unit octavian $`h`$ with $`h^2=h-1`$) is conjugate in $`W(E_8)`$ to $`c^5`$, where $`c`$ is a Coxeter element of $`E_8`$; both represent the unique $`\zeta_6`$-regular class.*

</div>

<div class="proof">

*Proof.* $`R_h\in W(E_8)`$ is orthogonal of order $`6`$ with $`R_h^3=-I_8`$; its $`\zeta_6`$-eigenspace has dimension $`4`$. For the $`E_8`$ Coxeter element $`c`$ (order $`30`$), $`c^5`$ has order $`6`$ and $`\zeta_6`$-eigenspace dimension $`a(6)=4`$. By Cited Theorem <a href="#cited:springer" data-reference-type="ref" data-reference="cited:springer">33</a> the two are conjugate, being $`\zeta_6`$-regular of equal eigenspace dimension. The eigenspace dimension is the linchpin: characteristic polynomial and cycle type alone do not determine a Weyl class, but the regular-eigenspace dimension does. ◻

</div>

# The totient cap

Ring: $`\mathbb{Z}`$.

<div id="thm:cap" class="theorem">

**Theorem 35** (Registry 24). *$`|W(E_8)|=696729600=2^{14}\cdot3^{5}\cdot5^{2}\cdot7`$ is not the totient of any factorial, primorial, or $`\mathop{\mathrm{lcm}}\nolimits (1,\dots,k)`$. Consequently the totient anchor $`\varphi(5040)=|W(F_4)|`$ of Theorem <a href="#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a> is specific to the $`F_4`$ level and does not continue to $`E_8`$.*

</div>

<div class="proof">

*Proof.* Direct: $`\varphi(k!)`$ for $`k\le15`$, $`\varphi`$ of the primorials, and $`\varphi(\mathop{\mathrm{lcm}}\nolimits (1,\dots,k))`$ for $`k\le40`$ are enumerated and none equals $`696729600`$ (Appendix <a href="#app:cert" data-reference-type="ref" data-reference="app:cert">43</a>). The prime support of $`|W(E_8)|`$ is $`\{2,3,5,7\}`$, the same as that of $`5040`$, but the value is not in the totient image of the relevant families. ◻

</div>

<div class="remark">

**Remark 36**. *The consequence drawn throughout is methodological: the bridge from $`E_8`$ upward to Leech and the Monster is carried by modular forms (§<a href="#sec:modular" data-reference-type="ref" data-reference="sec:modular">15</a>) and complex multiplication (§<a href="#sec:heegner2" data-reference-type="ref" data-reference="sec:heegner2">21</a>), not by the totient, which is silent above $`F_4`$.*

</div>

# Modular forms of the tower

Ring: $`\mathbb{Z}`$ coefficients of $`q`$-series.

<div id="cited:theta" class="citedtheorem">

**Cited Theorem 37** (Registry 25 and 26). *The theta series of $`E_8`$ is the Eisenstein series $`\Theta_{E_8}=E_4=1+240\sum_{n\ge1}\sigma_3(n)q^n`$; the $`D_4`$ theta series has coefficients governed by $`24\sigma`$. The Leech theta series is $`\Theta_{\Lambda_{24}}=E_4^3-720\Delta`$, whose first nonconstant coefficient is the kissing number $`196560`$. (Conway–Sloane, *SPLAG*.)*

</div>

<div class="remark">

**Remark 38**. *These are the load-bearing bridge: the same $`E_4,\Delta,j=E_4^3/\Delta`$ that describe the lattices reappear in §<a href="#sec:heegner2" data-reference-type="ref" data-reference="sec:heegner2">21</a> as the Monster’s graded character, which is why complex multiplication connects the framework’s Heegner cells to moonshine.*

</div>

---

**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 1 of 6** · [Chapter 2 →](chapter-02.md)
