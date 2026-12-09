# Research record, Part 1: Foundations

*One record in two parts: [Part 1, Foundations](RECORD-PART-1-FOUNDATIONS.md) and [Part 2, Brocard, Pell and the lattices](RECORD-PART-2-BROCARD-AND-LATTICES.md); start from [the record's start page](README.md). Part 1 was earlier called Master Reference 11 and Part 2 Master Supplement 12: in the text below, "Master 11" means Part 1 and "Master 12" means Part 2.*

**A Complete Reference: the Reduced Residue System modulo 5040, its Exceptional-Group Structure, the 5041 Geometry, and the Heegner–Wagstaff–NMC Census**

Consolidated archival edition — Foundations 1–6 unified, August 19 audit (Entries 93–105), September 10 session (Entries 106–128). Freehahn Framework working record, 11 September 2026.

> **Reading note (1 October 2026).** This is a Markdown rendering of [`RECORD-PART-1-FOUNDATIONS.tex`](RECORD-PART-1-FOUNDATIONS.tex), converted with pandoc so that every statement and proof is readable on GitHub. The TeX file is the source; theorem numbers here are pandoc's running numbers, and the registry numbers in each title are the stable references. Later work regrades some entries: Master 12 §R gives each registry row's current status in its last column, and the corrections that touch Master 11 are indexed in Master 12 §22.4 and §24.15 (notably Registry 10/158: φ(5040) = |W(F₄)| as integers only, the groups are not isomorphic; Registry 13: see baseline §8; Registry 22: five order-12 classes; Registry 32 and 66: resolved). The current statements are collected in the [baseline](CURRENT-RESULTS.md).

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
|  73 | Isoclinic $`60^\circ`$ rotation is generic to $`C_6\times C_6`$                                                             | Computational       | <a href="#op:c6" data-reference-type="ref" data-reference="op:c6">105</a>                        |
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

- ***Sum of divisors:** $`\sigma(5040)=19344=2^4\cdot3\cdot13\cdot31`$, with $`\sigma(n)/n=3.838`$; $`5040`$ is colossally abundant (the basis of Robin’s theorem, Correction <a href="#cor:robin" data-reference-type="ref" data-reference="cor:robin">101</a>).*

- ***Totient and group:** $`\varphi(5040)=1152=|W(F_4)|`$ (Theorem <a href="#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a>), with $`(\mathbb{Z}/5040)^\times\cong C_2\times C_4\times C_6\times C_4\times C_6`$ (Theorem <a href="#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>) — structural.*

- ***Factorial/primorial identities:** $`5040=7!=6!\cdot7=720\cdot7`$; $`5040=7\#\cdot24=210\cdot24`$ (primorial $`\times`$ the $`24`$-cell order); $`5040=|W(A_6)|`$ (automatic, since $`|W(A_n)|=(n+1)!`$).*

- ***Neighbours:** $`5040-1=5039`$ is prime (a factorial prime) and $`5040+1=5041=71^2`$ is a Brocard square (Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>, Registry <a href="#log:sandwich" data-reference-type="ref" data-reference="log:sandwich">87</a>).*

- ***CRT prime-power pieces:** $`(\mathbb{Z}/16)^\times\cong C_2\times C_4`$, $`(\mathbb{Z}/9)^\times\cong C_6`$, $`(\mathbb{Z}/5)^\times\cong C_4`$, $`(\mathbb{Z}/7)^\times\cong C_6`$; the two $`C_6`$ factors (from $`9`$ and $`7`$) carry the hexagonal structure and the operator $`w`$ (Registry <a href="#res:omega" data-reference-type="ref" data-reference="res:omega">93</a>).*

</div>

<div id="rem:boundaries" class="remark">

**Remark 13** (the boundaries are as load-bearing as the presences). *What $`5040`$ *lacks* determines the framework as much as what it has:*

- *$`11\nmid5040`$: the prime $`11`$ is exactly where the colossal-abundance streak breaks; adding it (to form $`55440`$) ends the run of $`\sigma`$-record holders, which is why $`5040`$ is Robin’s largest violator.*

- *$`5^1`$ exactly: $`(\mathbb{Z}/5)^\times\cong C_4`$, not $`C_5`$. There is no order-$`5`$ element in the modulus, hence no pentagon and no $`\varphi`$ in the arithmetic; the golden ratio lives one level up, at $`E_8`$ (Registry <a href="#res:e8sib" data-reference-type="ref" data-reference="res:e8sib">102</a>). The appearance of $`5`$ to a higher power would be required for icosahedral symmetry, and it is absent.*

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

# The Golay code

Ring: $`\mathbb{F}_2`$.

<div id="res:golay" class="computation">

**Computational Result 39** (Registry 27). *The cyclic $`[23,12]`$ code with generator polynomial $`g(x)=x^{11}+x^{10}+x^6+x^5+x^4+x^2+1`$ over $`\mathbb{F}_2`$, extended by an overall parity bit, has $`2^{12}=4096`$ codewords, weight enumerator $`\{0{:}1,\,8{:}759,\,12{:}2576,\,16{:}759,\,24{:}1\}`$, and minimum distance $`8`$: the extended binary Golay code. Verified by full enumeration (Appendix <a href="#app:cert" data-reference-type="ref" data-reference="app:cert">43</a>).*

</div>

<div id="res:steiner" class="computation">

**Computational Result 40** (Registry 28). *The $`759`$ octads (weight-$`8`$ supports) form the Steiner system $`S(5,8,24)`$: each of the $`\binom{24}{5}=42504`$ five-element subsets lies in exactly one octad ($`759\cdot\binom85=42504`$), and pairwise octad intersections take sizes only in $`\{0,2,4\}`$. Verified exhaustively.*

</div>

<div id="cited:m24" class="citedtheorem">

**Cited Theorem 41** (Registry 29). *The automorphism group of the Golay code is the Mathieu group $`M_{24}`$, $`5`$-transitive on the $`24`$ points, of order $`|M_{24}|=244823040=2^{10}\cdot3^3\cdot5\cdot7\cdot11\cdot23`$.*

</div>

<div id="cor:badmatrix" class="correction">

**Correction 42** (Registry 32). *A systematic generator matrix $`[\,I_{12}\mid A\,]`$ found in the working journals produces only $`179`$ weight-$`8`$ words and is *not* a Golay generator; the defect is in the block $`A`$, not in the $`\mathbb{F}_2`$ arithmetic routine (which was independently checked). Any character-sum spectrum computed over that $`179`$-octad object (yielding $`22{,}912`$ sign vectors) is void; the correct recomputation runs over $`759\cdot128=97{,}152`$. The cyclic construction of Result <a href="#res:golay" data-reference-type="ref" data-reference="res:golay">39</a> is the repaired standard.*

</div>

# The Golay code in MOG coordinates

Ring: $`\mathbb{F}_2`$ and $`\mathbb{F}_4`$. This realizes the code in the $`4\times6`$ Miracle Octad Generator frame, exposing the mechanism behind the quaternionic socket of §<a href="#sec:octleech" data-reference-type="ref" data-reference="sec:octleech">26</a>.

<div id="res:mog" class="computation">

**Computational Result 43** (Registry 46). *Arrange the $`24`$ points as six columns of four rows labelled $`(0,1,\omega,\bar\omega)`$ over $`\mathbb{F}_4`$. A binary array is a Golay codeword iff every column parity equals the top-row parity and the six column $`\mathbb{F}_4`$-scores form a hexacode word (§<a href="#sec:hexacode" data-reference-type="ref" data-reference="sec:hexacode">25</a>). Enumerating all such arrays yields $`4096`$ words with the Golay weight enumerator of Result <a href="#res:golay" data-reference-type="ref" data-reference="res:golay">39</a> and closure under addition. (Curtis 1976.)*

</div>

<div id="ref:blockdict" class="refuted">

**Refuted Claim 44** (Registry 51). *No assignment of the four MOG rows to signed elements of $`\{1,i,j,k\}`$, uniform across the six columns and in either chirality (all $`384`$ candidates), makes the binary-coordinate Leech lattice closed under blockwise multiplication by $`i`$, $`j`$, and $`\omega`$. Quaternionic structure cannot be retrofitted onto the binary coordinates; it requires the native octavian coordinates of §<a href="#sec:octleech" data-reference-type="ref" data-reference="sec:octleech">26</a>.*

</div>

# The Leech lattice from Golay

Ring: $`\mathbb{Z}`$ (standard integral scaling, minimum norm $`32`$).

<div id="res:leechbin" class="computation">

**Computational Result 45** (Registry 30 and 47). *Over the MOG-coordinate Golay code, the standard congruence construction yields a lattice whose minimal vectors number $`\displaystyle \underbrace{4\binom{24}{2}}_{1104}+\underbrace{759\cdot2^{7}}_{97152} +\underbrace{2^{12}\cdot24}_{98304}=196560,`$ the middle class being the octads dressed in even sign patterns. All $`196560`$ are membership-verified. The minimum norm is $`32`$, proved by finite case exhaustion: all $`171{,}168`$ candidate vectors of norms $`8`$ and $`16`$ (including every $`(\pm2)^4`$ pattern) fail membership, and norms $`24`$ and the odd values below $`32`$ are excluded by the Golay support weights (all $`\equiv0\bmod4`$) and parity. A $`24`$-vector basis has covolume $`8^{12}`$ exactly (Hermite normal form, Appendix <a href="#app:cert" data-reference-type="ref" data-reference="app:cert">43</a>). Uniqueness of the even unimodular rank-$`24`$ lattice with this data: Conway 1969.*

</div>

# Vertex algebras: $`196884`$ two ways

Ring: $`\mathbb{Z}`$-graded dimensions.

<div id="cited:vertex" class="citedtheorem">

**Cited Theorem 46** (Registry 31). *The Leech lattice vertex algebra $`V_{\Lambda}`$ has weight-$`2`$ dimension $`\displaystyle 24+300+196560=196884,`$ carrying the Conway group $`\mathrm{Co}_0`$ (oscillator modes $`24`$, symmetric square $`300`$, lattice states $`196560`$). The Monster’s Griess algebra is the weight-$`2`$ space of the orbifold $`V^\natural`$, with the different splitting $`\displaystyle 300+98280+98304=196884,\qquad 98280=196560/2,\ \ 98304=2^{12}\cdot24,`$ where $`98304`$ is the twisted sector; $`V^\natural`$ has no weight-$`1`$ space, so the $`24`$ oscillator modes are projected out. (Frenkel–Lepowsky–Meurman 1988; Borcherds 1992.) The arithmetic of both splittings is verified here; the structure theory is cited.*

</div>

<div id="cor:24killed" class="corollary">

**Corollary 47** (consequence for the framework’s $`24`$). *Any proposed bridge that carries the factor $`24`$ of $`5040=210\cdot24`$ through the oscillator modes terminates at the Conway level: those modes do not survive to $`V^\natural`$. A genuine passage to the Monster must use the complex-multiplication route of §<a href="#sec:heegner2" data-reference-type="ref" data-reference="sec:heegner2">21</a>, not the oscillator $`24`$.*

</div>

# Supersingular primes and the $`71`$ ceiling

Ring: $`\mathbb{Z}`$; modular curves $`X_0(p)^+`$.

<div id="cited:ogg" class="citedtheorem">

**Cited Theorem 48** (Registry 33; Ogg). *The primes dividing the order of the Monster are exactly the fifteen supersingular primes $`\{2,3,5,7,11,13,17,19,23,29,31,41,47,59,71\}`$, equivalently the primes $`p`$ for which $`X_0(p)^+`$ has genus $`0`$.*

</div>

<div id="res:ladder" class="computation">

**Computational Result 49** (Registry 34 and 35). *The largest prime dividing the group order climbs $`3\to7\to23\to71`$ along $`W(F_4)\to W(E_8)\to\{M_{24},\mathrm{Co}_0\}\to\mathbb{M}`$. The smallest faithful Monster representation has dimension $`196883=47\cdot59\cdot71`$, the product of the three largest supersingular primes, and $`196884=1+196883`$ is the first nonconstant $`j`$-coefficient (McKay). All factorizations verified exactly.*

</div>

<div id="log:53" class="logged">

**Logged Observation 50** (Registry 36: the $`53`$ tell). *The framework’s $`71`$ (a corner of the $`41`$-cell $`\{41,53,71,83\}`$) and the Monster’s $`71`$ (the largest supersingular prime) share a value but not a demonstrated mechanism. The prime sets overlap in $`\{17,29,41,71\}`$ but diverge: $`53`$ is a framework anchor that is *not* supersingular, and $`37,43,67`$ are absent from the framework. Were the two the same phenomenon, $`53`$ would have to be supersingular; it is not. Retained as a coincidence pending a mechanism; the genus refinement of §<a href="#sec:genus" data-reference-type="ref" data-reference="sec:genus">30</a> sharpens, and does not remove, the tell.*

</div>

# The Heegner–$`j`$ bridge

Ring: imaginary quadratic orders; the modular $`j`$-function.

<div id="cited:heegner" class="citedtheorem">

**Cited Theorem 51** (Registry 37 and 38). *For a Heegner number $`d`$ (class number $`1`$), $`j`$ is an algebraic integer at the CM point, in fact a rational integer; e.g. $`j\!\left(\tfrac{1+\sqrt{-163}}2\right)=-640320^3`$. The Rabinowitsch primes $`\{11,17,41\}`$ of Cited Theorem <a href="#cited:rab" data-reference-type="ref" data-reference="cited:rab">24</a> correspond to the three largest Heegner numbers $`\{-43,-67,-163\}`$. The $`j`$-function is the Monster’s graded character (monstrous moonshine, Borcherds 1992), so the framework’s Heegner cells connect to the Monster through $`j`$.*

</div>

<div id="res:ramanujan" class="computation">

**Computational Result 52** (Registry 39). *$`e^{\pi\sqrt{163}}=262537412640768743.99999999999925\ldots =640320^3+744-7.5\times10^{-13}`$, verified to $`40`$ digits. This is the integrality of $`j`$ at discriminant $`-163`$ displayed numerically; the underlying identity is exact and cited, not a fit.*

</div>

<div class="remark">

**Remark 53** (the honest map to the Monster). *The provable route from the framework to the Monster runs $`41\text{-cell}\to-163\to\text{class number }1\to j\in\mathbb{Z}\to j\text{-function}\to\mathbb{M}`$, each link a theorem. This is the substantive bridge; the supersingular/$`71`$ coincidence (§<a href="#sec:supersingular" data-reference-type="ref" data-reference="sec:supersingular">20</a>) is not, until a mechanism is produced.*

</div>

# Excluded and refuted material

Recorded so the boundary of the framework is explicit.

<div id="ref:excluded" class="refuted">

**Refuted Claim 54** (Registry 40). *The following are excluded on the base-rate and mechanism standards. *(i) Fine-structure fit:* $`\alpha^{-1}`$ recovered as $`1/(N_{\mathrm{eff}}\varphi)`$ is a one-parameter back-solve and carries no predictive content. *(ii) The “$`403`$-lock”:* a claimed Wieferich residue coincidence that is a tautology given only the two known Wieferich primes and rests on FLT-automatic facts. *(iii) “Orbit unzip”:* a base-$`10`$ identity holding for every odd number. *(iv) The $`911\to1823\to196884`$ “Griess link”* and its torus re-dressing: retrodictive, treated in full in §<a href="#sec:retro" data-reference-type="ref" data-reference="sec:retro">31</a>. *(v) The $`\tau`$-coefficient and dominant-character claims:* the character $`(1,3,1,2,4)`$ ranks fifth, not dominant; the $`\tau`$ bridge between $`1152`$ and $`5040`$ fails as neither appears in $`\tau(1),\dots,\tau(40)`$.*

</div>

# The Fibonacci bench

Ring: $`\mathbb{Z}`$ and $`\mathbb{F}_p`$; $`\varphi`$ enters only as the residue symbol $`(\tfrac5p)`$.

<div id="res:pisano" class="computation">

**Computational Result 55** (Registry 41 and 42). *The Pisano periods of the framework moduli are $`\pi(10)=60`$, $`\pi(24)=24`$, $`\pi(30)=\pi(60)=120`$, $`\pi(210)=\pi(5040)=240`$, $`\pi(720720)=1680`$. The fixed points of $`m\mapsto\pi(m)`$ with $`m\le5040`$ are exactly $`\{24,120,600,3000\}=\{24\cdot5^{k}\}`$. The value $`240=\mathop{\mathrm{lcm}}\nolimits (24,24,20,16)`$ coincides with the octavian unit count; this is an lcm identity with no established mechanism and is held at logged status, the same shelf as the $`71`$ coincidence.*

</div>

<div id="res:wss" class="computation">

**Computational Result 56** (Registry 43). *For each anchor/cell prime $`p\in\{11,17,23,29,41,53,59,71,83\}`$ the rank of apparition $`\alpha(p)`$ divides $`p-(\tfrac5p)`$, with the sign governed by $`p\bmod5`$, and $`\pi(p)/\alpha(p)\in\{1,2,4\}`$ throughout. The Wall–Sun–Sun condition $`F_{p-(\frac5p)}\equiv Ap\pmod{p^2}`$ gives $`A\ne0`$ for all $`78{,}495`$ primes $`5<p<10^6`$; the published search bound is $`2^{64}\approx1.8\times10^{19}`$ with none found (Dorais–Klyve 2011; PrimeGrid). Anchors $`17`$ and $`41`$ appear among nine near-misses $`|A|\le2`$; the base-rate expectation for anchor appearances is $`\approx1.6`$, so the observed $`2`$ is null-typical and no signal is claimed. Being empty as far as searched, the Wall–Sun–Sun set supports no lane theorem; the data-rich invariant is $`\alpha(p)`$ itself.*

</div>

# The $`\mathbb{F}_4`$ mechanism

Ring: the Hurwitz order.

<div id="res:f4" class="computation">

**Computational Result 57** (Registry 44). *In $`\mathbb{H}_{\mathrm{Hur}}`$ the ideal $`P=(1+i)\mathbb{H}_{\mathrm{Hur}}`$ is two-sided, the quotient is the field $`\mathbb{F}_4`$, the images of $`i,j,k`$ all equal $`1`$, and the generator of $`\mathbb{F}_4^\times`$ is the class of the Hurwitz unit $`\omega=\tfrac 12(-1+i+j+k)`$, which satisfies $`\omega^2=\omega-1`$ and $`\omega^3=1`$. The $`24`$ units split $`8/8/8`$ over the classes $`\{1,\omega,\bar\omega\}`$. This is the mechanism behind the MOG/Hurwitz socket: the alphabet of the hexacode is literally the Hurwitz quaternions modulo $`(1+i)`$.*

</div>

<div class="proof">

*Verification.* Two-sidedness, the coset sizes, the images of $`i,j,k`$, and the field relations $`\omega^2=\omega-1`$, $`\omega^3=1`$ are checked directly on representatives (Appendix <a href="#app:cert" data-reference-type="ref" data-reference="app:cert">43</a>). ◻

</div>

# The hexacode

Ring: $`\mathbb{F}_4`$.

<div id="res:hexacode" class="computation">

**Computational Result 58** (Registry 45). *The code $`\{(a,b,c,f(1),f(\omega),f(\bar\omega)):f(t)=at^2+bt+c,\ a,b,c\in\mathbb{F}_4\}`$ has $`64`$ words, weight distribution $`\{0{:}1,4{:}45,6{:}18\}`$, and minimum distance $`4`$: the $`[6,3,4]_4`$ hexacode. Verified by enumeration.*

</div>

# The octonionic Leech lattice

Ring: the octavian order $`L=\mathbb{O}_{\mathrm{oct}}`$, doubled coordinates.

<div id="lem:param" class="lemma">

**Lemma 59** (kernel-first parametrization). *Let $`s\in L`$ with $`N(s)=2`$, and let $`T_1,T_2`$ be the integer matrices expressing $`\mathbb{Z}`$-bases of the right ideals $`L\bar s`$ and $`Ls`$ in a fixed basis of $`L`$. If $`2T_2T_1^{-1}`$ is integral, then the solution set of the congruences $`\displaystyle x,y,z\in L,\qquad x+y,\ y+z,\ x+z\in L\bar s,\qquad x+y+z\in Ls`$ is exactly the image of $`\mathbb{Z}^{24}`$ under an explicit integer matrix, giving a deterministic basis with no shape conventions.*

</div>

<div class="proof">

*Proof.* Each condition is a congruence modulo a finite-index subideal; over $`\mathbb{Z}`$ the joint solution set is the kernel lattice of the stacked reduction map, whose Hermite normal form is the stated basis. Integrality of $`2T_2T_1^{-1}`$ is the compatibility condition making the $`x+z`$ constraint consistent with the others; it is verified for the chosen $`s`$. ◻

</div>

<div id="thm:octleech" class="theorem">

**Theorem 60** (Registry 52: the Leech lattice over the octavians). *Let $`s=\tfrac 12(-1+e_1+e_2+e_3+e_4+e_5+e_6+e_7)`$, which has norm $`2`$ and lies in $`L`$; it is Wilson’s element, here *selected by certificate* from a blind candidate list. The lattice $`\Lambda_\mathbb{O}`$ of Lemma <a href="#lem:param" data-reference-type="ref" data-reference="lem:param">59</a>, with norm $`N(x,y,z)=x\bar x+y\bar y+z\bar z`$, satisfies:*

1.  *the parametrized basis has determinant $`4096`$ exactly;*

2.  *its Gram matrix is integral, even, and of determinant $`1`$;*

3.  *$`2L\subseteq Ls\cap L\bar s`$, so the $`720`$ vectors $`(2\lambda,0,0)`$ lie in $`\Lambda_\mathbb{O}`$ at norm $`4`$;*

4.  *$`\Lambda_\mathbb{O}`$ has no vectors of norm $`2`$: the full $`2160`$-vector norm-$`2`$ shell of $`L`$ meets $`Ls\cap L\bar s`$ in nothing, and no unit lies in $`L\bar s`$.*

*Hence $`\Lambda_\mathbb{O}`$ is even, unimodular, of rank $`24`$, with minimum $`4`$: it is the Leech lattice. Construction after Wilson (*J. Algebra* 322, 2009); uniqueness of the rootless even unimodular rank-$`24`$ lattice: Conway 1969. The Leech lattice is thereby realized as a rank-$`3`$ module over the framework’s own $`E_8`$ ring, $`3\times8=24`$, constructed rather than cited.*

</div>

<div class="proof">

*Proof.* (i)–(iv) are exact computations recorded in Appendix <a href="#app:cert" data-reference-type="ref" data-reference="app:cert">43</a>: the determinant of the parametrization matrix, the Gram matrix in Wilson norm (integral, even diagonal, determinant $`1`$), the containment $`2L\subseteq Ls\cap L\bar s`$ witnessed on a basis of $`2L`$, and the empty intersection of the enumerated norm-$`2`$ shell with $`Ls\cap L\bar s`$ together with the absence of units in $`L\bar s`$. An even unimodular lattice of rank $`24`$ with no roots is the Leech lattice by Conway’s uniqueness theorem, and minimum $`4`$ follows from (iii)–(iv). ◻

</div>

# Symmetries of $`\Lambda_\mathbb{O}`$ and a retraction

Ring: $`L`$ acting on $`\Lambda_\mathbb{O}`$.

<div id="res:octsym" class="computation">

**Computational Result 61** (Registry 53). *Among the $`240`$ octavian units $`u`$, the diagonal maps $`x\mapsto ux`$, $`x\mapsto xu`$, and the conjugations $`x\mapsto(ux)\bar u`$ preserve $`\Lambda_\mathbb{O}`$ only for $`u=\pm1`$; no unit acts on a single coordinate slot except $`\pm1`$. The $`S_3`$ coordinate permutations do preserve $`\Lambda_\mathbb{O}`$. Its octonionic symmetry is therefore irreducibly compound.*

</div>

<div id="cor:artin" class="correction">

**Correction 62** (Registry 54: retraction of the $`B_u`$ claim). *An intermediate report during the construction claimed the diagonal bimultiplication $`B_h:x\mapsto(x\bar h)h`$ as a nontrivial order-$`2`$ symmetry of $`\Lambda_\mathbb{O}`$. By Artin’s theorem any two elements of an alternative algebra generate an associative subalgebra, and since $`\bar u\in\mathop{\mathrm{span}}\nolimits (1,u)`$ one has $`(x\bar u)u=x(\bar uu)=x`$ identically. Thus $`B_u`$ is the identity for every unit, and the reported “$`240/240`$ stabilizer” was vacuous; the spurious order-$`2`$ reading came from a type-comparison error in the order routine, corrected and re-verified so that $`B_h=\mathrm{id}`$ on the basis exactly. The claim is retracted. It is recorded because the self-audit that caught it is the evidentiary standard functioning as intended.*

</div>

# The icosian $`E_8`$: the golden door

Ring: $`\mathbb{Z}[\varphi]`$, with $`\varphi^2=\varphi+1`$.

<div id="res:icosian" class="computation">

**Computational Result 63** (Registry 55). *The $`120`$ unit icosians, constructed exactly over $`\mathbb{Z}[\varphi]`$, are closed under quaternion multiplication (the binary icosahedral group $`2I`$), and their $`\mathbb{Z}`$-span has rank $`8`$ and is stable under the scalar $`\varphi`$. Writing the quaternion norm as $`n(q)=A+B\varphi`$ with $`A,B\in\mathbb{Z}`$, the naive trace form $`2A+B`$ produces a non-integral Gram of determinant $`625/256`$ (diagnosed and discarded); the correct golden form is $`\displaystyle \langle q,q\rangle = 2(A+B),`$ under which the Gram of the span is integral, even, and of determinant $`1`$, with all $`120`$ units at norm $`2`$. A rank-$`8`$ even unimodular lattice is $`E_8`$ (Mordell). The golden coordinatization of $`E_8`$ is thus constructed and verified, $`\mathbb{Z}[\varphi]`$-stable, with the icosians among its roots.*

</div>

<div id="rem:phi" class="remark">

**Remark 64** (reconciliation of the $`\varphi`$ regimes). *The rational octavian frame of §<a href="#sec:octavian" data-reference-type="ref" data-reference="sec:octavian">11</a> correctly excludes $`\varphi`$ (its inner products are $`\{0,\pm\tfrac 12,\pm1\}`$; the $`\tau`$-refutation). Result <a href="#res:icosian" data-reference-type="ref" data-reference="res:icosian">63</a> locates $`\varphi`$’s legitimate lattice home: the $`\mathbb{Z}[\varphi]`$ coordinatization of the same $`E_8`$. Its residue shadow is the symbol $`(\tfrac5p)`$ of Result <a href="#res:wss" data-reference-type="ref" data-reference="res:wss">56</a>. The two statements are compatible under the ring discipline of §<a href="#sec:ring" data-reference-type="ref" data-reference="sec:ring">1.3</a> and are recorded together to prevent regime mixing. This is the rigorous form of the framework’s earliest instinct that the golden ratio was central: it is central to $`E_8`$, in the extension ring, and nowhere in the rational core.*

</div>

# The primorial ladder

Ring: $`\mathbb{Z}`$; $`720720=13\#`$.

<div id="res:ladder2" class="computation">

**Computational Result 65** (Registry 56 and 57). *In $`\mathbb{Z}/720720\mathbb{Z}`$ the residue $`11`$ is a wheel divisor, so the cell $`C_{11}=\{11,23,41,53\}`$ cannot anchor and is structurally absent; the cells $`C_{29}=\{29,41,59,71\}`$ and $`C_{41}=\{41,53,71,83\}`$ have all members coprime to $`13\#`$ and survive. The offset pattern $`\{0,12,30,42\}`$ is an admissible quadruple (checked modulo $`2,3,5,7,11,13`$). Moreover $`\varphi(720720)=138240`$ exactly, and the $`13\#`$ wheel sieve on those lanes reproduces the primes up to $`10{,}090{,}080`$ (count consistent with $`\pi(10^7)=664579`$). General mechanism: each primorial step converts the newly absorbed prime into a wall and removes every cell anchored on it, while multiplying the admissible count by $`p-\nu_p(H)`$ (Theorem <a href="#thm:box" data-reference-type="ref" data-reference="thm:box">21</a>).*

</div>

# Genus of $`X_0(p)^+`$ and the anchor split

Ring: $`\mathbb{Z}`$; class numbers of imaginary quadratic orders.

<div id="res:genus" class="computation">

**Computational Result 66** (Registry 48 and 49). *Using $`g(X_0(p))=\tfrac{p+1}{12}-\tfrac{\nu_2}{4}-\tfrac{\nu_3}{3}`$ with $`\nu_2=1+(\tfrac{-1}{p})`$, $`\nu_3=1+(\tfrac{-3}{p})`$, and $`g(X_0(p)^+)=\tfrac{g+1}{2}-\tfrac{R}{4}`$ where $`R`$ counts Fricke fixed points via class numbers ($`R=h(-4p)`$, plus $`h(-p)`$ when $`p\equiv3\bmod4`$), all computed by exact reduced-form enumeration: every one of the fifteen supersingular primes returns genus $`0`$ (reproducing Cited Theorem <a href="#cited:ogg" data-reference-type="ref" data-reference="cited:ogg">48</a>), and the framework anchors split as $`\displaystyle \text{genus }0:\ \{17,29,41,71\},\qquad \text{genus }1:\ \{53,83\}.`$ This sharpens the $`53`$ tell of §<a href="#sec:supersingular" data-reference-type="ref" data-reference="sec:supersingular">20</a>: the non-supersingular anchors are genus-$`1`$ Fricke primes, a refinement, not a dissolution, of the coincidence.*

</div>

<div id="ref:weave" class="refuted">

**Refuted Claim 67** (Registry 50: the genus-weaving law). *The proposal that $`n^2+n+41`$ weaves permanently between genus $`0`$ and genus $`1`$ fails at its first untested step: $`n=7`$ gives $`97`$ with $`g(X_0(97)^+)=3`$, and $`n=8`$ gives $`113`$, also genus $`3`$. For primes $`\le89`$ the genus-$`1`$ set is $`\{37,43,53,61,79,83,89\}`$ and genus $`\ge2`$ begins at $`67`$; the early Euler values sit in a small-prime window that closes at $`97`$. It is a window, not a law.*

</div>

# The retrodiction audit

Ring: $`\mathbb{Z}`$. This section records, in full, a chain that is arithmetically true and mechanistically empty, as a worked example of the standard.

<div id="res:1823fac" class="computation">

**Computational Result 68** (Registry 62). *$`196884=2^2\cdot3^3\cdot1823`$, and $`1823`$ divides none of $`24`$, $`210`$, $`5040`$. Also $`196884=196883+1`$ with $`196883=47\cdot59\cdot71`$; the “$`+1`$” is the identity representation (McKay), and adding it destroys the supersingular factorization, so $`1823`$ is an artifact of the $`+1`$.*

</div>

<div id="log:1823" class="logged">

**Logged Observation 69** (Registry 58: the $`911\to1823`$ chain). *Every link is true: $`196884=108\cdot1823`$, $`1823=2\cdot911+1`$ with both prime, and $`911\equiv71\pmod{210}`$. The chain is nonetheless retrodictive. The residue class $`71\bmod210`$ contains several Sophie Germain primes below $`4000`$ ($`281,491,911,3851`$, with safe primes $`563,983,1823,7703`$); only foreknowledge of $`196884`$ selects $`911`$, since only its safe prime divides $`196884`$. The multiplier $`108=196884/1823`$ is read from the target, and $`1823`$ itself lies in class $`143=11\cdot13`$, not a framework class. The same content re-dressed as a “Griess link” inside the $`13\#`$ torus makes $`911`$ one of $`35{,}640`$ qualifying lanes and changes nothing. *Promotion criterion (blind-forward):* a framework rule, stated with $`196884`$ concealed, that forces $`911`$ specifically and the multiplier $`108`$, would promote this entry; absent that, it remains logged.*

</div>

# Tooling corrections

Ring: $`\mathbb{Z}`$. Corrections to the on-device validation scripts, recorded because they alter reported counts.

<div id="cor:box2" class="correction">

**Correction 70** (Registry 59). *An `AdmissibleBox` implementation multiplied the axis product by a spurious “fibre” of $`24`$, reporting $`8640`$ twin-admissible residues modulo $`5040`$. The axes are computed at prime-power level, so their product is already the full count, $`8\cdot3\cdot3\cdot5=360`$, matching Theorem <a href="#thm:box" data-reference-type="ref" data-reference="thm:box">21</a> and direct enumeration. The corrected tool carries the direct-count cross-check inline.*

</div>

<div id="lem:vac" class="lemma">

**Lemma 71** (Registry 60: filter vacuity and the mod-9 collapse). *On the $`360`$ twin-admissible residues modulo $`5040`$:*

1.  *the “$`6k\pm1`$”, digital-root $`\{1,2,4,5,7,8\}`$, and $`60^\circ/300^\circ`$ angular filters each pass all $`360`$ residues, being consequences of coprimality to $`6`$;*

2.  *the GS digital-root filter, $`\mathrm{DR}\in\{1,4,7,8\}`$, passes exactly the $`120`$ residues with $`n\equiv8\pmod9`$.*

</div>

<div class="proof">

*Proof.* (i) Twin-admissibility forces $`\gcd(n,6)=1`$, i.e. $`n\equiv1,5\pmod6`$, which is the first and third condition; and $`\mathrm{DR}(n)\in \{1,2,4,5,7,8\}`$ iff $`3\nmid n`$. (ii) $`H=\{0,2\}`$ forces $`n\equiv2\pmod3`$, i.e. $`\mathrm{DR}(n)\in\{2,5,8\}`$; intersecting with $`\{1,4,7,8\}`$ leaves $`\{8\}`$, one of the three admissible residues mod $`9`$, hence $`360/3=120`$. ◻

</div>

<div id="cor:char" class="correction">

**Correction 72** (Registry 61: signed characters). *An unsigned Legendre routine returned the residue $`22`$ in place of $`-1`$, inflating a character sum to $`47`$. The signed symbols of $`\{41,53,71,83,3991\}`$ modulo $`23`$ (residues $`18,7,2,14,12`$) are $`(+1,-1,+1,-1,+1)`$ with sum $`+1`$; at $`n=5`$ the null standard deviation is $`\sqrt5\approx2.24`$, so the corrected value is null-typical and no signal is claimed in either direction.*

</div>

# The transfer dictionary

Ring: $`\mathbb{O}`$. This addresses whether Wilson’s PL(7) multiplication table and the Cayley–Dickson table of Definition <a href="#def:octavian" data-reference-type="ref" data-reference="def:octavian">26</a> are the same algebra, and whether his $`\mathrm{Co}_0`$ generators transfer.

<div id="res:transfer" class="computation">

**Computational Result 73** (Registry 63 and 64). *Wilson’s PL(7) table and the Cayley–Dickson oracle are isomorphic as octonion algebras. A signed-permutation isomorphism $`\phi(e_a^{\mathrm{W}})=\varepsilon_a e_{\sigma(a)}^{\mathrm{CD}}`$ exists; the specific dictionary $`\sigma=(0,1,3,2,5,6,4)`$ with signs $`(1,1,1,1,1,-1,1)`$ passes verification on all $`49`$ product cells. The number of valid dictionaries is exactly $`\displaystyle 1344=2^{6}\cdot21=|G_2(\mathbb{F}_2)|/9,`$ the finite frame stabilizer (not $`480`$, which counts a different normalization).*

</div>

<div id="ref:transfer" class="refuted">

**Refuted Claim 74** (Registry 65: generators do not transfer automatically). *Transporting Wilson’s $`\mathrm{Co}_0`$ generators through the dictionary does not preserve $`\Lambda_\mathbb{O}`$. Both the monomial generator $`(x,y,z)\mapsto(x,ye_1,ze_1)`$ and the diagonal $`x\mapsto\tfrac 12(x(1-e_1))(1+e_t)`$, pushed through $`\phi`$ and applied to the basis of Theorem <a href="#thm:octleech" data-reference-type="ref" data-reference="thm:octleech">60</a>, fail membership for every $`t`$. The reason is exact: $`\Lambda_\mathbb{O}`$ is defined by the ideals of *our* $`s`$, and Wilson’s maps are adapted to *his* $`s`$-congruences; an isomorphism of multiplication tables is necessary but not sufficient, since the lattice is fixed by the $`s`$-ideal, not by the table alone.*

</div>

<div id="res:native" class="computation">

**Computational Result 75** (Registry 66: native generators). *Generators of $`\Lambda_\mathbb{O}`$ are instead obtained directly from our $`s`$: the $`3`$-cycle $`(x,y,z)\mapsto(y,z,x)`$ preserves $`\Lambda_\mathbb{O}`$, and combined with one-slot right multiplication by suitable units it yields further symmetries preserving $`\Lambda_\mathbb{O}`$ (verified on the basis). This is the correct path to the octonionic $`\mathrm{Co}_0`$ action: native construction from $`s`$, not relabelling of Wilson’s basis.*

</div>

# The two 96-element sets

Ring: $`\mathbb{Z}`$ and $`\mathbb{F}_p`$; the acting groups are $`W(F_4)`$ (geometric) and $`(\mathbb{Z}/5040)^\times`$ (residue). This section records a direct test of whether the framework’s $`96`$ residue cells coincide, as group-actions, with a natural geometric $`96`$.

<div id="res:geo96" class="computation">

**Computational Result 76** (the geometric $`96`$). *The $`24`$-cell has $`24`$ vertices, $`96`$ edges, $`96`$ triangular faces, and $`24`$ octahedral cells. Constructing $`W(F_4)`$ explicitly as the $`1152`$-element matrix group generated by coordinate permutations, sign changes, and the half-reflection, its action on the $`96`$ triangular-face centroids is transitive with point-stabilizer of order $`12`$: a single orbit, $`1152/12=96`$. Verified by direct enumeration.*

</div>

<div id="res:96distinct" class="computation">

**Computational Result 77** (distinct actions). *The two $`96`$-element sets are not isomorphic as group-actions. The residue cells are cosets of $`\langle w,-1\rangle`$ in the *abelian* group $`(\mathbb{Z}/5040)^\times`$, so every point-stabilizer is the identical subgroup $`K\cong C_6\times C_2`$ (element orders $`\{1,2,2,2,3,3,6,6,6,6,6,6\}`$). The geometric faces have point-stabilizers that are *conjugate but not equal* (the acting group $`W(F_4)`$ is non-abelian; $`10`$ distinct stabilizers appear among sampled faces), each isomorphic to the dihedral group $`D_6`$ (element orders $`\{1,2,2,2,2,2,2,2,3,3,6,6\}`$: seven involutions). Since $`C_6\times C_2`$ has three involutions and $`D_6`$ has seven, the point-stabilizers are non-isomorphic, so the two $`96`$-sets carry different actions. They share cardinality and fiber size $`12`$ only.*

</div>

<div class="remark">

**Remark 78**. *The consequence for Open Problem <a href="#op:c6" data-reference-type="ref" data-reference="op:c6">105</a> is that the geometric $`96`$ cannot supply the residue-side fiber involution: the stabilizer types differ. The residual freedom in $`t`$ must be resolved within the residue arithmetic or against a geometric model whose point-stabilizer is $`C_6\times C_2`$ rather than $`D_6`$.*

</div>

# Base-free structure: period spectra

Ring: $`\mathbb{Z}`$ and $`\mathbb{F}_p`$. This section isolates what in the framework’s number-theoretic observations is intrinsic to the primes versus what is an artifact of base-$`10`$ representation. The organizing principle: a quantity is real only if it survives change of base. Repunit and decimal-period phenomena are recorded at their true status, and the base-free residue underneath them is extracted.

<div id="def:spectrum" class="definition">

**Definition 79**. *For a prime $`p`$ and base $`b`$ with $`\gcd(b,p)=1`$, the *period* of $`b`$ is $`\mathop{\mathrm{ord}}\nolimits _p(b)`$, the multiplicative order. The *period spectrum* of $`p`$ is the set of periods realized as $`b`$ ranges over all bases coprime to $`p`$.*

</div>

<div id="thm:spectrum" class="theorem">

**Theorem 80** (Registry 67: the period spectrum is the divisor lattice). *For every prime $`p`$, the period spectrum equals the set of divisors of $`p-1`$. Equivalently, $`\{\mathop{\mathrm{ord}}\nolimits _p(b):1\le b\le p-1\}=\{d:d\mid p-1\}`$.*

</div>

<div class="proof">

*Proof.* $`(\mathbb{Z}/p\mathbb{Z})^\times`$ is cyclic of order $`p-1`$; for each divisor $`d\mid p-1`$ it has exactly $`\varphi(d)`$ elements of order $`d`$, and every element order is a divisor of $`p-1`$. Hence the set of realized orders is exactly the divisors of $`p-1`$. Verified for the anchor primes in Appendix <a href="#app:cert" data-reference-type="ref" data-reference="app:cert">43</a>. ◻

</div>

<div id="rem:base10" class="remark">

**Remark 81** (the base-$`10`$ artifacts). *The decimal observations reduce to single readings of this spectrum. The “repunit-$`3`$ prime” $`37`$ (with $`10^3\equiv1`$, $`111=3\cdot37`$) is merely the base-$`10`$ representative of the period-$`3`$ condition: the period-$`3`$ prime in base $`b`$ is a prime divisor of $`b^2+b+1`$, which is base-dependent ($`37`$ at $`b=10`$, but $`7`$ at $`b=2`$, $`13`$ at $`b=3`$, $`31`$ at $`b=5`$). The existence of a period-$`3`$ prime in every base is the invariant; its identity is not. Likewise the cyclic digit-rotation $`168\to681\to816`$ lives modulo $`10^3-1=999=27\cdot37`$ and is a base-$`10`$ fact; and $`1001=7\cdot11\cdot13`$ divides $`b^6-1`$ only for those bases in which $`7,11,13`$ all have period dividing $`6`$ (true at $`b=10`$, giving $`10^6-1=999999=3^3\cdot7\cdot11\cdot13\cdot37`$, but false at $`b=2,3,4,5,6`$). These are recorded as base-$`10`$ structure, not promoted.*

</div>

<div id="res:base2" class="computation">

**Computational Result 82** (Registry 68: base-2 is the structural base). *Two identifications collapse the decimal threads into known invariants when the base is taken to be $`2`$. *(i)* The base-$`2`$ period-$`3`$ prime is $`2^2+2+1=7`$, the Fano/octonion prime and the ceiling prime of $`5040=7!`$; the base-$`10`$ value $`37`$ is its shadow. *(ii)* Base-$`2`$ repunits are the Mersenne numbers: $`R_n^{(2)}=\underbrace{1\cdots1}_{n}{}_{(2)}=2^n-1`$. The framework’s separate “repunit/cloning” and “Mersenne” threads are therefore a single object viewed in base $`2`$; base $`10`$ split one structure into two. The Wagstaff companion $`(2^p+1)/3`$ carries the factor $`3`$ that is forced by $`2\equiv-1\pmod3`$ for all odd $`p`$, the same $`3`$ appearing in $`111=3\cdot37`$ and $`999=27\cdot37`$.*

</div>

<div id="res:nohex" class="computation">

**Computational Result 83** (Registry 69: the anchors carry no hexagon). *For every anchor prime $`p\in\{11,17,29,41,53,71,83\}`$, $`3\nmid(p-1)`$; equivalently $`(\mathbb{Z}/p\mathbb{Z})^\times`$ contains no subgroup $`C_3`$ or $`C_6`$, so no anchor prime individually supports a hexagonal (order-$`6`$) multiplicative rotation. The two $`C_6`$ factors of the framework (Theorem <a href="#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>) arise from the mod-$`9`$ and mod-$`7`$ components of $`5040`$, not from the anchor primes; the anchors sit inside the hexagonal structure without generating it. The value $`p\bmod3`$ is $`2`$ for all seven anchors.*

</div>

<div id="log:univ" class="logged">

**Logged Observation 84** (Registry 70: the universal involution). *Every anchor period spectrum contains $`\{1,2\}`$, and the period-$`2`$ element of $`(\mathbb{Z}/p\mathbb{Z})^\times`$ is $`-1`$. This is the same central involution $`-1`$ that appears as the fiber generator in the cell decomposition of $`(\mathbb{Z}/5040)^\times`$ (§<a href="#sec:W" data-reference-type="ref" data-reference="sec:W">8</a>) and as the antipode $`R_{q_H}^3=-I`$ on the geometric side. The recurrence of $`-1`$ across all anchors and both sides is noted; it is structural rather than coincidental (the $`-1`$ involution is forced in any even-order cyclic group), and is recorded to keep the through-line explicit.*

</div>

# The Brocard relation

Ring: $`\mathbb{Z}`$, then $`\mathbb{Z}/5040`$. This is the framework’s genuine, rare, $`5040`$-specific anchor, and the source from which the transpose structure of §<a href="#sec:transpose" data-reference-type="ref" data-reference="sec:transpose">37</a> follows.

<div id="thm:brocard" class="theorem">

**Theorem 85** (Registry 74: the Brocard relation). *$`5040+1=5041=71^2`$. Equivalently $`(7,71)`$ solves Brocard’s problem $`n!+1=m^2`$, of which only three solutions are known: $`(4,5)`$, $`(5,11)`$, $`(7,71)`$; whether others exist is open. Consequently $`\displaystyle 71^2\equiv 1 \pmod{5040},`$ so $`71`$ is an involution in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ — the unique framework anchor that is one. No modular or Monster-theoretic input is used.*

</div>

<div class="proof">

*Proof.* $`5040=7!`$ and $`71^2=5041=5040+1`$ by direct computation; hence $`71^2\equiv1`$ and $`\mathop{\mathrm{ord}}\nolimits (71)=2`$. The three-solution census of Brocard’s problem is classical. ◻

</div>

<div id="rem:71routes" class="remark">

**Remark 86** (four convergent routes to $`71`$). *The prime $`71`$ enters the framework by four independent characterizations: (i) $`71=41+30`$, an Euler-corner member of the $`41`$-cell; (ii) $`71=29+42`$, an Euler-corner member of the $`29`$-cell; (iii) $`71^2=7!+1`$, the Brocard relation, giving the involution; (iv) $`71`$ is the largest supersingular prime (Cited Theorem <a href="#cited:ogg" data-reference-type="ref" data-reference="cited:ogg">48</a>). Routes (i)–(iii) are facts about $`7!`$-arithmetic with no modular input; route (iv) is independent of all three. The empirical observation (Registry <a href="#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a> and §<a href="#sec:cells" data-reference-type="ref" data-reference="sec:cells">4</a>) that $`71`$ is the unique anchor of order $`2`$ is therefore *forced* by (iii): it is not a coincidence but a consequence of the base modulus being a Brown factorial.*

</div>

<div id="log:sandwich" class="logged">

**Logged Observation 87** (Registry 87: the factorial-prime sandwich and the Brown lane). *The base modulus is bracketed by two special integers: $`\displaystyle 7!-1=5039=\text{prime (a factorial prime)},\qquad 7!+1=5041=71^2\text{ (Brocard)}.`$ The “prime below” condition reduces exactly to $`71^2-2`$ being prime, since $`7!-1=(7!+1)-2=m^2-2`$ whenever Brocard holds. This sandwich holds for two of the three known Brocard solutions — $`n=4`$ ($`4!-1=23`$ prime, $`4!+1=5^2`$) and $`n=7`$ — and fails at $`n=5`$ for a single reason: $`11^2\equiv2\pmod7`$, so $`7\mid11^2-2=119=7\cdot17`$, whereas $`5^2\equiv4`$ and $`71^2\equiv1\pmod7`$ keep $`m^2-2`$ free of the factor $`7`$. The sandwich is thus a *consequence* layered on a Brocard solution (governed by whether $`m^2-2`$ is prime), not evidence bearing on how many Brocard solutions exist; it is logged, not promoted. Two structural facts do survive. First, all three Brown numbers $`\{5,11,71\}`$ satisfy $`m\equiv-1\pmod6`$: for $`n\ge3`$, $`6\mid n!`$ forces $`m^2=n!+1\equiv1\pmod6`$, hence $`m\equiv\pm1\pmod6`$, and oddness with $`m>3`$ lands them on $`5\bmod6`$ — the framework’s live hexagonal ($`C_6`$) lane, the same residue class as $`71`$ in the modulus. Second, the Erdős heuristic that $`n!+1`$ is a square with “probability” $`\sim1/\sqrt{n!}`$ gives $`\sum_{n\ge8}1/\sqrt{n!}\approx7.4\times10^{-3}`$, and no solution exists for $`8\le n\le10^9`$ (Berndt–Galway and later); so $`7!`$ is almost certainly the *largest* Brown factorial, though Brocard’s problem remains open. This strengthens Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>: $`71`$ is not merely a Brown partner but, heuristically, the terminal one, which sharpens the coincidence of Open Problem <a href="#op:71" data-reference-type="ref" data-reference="op:71">110</a>.*

</div>

<div id="thm:twinlaw" class="theorem">

**Theorem 88** (Registry 90: the twin splitting law). *For every twin prime pair $`(p,p+2)`$ with $`p>3`$, the lower member satisfies $`p\equiv2\pmod3`$ and the upper member $`p+2\equiv1\pmod3`$; consequently the lower member is *inert* and the upper member *split* in the Eisenstein ring $`\mathbb{Z}[\omega]`$ (discriminant $`-3`$). In the Gaussian ring $`\mathbb{Z}[i]`$ (discriminant $`-4`$) the two members are always of opposite type, one inert and one split, since they differ by $`2`$ modulo $`4`$.*

</div>

<div class="proof">

*Proof.* If $`p\equiv1\pmod3`$ then $`p+2\equiv0\pmod3`$, so $`3\mid p+2`$, impossible for a prime $`p+2>3`$; hence $`p\equiv2\pmod3`$ and $`p+2\equiv1\pmod3`$. The splitting law in $`\mathbb{Z}[\omega]`$ (inert iff $`\equiv2\bmod3`$) gives the Eisenstein claim. For $`\mathbb{Z}[i]`$, odd $`p`$ and $`p+2`$ occupy the two odd classes $`\{1,3\}`$ modulo $`4`$, and the splitting law (inert iff $`\equiv3\bmod4`$) makes them opposite types. All parts are forced, hence hold for all twin pairs, infinitely. ◻

</div>

<div id="rem:twinlaw" class="remark">

**Remark 89** (the framework anchors obey the twin law, not the reverse). *Framework anchors that are lower twin members — $`11`$ (of $`11,13`$), $`29`$ (of $`29,31`$), $`41`$ (of $`41,43`$), $`59`$ (of $`59,61`$), $`71`$ (of $`71,73`$) — are inert in $`\mathbb{Z}[\omega]`$ *because* of Theorem <a href="#thm:twinlaw" data-reference-type="ref" data-reference="thm:twinlaw">88</a>, not because of any framework-specific property; this is the same forced $`\equiv2\bmod3`$ uniformity recorded in Registry 72’s descent and the anchor inertia observation. The Gaussian ($`\bmod4`$) class further splits them: the anchors with $`p\equiv3\bmod4`$, namely $`\{11,71,83\}\equiv11\pmod{12}`$, are *doubly inert* (inert in both $`\mathbb{Z}[\omega]`$ and $`\mathbb{Z}[i]`$, hence not of the form $`x^2+4y^2`$), while $`\{17,29,41,53\}\equiv5\pmod{12}`$ are inert only in $`\mathbb{Z}[\omega]`$. The doubly-inert set is not forced — the $`\bmod4`$ class is the one free bit — but it is not framework-specific either: it is the generic $`\equiv11\bmod12`$ condition. The observation that $`71`$ and $`73`$ (or $`11`$ and $`13`$) sit as opposite-type mirror images across a divisor of $`5040`$ ($`72=2^3\cdot3^2`$, resp. $`12=2^2\cdot3`$) is a genuine but non-unique pattern: $`5040`$ has eleven twin-pivots $`\{4,6,12,18,30,42,60,72,180,240,420\}`$, each exhibiting the same mirror by Theorem <a href="#thm:twinlaw" data-reference-type="ref" data-reference="thm:twinlaw">88</a>.*

</div>

<div id="res:brocardpivot" class="computation">

**Computational Result 90** (Registry 91: $`72`$ is the unique Brocard twin-pivot). *Among the eleven divisors $`d\mid5040`$ with $`d-1`$ and $`d+1`$ both prime (the twin-pivots $`\{4,6,12,18,30,42,60,72,180,240,420\}`$), exactly one — $`d=72`$ — has a member equal to the Brocard anchor: $`72-1=71`$ with $`71^2=5041=5040+1`$ (Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>), and $`71`$ is the unique prime whose square is $`7!+1`$. This separates $`71`$ from the universal twin-mirror structure of Theorem <a href="#thm:twinlaw" data-reference-type="ref" data-reference="thm:twinlaw">88</a>: while $`71`$ is doubly-inert only generically (shared with $`11,83`$ as an $`\equiv11\bmod12`$ prime), it is the Brocard anchor uniquely. The distinguishing property of $`71`$ is thus the intersection of a common condition (doubly-inert lower twin) with a rare one (Brocard), and that intersection is $`71`$ alone among the framework’s twin-pivots. This is the correct, base-rate-honest statement of the $`71,72,73`$ observation: the mirror is generic, the Brocard tie is not, and only their coincidence singles out $`71`$.*

</div>

# The grid transpose and the plane selectors

Ring: $`\mathbb{Z}/5040`$, coordinatized by the Brocard square. Write $`r=a+71b`$ with $`a,b\in\{0,\dots,70\}`$; by Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a> the $`71\times71`$ grid carries every residue exactly once, with the single identification $`0\equiv5040`$ (opposite corners fold together).

<div id="thm:gridT" class="theorem">

**Theorem 91** (Registry 75: multiplication by $`71`$ is the transpose). *In grid coordinates, for every $`r=a+71b`$, $`\displaystyle 71\cdot r = 71a+71^2 b = 71a+5041b \equiv b+71a \pmod{5040},`$ since $`5041\equiv1`$. Hence multiplication by $`71`$ is exactly the transpose $`(a,b)\mapsto(b,a)`$; $`-1=5039`$ is the $`180^\circ`$ rotation $`(a,b)\mapsto(70-a,70-b)`$; and $`-71=4969`$ is the anti-transpose $`(a,b)\mapsto(70-b,70-a)`$. The $`90^\circ`$ rotation is *not* a multiplication. Thus $`\{1,71,-1,-71\}`$ is a Klein four-group, and $`71^2\equiv1`$ holds *because the transpose is an involution*: the Brocard relation and the base-$`71`$ digit swap are the same fact. Fixed-point sets: $`71`$ fixes the main diagonal $`a=b`$ (the multiples of $`72`$), $`-71`$ fixes the anti-diagonal $`a+b=70`$ (the multiples of $`70`$), and the centre $`2520=(35,35)`$, on both diagonals, is the unique common fixed point. None of the three non-identity elements fixes any unit; each acts freely, pairing the $`1152`$ units into $`576`$ orbits and the $`96`$ cells into $`48`$ pairs.*

</div>

<div class="proof">

*Proof.* The congruence is immediate from $`71^2=5041\equiv1`$; the other maps follow by composing with $`-1`$, and all three were verified against every residue. No unit is fixed: $`71r\equiv r`$ forces $`70r\equiv0`$, impossible for a unit; similarly for $`-71`$ ($`72r\equiv0`$) and $`-1`$ ($`2r\equiv0`$). The mechanism is general — for any $`m`$, multiplication by $`m`$ in $`\mathbb{Z}/(m^2-1)`$ swaps base-$`m`$ digits — but that $`5040`$ *is* $`71^2-1`$ is the Brocard relation, which is specific. ◻

</div>

<div id="res:planesel" class="computation">

**Computational Result 92** (Registry 76: the plane selectors). *In the hexagonal coordinates of §<a href="#sec:basefree" data-reference-type="ref" data-reference="sec:basefree">35</a> (discrete logs on the mod-$`9`$ and mod-$`7`$ factors, each unit $`=60^\circ`$), the operators carry signatures $`\displaystyle w=(1,1),\quad w^3=(3,3),\quad t_0=(0,0),\quad T=71=(3,0),\quad -T=4969=(0,3).`$ Thus $`w`$ is isoclinic ($`60^\circ`$ in both planes), while $`T`$ executes a $`180^\circ`$ half-turn in *one* hexagonal plane and fixes the other pointwise; $`-T`$ does the complementary plane; their product is $`-1=(3,3)`$. As $`4\times4`$ matrices, $`w=\mathrm{diag}(\rho_{60},\rho_{60})`$ and $`T=\mathrm{diag}(\rho_{180},I)`$, so $`T\in SO(4)`$ is not isoclinic. The Klein four-group of Theorem <a href="#thm:gridT" data-reference-type="ref" data-reference="thm:gridT">91</a> is precisely the group of independent half-turns of the two rotation planes; the grid’s two diagonals correspond to those planes. $`W(F_4)`$ contains $`90`$ planar half-turns (order $`2`$, determinant $`+1`$, trace $`0`$), so $`T`$ has a geometric counterpart. Since $`T\notin\langle w,t_0\rangle`$, it is an independent symmetry, and $`\langle w,t_0,T\rangle\cong C_6\times C_2\times C_2`$ has order $`24`$.*

</div>

<div id="res:omega" class="computation">

**Computational Result 93** (Registry 77: $`w`$ is multiplication by $`\omega`$). *On the hexagonal (Eisenstein) closure $`\mathbb{Z}[\omega]`$, $`\omega=e^{2\pi i/6}`$, multiplication by $`\omega`$ is the map $`(a,b)\mapsto(-b,a+b)`$ of order $`6`$ (verified: the orbit of $`(1,0)`$ closes after six steps). Since $`w=1361`$ has hexagonal signature $`(+1,+1)`$, one $`\omega`$-step on each of the two clocks, $`w`$ is precisely isoclinic $`\omega`$-multiplication on two hexagonal tori. The hexagonal lattice is the $`j=0`$ point of the modular curve (maximal, order-$`6`$ symmetry) and the square lattice ($`71\times71`$ Brocard grid) is $`j=1728`$; the framework’s two coordinate systems are the two most symmetric points of the modular surface. This is exact but not $`5040`$-specific: it holds for any $`C_6\times C_6`$ modulus (cf. Registry 73).*

</div>

<div class="remark">

**Remark 94**. *The numeric coincidence $`1152/24=48=|\Phi(F_4)|`$ (the $`F_4`$ root count) is *not* promoted: $`W(F_4)`$ acting on its $`48`$ roots has two orbits with point-stabilizer of order $`48`$, whereas the extended stabilizer $`\langle w,t_0,T\rangle`$ has order $`24`$, so the group actions do not correspond.*

</div>

# The symplectic $`L`$-function family

Ring: the $`1152`$ Dirichlet characters modulo $`5040`$, which by Theorem <a href="#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a> form a group isomorphic to $`(\mathbb{Z}/5040)^\times`$ itself. The Riemann zeta function is $`L(s,\chi_0)`$, the trivial character. This section records the one rigorous, surviving connection between the framework and the zeros of $`L`$-functions.

<div id="res:symplectic" class="computation">

**Computational Result 95** (Registry 78: the operators are the symplectic family). *Under the Katz–Sarnak classification, the family of *all* characters mod $`5040`$ has unitary symmetry, while the sub-family of *real* (quadratic) characters — those with $`\chi^2=\chi_0`$, equivalently the involutions of the group — has symplectic symmetry. The involutions number $`2^{4}=16`$ from the $`2`$-torsion count $`4\times2\times2\times2`$ over the CRT factors $`(\text{mod }16,9,5,7)`$; together with signed variants the real primitive characters total $`32`$. This set contains every framework operator: $`71`$ (Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>), $`t_0=4159`$ (Registry <a href="#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a>), $`w^3=881`$, and $`-1=5039`$ are all quadratic Dirichlet characters. Hence the framework’s operator group *is* the symplectic sub-family. By Rubinstein’s theorem the $`1`$-level density of a symplectic family is $`W_{\mathrm{Sp}}(x)=1-\sin(2\pi x)/(2\pi x)`$, which vanishes at the central point: the zeros of these $`L`$-functions are repelled from $`s=\tfrac12`$. This collective statement is proven and is determined by the group structure; it does not localize to individual primes.*

</div>

<div id="res:disjoint" class="computation">

**Computational Result 96** (Registry 79: family and cells share no primes). *The $`30`$ fundamental discriminants ramified only at $`\{2,3,5,7\}`$ (the primes dividing $`5040`$) are the quadratic fields the symplectic family sees. The anchors $`\{11,17,29,41,53,71,83\}`$ and cell members $`\{23,59\}`$ are all $`>7`$, so their quadratic fields ramify at primes not dividing $`5040`$; none lies in the family. The family’s primes $`\{2,3,5,7\}`$ and the cell primes $`\{11,\dots,83\}`$ are disjoint: the $`L`$-function family lives on the *factors* of $`5040`$, the cells on the *units*. The Heegner discriminant $`-163`$ is not in the family ($`163\nmid5040`$), confirming from the character side that the framework’s Heegner bridge (§<a href="#sec:heegner2" data-reference-type="ref" data-reference="sec:heegner2">21</a>) runs through the Euler polynomial, not the modulus. The three small Heegner discriminants $`\{-3,-7,-8\}`$ (class number $`1`$, ramified only at $`2,3,7`$) *are* in the family, but this is forced by which primes divide $`5040`$ and is logged, not promoted.*

</div>

<div id="log:race" class="logged">

**Logged Observation 97** (Registry 80: the lanes race, driven by their zeros). *Counting primes below $`10^7`$ by residue class mod $`5040`$ gives a spread of $`\sim50`$ primes across the anchor lanes about the mean of $`577`$: lanes $`11`$, $`71`$, $`83`$ lead; $`17`$, $`29`$, $`41`$, $`53`$ lag. The lanes are therefore not equidistributed at finite scale (Chebyshev–Rubinstein–Sarnak), and the race order is governed by the low-lying zeros of each lane’s $`L`$-function. The bias toward non-residue lanes is confirmed in aggregate (top $`100`$ lanes average $`2.08`$ non-residues among $`\{3,5,7,16\}`$ versus $`1.88`$ for the bottom $`100`$) but is *not* predictive of any individual lane, including the anchors, at $`7`$ samples. The mechanism (zeros drive the race) is real and runs zeros $`\to`$ lanes; it applies to all $`1152`$ lanes identically and does not distinguish the framework’s. This confirms, with measurement, the intuition that “the lanes do not act the same”: Dirichlet’s equidistribution is an asymptotic generalization that discards the finite-scale race, the first-prime timing (some lanes open at $`11`$, others not until $`\sim75{,}000`$), and the multiplicative connectivity, all of which are real and lane-specific. A naive Chebyshev prediction on the seven anchor lanes alone comes out backwards ($`r=-0.49`$), a sample-size artifact — the bias is statistical over hundreds of lanes and does not fix any individual one. This entry resolves the collective symplectic repulsion of Registry 78 down to the level of individual lane races.*

</div>

# Session deflations and the surviving core

The following were tested during the work of this revision and did not survive; they are recorded per the layering discipline of §<a href="#sec:conv" data-reference-type="ref" data-reference="sec:conv">1</a>.

<div id="cor:binary" class="correction">

**Correction 98** (Registry 81: the $`4159`$ binary form). *The fiber involution has the exact binary form $`4159=2^{12}+2^6-1=2^6(2^6+1)-1`$, with $`7`$ one-bits across $`13`$ bits, and is the midpoint of the Mersenne primes $`M_7=127`$ and $`M_{13}=8191`$. The exponents $`6,12`$ match the rotation and stabilizer orders and $`7,13`$ the ceiling primes of $`7!`$ and $`13\#`$; the appearance is not retrodictive, since $`t_0`$ was derived independently. *But the forward-blind test fails:* the identical construction on $`720720=13\#`$ (same hexagonal factors, rotation order $`6`$, stabilizer order $`12`$) gives fiber involution $`331759=19^2\cdot919`$, not of the form $`2^a+2^b-1`$. The structure is a coincidence of the specific integer $`4159`$ within $`\mathbb{Z}/5040`$, confirmed across five moduli, and is not a law about fiber involutions.*

</div>

<div id="cor:t0notM" class="correction">

**Correction 99** (Registry 130: $`t_0(80)`$ is not a Mersenne prime). *The $`5040`$-row fiber involution is $`t_0=4159=2^{12}+2^6-1`$. This is *not* of the form $`2^n-1`$: $`4159+1=4160=2^6\cdot65`$. Mersenne primes appear in the fiber census only as the freeze $`t_0=127=M_7`$ on the pure $`2`$-power moduli $`M\in\{4,8,16,32,64\}`$ (Registry <a href="#res:fiberuniqverify" data-reference-type="ref" data-reference="res:fiberuniqverify">108</a>). The two objects are adjacent on the $`144\times35`$ covering — $`4159`$ sits at $`(127,28)`$ — but $`4159`$ is not $`127`$, and $`127`$ does not generate the order-$`12`$ stabilizer. Duality writeups that set $`t_0`$ “driven by the Mersenne baseline $`2^n-1`$” are describing the freeze, not the $`5040`$-row generator.*

</div>

<div id="cor:f81" class="correction">

**Correction 100** (Registry 82: the $`f(81)=163\cdot41`$ identity). *The claim that Euler’s polynomial “discovers” $`163\times41`$ at the ramification point of its discriminant is retracted. For every quadratic $`n^2+n+c`$ with $`p=4c-1`$, the identity $`f((p-1)/2)=p\cdot c`$ holds by three lines of algebra; $`f(81)=163\cdot41`$ is $`c=41`$ of this identity, i.e. the discriminant relation $`163+1=4\cdot41`$ rewritten. It carries no information about $`163`$, the Heegner field, or the framework. Similarly $`f(5)=71`$ is a polynomial value, not a structural fact, and $`5040\equiv-13\pmod{163}`$ is a remainder ($`\approx13\%`$ base rate). The framework contributes no new $`163`$ structure; it inherits Euler’s, which is classical throughout.*

</div>

<div id="cor:robin" class="correction">

**Correction 101** (Registry 83: Robin’s theorem is common cause, not connection). *Robin’s theorem (RH $`\iff \sigma(n)<e^\gamma n\ln\ln n`$ for all $`n>5040`$) names $`5040`$ because a finite computation of the colossally abundant violators terminated there; $`5040=2^4\cdot3^2\cdot5\cdot7`$ is the last because adding the next prime $`11`$ gives growth factor $`1+\tfrac1{11}< \ln\ln(55440)/\ln\ln(5040)`$, breaking the violation streak. Both framework moduli are colossally abundant ($`5040`$ violates, $`720720`$ complies), and $`720,2520`$ (framework recurrences) are also violators — but this is a *common cause* (high compositeness produces both a large $`\sigma`$ and a rich CRT structure), not a link between $`\sigma`$ and the group: they constrain no shared quantity ($`\varphi\sigma/n^2=0.877`$ sits in the standard band $`(6/\pi^2,1)`$). Robin is a cited external fact that names $`5040`$; it gives the framework no leverage on RH.*

</div>

<div id="res:e8sib" class="computation">

**Computational Result 102** (Registry 84: the $`\omega`$-side and $`\varphi`$-side are $`E_8`$-siblings). *The framework’s hexagonal structure and its golden structure meet at $`E_8`$ and nowhere below it. The two special lattice symmetries split cleanly by the prime $`5`$: the hexagon ($`\omega=e^{2\pi i/6}`$, $`C_6`$, the Eisenstein lattice at $`j=0`$) carries only the primes $`\{2,3\}`$, while the pentagon ($`\varphi=\tfrac{1+\sqrt5}2`$, $`C_5`$, the icosahedral/quasicrystal symmetry) requires the prime $`5`$. Concretely: $`|W(F_4)|=1152`$ is not divisible by $`5`$, so $`W(F_4)`$ has *no* element of order $`5`$ and cannot contain a five-fold (golden) rotation; the residue arithmetic confirms this, as $`(\mathbb{Z}/5040)^\times=C_2\times C_4\times C_6\times C_4\times C_6`$ has no $`C_5`$ factor (the prime $`5`$ enters $`5040`$ to the first power, giving $`C_4`$ mod $`5`$, not $`C_5`$). The Coxeter numbers mark the transition exactly: $`h(F_4)=12=2^2\cdot3`$ and $`h(E_8)=30=2\cdot3\cdot5`$, so the $`5`$ appears precisely at $`E_8`$. In the icosian model $`E_8=\{(a+bi+cj+dk)/2: a,b,c,d\in\mathbb{Z}[\varphi]\}`$, the golden ratio is the coordinate ring and the $`120`$ unit icosians form the binary icosahedral group $`2I`$ (order $`120=2^3\cdot3\cdot5`$), whose five-fold axes carry $`\varphi`$; the binary tetrahedral group $`2T`$ (order $`24`$, the $`24`$-cell vertices) and binary octahedral $`2O`$ (order $`48`$) have *no* factor of $`5`$ and do not reach the golden part. Thus the $`24`$-cell/$`F_4`$ structure is the $`\varphi`$-free $`\{2,3\}`$-part of $`E_8`$; the hexagonal ($`\omega`$) and golden ($`\varphi`$) symmetries are $`E_8`$-siblings joined above the $`F_4`$ level. The join sits exactly at the totient wall (Registry 24: $`|W(E_8)|=696{,}729{,}600`$ is not the totient of any factorial or primorial), so the $`\omega`$–$`\varphi`$ bridge is real geometrically and unreachable arithmetically — the residue framework tops out at $`F_4`$, where $`\omega`$ lives and $`\varphi`$ does not. This is a second, independent confirmation of the totient cap, now from the $`\varphi`$ side.*

</div>

<div id="ref:fricke" class="refuted">

**Refuted Claim 103** (Registry 85: the Fricke class-number bridge). *The most sophisticated bridge attempt between Tower A ($`5040`$) and Tower B (supersingularity) is ruled out by a direct test. The genus-$`0`$ collapse of $`X_0(71)^+`$ is exact and factors over $`\{2,3,7\}`$: the base genus is $`g(X_0(71))=6=2\cdot3`$ (both $`\nu_2,\nu_3`$ vanish since $`71\equiv3\bmod4`$, $`71\equiv2\bmod3`$); the class numbers are $`h(-71)=7`$ and $`h(-284)=7`$, giving $`R=14=2\cdot7`$; and $`g(X_0(71)^+)=\tfrac{6+1}2-\tfrac{14}4=0`$. The claim was that this factorization over the primes of $`7!`$ constitutes a bridge. It does not: the deciding census over primes $`5\le p\le300`$ shows that factoring over $`\{2,3,5,7\}`$ is *neither sufficient nor the criterion* for collapse. Concretely, $`83`$ and $`89`$ have genus/fixed-point data factoring over exactly $`\{2,3,7\}`$ — the same primes as $`71`$ — yet do *not* collapse (genus $`1`$); across the census $`13`$ primes factor inside $`\{2,3,5,7\}`$ and collapse while $`31`$ factor inside and do not, and $`0`$ collapse using outside primes. The pattern is the smallness regime (small $`p\Rightarrow`$ small invariants $`\Rightarrow`$ small prime factors, which are $`5040`$’s primes only because $`5040`$ is built from all small primes), not a $`5040`$-specific lock. The class-number half of the claim was pre-selected ($`4`$ supersingular primes have $`h=1`$, not a factor of $`5040`$). $`83`$ and $`89`$ are the “$`53`$” of this argument. The Diophantine vector (Registry 74: $`m^2=n!+1`$ forces $`m\equiv\pm1`$ mod every prime $`\le n`$) was also tested as a candidate mechanism: primes $`\equiv\pm1\bmod210`$ are supersingular at rate $`0.33`$ versus base rate $`0.24`$, a lift of only $`1.4\times`$ — a real but weak correlation, closer to co-smallness than to forcing. The Brown/ supersingular coincidence at $`71`$ therefore stands unexplained (OP <a href="#op:71" data-reference-type="ref" data-reference="op:71">110</a>); the class-number bridge is not the mechanism.*

</div>

<div id="rem:core" class="remark">

**Remark 104** (the surviving core). *After this revision the genuinely rare, $`5040`$-specific, non-retrodictive results are: the Brocard relation $`7!+1=71^2`$ (Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>), the grid transpose and plane selectors (Theorems <a href="#thm:gridT" data-reference-type="ref" data-reference="thm:gridT">91</a>, Registry <a href="#res:planesel" data-reference-type="ref" data-reference="res:planesel">92</a>), the octonionic Leech construction (Theorem <a href="#thm:octleech" data-reference-type="ref" data-reference="thm:octleech">60</a>), and the identification of the operator group with the symplectic $`L`$-function family (Registry <a href="#res:symplectic" data-reference-type="ref" data-reference="res:symplectic">95</a>). The isoclinic rotation (OP-1) is a correct theorem but generic to $`C_6\times C_6`$; the totient anchor is the top of the $`24`$-cell’s symmetry tower under $`\varphi`$ (Correction <a href="#cor:totient" data-reference-type="ref" data-reference="cor:totient">15</a>), which explains its non-uniqueness rather than dismissing it; the $`\omega`$- and $`\varphi`$-sides of the framework are $`E_8`$-siblings joined above $`F_4`$ at the totient wall (Registry <a href="#res:e8sib" data-reference-type="ref" data-reference="res:e8sib">102</a>); the Fricke class-number bridge to supersingularity is refuted (Registry <a href="#ref:fricke" data-reference-type="ref" data-reference="ref:fricke">103</a>); Robin’s theorem is common cause (Correction <a href="#cor:robin" data-reference-type="ref" data-reference="cor:robin">101</a>). The framework’s principal contribution is methodological: a registry that records and corrects its own overclaims, including those made during its own construction. The single sharpest open question is unchanged and now well-posed: *why is the Brown partner of $`7!`$ the largest supersingular prime?**

</div>

# Open problems

<div id="op:c6" class="openproblem">

**Open Problem 105** ($`C_6`$-block equivariance — substantially resolved). **Status: the operator and its angle are derived; the fiber involution remains open.* Let $`(\mathbb{Z}/5040)^\times\cong C_2\times C_4\times C_6\times C_4\times C_6`$ be the decomposition of Theorem <a href="#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>. The residue element $`w=1361`$, defined by $`w\equiv1\ (16),\ 2\ (9),\ 1\ (5),\ 3\ (7)`$, is the unique unit acting as the simultaneous $`+1`$ shift on both hexagonal (mod-$`9`$, mod-$`7`$) coordinates and as the identity on the $`C_2\times C_4\times C_4`$ part; it has order $`6`$. It is conjugate over $`\mathbb{Q}`$ to the geometric operator $`W=R_{q_H}`$ of Theorem <a href="#thm:W" data-reference-type="ref" data-reference="thm:W">18</a>: both are annihilated by $`\Phi_6`$ with invariant factors $`(\Phi_6,\Phi_6)`$, and an explicit intertwiner $`P`$ with $`P^{-1}R_{q_H}P=W_{\mathrm{res}}`$ is exhibited. The $`60^\circ`$ angle and its equal sign in both planes are forced: $`w`$ is isoclinic $`(+60,+60)`$ because the two $`C_6`$ generators are like-oriented, and isoclinic rotations are exactly those commuting with the left quaternion action, the class of $`R_{q_H}`$; the anti-isoclinic alternative $`w_A`$ ($`+1`$ on mod-$`9`$, $`-1`$ on mod-$`7`$) is a different, non-conjugate class. Thus $`W`$ and its rotation angle are read off the residue clocks rather than imposed. The involution $`t`$ completing $`\langle w,t\rangle`$ to the order-$`12`$ cell stabilizer is selected by the criterion of Registry <a href="#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a>. The $`96`$ triangular faces of the $`24`$-cell do not supply it: they carry a dihedral $`D_6`$ point-stabilizer, whereas the residue cells carry $`C_6\times C_2`$, so the two $`96`$-sets have distinct group actions (§<a href="#sec:cellcompare" data-reference-type="ref" data-reference="sec:cellcompare">34</a>).*

**Genericity (Registry 73).* The derivation is a theorem, but its content is a fact about $`C_6\times C_6`$, not about $`5040`$. Any modulus whose unit group has two like-oriented $`C_6`$ factors admits the identical construction: the smallest is $`63=9\cdot7`$, where $`w=38`$ acts as the same $`(+1,+1)`$ double shift, has order $`6`$, and is conjugate to $`R_{q_H}`$ by the same argument; there are $`25`$ such moduli below $`400`$. The isoclinic $`60^\circ`$ rotation is therefore recovered from residue arithmetic *wherever two hexagonal clocks are present*, and OP-1 does not distinguish $`5040`$. What remains $`5040`$-specific is the Brocard relation (§<a href="#sec:brocard" data-reference-type="ref" data-reference="sec:brocard">36</a>) and the transpose structure (§<a href="#sec:transpose" data-reference-type="ref" data-reference="sec:transpose">37</a>).*

</div>

<div id="res:fiber" class="computation">

**Computational Result 106** (Registry 71: the fiber involution). *Impose the criterion that the cell stabilizer fix both hexagonal coordinates and contain the central inversion $`-I=5039`$ (the residue image of $`R_{q_H}^3=-I`$). Among the $`30`$ involutions $`t`$ for which $`\langle w,t\rangle`$ has order $`12`$, exactly seven fix both hexagonal coordinates (the seven non-identity involutions of the $`(\text{mod }16)\times(\text{mod }5)`$ block $`C_2\times C_4\times C_4`$), and of these exactly one places $`-I`$ inside $`\langle w,t\rangle`$: $`t_0=4159`$, with CRT signature $`(15,1,4,1)`$. The selection is forced by the factorization $`-I=w^3\cdot t_0`$: the rotation antipode $`w^3=881`$, signature $`(1,8,1,6)`$, already supplies the $`-1`$ in the two hexagonal factors, so $`t_0`$ must carry precisely the complementary sign $`(-1`$ in $`\bmod 16`$ and $`\bmod 5`$, identity on the hexagonal part$`)`$. The canonical order-$`12`$ stabilizer is therefore $`\displaystyle \langle w,t_0\rangle=\{1,479,881,1361,1759,2399,2641,3281,3679,4159,4561,5039\} \cong\langle w\rangle\times\langle t_0\rangle,`$ the order-$`6`$ isoclinic rotation times the pure fiber sign, with $`-I=w^3\,t_0`$ internal. Uniqueness verified by exhaustion over all $`30`$ candidates. *Status: conditional on the stated criterion, which is geometrically motivated ($`-I`$ is the distinguished central involution on both sides) but is a hypothesis on the residue side rather than a theorem forced by the arithmetic alone.**

</div>

<div id="lem:fiberuniq" class="lemma">

**Lemma 107** (Registry 92: fiber-involution uniqueness is generic). *Registry <a href="#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a> has two logically independent parts: (A) the criterion that the cell stabilizer must contain $`-I`$, and (B) that this criterion picks out a unique fiber involution. Part (A) remains a geometric hypothesis, unresolved here. Part (B) is now proved in general.*

*Let $`N=9\cdot7\cdot M`$ with $`\gcd(M,63)=1`$, $`M>2`$, and let $`w\equiv(g_9,g_7,1)\pmod{(9,7,M)}`$ for generators $`g_9,g_7`$ of the two hexagonal factors $`(\mathbb{Z}/9)^\times\cong(\mathbb{Z}/7)^\times\cong C_6`$. Among the hex-fixing involutions $`t\equiv(1,1,x)`$, $`x^2\equiv1\pmod M`$, $`x\neq1`$, exactly one satisfies $`-I\in\langle w,t\rangle`$, namely $`t\equiv(1,1,-1)`$.*

</div>

<div class="proof">

*Proof.* In a cyclic group of order $`6`$ the unique element of order $`2`$ is the cube of any generator, so $`g_9^3\equiv-1\pmod9`$ and $`g_7^3\equiv-1\pmod7`$ for any choice of generators, giving $`w^3\equiv(-1,-1,1)\pmod{(9,7,M)}`$ independent of $`M`$. Since $`\langle w\rangle`$ is trivial on the $`M`$-coordinate while any nontrivial hex-fixing $`t`$ is not, $`\langle w,t\rangle=\langle w\rangle\times\langle t\rangle`$, with elements $`w^at^b`$, $`a\in\{0,\dots,5\}`$, $`b\in\{0,1\}`$. Matching the hex coordinates to $`(-1,-1)`$ forces $`a=3`$ uniquely; matching the $`M`$-coordinate then requires $`t^b\equiv-1\pmod M`$, which forces $`b=1`$ (as $`M>2`$ gives $`1\not\equiv-1`$) and hence $`t\equiv-1\pmod M`$ exactly — a single residue by CRT. ◻

</div>

<div id="res:fiberuniqverify" class="computation">

**Computational Result 108** (Registry 92 continued: cross-modulus verification). *Validated first against Registry <a href="#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a> itself ($`M=80`$: order-$`12`$ count $`30`$, hex-fixing count $`7`$, unique $`t_0=4159`$, exact match), then run across $`16`$ further values of $`M`$ spanning powers of $`2`$, powers of $`5`$, and primes unrelated to $`5040`$’s own factorization ($`11,13,121`$), to rule out the pattern being an artifact of $`5040`$’s specific extension: $`\displaystyle \begin{array}{c|c|ccc} M & N & \text{order-12} & \text{hex-fix} & \text{with }-I \\\hline 2   & 126  & 2  & 0 & 0\\ 4   & 252  & 6  & 1 & 1\\ 5   & 315  & 6  & 1 & 1\\ 8   & 504  & 14 & 3 & 1\\ 10  & 630  & 6  & 1 & 1\\ 11  & 693  & 6  & 1 & 1\\ 13  & 819  & 6  & 1 & 1\\ 16  & 1008 & 14 & 3 & 1\\ 20  & 1260 & 14 & 3 & 1\\ 25  & 1575 & 6  & 1 & 1\\ 32  & 2016 & 14 & 3 & 1\\ 40  & 2520 & 30 & 7 & 1\\ 50  & 3150 & 6  & 1 & 1\\ 64  & 4032 & 14 & 3 & 1\\ \mathbf{80}  & \mathbf{5040} & \mathbf{30} & \mathbf{7} & \mathbf{1}\\ 100 & 6300 & 14 & 3 & 1\\ 121 & 7623 & 6  & 1 & 1 \end{array}`$ $`16`$ of $`17`$ non-degenerate cases give exactly one $`t_0`$; the sole exception ($`M=2`$) is the trivial-group case Lemma <a href="#lem:fiberuniq" data-reference-type="ref" data-reference="lem:fiberuniq">107</a> itself predicts should give zero, since $`(\mathbb{Z}/2)^\times`$ is trivial and no nontrivial $`x`$ exists.*

</div>

<div class="remark">

**Remark 109** (what remains open). *Lemma <a href="#lem:fiberuniq" data-reference-type="ref" data-reference="lem:fiberuniq">107</a> closes part (B) of Registry <a href="#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a> but leaves part (A) untouched: nothing here explains why $`-I\in\langle w,t\rangle`$ is the criterion to impose, as opposed to some other distinguishing property of the stabilizer. A companion computation tested the degenerate case $`N=63`$ ($`M=1`$) alone and argued this forces $`t_0`$; it does not, since at $`M=1`$ there is no extra structure for $`w^3`$ to miss $`-I`$ on, so no fiber involution is ever needed there and the criterion is never actually engaged. Registry <a href="#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a> therefore remains correctly stated as conditional on its criterion; only the uniqueness *given* that criterion is now a theorem.*

</div>

<div id="op:71" class="openproblem">

**Open Problem 110** (the $`71`$ ceiling — sharpened). **Status: the framework side is now solved geometrically; the Brocard–Ogg map remains open.* By Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a> the appearance of $`71`$ is forced by $`7!+1=71^2`$, with no modular input. By Theorem <a href="#thm:walk" data-reference-type="ref" data-reference="thm:walk">130</a> that identity is a $`+1`$ defect on every $`5040`$-torus: the $`71`$-walk of length $`71`$ lands at $`(1,0)`$ and cannot close. That is why $`71`$ is the framework anchor — it is the unique defect of the $`5040`$ crystal. By Ogg’s theorem $`71`$ is the largest supersingular prime. The open question is not why the framework contains $`71`$ but: *why is the Brown partner of $`7!`$ the largest supersingular prime?* No mechanism links Brocard’s problem to moonshine. Base-rate note: all three Brown numbers $`\{5,11,71\}`$ are supersingular, but supersingular primes are dense among small primes ($`15`$ of the $`25`$ below $`100`$), so this alone occurs with probability $`\approx0.20`$; only the narrow claim $`\max(\text{Brown})=\max(\text{supersingular})=71`$ requires explanation. The standing obstacle: $`53`$ is a framework anchor and is not supersingular (Registry <a href="#log:53" data-reference-type="ref" data-reference="log:53">50</a>), so the two prime sets are not identical, and the genus split $`\{17,29,41,71\}_{g=0}`$ vs. $`\{53,83\}_{g=1}`$ (Result <a href="#res:genus" data-reference-type="ref" data-reference="res:genus">66</a>) is the first hurdle any candidate rule must clear.*

</div>

<div id="op:co0" class="openproblem">

**Open Problem 111** (native $`\mathrm{Co}_0`$ from $`s`$). *Extend Result <a href="#res:native" data-reference-type="ref" data-reference="res:native">75</a> to a generating set for the full $`\mathrm{Co}_0`$ action on $`\Lambda_\mathbb{O}`$, built from the $`S_3`$ permutations and compound two-constant maps $`x\mapsto\tfrac 12(xa)b`$ with $`N(a)N(b)=4`$. Result <a href="#res:octsym" data-reference-type="ref" data-reference="res:octsym">61</a> shows one-constant maps are trivial, so any nontrivial generator is genuinely two-constant.*

</div>

<div id="op:transfer" class="openproblem">

**Open Problem 112** (transfer completion). *Determine the Fano relabelling carrying Wilson’s basis to the Cayley–Dickson table (one of the $`1344`$ dictionaries of Result <a href="#res:transfer" data-reference-type="ref" data-reference="res:transfer">73</a>) under which his $`\mathrm{Co}_0`$ generators also match *our* $`s`$-ideal, or prove no single dictionary does both. This sharpens Refuted Claim <a href="#ref:transfer" data-reference-type="ref" data-reference="ref:transfer">74</a>.*

</div>

<div id="res:genustab" class="computation">

**Computational Result 113** (Registry 89: genus tabulation — OP resolved). *The genus table $`g(X_0(p)^+)`$ for every framework prime and cell member, computed in exact arithmetic (class numbers via reduced-form counting): $`\displaystyle \begin{array}{c|cccccccc} p & 11 & 17 & 23 & 29 & 41 & 53 & 59 & 71 \\\hline g(X_0(p)) & 1 & 1 & 2 & 2 & 3 & 4 & 5 & 6 \\ g(X_0(p)^+) & 0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\ \text{supersingular} & \checkmark & \checkmark & \checkmark & \checkmark & \checkmark & - & \checkmark & \checkmark \end{array}`$ with $`83`$ giving $`g(X_0(83))=7`$, $`g(X_0(83)^+)=1`$, non-supersingular. The prediction stated before computation — that $`g(X_0(p)^+)=0 \Leftrightarrow p`$ supersingular, exactly, across all framework primes and cell members — is *confirmed with no exception*. This resolves the open problem: the genus split of $`X_0(p)^+`$ over the framework primes *is* the supersingular split, as it must be, since Ogg’s theorem makes genus $`0`$ and supersingularity the identical condition on precisely these $`15`$ primes. Consequently the observation that $`53`$ and $`83`$ (an anchor and a cell member) have genus $`1`$ is not an independent distinction but the same fact as their non-supersingularity (Registry <a href="#log:53" data-reference-type="ref" data-reference="log:53">50</a>); there is no hidden genus structure to exploit. In particular Open Problem <a href="#op:71" data-reference-type="ref" data-reference="op:71">110</a> (the $`71`$ ceiling) can draw no additional leverage from genus data, because genus data *is* supersingular data.*

</div>

Also carried without change: the log$`_2 3`$ convergent connection (§<a href="#sec:diophantine" data-reference-type="ref" data-reference="sec:diophantine">3</a>), the $`84`$ double-appearance, genuine triality, and the weak cell-correspondence question. The cell-structure lift is narrowed by Theorem <a href="#thm:closure" data-reference-type="ref" data-reference="thm:closure">32</a> to the diagonal route.

# August 19 audit

Ring: $`\mathbb{Z}`$, except Registry 93 which is a floating-point display of a refuted claim (no promoted content). Independently recomputed August 20, 2026; every arithmetic figure below was reproduced. Nothing in this section is promoted to Theorem. The surviving core of Remark <a href="#rem:core" data-reference-type="ref" data-reference="rem:core">104</a> is unchanged.

## Refuted claims

<div id="ref:epie" class="refuted">

**Refuted Claim 114** (Registry 93). *The claim that $`e^{\pi e}`$ “lands on” the Brocard grid via $`\lfloor e^{\pi e}\rfloor-5041=72`$ is refuted. High-precision evaluation gives $`\displaystyle e^{\pi e}=5113.98499975\ldots,`$ so the integer $`72`$ is an artifact of flooring: rounding yields $`5114`$, hence $`5114-5041=73`$, not $`72`$. The associated log-space mantissa of $`e^{\pi e-5040}`$ was reported as $`7.282\times10^{-2186}`$; the correct value is $`7.321004\ldots\times10^{-2186}`$. No mechanism survives either the rounding-sensitivity or the mantissa-precision check.*

</div>

<div id="ref:routezero" class="refuted">

**Refuted Claim 115** (Registry 94). *The proposed “route to zero” linking $`e^{\pi e-5040}\to0`$ (an underflow of a real exponential) to the unrelated exact identity $`73^2-5040=17^2`$ is refuted. The two are different mathematical objects with no shown bridge.*

</div>

<div id="ref:osc24reaffirm" class="refuted">

**Refuted Claim 116** (Registry 95). *A proposed bridge carrying the $`24`$ of $`5040=210\times24`$ through the Leech vertex-algebra oscillator modes is refuted: it is exactly the bridge Corollary <a href="#cor:24killed" data-reference-type="ref" data-reference="cor:24killed">47</a> already rules out. Reaffirmed, not new content.*

</div>

<div id="ref:g2cell" class="refuted">

**Refuted Claim 117** (Registry 96). *$`G_2`$’s Coxeter number ($`6`$) does not extend the anchor-cell family. Testing $`k=6`$ (anchor $`p=k-1=5`$) against the offset set $`\{0,12,30,42\}`$: $`p+30=35=5\cdot7`$, always composite, since $`30`$ is itself a multiple of $`5`$. This is a forced structural exclusion: any candidate anchor dividing one of $`\{12,30,42\}=\{2^2\cdot3,\,2\cdot3\cdot5,\,2\cdot3\cdot7\}`$ is dead on arrival, which is why only primes coprime to $`210`$ were ever eligible.*

</div>

## Logged observations

<div id="log:73sq" class="logged">

**Logged Observation 118** (Registry 97). *$`73^2-5040=289=17^2`$ (exact). Base-rate check: among $`n=71,\dots,88`$, six integers $`\{71,72,73,81,83,88\}`$ give $`n^2-5040`$ a perfect square — $`6/18`$, not rare. Explained as a generic consequence of sitting adjacent to $`71^2=5041`$ (difference-of-squares factoring), not independent evidence of anything.*

</div>

<div id="log:carmichael" class="logged">

**Logged Observation 119** (Registry 98). *$`5040/9=560`$ and $`560+1=561=3\cdot11\cdot17`$, the smallest Carmichael number. Unique among all $`60`$ divisors of $`5040`$ (only $`d=560`$ gives $`d+1`$ Carmichael). Base rate $`\approx6\%`$ (Poisson, given five Carmichael numbers below $`5041`$ and $`60`$ trials). No mechanism connects Korselt’s criterion to $`5040`$’s structure. Real, moderately rare, unexplained.*

</div>

<div id="log:carm13" class="logged">

**Logged Observation 120** (Registry 99). *Among the $`43`$ Carmichael numbers below $`10^6`$, the prime $`13`$ divides $`22`$ of them ($`51.2\%`$), more than any other prime ($`7`$ is second, at $`17/43=39.5\%`$). Partial mechanism: $`13-1=12`$ is divisor-rich ($`d(12)=6`$) relative to its size, easing Korselt’s $`(p-1)\mid(n-1)`$ — though this alone does not explain the frequency ($`19`$ has $`d(18)=6`$ and appears in only $`10/43`$; $`31`$ has $`d(30)=8`$ and appears in $`7/43`$). No demonstrated link to the framework’s Mersenne/Wagstaff lane work ($`3991=13\cdot307`$) beyond both containing the same common small prime.*

</div>

<div id="log:coxeter" class="logged">

**Logged Observation 121** (Registry 100). *The Euler-corner cell family’s internal gap set $`\{12,18,30,42\}`$ overlaps $`3`$-of-$`4`$ exceptional Weyl Coxeter numbers $`\{6,12,18,30\}`$ ($`G_2=6`$, $`F_4=E_6=12`$, $`E_7=18`$, $`E_8=30`$). Both sets are drawn from the $`7`$ multiples of $`6`$ that are $`\le42`$; a hypergeometric draw of $`4`$ from those $`7`$ gives $`\mathbb{P}(X=3)=\binom{4}{3}\binom{3}{1}/\binom{7}{4}=12/35\approx34\%`$. Not independently significant. The Coxeter framing of the $`17`$-cell (Registry <a href="#res:17cell" data-reference-type="ref" data-reference="res:17cell">123</a>) remains on this shelf.*

</div>

<div id="log:mod9" class="logged">

**Logged Observation 122** (Registry 101). *Three anchor/cell primes $`\{17,53,71\}`$ satisfy $`p\equiv8\pmod9`$, i.e. $`(p+1)\equiv0\pmod9`$. The residue is shared, so $`53`$ is not unique among them. Flagged in case the class $`8\pmod9`$ connects to the mod-$`9`$ CRT factor of Theorem <a href="#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a> under further work; no promoted content.*

</div>

## New computational results

<div id="res:17cell" class="computation">

**Computational Result 123** (Registry 102: the $`17`$-cell). *Using the construction of Theorem <a href="#thm:corner" data-reference-type="ref" data-reference="thm:corner">5</a> — anchor $`p=k-1`$, cell $`=p+\{0,12,30,42\}`$ — the value $`k=18`$ gives $`p=17`$ and the entirely-prime cell $`\{17,29,47,59\}`$. Verified. This is a genuine further instance of the same offset scheme; $`47`$ is a newly surfaced member of the family. The offset $`18`$ is *not* an Euler corner ($`n^2+n=18`$ has non-integer $`n`$), so the construction here is the offset scheme detached from the Euler-polynomial corners.*

*Base-rate caveat, required for honest logging: among the $`42`$ primes coprime to $`210`$ and at most $`200`$, $`13`$ produce a fully-prime cell under this offset scheme ($`31\%`$). The construction is common, not rare, once the coprime-to-$`210`$ filter is cleared. Getting valid cells at all three Coxeter-derived anchors $`\{11,17,29\}`$ has probability $`\binom{39}{10}/\binom{42}{13}\approx2.5\%`$ under that base rate — worth noting, not promoting the Coxeter-number framing, which remains Logged (Registry <a href="#log:coxeter" data-reference-type="ref" data-reference="log:coxeter">121</a>).*

</div>

<div id="res:dual53" class="computation">

**Computational Result 124** (Registry 103: dual membership of $`53`$). *Among all non-anchor members of the three Euler-corner cells, $`53`$ is the unique member with dual membership spanning a primorial-collapsed cell and a surviving one. It belongs to both $`C_{11}=\{11,23,41,53\}`$ (dies at $`13\#`$, since the anchor $`11`$ divides $`13\#=30030`$) and $`C_{41}=\{41,53,71,83\}`$ (survives: $`41`$ is coprime to $`13\#`$), via the pairwise intersection $`\{41,53\}`$ already in Theorem <a href="#thm:corner" data-reference-type="ref" data-reference="thm:corner">5</a>. The other non-anchor members: $`23`$ sits only on $`C_{11}`$; $`59`$ only on $`C_{29}`$; $`83`$ only on $`C_{41}`$; $`71`$ is dual but on two *surviving* cells ($`C_{29}`$ and $`C_{41}`$). Genuinely verified, not previously stated in this combined form.*

</div>

<div id="res:alpha13" class="computation">

**Computational Result 125** (Registry 104: rank of apparition of $`13`$). *The rank-of-apparition rule of Result <a href="#res:wss" data-reference-type="ref" data-reference="res:wss">56</a> extends to $`13`$ (not previously in the tested set): $`\alpha(13)=7`$ (since $`13=F_7`$), $`\bigl(\tfrac{5}{13}\bigr)=-1`$, and the prediction $`\alpha(13)\mid\bigl(13-(-1)\bigr)=14`$ holds. Confirms the existing formula beyond the original anchor set.*

</div>

## Tooling correction

<div id="cor:gridvis" class="correction">

**Correction 126** (Registry 105). *The grid-transpose HTML visualizer’s continuous mode used $`b=r/71`$ (unfloored) instead of $`b=\lfloor r/71\rfloor`$, so at integer $`r`$ it did not reproduce Theorem <a href="#thm:gridT" data-reference-type="ref" data-reference="thm:gridT">91</a>’s actual coordinates — e.g. the true centre $`r=2520=(35,35)`$ displayed as $`(35,\,35.49)`$. This produced a false “$`2520.5`$ seam pivot,” an artifact of the parametrization, not a grid property. Discrete mode must follow Theorem <a href="#thm:gridT" data-reference-type="ref" data-reference="thm:gridT">91</a> exactly: diagonal fixed points at multiples of $`72`$, anti-diagonal at multiples of $`70`$, centre at $`r=2520`$, separated from any continuous exploratory mode.*

</div>

<div class="remark">

**Remark 127** (audit summary). *Nothing in Entries 93–105 is promoted to Theorem. Logged stays Logged until a mechanism is shown; Refuted stays on file, not deleted. The two new Computational Results (the $`17`$-cell; $`53`$’s dual membership) are the only items from this audit ready for full registry inclusion at Computational-Result tier, and they are so included. The surviving core of Remark <a href="#rem:core" data-reference-type="ref" data-reference="rem:core">104</a> is not enlarged by the August 19 audit. September 10 additions that meet the promoted bar are listed in Remark <a href="#rem:core2" data-reference-type="ref" data-reference="rem:core2">181</a>.*

</div>

# September 10 session

Ring: $`\mathbb{Z}`$ and rectangular coverings of $`5040`$ vertices. This section records geometry of the $`+1`$ defect, the sandwich operator, cell incidence, the Heegner split, Wagstaff landings, and the New Mersenne census. Classification is the same as the rest of the document. Session shorthand holds $`/`$ open $`/`$ failed maps onto Computational Result or Theorem $`/`$ Logged Observation $`/`$ Refuted Claim; “coincidence” is not used as a verdict.

## Leading edge (orientation, 11 September)

The arithmetic of $`5040`$ is no longer only a residue ring; it is a constructible surface. Four points of contact, none of them new theorems, all of them already classified below.

**The crystal.** $`\mathrm{GP}(12,6)`$ has $`V=20T=5040`$ vertices (Registry <a href="#res:gp126" data-reference-type="ref" data-reference="res:gp126">128</a>, face-count Correction <a href="#cor:gpfaces" data-reference-type="ref" data-reference="cor:gpfaces">129</a>). The parameter $`12`$ is the same integer as the $`12`$-lock $`w\equiv12\pmod{71}`$ (Registry <a href="#res:w12" data-reference-type="ref" data-reference="res:w12">167</a>). That numerical agreement is logged, not a map from Goldberg parameters to the CRT clocks.

**The defect.** A walk of $`71`$ steps of stride $`71`$ has displacement $`5041`$, so on any $`5040`$-torus it lands at $`(1,0)`$ (Theorem <a href="#thm:walk" data-reference-type="ref" data-reference="thm:walk">130</a>). A perfect $`5040`$-crystal cannot absorb $`5041`$. The $`+1`$ is a physical defect. This is why $`71`$ is the framework anchor: it is the unique Brocard defect of this crystal, not because of moonshine.

**The Brocard–Ogg gap (Open Problem <a href="#op:71" data-reference-type="ref" data-reference="op:71">110</a>).** Brocard proves $`71`$ from $`7!`$. Ogg proves $`71`$ is the largest supersingular prime. There is no mechanism linking Brocard’s problem to the Monster. Logged, not a theorem. Geometry locks the framework side; it does not close the gap.

**The probe $`S(N)`$.** $`S(7!)`$ odd part is $`\{11,13,17,19,29,41,71\}`$ (Registry <a href="#res:SN" data-reference-type="ref" data-reference="res:SN">163</a>). Doubling to $`2\cdot7!`$ catches exactly one new prime, $`31`$ (Registry <a href="#res:thirtyone" data-reference-type="ref" data-reference="res:thirtyone">176</a>), which is a full NMC triple and $`f_{11}(4)`$ on the Euler-$`11`$ spine (Registry <a href="#res:eulerspine" data-reference-type="ref" data-reference="res:eulerspine">177</a>).

## Goldberg geometry and the $`71`$-walk

Ring: the Goldberg polyhedron and the torus $`C_W\times C_H`$ with $`WH=5040`$.

<div id="res:gp126" class="computation">

**Computational Result 128** (Registry 106: Goldberg $`\mathrm{GP}(12,6)`$). *The Goldberg–Coxeter polyhedron $`\mathrm{GP}(m,n)`$ of icosahedral type has triangulation number $`T=m^2+mn+n^2`$ and vertex count $`V=20T`$. For $`(m,n)=(12,6)`$, $`\displaystyle T=144+72+36=252,\qquad V=20\cdot252=5040.`$ Vertices are $`3`$-valent, so $`2E=3V=15120`$, $`E=7560`$, and Euler gives $`F=E-V+2=2522`$: $`12`$ pentagons and $`2510`$ hexagons. The dual geodesic icosahedron has $`V^*=10T+2=2522`$ vertices and $`F^*=20T=5040`$ triangles. This is a constructible spherical packing; it is not an optical illusion. The parameter $`12`$ is the same integer as the $`12`$-lock ($`71\equiv83\equiv11 \pmod{12}`$) and as $`w\equiv12\pmod{71}`$ (Registry <a href="#res:w12" data-reference-type="ref" data-reference="res:w12">167</a>).*

</div>

<div id="cor:gpfaces" class="correction">

**Correction 129** (Registry 129: face count of $`\mathrm{GP}(12,6)`$). *An earlier typesetting of Registry <a href="#res:gp126" data-reference-type="ref" data-reference="res:gp126">128</a> (master-11, 10 September) gave $`F=5042`$ faces of which $`5030`$ hexagons. That is the dual’s triangle count misread as Goldberg faces. The $`3`$-valent count is $`F=2522=12`$ pentagons $`+2510`$ hexagons, matching the lab occupancy table and the mesh certificate. $`V=5040`$ is unchanged. The walk theorem does not depend on $`F`$.*

</div>

<div id="thm:walk" class="theorem">

**Theorem 130** (Registry 107: the walk terminates at $`(1,0)`$). *Let $`W,H`$ be positive integers with $`WH=5040`$. On the torus $`(\mathbb{Z}/W)\times(\mathbb{Z}/H)`$, the walk of $`71`$ steps of stride $`71`$ has displacement $`71^2=5041=5040+1`$, hence ends at $`\displaystyle x=5041\bmod W=1,\qquad y=\bigl\lfloor5041/W\bigr\rfloor\bmod H=H\bmod H=0.`$ The terminus is $`(1,0)`$ on every rectangular covering of $`5040`$ vertices. The loop fails to close by exactly one unit on the $`x`$-axis. This is the geometric form of Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>: a perfect $`5040`$-crystal cannot absorb $`5041`$; the $`+1`$ is the Brocard defect.*

</div>

<div class="proof">

*Proof.* $`71^2=5041`$ by Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>. Then $`5041=WH+1`$, so the displayed remainders are immediate and independent of the aspect ratio $`(W,H)`$. ◻

</div>

<div id="res:coverings" class="computation">

**Computational Result 131** (Registry 108: three coverings). *Three fundamental domains of $`5040`$ used in the session: $`\displaystyle 12\times420,\qquad 144\times35,\qquad 72\times70.`$ On each, Theorem <a href="#thm:walk" data-reference-type="ref" data-reference="thm:walk">130</a> gives terminus $`(1,0)`$. A second walk — the $`x`$-orbit of stride $`71`$ — lands at $`(0,1)`$ on $`72\times70`$ (verified). The $`144\times35`$ covering is the one in which $`t_0=4159`$ sits at $`(127,28)`$: $`4159=28\cdot144+127`$.*

</div>

<div id="res:crtlat" class="computation">

**Computational Result 132** (Registry 131: CRT lift and covering cyclicity). *Write $`5040=16\cdot9\cdot5\cdot7`$. Under $`\mathbb{Z}/5040\cong\mathbb{Z}/16\times\mathbb{Z}/9\times\mathbb{Z}/5\times\mathbb{Z}/7`$ the signatures are $`\displaystyle 127\equiv(15,1,2,1),\qquad 4159\equiv(15,1,4,1).`$ Only the $`5`$-component changes. Equivalently $`4159\equiv127\pmod{1008}`$ with $`1008=\mathrm{lcm}(16,63)=N(16)=5040/5`$, and $`4159=127+N(64)=127+4032`$. Hence on a $`W\times H`$ covering of $`5040`$ points, $`t_0(80)`$ and the freeze share an $`x`$-column if and only if $`W\mid4032`$. Among the session domains: $`144\times35`$ is cyclic ($`\gcd=1`$) and displays the column as the integer $`127`$; $`72\times70`$ locks too but wraps $`127\equiv55\pmod{72}`$; $`12\times420`$ wraps to $`7`$. The coprime covering $`80\times63`$ puts the $`5`$-gear on the width, so the columns split ($`47`$ vs $`79`$). On $`1008\times5`$ the lift is exactly $`(127,0)\mapsto(127,4)`$, the four $`1008`$-steps of the $`5`$-gear hunt. This is ring CRT (Theorem <a href="#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>) plus Smith classification of index-$`5040`$ sublattices of $`\mathbb{Z}^2`$. Kneser gluing of unimodular lattices is a CRT on discriminant groups; no map from these gears to Leech is claimed.*

</div>

<div id="res:niemeier" class="computation">

**Computational Result 133** (Registry 132: Niemeier gluing census). *There are $`24`$ even unimodular lattices in dimension $`24`$ (Niemeier). Twenty-three have roots; all irreducible components share a Coxeter number $`h`$, and Venkov’s formula is $`|\Phi|=24h`$ (cited). Glue is a self-dual code on the discriminant group of the root lattice — Kneser gluing, a CRT, not the ring CRT of Theorem <a href="#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>. The Leech lattice is the unique Niemeier with no roots; Conway–Sloane give $`23`$ “holy” constructions of Leech, one from each rooted Niemeier, matching the $`23`$ orbits of deep holes.*

*The unique lattice with $`h=7`$ is $`A_6^4`$: glue order $`7^2=49`$, $`|\Phi|=168`$, Weyl group of the root system $`(7!)^4`$. Identity, from the classification, not derived from $`\mathbb{Z}/5040`$.*

*Leech kissing number: $`196560=39\cdot7!=3\cdot13\cdot5040`$. Extra prime powers versus $`7!`$ are one $`3`$ and the $`13`$-gear. Identity. Already cited as the $`196560`$ minima of Registry <a href="#res:leechbin" data-reference-type="ref" data-reference="res:leechbin">45</a>; the factor $`39`$ is the $`7!`$ rewrite.*

*$`S(7!)\cap\{\text{Niemeier }h\}=\{2,3,5,7,13\}`$. The odd sandwich primes $`\{11,17,19,29,41,71\}`$ are *not* Coxeter numbers. In particular the cell/Heegner primes $`\{11,17,41,71\}`$ miss the list. $`13`$ is both in $`S(7!)`$ and $`h`$ ($`A_{12}^2`$, glue order $`13`$), and is not a cell vertex. $`D_{24}`$ has $`h=46`$, not the supersingular $`47`$ of the $`17`$-cell (Registry <a href="#res:17cell" data-reference-type="ref" data-reference="res:17cell">123</a>).*

*Covering integers as root counts, two constructions, no map: $`|\Phi|(A_2^{12})=72=|G_\infty|(A_5^4D_4)`$; $`|\Phi|(A_3^8)=96`$ (the cell count) with $`G_2=1344`$ already Registry <a href="#res:transfer" data-reference-type="ref" data-reference="res:transfer">73</a>; $`|\Phi|(h=6)=144`$. Golay glue $`|G_\infty|(A_1^{24})=2^{12}=4096`$ is the same power as the leading term of $`t_0=2^{12}+2^6-1`$. Logged, not a map.*

*No map from $`\langle w,t_0\rangle`$ or the gears $`16,9,5,7`$ to a Niemeier glue code is claimed.*

</div>

<div id="res:bezout" class="computation">

**Computational Result 134** (Registry 133: Bézout of the $`12`$-lock). *$`\displaystyle 6\cdot83-7\cdot71=1.`$ This is Euclidean algorithm on the $`12`$-lock pair $`83=71+12`$: $`\displaystyle 1=6\cdot12-71=8\cdot9-71,`$ i.e. $`72-71=1`$ with the two factorizations $`72=6\cdot12=8\cdot9`$. The $`6`$ is the common order of both $`C_6`$ clocks and $`\varphi(7)`$; the $`12`$ is the lock; $`8=\varphi(16)`$ and $`9`$ is the other clock modulus. Expanding $`12=83-71`$ produces the coefficient $`7=6+1`$, which equals the remaining clock modulus. That matching is the same integer $`7`$, two constructions: Euclidean $`6+1`$, and $`(\mathbb{Z}/7\mathbb{Z})^\times`$.*

*The claim that $`6\cdot83-7\cdot71=1`$ *is* the intersection of the two $`C_6`$ clocks is retracted as a reading of this one form. The $`9`$-clock does not appear as a coefficient there; it appears as $`8\cdot9-71=1`$, a second writing of $`72-71`$. Both writings hold. The hexagon talking through the anchors is $`71+1=72`$ carrying $`6\cdot12`$ and $`8\cdot9`$.*

*Companion Eisenstein norms (not a map): $`\displaystyle 127=6^2+6\cdot7+7^2,\qquad 4159=57^2+57\cdot13+13^2.`$ The freeze is the hex period of the same $`(6,7)`$ pair. $`t_0(80)`$ uses the $`13`$-gear. Anchors $`71,83\equiv2\pmod3`$ are themselves not hex periods (Registry <a href="#res:nohex" data-reference-type="ref" data-reference="res:nohex">83</a>).*

</div>

<div id="res:hex1008" class="computation">

**Computational Result 135** (Registry 134: the $`1008`$ hex torus). *$`1008=5040/5=2^4\cdot3^2\cdot7`$ is an Eisenstein norm: $`\displaystyle T(24,12)=24^2+24\cdot12+12^2=1008=4\cdot T(12,6).`$ The generator $`(24,12)`$ is $`2\cdot(12,6)`$, the Goldberg seed scaled by $`2^2`$. It is also the pair of integers $`24`$ (Hurwitz units / $`24`$-cell) and $`h(F_4)=12`$. Two constructions of the same pair; the scale identity is the one forced by $`T(km,kn)=k^2T(m,n)`$. $`\mathbb{Z}/1008\cong\mathbb{Z}/16\times\mathbb{Z}/63`$ since $`\gcd(16,63)=1`$. The base $`63=N(6,3)`$ is itself a hex period; the fiber $`16=N(4,0)`$ is a hex period as a lattice, while $`(\mathbb{Z}/16)^\times\cong C_2\times C_4`$ has no $`C_6`$. Product, not a nontrivial bundle.*

*The ring operator $`w=1361`$ satisfies $`w\equiv1\pmod{16}`$ (so it is the identity on the $`16`$-fiber), has order $`6`$ modulo $`9`$ and modulo $`7`$, and order $`6`$ on $`\mathbb{Z}/1008`$ where it acts as $`\times353`$. The spatial map $`(a,b)\mapsto(-b,a+b)`$ on $`\mathbb{Z}[\omega]`$ also has order $`6`$ and preserves the $`1008`$-norm (the orbit of $`(24,12)`$). Same order, two arrows. An $`\omega`$-DFT is the spatial kernel, not yet built. Square DFT on Brocard is the $`j=1728`$ radar (Theorem <a href="#thm:gridT" data-reference-type="ref" data-reference="thm:gridT">91</a>); this torus is the $`j=0`$ radar (Registry <a href="#res:omega" data-reference-type="ref" data-reference="res:omega">93</a>).*

</div>

<div id="log:omegaL" class="logged">

**Logged Observation 136** (Registry 135: Chaitin $`\Omega`$ and Liouville $`L`$). *Two reals proposed as macro-structures. Method: same standard as the rest of the document.*

*Chaitin’s $`\Omega`$ (halting probability) is not a unique real: the bit string depends on the universal machine. The first $`N`$ bits decide the halting of programs of length $`<N`$, which is an oracle bound, not a coordinate on $`\mathbb{Z}/5040`$. *Refuted as a geometric map.* Information theory, retained only as a boundary.*

*Liouville’s constant $`L=\sum_{n\ge1}10^{-n!}`$ has digit $`1`$ at positions $`n!`$, hence at $`1,2,6,24,120,720,5040,40320,\ldots`$. That is the definition, in base $`10`$. The integers $`24,720,5040`$ appear because every factorial does, including $`8!=40320`$. Base $`10=2\cdot5`$ is the $`5`$-gear that blocks the hex period of $`5040`$, times a $`2`$; that matching is logged, not a reason to study $`L`$ as a torus. The framework already uses the factorial ladder as moduli. $`L`$ is a decimal display of that ladder, not a second lattice.*

</div>

<div id="res:liouville" class="computation">

**Computational Result 137** (Registry 136: three jobs of $`n!`$; decimal periods of the anchors). *The factorial ladder is used in three inequivalent ways:*

- *size: $`e=\sum 1/n!`$;*

- *position: Liouville $`L=\sum b^{-n!}`$, digit $`1`$ at $`n!`$ by construction;*

- *period: the rings $`\mathbb{Z}/n!\mathbb{Z}`$, here $`\mathbb{Z}/7!`$.*

*No map among the three is claimed. In particular digit $`5041`$ of $`L`$ (any base $`b\ge2`$) is $`0`$: the Brocard point $`7!+1`$ is the first blank after the $`7!`$ one. $`L`$ cannot see $`71^2`$.*

*The base of the usual $`L`$ is $`10=2\cdot5`$. Multiplicative orders: $`\displaystyle \mathrm{ord}_{7}(10)=6,\quad \mathrm{ord}_{41}(10)=5,\quad \mathrm{ord}_{71}(10)=35=\tfrac{71-1}{2},\quad \mathrm{ord}_{83}(10)=41=\tfrac{83-1}{2}.`$ $`35`$ is the height of $`144\times35`$. $`41`$ is the hub, and $`83=2\cdot41+1`$ makes $`\tfrac{83-1}{2}=41`$ tautological once $`10`$ is a quadratic residue generating that subgroup. The same orders hold for bases $`12`$ and $`16`$ at both $`71`$ and $`83`$; base $`2`$ matches at $`71`$ (order $`35`$) but is primitive modulo $`83`$ (order $`82`$). So the periods are the index-$`2`$ subgroups of $`(\mathbb{Z}/71)^\times`$ and $`(\mathbb{Z}/83)^\times`$, not a base-$`10`$ coordinate map, and not a property of the digit string $`L`$.*

</div>

<div id="res:gaps" class="computation">

**Computational Result 138** (Registry 137: Liouville gaps, Euclid–Euler, binary break). *The gaps in $`L`$ (any base) are $`\displaystyle n!-(n-1)!=(n-1)\cdot(n-1)!,`$ zeros between the $`1`$s equal that minus $`1`$. First values: $`1,4,18,96,600,4320,35280`$. The $`1/0`$ place pattern is independent of base: $`L_2`$ and $`L_{10}`$ occupy the same indices.*

*Euclid–Euler: even perfect $`P=2^{p-1}(2^p-1)`$ iff $`2^p-1`$ is Mersenne. Binary form: $`p`$ ones followed by $`p-1`$ zeros (one break). Head: $`6=110`$, $`28=11100`$, $`496=111110000`$, $`8128=1111111000000`$. Identities: $`6=3!=P(2)`$; $`28=4!+2^{3-1}=P(3)`$. Both $`6`$ and $`28`$ divide $`5040`$; $`496`$ does not. $`P(7)=8128=2^6\cdot127`$ uses the $`t_0`$ freeze $`M_7`$ as the ones-block.*

*The binary break of $`t_0(80)=4159`$ is the reverse of Euclid–Euler: $`\displaystyle 4159=2^{12}+2^6-1=\mathtt{1000000111111}=1\,0^6\,1^6`$ (one, then zeros, then ones). $`127=1^7`$ is the ones-block of $`P(7)`$ with no trailing zeros. $`1008=\mathtt{1111110000}`$ is six ones and four zeros, not an even-perfect shape. $`5040=\mathtt{1001110110000}`$ is abundant ($`\sigma(5040)/5040=3.838\ldots`$), not perfect.*

*The gaps are not the perfect numbers. $`P(3)/\mathrm{gap}(2\to3)=28/4=7=M_3`$ holds; $`P(5)/96=31/6`$ and $`P(7)/4320`$ do not continue a law. Logged as two binary languages (perfect: $`1^p0^{p-1}`$; fiber: $`10^61^6`$), not a map from $`L`$ to Euclid–Euler.*

</div>

<div id="res:insert37" class="computation">

**Computational Result 139** (Registry 138: binary insertion $`37\times3=111`$). *Even perfect numbers *are* Mersenne primes written with trailing zeros: $`P=M_p\cdot 2^{p-1}=1^p0^{p-1}`$ in binary. That is Euclid–Euler, already Registry <a href="#res:gaps" data-reference-type="ref" data-reference="res:gaps">138</a>. The $`1`$-string is $`M_p`$; the zeros are the $`2`$-power.*

*The decimal generator $`37\times3=111`$ is the same $`M_7`$ with the $`16`$-gear bit off: $`\displaystyle 111=3\times37=3(6^2+1)=127-16=M_7-2^4,\qquad \mathtt{1101111}=\mathtt{1111111}\text{ with bit $2^4$ cleared}.`$ Insert that bit, recover $`127=1^7`$. Insert six trailing zeros, recover $`P(7)=8128=1^70^6`$. Two insertions, one Mersenne: a $`1`$ at the $`16`$-gear, or zeros for Euclid–Euler.*

*Further identities, not a cell: $`\mathrm{ord}_{37}(10)=3`$ so $`37\mid R_3`$; $`\varphi(37)=36=6^2`$; $`37`$ does not divide $`5040`$ and $`38\nmid5040`$ so $`37\notin S(7!)`$. $`1110=37\times30=1008+6\times17`$ (hex torus plus $`F_2\times C_6`$). The $`1008`$ steps $`+`$<!-- -->12$`\to1020`$ and $`+`$<!-- -->32$`\to1040`$ are independent of this landing.*

</div>

<div id="res:spine37" class="computation">

**Computational Result 140** (Registry 139: the $`37`$ spine is $`\Phi_3`$). *$`37`$ is a framework number as the base-$`10`$ fiber of the period-$`3`$ cyclotomic, not as a second Brocard prime. $`\displaystyle \Phi_3(b)=b^2+b+1=\frac{b^3-1}{b-1}.`$ Head: $`\Phi_3(2)=7=M_3`$, $`\Phi_3(3)=13`$, $`\Phi_3(5)=31=M_5`$, $`\Phi_3(6)=43=W(7)`$, $`\Phi_3(8)=73`$, $`\Phi_3(10)=111=3\times37`$. When $`b\equiv1\pmod3`$, $`3`$ divides $`\Phi_3(b)`$ and the cofactor is the period-$`3`$ prime of that base: $`\Phi_3(10)/3=37`$. The pin $`\displaystyle 3\cdot37+2^4=2^7-1,\qquad (3\cdot37+16)\cdot2^6=8128`$ is Registry <a href="#res:insert37" data-reference-type="ref" data-reference="res:insert37">139</a>. Mirror: $`73=\Phi_3(8)`$, $`73-37=\varphi(37)=36`$, $`37+73=110`$. The $`9k{+}1`$ family contains $`28=P(3)`$, $`37`$, and $`73`$. Digit reversals $`37\leftrightarrow73`$, $`19\leftrightarrow91`$, $`17\leftrightarrow71`$ sum to multiples of $`11`$ by the two-digit law $`10a+b+10b+a=11(a+b)`$; that is a second construction of the pair, not a mechanism.*

*The archive label “$`[51,168,816]`$ $`37`$-divisible” fails: remainders $`14,20,2`$. Digital root $`6`$ holds. $`168=|\Phi|(A_6^4)`$. $`816=16\times51`$. $`1110`$ stays logged, not in this theorem. $`37\nmid5040`$ and $`37\notin S(7!)`$. It works for $`7`$s because $`\Phi_3(2)=7`$ and the pin lands on $`M_7`$.*

</div>

<div id="res:n37" class="computation">

**Computational Result 141** (Registry 140: $`37=N(3,4)`$ is a hex period, not a $`1008`$ operator). *The period-$`3`$ polynomial is the Eisenstein norm on the axis $`a=1`$: $`\displaystyle N(1,b)=1+b+b^2=\Phi_3(b).`$ This identity was already the content of Registry <a href="#res:spine37" data-reference-type="ref" data-reference="res:spine37">140</a>; naming it $`N(1,b)`$ does not refute a “base-$`10`$ artifact” (the polynomial was never classified as one; the cofactor $`\Phi_3(10)/3=37`$ is still the base-$`10`$ fiber). Head: $`N(1,1)=3`$ (ramified), $`N(1,2)=7`$, $`N(1,3)=13`$, $`N(1,5)=31`$, $`N(1,6)=43`$, $`N(1,8)=73`$, $`N(1,10)=111`$.*

*New: $`37`$ itself is a value of the binary form, $`\displaystyle N(3,4)=3^2+3\cdot4+4^2=37.`$ Hence $`37\equiv1\pmod3`$ is split and is a legal hex period, unlike the inert anchors $`\{41,53,71,83\}`$. Unit orbit of $`(3,4)`$: $`(3,4),(-4,7),(-7,3),(-3,-4),(4,-7),(7,-3)`$.*

*Norm is multiplicative. With $`\zeta^2=\zeta-1`$, $`\displaystyle (3,4)\cdot(1,1)=(-1,11),\qquad N(-1,11)=111=3\cdot37.`$ $`N(1,10)=111`$ as well, but $`(1,10)`$ and $`(-1,11)`$ lie on *distinct* unit orbits. The integer $`3\cdot37=111`$ is forced; the identification of that product with the base-$`10`$ vector $`(1,10)`$ is not. $`\gcd(37,5040)=1=\gcd(37,1008)`$. $`37`$ does not act on the $`1008`$ torus. The pin $`111=127-16`$ remains an integer identity (Registry <a href="#res:insert37" data-reference-type="ref" data-reference="res:insert37">139</a>), not a proof that $`37`$ rotates $`j=0`$ in place of $`w`$.*

</div>

<div id="res:eisen" class="computation">

**Computational Result 142** (Registry 141: Eisenstein census). *The ring is $`\mathbb{Z}[\zeta]`$, $`\zeta=e^{\pi i/3}`$, $`N(a,b)=a^2+ab+b^2`$. Units $`C_6`$. $`3`$ ramifies ($`N(1,1)=3`$). $`p\equiv1\pmod3`$ splits; $`p\equiv2\pmod3`$ is inert and is a norm iff its exponent is even. This is the Heegner field $`d=-3`$, $`j=0`$ (Registry <a href="#res:omega" data-reference-type="ref" data-reference="res:omega">93</a>).*

*Split among the spine: $`7,13,19,31,37,43,73,127`$. Inert anchors: $`41,53,71,83`$. Sandwich $`S(7!)`$ odds split only $`13,19`$; the rest ($`11,17,29,41,71`$) are inert. $`w=1361\equiv2\pmod3`$ is inert and is *not* a hex period, while it has order $`6`$ as a unit of $`\mathbb{Z}/5040`$. Two $`C_6`$s.*

*Hex periods: $`\displaystyle \begin{align*} 5040 &\text{ is not a norm (the $5^1$ block)},\\ 5041=N(71,0) &\text{ is: Brocard is the inert prime on the axis},\\ 1008=N(24,12),\quad 127=N(6,7),\quad 4159=N(57,13),\quad 37=N(3,4). \end{align*}`$ The $`\omega`$-orbit of $`(71,0)`$ is the six axis vectors. $`7!+1`$ is a degenerate hex period (square axis of the $`60^\circ`$ form). $`7!`$ is not.*

*Even perfects: $`P(2)=6`$ is not a norm ($`2^1`$). From $`p=3`$ on, $`P=2^{p-1}M_p`$ has even power of $`2`$ and $`M_p\equiv1\pmod3`$, hence is a norm. $`28=N(4,2)`$, $`8128=N(8,0)N(6,7)`$. Euclid–Euler in this ring, not $`5040`$-specific. $`72`$ and $`96`$ are not norms; $`144=N(12,0)`$ is.*

*$`7!\times5=25200=N(5,0)N(24,12)`$ is a norm (the pentagon squared times the hex torus). Logged, not a $`5040`$ operator.*

</div>

<div id="res:816" class="computation">

**Computational Result 143** (Registry 142: circulation, $`168`$, and the $`816`$ tail). *Digital root is $`n\bmod9`$. A prime $`p>3`$ is coprime to $`9`$, hence a unit: its DR lies in $`(\mathbb{Z}/9\mathbb{Z})^\times=\{1,2,4,5,7,8\}`$, which is the $`C_6`$ $`9`$-clock already in Theorem <a href="#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>. DR $`3,6,9`$ means $`3\mid n`$. The “vortex extinction” in the binary-insertion run is this filter, not an experimental discovery. Count $`140{,}598`$ unverified, logged.*

*$`6\times28=168=24\times7=|\Phi|(A_6^4)`$. Product of the first two even perfects; also the Niemeier $`h=7`$ root count. Two constructions, no map. $`168`$ is not a $`\mathrm{mod}\,1000`$ tail of $`2^{p-1}(2^p-1)`$ for $`p<120`$.*

*Euclid–Euler form (Mersenne or not) $`\displaystyle N(p)=2^{p-1}(2^p-1)\equiv816\pmod{1000} \quad\text{iff}\quad p\equiv9\text{ or }26\pmod{100}`$ ($`p\ge9`$). CRT: $`N\equiv0\pmod8`$ and $`N\equiv66\pmod{125}`$. Verified at $`p=9,26,109,126,209,226`$. $`N(9)=130816`$ and $`2^9-1=511=7\times73`$ is composite, so $`N(9)`$ is *not* a perfect number. $`816=16\times3\times17`$. $`\bmod8`$ vs $`\bmod125=5^3`$ splits a $`2`$-power from a $`5`$-power, analogous to the $`5`$ that blocks $`5040`$ from being a hex period, not identical to gears $`16,9,5,7`$.*

</div>

<div id="cor:n9" class="correction">

**Correction 144** (Registry 143: $`N(9)`$ is not perfect). *Write $`N(p)=2^{p-1}(2^p-1)`$ for the Euclid–Euler *form*, for any odd $`p`$. The Euclid–Euler *theorem* says this is even perfect if and only if $`2^p-1`$ is Mersenne prime. At $`p=9`$, $`\displaystyle 2^9-1=511=7\times73,\qquad N(9)=256\times511=130816.`$ $`130816`$ is not perfect ($`\sigma(130816)\ne 2\cdot130816`$). The $`816`$ tail and the class $`p\equiv9,26\pmod{100}`$ are properties of the form, including composites. Same hygiene as Correction <a href="#cor:t0notM" data-reference-type="ref" data-reference="cor:t0notM">99</a>: do not call a formula output by the name of the theorem’s conclusion. Even perfects in this range remain $`6,28,496,8128`$ ($`p=2,3,5,7`$).*

</div>

<div id="res:wagplus" class="computation">

**Computational Result 145** (Registry 144: Wagstaff $`+1`$ is not Fermat $`+1`$). *For odd $`p`$, $`2\equiv-1\pmod3`$ so $`2^p+1\equiv0\pmod3`$. Wagstaff is that cofactor: $`\displaystyle W_p=\frac{2^p+1}{3}.`$ This is the same *reason* one divides by $`3`$ as in $`111/3=37`$, not the same integer: $`2^7+1=129=3\times43`$ and $`111=127-16`$. $`129-111=18`$.*

*NMC triples already in the census: $`p=5`$ gives $`M_5=31`$, $`W_5=11`$; $`p=7`$ gives $`M_7=127`$, $`W_7=43=N(1,6)`$. Also $`t_0(80)\equiv127\pmod{144}`$ and $`\pmod{1008}`$. $`41`$ and $`43`$ are twins, inert and split. $`11^2=5!+1`$ is a second construction of $`11`$, not a birth from $`W_5`$.*

*Fermat $`F_n=2^{2^n}+1`$ satisfies $`F_n\equiv2\pmod3`$ for $`n\ge1`$ (even exponent). It is not the Wagstaff $`+1`$ track. Do not merge them.*

*NMC at $`p=5,7`$ *selects* numbers already on the ring. It is not a factory that constructs $`5040`$. If-two-then-three remains cited, not a $`7!`$ theorem.*

</div>

<div id="res:litMW" class="computation">

**Computational Result 146** (Registry 145: literature lock — centered $`9`$-gon, Jacobsthal, NMC status). *What the record already knew, now absorbed.*

***Identity.** For odd $`p`$, $`\displaystyle 3W_p-2=M_p,\qquad 3W_p-1=2^p,\qquad \frac{(3W_p-1)(3W_p-2)}{2}=2^{p-1}(2^p-1).`$ The right-hand side is the Euclid–Euler form. It is even perfect iff $`M_p`$ is prime. The left-hand side is the $`W_p`$-th centered $`9`$-gonal number (Wikipedia: those include every even perfect except $`6`$; OEIS A060544, A302333). Checks: $`W_3\mapsto28`$, $`W_5\mapsto496`$, $`W_7\mapsto8128`$, $`W_{13}\mapsto33550336`$. The missing $`6=P(2)`$ is again the $`2^1`$ hex-period failure. The $`9`$-clock is the figurate side of the same $`3`$-extraction.*

***Jacobsthal.** $`J_n=(2^n-(-1)^n)/3`$. For odd $`n`$, $`J_n=W_n`$ as a number (prime iff that $`n`$ is a Wagstaff exponent). Wagstaff primes are prime Jacobsthal numbers of prime index (OEIS A000979).*

***Disjoint factors.** Factors of $`M_p`$ and $`W_p`$ (prime $`p`$) are disjoint except the improper $`3=M_2=W_3`$. $`\gcd(31,11)=\gcd(127,43)=1`$.*

***NMC status (cited).** If-two-then-three. Known triples: $`3,5,7,13,17,19,31,61,127`$ (A107360). No further triple among known Mersenne exponents through $`M_{57885161}`$ (and later GIMPS checks). Selfridge: “obviously true,” a curious observation fit to the data; heuristics say two exponential sequences have finite intersection. Original Mersenne failures $`67,257`$ satisfy form (a) only. $`89`$ is $`M`$-only on our ring. Not a $`7!`$ theorem.*

***Not absorbed as operators.** Generalized $`Q(b,n)=(b^n+1)/(b+1)`$; no Lucas–Lehmer for Wagstaff (ECPP / BLS $`N{-}1`$ / Chua $`\mathbb{Z}[\sqrt{2}]`$); exponent bias $`M`$ prefers $`1\bmod 8`$, $`W`$ prefers $`7\bmod 8`$ (logged, not a gear). Fermat remains the even-exponent $`+1`$ family, disjoint from Wagstaff.*

</div>

<div id="res:jacobsthal" class="computation">

**Computational Result 147** (Registry 146: Jacobsthal pair). *Lucas sequence $`U_n(1,-2)`$. Closed form $`J_n=(2^n-(-1)^n)/3`$, recurrence $`J_n=J_{n-1}+2J_{n-2}`$, $`J_0=0`$, $`J_1=1`$. Companion (Jacobsthal–Lucas) $`j_n=2^n+(-1)^n`$. Identities, all checked: $`\displaystyle J_n+J_{n+1}=2^n,\qquad J_{2n}=J_n\,j_n,\qquad \gcd(J_a,J_b)=J_{\gcd(a,b)}.`$ At odd index the pair *is* Wagstaff/Mersenne: $`\displaystyle J_5=11=W_5,\ j_5=31=M_5;\qquad J_7=43=W_7,\ j_7=127=M_7.`$ At even index $`j_{2^k}=2^{2^k}+1=F_k`$ when the index is a power of two: $`j_4=17=F_2`$, $`j_8=257=F_3`$. $`j_9=511=7\times73`$ is the composite in $`N(9)`$. Binary of $`J_n`$ is the alternating $`10`$ string (Rule 28 CA). Entry point of prime $`q`$ in $`(J_n)`$ is the order of $`-2`$ modulo $`q`$ (OEIS A337878).*

*$`J_{12}=1365=3\cdot5\cdot7\cdot13`$ and $`w=1361`$ differ by $`4`$. Logged, not an operator. $`J_6=21=3\cdot7`$, $`J_8=85=5\cdot17`$, $`J_{10}=341=11\cdot31=W_5M_5`$. The sequence is the single recurrence that emits the $`+1`$ and $`-1`$ tracks at the same $`n`$.*

</div>

<div id="res:mersenne" class="computation">

**Computational Result 148** (Registry 147: Mersenne primes on this ring). *Necessary: $`p`$ prime. Sufficient: Lucas–Lehmer, $`s_0=4`$, $`s\mapsto s^2-2`$, $`M_p`$ prime iff $`s_{p-2}\equiv0\pmod{M_p}`$. Checked $`s_{5}=0`$, $`s_{7}=0`$, $`s_{11}\ne0`$. GIMPS: $`52`$ known; $`51`$st $`M(82589933)`$ verified 4 Sep 2026; $`52`$nd $`M(136279841)`$ provisional (gap not closed).*

*Residues, odd $`p`$: $`M_p\equiv7\pmod8`$ and $`M_p\equiv7\pmod{12}`$. The $`12`$-lock sees every odd Mersenne as remainder $`7`$. Factors: $`q\mid M_p`$ implies $`q=2kp+1`$ and $`q\equiv\pm1\pmod8`$. If $`2p+1`$ is prime and $`\equiv7\pmod8`$ (Sophie Germain), then $`2p+1\mid M_p`$ so $`M_p`$ is composite ($`23\mid M_{11}`$, $`167\mid M_{83}`$).*

*Nesting: $`MM_p=2^{M_p}-1`$. $`MM_2=M_3=7`$, $`MM_3=M_7=127`$, $`MM_5=M_{31}`$, $`MM_7=M_{127}`$. The freeze $`127`$ is both $`M_7`$ and the double Mersenne at $`3`$. Odd $`M_p\equiv1\pmod3`$, hence a hex period ($`127=N(6,7)`$).*

*On the ring as exponents: $`2,3,5,7,13,17,19,31,61,89,127`$. As values dividing $`5040`$ or $`1008`$: only $`M_2=3`$ and $`M_3=7`$. $`M_5=31`$ does not. $`89`$ is $`M`$-only on NMC. Original Mersenne list fails at $`67,257`$ (form (a) only). Not a factory for $`5040`$.*

</div>

<div id="res:mshort" class="computation">

**Computational Result 149** (Registry 148: side quest — no Mersenne shortcut from the gears). *Question: can $`5040`$ CRT, the $`12`$-lock, NMC form, or Jacobsthal replace Lucas–Lehmer?*

*For odd $`p`$, $`2^p\bmod5040`$ depends only on $`p\bmod12\in\{1,5,7,11\}`$: $`\displaystyle M_p\equiv \begin{cases} 3151\pmod{5040} & p\equiv1\pmod{12},\\ 31\pmod{5040} & p\equiv5\pmod{12},\\ 127\pmod{5040} & p\equiv7\pmod{12},\\ 2047\pmod{5040} & p\equiv11\pmod{12}. \end{cases}`$ These are $`M_{13},M_5,M_7,M_{11}`$ as residues. They hold for *every* odd Mersenne number, prime or composite. Four bodies, not a primality test. All four classes contain Mersenne primes ($`13,5,7,107`$).*

*Cheap kills that already exist: $`p`$ prime; trial factors $`q=2kp+1`$; Sophie Germain $`2p+1`$ prime and $`\equiv7\pmod8`$ (kills $`11,23,83,\ldots`$; exception $`p=3`$ where $`2p+1=M_p`$). NMC form $`2^k\pm1`$ or $`4^k\pm3`$ *misses* $`89,107,521`$. Jacobsthal $`j_p=M_p`$ is the same integer.*

*The test remains Lucas–Lehmer (or PRP then LL). GIMPS’s trial-factor stage is the shortcut. The gears read $`M_p`$; they do not find it.*

</div>

<div id="res:mnear" class="computation">

**Computational Result 150** (Registry 149: geometric neighborhood of Mersenne). *Exponents hug $`2^k`$: $`\Delta=\pm1`$ at $`3,5,7,17,31,127`$. Twin pairs $`(3,5)`$, $`(5,7)`$, $`(17,19)`$. That is the NMC $`2^k\pm1`$ list, plus the $`4^k\pm3`$ cluster $`13,19,61`$. Not a predictor: $`89,107`$ sit $`25`$ and $`21`$ off a power of two.*

*Values: every odd $`M_p`$ is a hex period. Always one below a power of two.*

*Placement identity, any $`q\ge2`$: $`\displaystyle M_{2q-1}-N(q)=M_{q-1}, \qquad N(q)=2^{q-1}(2^q-1).`$ $`M_p`$ with $`p=2q-1`$ sits exactly $`M_{q-1}`$ above the Euclid–Euler form at $`q`$. If $`N(q)`$ is even perfect, that is a perfect number. Double landings (both $`q`$ and $`2q-1`$ Mersenne exponents): $`(2,3)`$, $`(3,5)`$, $`(7,13)`$, $`(31,61)`$. Also $`M_{17}-N(9)=255=M_8`$ (the $`130816`$ tail, $`q=9`$ not Mersenne). Does not generate new exponents: $`2\cdot13-1=25`$ composite, $`2\cdot61-1=121=11^2`$.*

*Extra at $`7`$: $`M_7-11^2=6=3!`$, and $`11^2=5!+1`$. Brocard sitting $`3!`$ below the freeze. Logged with the identity, not merged.*

</div>

<div id="res:mfig" class="computation">

**Computational Result 151** (Registry 150: squares, triangles, $`9`$-gons, factorial, primorial). *Exponents $`p`$ versus $`n!`$ and primorials: $`3,5,7`$ have $`\Delta=\pm1`$ from $`2!`$ or $`3!`$; $`13`$ is $`+7`$ from $`3!`$; $`17,19`$ are $`-7,-5`$ from $`4!`$; $`31`$ is $`+7`$ from $`4!`$ and $`+1`$ from $`30=5\#`$; $`61`$ has drifted ($`+37`$ from $`4!`$, $`+31`$ from $`30`$); $`89,107,127`$ nearest $`5!=120`$ with $`\Delta=-31,-13,+7`$. The factorial hug dies after $`7`$; primorial still $`\Delta=+1`$ at $`31`$. $`p-1\in\{2,4,6,12,16,18,30,60,88,106,126\}`$, smooth, not a test.*

*Values $`M_p`$. Closest object is always $`2^p`$ ($`\Delta=+1`$), except two exact centered-hex hits: $`\displaystyle M_3=7=3\cdot2\cdot1+1,\qquad M_7=127=3\cdot7\cdot6+1.`$ Disc $`(2^{p+2}-5)/3`$ is square at $`p=3,7`$ only in range (not $`5,13`$).*

*Triangle, hexagon, and centered $`9`$-gon are the same neighbor when $`p=2q-1`$: that neighbor is $`N(q)`$, $`\displaystyle T_{M_q}=H_{2^{q-1}}=\mathrm{c9}(W_q\text{ as a number})=N(q).`$ $`M_5`$: $`T_7=H_4=\mathrm{c9}(3)=28`$, gap $`3`$. $`M_7`$: $`T_{15}=H_8=120=5!`$, gap $`7`$; c9 misses at $`136`$ ($`\Delta=-9`$). $`M_{13}`$: $`T_{127}=H_{64}=\mathrm{c9}(43)=8128=P(7)`$, gap $`63`$. $`M_{17}`$: $`T_{511}=H_{256}=\mathrm{c9}(171)=130816=N(9)`$, gap $`255`$.*

*Squares, separate: $`M_5`$ is $`5`$ below $`6^2`$ and $`6`$ above $`5^2`$; $`M_7-11^2=6=3!`$; $`M_{17}-362^2=27=3^3`$; $`M_{13}`$ is $`90`$ below $`91^2`$ ($`91=7\cdot13`$). No square identity. Relative $`|\Delta|/M`$: $`2^p`$ first, then square, then the $`N(q)`$ cluster. Factorial of the value is far once $`p\ge13`$ ($`M_{13}-7!=3151`$).*

</div>

<div id="res:mwall" class="computation">

**Computational Result 152** (Registry 151: the wall, and the steps that died). *What the neighborhood *requires* of a future exponent: $`p`$ prime, $`p>2`$ odd, and not Sophie Germain killed ($`2p+1`$ prime and $`\equiv7\pmod8`$, exception $`p=3`$). $`M_p\equiv7\pmod{12}`$ is automatic. All four classes $`p\bmod12\in\{1,5,7,11\}`$ already contain Mersenne primes.*

*What the neighborhood *no longer does* after $`127`$:*

- *NMC form $`2^k\pm1`$ or $`4^k\pm3`$: nine hits, last $`127`$. Zero of the remaining $`43`$ known exponents. Future $`p`$ should be $`M`$-only.*

- *$`2q-1`$ double landing: only $`(2,3),(3,5),(7,13),(31,61)`$. $`2\cdot61-1=121=11^2`$. The chain is dead as a generator.*

- *Factorial $`\Delta=\pm1`$: dead after $`7`$. Primorial $`\Delta=+1`$: dead after $`31`$. Hugging $`2^k`$ with $`|\Delta|\le3`$: dead after $`127`$ as a rule ($`521`$ is $`+9`$ from $`512`$; later relative $`\Delta`$ is $`O(1)`$ random in $`[0,1/2]`$).*

*Empirical bias on $`52`$ exponents, *not a wall*: $`p\equiv1\pmod8`$ most ($`20`$); $`p\equiv5\pmod{12}`$ most ($`21`$); last digit $`1`$ or $`7`$ ($`29/49`$); $`p\equiv1\pmod4`$ ($`32/51`$). Class $`11\bmod12`$ is rare ($`5`$), not empty — killing it would have killed $`107`$. Consecutive ratio $`p_{n+1}/p_n`$ median $`\approx1.31`$ (Lenstra–Pomerance–Wagstaff scale). The $`127\to521`$ jump is the outlier (ratio $`4.10`$).*

*The wall tells us what future Mersennes are *not*: not NMC triples, not the next $`2q-1`$, not a factorial neighbor. It does not name the next $`p`$. Lucas–Lehmer remains the step.*

</div>

<div id="res:mwheel" class="computation">

**Computational Result 153** (Registry 152: rotate the $`127`$-wheel?). *Hypothesis: after the freeze $`p=127`$, the exponent wheel resets to $`1`$.*

*On the freeze itself: $`40`$ later exponents, $`0`$ satisfy $`p\equiv1\pmod{127}`$, $`0`$ satisfy $`p\equiv0`$. Two land on the small list, both at $`13`$: $`521\equiv13`$ and $`110503\equiv13\pmod{127}`$. The first step after $`127`$ is a return to $`13`$, not to $`1`$, and the sequence does not retrace $`2,3,5,7,\ldots`$.*

*On $`126=127-1=5!+6`$: $`521\equiv17`$, then $`1279\equiv19`$ (the twin). Four later exponents are $`\equiv1\pmod{126}`$. Expected $`\approx0.3`$ if uniform. Logged, not a law.*

*On the $`8`$-clock the reset is the one that holds as bias: $`127\equiv7\pmod8`$ (all ones). Of $`40`$ later, $`18`$ are $`\equiv1\pmod8`$ (expected $`\sim10`$). First of them is $`521\equiv1\pmod8`$. This is the known Mersenne-exponent preference for $`1\bmod8`$, read as $`7\to1`$ after the freeze. Not a predictor of the next $`p`$.*

*First-after each $`2^k-1`$ Mersenne exponent: $`5\equiv-1\pmod3`$, $`13\equiv-1\pmod7`$, $`61\equiv-1\pmod{31}`$, but $`521\equiv13\not\equiv-1 \pmod{127}`$. The $`-1`$ reset dies at the same wall.*

</div>

<div id="res:leave" class="computation">

**Computational Result 154** (Registry 153: the path after leaving $`5040`$). *The break at $`127`$ is the last furniture on the torus. The next geometry is $`\mathrm{AG}(2,71)`$, order $`5041`$. Exponents after $`127`$ written $`p=a\cdot71+r`$:*

*$`\displaystyle 521=7\cdot71+24,\qquad 1279=18\cdot71+1,\qquad 2203=31\cdot71+2,\qquad 9941=140\cdot71+1.`$*

*$`521`$ is row $`7`$ (the freeze index) with remainder $`24=4!`$. Then the first $`71`$-unit: $`\displaystyle 127+\varphi(5040)=127+1152=1279\equiv1\pmod{71}.`$ That is freeze plus the unit group of the torus, landing on residue $`1`$ of the affine plane. The second $`71`$-unit is $`9941`$, gap $`8662\ne1152`$, so this is not an arithmetic progression of $`1152`$. No later exponent is $`0\bmod71`$ ($`71`$ itself is not a Mersenne exponent). None of the later $`p`$ reduce into the small list modulo $`5041`$.*

*$`5041`$ is the plane, not a next exponent. The path is affine coordinates on that plane; the first two landmarks are $`(a,r)=(7,24)`$ and $`(18,1)`$. It does not yet give a recurrence for the next $`p`$. Open: a step on $`\mathrm{AG}(2,71)`$ that emits $`a`$.*

</div>

<div id="res:walls" class="computation">

**Computational Result 155** (Registry 154: the bend at $`720720`$ and $`19\#`$). *$`720720=5040\times11\times13=5040\times143`$. Because $`143=2\cdot71+1\equiv1 \pmod{71}`$, $`\displaystyle 720720\equiv5040\equiv-1\pmod{71}.`$ The $`11\times13`$ scale is a $`71`$-unit, so $`720720`$ is a larger copy of the $`5040`$ wall on the same $`71`$-rail. Totient growth: $`\displaystyle \varphi(720720)=138240=1152\times5!,\qquad \varphi(510510)=92160=1152\times80.`$ $`19\#=510510\equiv20\pmod{71}`$: a different rail (primorial, not $`5040`$-parallel).*

*Both walls sit in the same Mersenne gap $`\displaystyle 216091=(3043,38)_{71}\ \longrightarrow\ 756839=(10659,50)_{71},`$ ratio $`3.502`$ (second only to $`127\to521`$). Remainder moves $`\Delta r=+12`$. The same $`\pm12`$ remainder step at the other $`5040`$-family crossings: $`4423\to9689`$ (across $`5040/5041`$), $`23209\to44497`$ (across $`13\#`$). The $`23\#`$ gap is $`\Delta r=+25`$, not that rail.*

*$`127+\varphi`$ at these larger totients is not a Mersenne exponent. The $`1152`$ step does not scale. The bend is: jump the pair of walls in one gap, shift $`r`$ by a $`12`$-lock, stay off residue $`0\bmod71`$.*

</div>

<div id="res:9017" class="computation">

**Computational Result 156** (Registry 155: $`71\times127=9017`$). *$`640207=71^2\times127=5041\times M_7`$. Complete divisor list: $`\displaystyle \{1,\ 71,\ 127,\ 5041,\ 9017,\ 640207\}.`$ The only mixed divisor is $`9017=71\times127`$ (Brocard prime times freeze). Exact: $`\displaystyle \frac{9017}{127/71}=71^2=5041.`$ The calculator line $`9017\div1.789\approx5040.245`$ is $`9017/5040`$ rounded to three decimals, which returns a neighborhood of the torus instead of the plane. $`127/71=1.788732\ldots`$ recovers $`5041`$ exactly. $`1.789`$ is not a new constant.*

*$`9017\equiv89\pmod{144}`$, the same $`144`$-residue as the first post-freeze Mersenne exponent $`521`$. $`9017\equiv1\pmod7`$ and $`\equiv1\pmod8`$. Not a hex period ($`71\equiv2\pmod3`$ is inert).*

</div>

<div id="res:mod" class="computation">

**Computational Result 157** (Registry 156: modular arithmetic on this ring). *Brocard as a unit: $`71^2=5041\equiv1\pmod{5040}`$, so $`71`$ is its own inverse in $`(\mathbb{Z}/5040)^\times`$ (order $`2`$). Wilson as the same congruence: $`(71-1)!\equiv-1\pmod{71}`$ and $`7!\equiv-1\pmod{71}`$, hence $`7!\equiv70!\pmod{71}`$. Brocard $`7!+1=71^2`$ is Wilson at $`n=7`$.*

*CRT of the plane: $`5041\equiv1`$ on every gear $`(16,9,5,7)`$. The $`+1`$ of the torus is the identity in $`\mathbb{Z}/16\times\mathbb{Z}/9\times\mathbb{Z}/5\times\mathbb{Z}/7`$.*

*Pairing inverses: $`71^{-1}\equiv34\pmod{127}`$, $`127\equiv56\pmod{71}`$ with $`56^{-1}\equiv52`$. $`127^{-1}\equiv2143\pmod{5040}`$. $`\varphi`$-orders: $`\mathrm{ord}_{71}(2)=\mathrm{ord}_{71}(10)=\mathrm{ord}_{71}(3)=35=\varphi(71)/2`$; $`\mathrm{ord}_{127}(2)=7`$ (Mersenne), $`\mathrm{ord}_{127}(10)=42`$, $`\mathrm{ord}_{127}(3)=126`$. Units $`11,71,127`$ satisfy Euler $`a^{1152}\equiv1\pmod{5040}`$. $`-1`$ is a quadratic nonresidue modulo both $`71`$ and $`127`$ (both $`\equiv3\pmod4`$). $`7`$ is a nonresidue modulo both. $`1152\equiv16=2^4\pmod{71}`$.*

</div>

<div id="res:lambda" class="computation">

**Computational Result 158** (Registry 157: Carmichael applications). *Euler counts the units; Carmichael is the exponent. $`\lambda(5040)=\mathrm{lcm}(\lambda(16),\lambda(9),\lambda(5),\lambda(7))=\mathrm{lcm}(4,6,4,6)=12`$. Every $`a`$ coprime to $`5040`$ satisfies $`a^{12}\equiv1\pmod{5040}`$. The torsion of $`(\mathbb{Z}/5040)^\times`$ is exactly the divisors of $`12`$. $`768`$ units have order $`12`$, including $`11,13,17,19,23,29,37,43`$. Same exponent on the $`144`$-width and the hex torus: $`\lambda(144)=\lambda(1008)=12`$.*

*Brocard as a range of involution: $`71^2-1=5040`$ exactly, so $`\displaystyle 71^2\equiv1\pmod{M}\iff M\mid7!.`$ The involution holds on every covering of the torus and dies at $`55440`$ and $`720720`$ ($`71^2\equiv5041`$). That is the modular reason the step function does not climb. Past $`7!`$, $`\lambda(55440)=\lambda(720720)=60=5!`$. Pairing: $`\lambda(9017)=\mathrm{lcm}(70,126)=630=7!/8`$.*

*Quadratic reciprocity on the pairing: $`\bigl(\tfrac{71}{127}\bigr)=+1`$, $`\bigl(\tfrac{127}{71}\bigr)=-1`$ (both primes $`\equiv3\pmod4`$). $`12`$-lock residue of $`71,83`$ and $`\lambda=12`$ are the same integer from two jobs. No map yet.*

</div>

<div id="res:phi-f4" class="computation">

**Computational Result 159** (Registry 158: split Euler from $`F_4`$). *$`\varphi(5040)=1152`$ is Euler’s product on $`2^4\cdot3^2\cdot5\cdot7`$. $`|W(F_4)|=1152`$ is the product of the degrees $`2,6,8,12`$. Both equal $`2^7\cdot3^2`$. That is two constructions. There is no functor from the unit group of $`7!`$ to the Weyl group of $`F_4`$.*

*The leave-$`5040`$ identity $`127+1152=1279`$ uses the totient, not $`F_4`$. Carmichael $`\lambda(5040)=12`$ is $`\mathrm{lcm}(4,6,4,6)`$. The Coxeter number $`h(F_4)=12`$ is independent. Occupancy $`24\times48`$ is $`\varphi(72)\times48`$. $`|\Phi(F_4)|=48`$ is $`nh`$ at rank $`4`$. Those $`12`$s and $`48`$s stay unmapped.*

*Theorem <a href="#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a> is therefore two identities and an open equality. The $`24`$-cell totient tower (Registry 72) is a census of further matches ($`\varphi(1680)=|W(B_4)|`$, etc.). It does not supply the map. Pull Euler when the ring needs units. Park $`F_4`$ until a map exists.*

</div>

<div id="res:coxeter" class="computation">

**Computational Result 160** (Registry 159: Coxeter degrees). *Degrees $`d_i`$ of a finite Coxeter group are the degrees of a homogeneous invariant basis. $`|W|=\prod d_i`$. Exponents $`e_i=d_i-1`$. Coxeter number $`h=\max d_i`$.*

*$`F_4`$: $`2,6,8,12`$. Product $`1152`$. Exponents $`1,5,7,11`$. $`h=12`$. Euler gears of $`\mathbb{Z}/5040`$: $`\varphi(16),\varphi(9),\varphi(5),\varphi(7)=8,6,4,6`$. Same product, different parts. That is the test that there is no map.*

*$`A_6`$: $`2,3,4,5,6,7`$. Product $`7!`$. Tautology $`|W(A_n)|=(n+1)!`$. Not a discovery. “Every degree divides $`5040`$” holds for $`E_8`$ and $`H_4`$ too — highly composite, not Coxeter.*

*Exponents of $`F_4`$ equal $`(\mathbb{Z}/12\mathbb{Z})^\times`$. That set is also the residue classes of primes $`>3`$, hence of Mersenne exponents after $`3`$. Three constructions of $`\{1,5,7,11\}`$. $`F_4`$ is not required for the prime classes. $`B_4`$ exponents $`\{1,3,5,7\}=(\mathbb{Z}/8)^\times`$; $`E_8`$ exponents $`=(\mathbb{Z}/30)^\times`$. The pattern “exponents $`=(\mathbb{Z}/h)^\times`$” is not universal ($`D_4,H_3,E_6`$ fail).*

*Third $`1152`$: $`|W(A_3)\times W(B_3)|=24\times48`$, the occupancy shape on $`72\times70`$. Another construction, no map.*

</div>

<div id="res:occupancy" class="computation">

**Computational Result 161** (Registry 109: occupancy; tiling claims fail). *The unit group $`(\mathbb{Z}/5040)^\times`$ has order $`\varphi(5040)=1152`$ (Theorem <a href="#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a>). On the $`72\times70`$ torus the $`1152`$ units occupy a $`24\times48`$ mosaic, not a $`16\times72`$ tiling: $`16\times72=1152`$ is a factorization of $`\varphi`$, not a covering of $`5040`$ ($`16\nmid5040`$). After the $`11`$-gear, $`11520=\varphi(55440)`$ does not tile as $`160\times72`$ either ($`160\nmid55440`$); occupancy on width $`72`$ is $`24\times480`$. Both tiling claims are refuted by occupancy. The $`24`$ is $`4!`$, the rotation-side stabilizer already in the $`F_4`$ tower.*

</div>

## Cell incidence

Ring: $`\mathbb{Z}`$. Completes the picture of Theorem <a href="#thm:corner" data-reference-type="ref" data-reference="thm:corner">5</a> and Registry <a href="#res:17cell" data-reference-type="ref" data-reference="res:17cell">123</a>: which corners share which vertices.

<div id="res:incidence" class="computation">

**Computational Result 162** (Registry 113: incidence and Sophie Germain rays). *Offsets $`\{12,30,42\}=n(n+1)`$ at Euler $`n\in\{0,3,5,6\}`$. One Sophie Germain ray per offset-corner: $`11\mapsto23`$ by $`+12`$, $`29\mapsto59`$ by $`+30`$, $`41\mapsto83`$ by $`+42`$. Incidence:*

<div class="center">

| *cell* | *vertices*          | *SG ray*            | *glue besides $`41`$* |
|:-------|:--------------------|:--------------------|:--------------------|
| *$`11`$* | *$`\{11,23,41,53\}`$* | *$`11\to23`$*         | *$`53`$ (tell)*       |
| *$`29`$* | *$`\{29,41,59,71\}`$* | *$`29\to59`$*         | *$`71`$ (Brocard)*    |
| *$`41`$* | *$`\{41,53,71,83\}`$* | *$`41\to83`$*         | *— (hub)*           |
| *$`17`$* | *$`\{17,29,47,59\}`$* | *none of the three* | *$`29`$ via $`+12`$*    |

</div>

*Pairwise intersections: $`11\cap29=\{41\}`$, $`11\cap41=\{41,53\}`$, $`29\cap41=\{41,71\}`$, $`11\cap29\cap41=\{41\}`$. Hub $`41`$ sits in all three offset-cells. The $`17`$-cell uses the same offsets and is entirely prime (Registry <a href="#res:17cell" data-reference-type="ref" data-reference="res:17cell">123</a>), but $`47`$ is supersingular and not in $`S(7!)`$, so $`17`$ is Heegner/Fermat and not a fourth origin. Additive structure of the parallelogram: $`12+30=42`$.*

</div>

## The sandwich operator

Ring: $`\mathbb{Z}`$. Twin-pivots of Registry <a href="#res:brocardpivot" data-reference-type="ref" data-reference="res:brocardpivot">90</a> are the special case $`N=5040`$; the operator is defined for every $`N`$.

<div id="res:SN" class="computation">

**Computational Result 163** (Registry 110: $`S(N)`$). *Define $`S(N)=\{p\text{ prime}:(p-1)\mid N\text{ and }(p+1)\mid N\}`$. Then $`\displaystyle S(5040)=\{2,3,5,7,11,13,17,19,29,41,71\}.`$ The odd members $`\{11,13,17,19,29,41,71\}`$ are the live sandwich of $`7!`$. Unique $`p`$ with $`(p-1)(p+1)=5040`$ is $`p=71`$ (Brocard). Ladder, new primes only:*

<div class="center">

| *$`N`$*                  | *$`S(N)\setminus S(\text{previous})`$*                | *note*                       |
|:-----------------------|:----------------------------------------------------|:-----------------------------|
| *$`24=4!`$*              | *$`\{2,3,5,7\}`$*                                     | *$`24`$-cell*                  |
| *$`120=5!`$*             | *$`\{11\}`$*                                          | *Brocard partner of $`5!`$*    |
| *$`720=6!`$*             | *$`\{17,19\}`$*                                       | *$`89`$ is an involution here* |
| *$`2520=7!/2`$*          | *$`\{71\}`$, missing $`17`$ (needs $`16`$)*               | *Brocard centre*             |
| *$`5040=7!`$*            | *completes $`17`$; unique $`p`$ with $`p^2-1=N`$ is $`71`$* |                              |
| *$`10080=2\cdot7!`$*     | *$`\{31\}`$ only*                                     | *extra $`2`$ so $`32\mid N`$*    |
| *$`55440=24\cdot11\#`$*  | *$`\{23,43,89\}`$*                                    | *$`11`$-step*                  |
| *$`720720=24\cdot13\#`$* | *Brocard fill fails; SS property dies*              | *$`13`$-step*                  |
| *$`40320=8!`$*           | *$`\{127,\ldots\}`$*                                  | *$`2^7`$ admits $`M_7`$*         |

</div>

*$`89\in S(55440)`$ is the $`11`$-step sandwich; combined with Registry <a href="#res:89step" data-reference-type="ref" data-reference="res:89step">166</a> this is exact integer arithmetic, not a $`\pi`$ fit.*

</div>

## Fermat, $`w`$, and Mills

Ring: $`\mathbb{Z}/5040`$. The operator $`w=1361`$ is Registry <a href="#res:omega" data-reference-type="ref" data-reference="res:omega">93</a> / Open Problem <a href="#op:c6" data-reference-type="ref" data-reference="op:c6">105</a>; the identities below layer Fermat and Mills onto that existing unit.

<div id="res:wfermat" class="computation">

**Computational Result 164** (Registry 115: $`w=F_2\cdot80+1`$). *$`w`$ is the unique solution of the CRT system $`w\equiv1\pmod{16}`$, $`2\pmod9`$, $`1\pmod5`$, $`3\pmod7`$. The same integer is $`17\cdot80+1=1361`$, with $`17=F_2`$ and $`80`$ the $`5040`$-row of the fiber census. Independently $`11^3+2\cdot3\cdot5=1331+30=1361`$ and $`11^3+29=17\cdot80`$. The integer identities hold. Mills $`P_3=1361`$ is the least prime in $`[11^3,12^3)`$; that this equals $`w`$ is two constructions without a map (Registry <a href="#log:mills" data-reference-type="ref" data-reference="log:mills">168</a>).*

</div>

<div id="res:f4f2" class="computation">

**Computational Result 165** (Registry 116: $`F_4-F_2=13\cdot7!`$). *$`65537-17=65520=13\cdot5040`$. Equivalently $`2^{16}\equiv16\pmod{7!}`$, so $`F_4\equiv17\pmod{7!}`$. Fermat primes in $`S(7!)`$ are $`\{3,5,17\}`$.*

</div>

<div id="res:89step" class="computation">

**Computational Result 166** (Registry 117: the $`11`$-step identity). *$`7(89^2-1)=11\cdot7!=55440`$. Equivalently $`(89^2-1)/2520=22/7`$ exactly. $`89\in S(55440)`$. The identity uses $`89^2-1`$, not $`89^2/\pi`$.*

</div>

<div id="res:w12" class="computation">

**Computational Result 167** (Registry 128: $`w\equiv12\pmod{71}`$). *$`1361=19\cdot71+12`$ and $`83=71+12`$, so $`w\equiv83\equiv12\pmod{71}`$. The $`12`$ is the Goldberg parameter, the $`12`$-lock, and the first parallelogram offset.*

</div>

<div id="log:mills" class="logged">

**Logged Observation 168** (Registry 124: Mills $`P_2,P_3`$). *Mills sequence for the least $`A`$ with $`\lfloor A^{3^n}\rfloor`$ always prime begins $`P_1=2`$, $`P_2=11`$, $`P_3=1361`$, $`P_4=2521008887`$. $`P_2=11`$ is already the $`5!`$-Brocard partner and the $`11`$-cell; $`P_3=w`$. No map from $`A^{3^n}`$ to the CRT clocks is known. $`P_1=2`$ is the definition of minimal $`A`$, not a $`2`$-power-tower discovery. $`P_4`$ is not a $`5040`$ operator (refuted as a climb).*

</div>

## Heegner impact

Ring: $`\mathbb{Z}`$ and imaginary quadratic orders. Extends Cited Theorems <a href="#cited:rab" data-reference-type="ref" data-reference="cited:rab">24</a>, <a href="#cited:heegner" data-reference-type="ref" data-reference="cited:heegner">51</a> and Correction <a href="#cor:f81" data-reference-type="ref" data-reference="cor:f81">100</a>.

<div id="res:heegsplit" class="computation">

**Computational Result 169** (Registry 114: the split). *The six Rabinowitsch primes $`p\in\{2,3,5,11,17,41\}`$ with $`d=1-4p\in\{-7,-11,-19,-43,-67,-163\}`$ split on $`7!`$:*

<div class="center">

| *$`p`$*        | *$`d`$*            | *on $`7!`$*                   | *Euler $`f(0,3,5,6)`$* |
|:-------------|:-----------------|:----------------------------|:---------------------|
| *$`2,3,5`$*    | *$`-7,-11,-19`$*   | *divide the modulus*        | *(wheel, not cells)* |
| *$`11,17,41`$* | *$`-43,-67,-163`$* | *units, $`S(7!)`$, SS, cells* | *see below*          |

</div>

*$`7`$ divides $`7!`$ and is *not* Rabinowitsch ($`n^2+n+7`$ dies at $`n=1`$). Corner values: $`f_{11}(0,3,5,6)=\{11,23,41,53\}`$, $`f_{17}=\{17,29,47,59\}`$, $`f_{41}=\{41,53,71,83\}`$. Brocard $`71=f_{41}(5)`$, and $`n=5`$ is already a corner $`n`$.*

</div>

<div id="res:discsand" class="computation">

**Computational Result 170** (Registry 111: disc-primes enter sandwich). *$`\lvert d\rvert=4p-1`$ is prime for $`p=11,17,41`$, giving $`43,67,163`$. These are not in $`S(7!)`$. They enter $`S(N)`$ when $`(|d|-1)`$ and $`(|d|+1)`$ divide $`N`$, which is adjoining the previous cell: $`\displaystyle 43\in S(5040\cdot11)\quad\text{needs }4\cdot11,\qquad 67\in S(5040\cdot11\cdot17)\quad\text{needs $11$ and $17$},\qquad 163\in S(9!\cdot41)\quad\text{needs $3^4$ and $41$}.`$ Verified. This is the sandwich-side of the Heegner split.*

</div>

<div id="log:j163" class="logged">

**Logged Observation 171** (Registry 122: $`j(-163)^{1/3}`$). *The cited CM value $`\lvert j((1+\sqrt{-163})/2)\rvert^{1/3}=640320`$ factors as $`960\cdot23\cdot29`$. Here $`23=\mathrm{SG}(11)`$ and $`29`$ is an offset-corner. Two constructions, no map from $`j`$ to the parallelogram.*

</div>

<div id="log:ram24" class="logged">

**Logged Observation 172** (Registry 123: Ramanujan remainder $`24`$). *$`960^3+744\equiv5280^3+744\equiv24\pmod{5040}`$. Exact integer remainder. $`24=4!`$. Open: no map from the $`j`$-constant $`744`$ to the $`24`$-cell order beyond the remainder.*

</div>

<div id="cor:f81b" class="correction">

**Correction 173** (Registry 126: Correction 82 stands). *$`f(81)=163\cdot41`$ remains the identity $`f((4c-1-1)/2)=c(4c-1)`$ for every quadratic $`n^2+n+c`$. It is not $`163`$-discovery. $`5040\equiv-13\pmod{163}`$ is a remainder. The framework inherits Euler’s $`163`$, which is classical throughout (Correction <a href="#cor:f81" data-reference-type="ref" data-reference="cor:f81">100</a>).*

</div>

The cited Monster bridge is unchanged: $`41`$-cell $`\to-163\to`$ class number $`1\to j\in\mathbb{Z}\to j`$-function $`\to\mathbb{M}`$, each link a theorem. That is contact at the hub, not a new moonshine proof.

## Wagstaff landings

Ring: $`\mathbb{Z}`$. Wagstaff numbers $`W(p)=(2^p+1)/3`$ for odd $`p`$; Mersenne is the minus side. The product $`W(p)\cdot M(p)=(4^p-1)/3`$ is algebra for every odd $`p`$ (same grade as Correction <a href="#cor:f81" data-reference-type="ref" data-reference="cor:f81">100</a>).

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

**Remark 181** (the surviving core after September 10). *Promoted additions: the walk theorem (Registry <a href="#thm:walk" data-reference-type="ref" data-reference="thm:walk">130</a>), the $`S(N)`$ census and disc-sandwich steps, the Heegner split, the Wagstaff head and the $`p=5,7`$ landings including $`31`$, the Euler-$`11`$ spine, the NMC census, and the Fermat/$`w`$ integer identities. Logged and not promoted: $`j`$-root $`23\cdot29`$, Ramanujan remainder $`24`$, Mills $`P_3=w`$, $`167`$ as third construction, NMC as a theorem about $`7!`$. Failed: occupancy tilings $`16\times72`$ and $`160\times72`$; $`f(81)`$ as $`163`$-discovery; Mills $`P_1`$ and $`P_4`$ as ring structure. The sharpest open question of Remark <a href="#rem:core" data-reference-type="ref" data-reference="rem:core">104</a> is unchanged: why the Brown partner of $`7!`$ is the largest supersingular prime. A new well-posed open item sits next to it: why the $`11`$-ray is the Wagstaff-only NMC cluster while the $`41`$-hub is silent.*

</div>

# Computational certificates

The following are verbatim outputs of exact-arithmetic recomputations, each reproducing a load-bearing figure from the text. Integer and rational arithmetic throughout (Python `int`/`Fraction`; sympy for factorization, Hermite normal form, and determinants).

## Totient anchor and cap (Theorems <a href="#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a>, <a href="#thm:cap" data-reference-type="ref" data-reference="thm:cap">35</a>)

    [A] phi(5040) = 1152 = |W(F4)| = 2^7*3^2 = 1152
        |W(E8)| = 696729600 = {2: 14, 3: 5, 5: 2, 7: 1}
        696729600 a totient of any k! (k<=15): False

## Admissible box (Theorem <a href="#thm:box" data-reference-type="ref" data-reference="thm:box">21</a>)

    [B] admissible(5040,{0,2}): product formula = 360 ; direct enumeration = 360
        axes = {2: 8, 3: 3, 5: 3, 7: 5}

## Filter collapse (Lemma <a href="#lem:vac" data-reference-type="ref" data-reference="lem:vac">71</a>)

    [F] twin-admissible: 360 ; GS-DR survivors: 120 ; all == 8 mod 9: True

## Signed character (Correction <a href="#cor:char" data-reference-type="ref" data-reference="cor:char">72</a>)

    [S] mod-23 symbols on core set: [1, -1, 1, -1, 1] ; sum = 1

## Golay code and Steiner system (Results <a href="#res:golay" data-reference-type="ref" data-reference="res:golay">39</a>, <a href="#res:steiner" data-reference-type="ref" data-reference="res:steiner">40</a>)

    [G] Golay weight enumerator: {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
    [G] octads: 759 ; 5-subsets covered once: True ; count 42504 = C(24,5) = 42504
    [G] octad intersection sizes: {0: 11385, 2: 170016, 4: 106260}

## Octonionic Leech certificate (Theorem <a href="#thm:octleech" data-reference-type="ref" data-reference="thm:octleech">60</a>)

    [L] octonionic Leech: stored basis rank 24 ; parametrization determinant 4096
    [L] Wilson-norm Gram integral: True ; even diagonal: True ; det(Gram) = 1
        2L subset of Ls cap L-sbar: True ; norm-2 shell cap ideals: 0 (rootless)

The full membership sweeps (the $`196560`$-vector census in both lattice realizations, the $`57{,}600`$-pair order bound, the $`2160`$-vector norm-$`2`$ shell exclusion, the $`384`$-dictionary refutation, and the $`1344`$ transfer-dictionary count) were executed exhaustively in the sessions of record; the summary certificates above reproduce their load-bearing outputs.

## Base-free period spectra (Theorem <a href="#thm:spectrum" data-reference-type="ref" data-reference="thm:spectrum">80</a>, Registry 69)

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
