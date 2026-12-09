**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 3 of 6** · [← Chapter 2](chapter-02.md) · [Chapter 4 →](chapter-04.md)

---

# The symplectic $`L`$-function family

Ring: the $`1152`$ Dirichlet characters modulo $`5040`$, which by Theorem <a href="chapter-01.md#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a> form a group isomorphic to $`(\mathbb{Z}/5040)^\times`$ itself. The Riemann zeta function is $`L(s,\chi_0)`$, the trivial character. This section records the one rigorous, surviving connection between the framework and the zeros of $`L`$-functions.

<div id="res:symplectic" class="computation">

**Computational Result 95** (Registry 78: the operators are the symplectic family). *Under the Katz–Sarnak classification, the family of *all* characters mod $`5040`$ has unitary symmetry, while the sub-family of *real* (quadratic) characters — those with $`\chi^2=\chi_0`$, equivalently the involutions of the group — has symplectic symmetry. The involutions number $`2^{4}=16`$ from the $`2`$-torsion count $`4\times2\times2\times2`$ over the CRT factors $`(\text{mod }16,9,5,7)`$; together with signed variants the real primitive characters total $`32`$. This set contains every framework operator: $`71`$ (Theorem <a href="chapter-02.md#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>), $`t_0=4159`$ (Registry <a href="#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a>), $`w^3=881`$, and $`-1=5039`$ are all quadratic Dirichlet characters. Hence the framework’s operator group *is* the symplectic sub-family. By Rubinstein’s theorem the $`1`$-level density of a symplectic family is $`W_{\mathrm{Sp}}(x)=1-\sin(2\pi x)/(2\pi x)`$, which vanishes at the central point: the zeros of these $`L`$-functions are repelled from $`s=\tfrac12`$. This collective statement is proven and is determined by the group structure; it does not localize to individual primes.*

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

**Remark 104** (the surviving core). *After this revision the genuinely rare, $`5040`$-specific, non-retrodictive results are: the Brocard relation $`7!+1=71^2`$ (Theorem <a href="chapter-02.md#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>), the grid transpose and plane selectors (Theorems <a href="chapter-02.md#thm:gridT" data-reference-type="ref" data-reference="thm:gridT">91</a>, Registry <a href="chapter-02.md#res:planesel" data-reference-type="ref" data-reference="res:planesel">92</a>), the octonionic Leech construction (Theorem <a href="chapter-02.md#thm:octleech" data-reference-type="ref" data-reference="thm:octleech">60</a>), and the identification of the operator group with the symplectic $`L`$-function family (Registry <a href="#res:symplectic" data-reference-type="ref" data-reference="res:symplectic">95</a>). The isoclinic rotation (OP-1) is a correct theorem but generic to $`C_6\times C_6`$; the totient anchor is the top of the $`24`$-cell’s symmetry tower under $`\varphi`$ (Correction <a href="chapter-01.md#cor:totient" data-reference-type="ref" data-reference="cor:totient">15</a>), which explains its non-uniqueness rather than dismissing it; the $`\omega`$- and $`\varphi`$-sides of the framework are $`E_8`$-siblings joined above $`F_4`$ at the totient wall (Registry <a href="#res:e8sib" data-reference-type="ref" data-reference="res:e8sib">102</a>); the Fricke class-number bridge to supersingularity is refuted (Registry <a href="#ref:fricke" data-reference-type="ref" data-reference="ref:fricke">103</a>); Robin’s theorem is common cause (Correction <a href="#cor:robin" data-reference-type="ref" data-reference="cor:robin">101</a>). The framework’s principal contribution is methodological: a registry that records and corrects its own overclaims, including those made during its own construction. The single sharpest open question is unchanged and now well-posed: *why is the Brown partner of $`7!`$ the largest supersingular prime?**

</div>

# Open problems

<div id="op:c6" class="openproblem">

**Open Problem 105** ($`C_6`$-block equivariance — substantially resolved). **Status: the operator and its angle are derived; the fiber involution remains open.* Let $`(\mathbb{Z}/5040)^\times\cong C_2\times C_4\times C_6\times C_4\times C_6`$ be the decomposition of Theorem <a href="chapter-01.md#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>. The residue element $`w=1361`$, defined by $`w\equiv1\ (16),\ 2\ (9),\ 1\ (5),\ 3\ (7)`$, is the unique unit acting as the simultaneous $`+1`$ shift on both hexagonal (mod-$`9`$, mod-$`7`$) coordinates and as the identity on the $`C_2\times C_4\times C_4`$ part; it has order $`6`$. It is conjugate over $`\mathbb{Q}`$ to the geometric operator $`W=R_{q_H}`$ of Theorem <a href="chapter-01.md#thm:W" data-reference-type="ref" data-reference="thm:W">18</a>: both are annihilated by $`\Phi_6`$ with invariant factors $`(\Phi_6,\Phi_6)`$, and an explicit intertwiner $`P`$ with $`P^{-1}R_{q_H}P=W_{\mathrm{res}}`$ is exhibited. The $`60^\circ`$ angle and its equal sign in both planes are forced: $`w`$ is isoclinic $`(+60,+60)`$ because the two $`C_6`$ generators are like-oriented, and isoclinic rotations are exactly those commuting with the left quaternion action, the class of $`R_{q_H}`$; the anti-isoclinic alternative $`w_A`$ ($`+1`$ on mod-$`9`$, $`-1`$ on mod-$`7`$) is a different, non-conjugate class. Thus $`W`$ and its rotation angle are read off the residue clocks rather than imposed. The involution $`t`$ completing $`\langle w,t\rangle`$ to the order-$`12`$ cell stabilizer is selected by the criterion of Registry <a href="#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a>. The $`96`$ triangular faces of the $`24`$-cell do not supply it: they carry a dihedral $`D_6`$ point-stabilizer, whereas the residue cells carry $`C_6\times C_2`$, so the two $`96`$-sets have distinct group actions (§<a href="#sec:cellcompare" data-reference-type="ref" data-reference="sec:cellcompare">34</a>).*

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

**Open Problem 110** (the $`71`$ ceiling — sharpened). **Status: the framework side is now solved geometrically; the Brocard–Ogg map remains open.* By Theorem <a href="chapter-02.md#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a> the appearance of $`71`$ is forced by $`7!+1=71^2`$, with no modular input. By Theorem <a href="chapter-04.md#thm:walk" data-reference-type="ref" data-reference="thm:walk">130</a> that identity is a $`+1`$ defect on every $`5040`$-torus: the $`71`$-walk of length $`71`$ lands at $`(1,0)`$ and cannot close. That is why $`71`$ is the framework anchor — it is the unique defect of the $`5040`$ crystal. By Ogg’s theorem $`71`$ is the largest supersingular prime. The open question is not why the framework contains $`71`$ but: *why is the Brown partner of $`7!`$ the largest supersingular prime?* No mechanism links Brocard’s problem to moonshine. Base-rate note: all three Brown numbers $`\{5,11,71\}`$ are supersingular, but supersingular primes are dense among small primes ($`15`$ of the $`25`$ below $`100`$), so this alone occurs with probability $`\approx0.20`$; only the narrow claim $`\max(\text{Brown})=\max(\text{supersingular})=71`$ requires explanation. The standing obstacle: $`53`$ is a framework anchor and is not supersingular (Registry <a href="chapter-02.md#log:53" data-reference-type="ref" data-reference="log:53">50</a>), so the two prime sets are not identical, and the genus split $`\{17,29,41,71\}_{g=0}`$ vs. $`\{53,83\}_{g=1}`$ (Result <a href="chapter-02.md#res:genus" data-reference-type="ref" data-reference="res:genus">66</a>) is the first hurdle any candidate rule must clear.*

</div>

<div id="op:co0" class="openproblem">

**Open Problem 111** (native $`\mathrm{Co}_0`$ from $`s`$). *Extend Result <a href="chapter-02.md#res:native" data-reference-type="ref" data-reference="res:native">75</a> to a generating set for the full $`\mathrm{Co}_0`$ action on $`\Lambda_\mathbb{O}`$, built from the $`S_3`$ permutations and compound two-constant maps $`x\mapsto\tfrac 12(xa)b`$ with $`N(a)N(b)=4`$. Result <a href="chapter-02.md#res:octsym" data-reference-type="ref" data-reference="res:octsym">61</a> shows one-constant maps are trivial, so any nontrivial generator is genuinely two-constant.*

</div>

<div id="op:transfer" class="openproblem">

**Open Problem 112** (transfer completion). *Determine the Fano relabelling carrying Wilson’s basis to the Cayley–Dickson table (one of the $`1344`$ dictionaries of Result <a href="chapter-02.md#res:transfer" data-reference-type="ref" data-reference="res:transfer">73</a>) under which his $`\mathrm{Co}_0`$ generators also match *our* $`s`$-ideal, or prove no single dictionary does both. This sharpens Refuted Claim <a href="chapter-02.md#ref:transfer" data-reference-type="ref" data-reference="ref:transfer">74</a>.*

</div>

<div id="res:genustab" class="computation">

**Computational Result 113** (Registry 89: genus tabulation — OP resolved). *The genus table $`g(X_0(p)^+)`$ for every framework prime and cell member, computed in exact arithmetic (class numbers via reduced-form counting): $`\displaystyle \begin{array}{c|cccccccc} p & 11 & 17 & 23 & 29 & 41 & 53 & 59 & 71 \\\hline g(X_0(p)) & 1 & 1 & 2 & 2 & 3 & 4 & 5 & 6 \\ g(X_0(p)^+) & 0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\ \text{supersingular} & \checkmark & \checkmark & \checkmark & \checkmark & \checkmark & - & \checkmark & \checkmark \end{array}`$ with $`83`$ giving $`g(X_0(83))=7`$, $`g(X_0(83)^+)=1`$, non-supersingular. The prediction stated before computation — that $`g(X_0(p)^+)=0 \Leftrightarrow p`$ supersingular, exactly, across all framework primes and cell members — is *confirmed with no exception*. This resolves the open problem: the genus split of $`X_0(p)^+`$ over the framework primes *is* the supersingular split, as it must be, since Ogg’s theorem makes genus $`0`$ and supersingularity the identical condition on precisely these $`15`$ primes. Consequently the observation that $`53`$ and $`83`$ (an anchor and a cell member) have genus $`1`$ is not an independent distinction but the same fact as their non-supersingularity (Registry <a href="chapter-02.md#log:53" data-reference-type="ref" data-reference="log:53">50</a>); there is no hidden genus structure to exploit. In particular Open Problem <a href="#op:71" data-reference-type="ref" data-reference="op:71">110</a> (the $`71`$ ceiling) can draw no additional leverage from genus data, because genus data *is* supersingular data.*

</div>

Also carried without change: the log$`_2 3`$ convergent connection (§<a href="#sec:diophantine" data-reference-type="ref" data-reference="sec:diophantine">3</a>), the $`84`$ double-appearance, genuine triality, and the weak cell-correspondence question. The cell-structure lift is narrowed by Theorem <a href="chapter-01.md#thm:closure" data-reference-type="ref" data-reference="thm:closure">32</a> to the diagonal route.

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

**Refuted Claim 116** (Registry 95). *A proposed bridge carrying the $`24`$ of $`5040=210\times24`$ through the Leech vertex-algebra oscillator modes is refuted: it is exactly the bridge Corollary <a href="chapter-02.md#cor:24killed" data-reference-type="ref" data-reference="cor:24killed">47</a> already rules out. Reaffirmed, not new content.*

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

**Logged Observation 122** (Registry 101). *Three anchor/cell primes $`\{17,53,71\}`$ satisfy $`p\equiv8\pmod9`$, i.e. $`(p+1)\equiv0\pmod9`$. The residue is shared, so $`53`$ is not unique among them. Flagged in case the class $`8\pmod9`$ connects to the mod-$`9`$ CRT factor of Theorem <a href="chapter-01.md#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a> under further work; no promoted content.*

</div>

## New computational results

<div id="res:17cell" class="computation">

**Computational Result 123** (Registry 102: the $`17`$-cell). *Using the construction of Theorem <a href="chapter-01.md#thm:corner" data-reference-type="ref" data-reference="thm:corner">5</a> — anchor $`p=k-1`$, cell $`=p+\{0,12,30,42\}`$ — the value $`k=18`$ gives $`p=17`$ and the entirely-prime cell $`\{17,29,47,59\}`$. Verified. This is a genuine further instance of the same offset scheme; $`47`$ is a newly surfaced member of the family. The offset $`18`$ is *not* an Euler corner ($`n^2+n=18`$ has non-integer $`n`$), so the construction here is the offset scheme detached from the Euler-polynomial corners.*

*Base-rate caveat, required for honest logging: among the $`42`$ primes coprime to $`210`$ and at most $`200`$, $`13`$ produce a fully-prime cell under this offset scheme ($`31\%`$). The construction is common, not rare, once the coprime-to-$`210`$ filter is cleared. Getting valid cells at all three Coxeter-derived anchors $`\{11,17,29\}`$ has probability $`\binom{39}{10}/\binom{42}{13}\approx2.5\%`$ under that base rate — worth noting, not promoting the Coxeter-number framing, which remains Logged (Registry <a href="#log:coxeter" data-reference-type="ref" data-reference="log:coxeter">121</a>).*

</div>

<div id="res:dual53" class="computation">

**Computational Result 124** (Registry 103: dual membership of $`53`$). *Among all non-anchor members of the three Euler-corner cells, $`53`$ is the unique member with dual membership spanning a primorial-collapsed cell and a surviving one. It belongs to both $`C_{11}=\{11,23,41,53\}`$ (dies at $`13\#`$, since the anchor $`11`$ divides $`13\#=30030`$) and $`C_{41}=\{41,53,71,83\}`$ (survives: $`41`$ is coprime to $`13\#`$), via the pairwise intersection $`\{41,53\}`$ already in Theorem <a href="chapter-01.md#thm:corner" data-reference-type="ref" data-reference="thm:corner">5</a>. The other non-anchor members: $`23`$ sits only on $`C_{11}`$; $`59`$ only on $`C_{29}`$; $`83`$ only on $`C_{41}`$; $`71`$ is dual but on two *surviving* cells ($`C_{29}`$ and $`C_{41}`$). Genuinely verified, not previously stated in this combined form.*

</div>

<div id="res:alpha13" class="computation">

**Computational Result 125** (Registry 104: rank of apparition of $`13`$). *The rank-of-apparition rule of Result <a href="chapter-02.md#res:wss" data-reference-type="ref" data-reference="res:wss">56</a> extends to $`13`$ (not previously in the tested set): $`\alpha(13)=7`$ (since $`13=F_7`$), $`\bigl(\tfrac{5}{13}\bigr)=-1`$, and the prediction $`\alpha(13)\mid\bigl(13-(-1)\bigr)=14`$ holds. Confirms the existing formula beyond the original anchor set.*

</div>

## Tooling correction

<div id="cor:gridvis" class="correction">

**Correction 126** (Registry 105). *The grid-transpose HTML visualizer’s continuous mode used $`b=r/71`$ (unfloored) instead of $`b=\lfloor r/71\rfloor`$, so at integer $`r`$ it did not reproduce Theorem <a href="chapter-02.md#thm:gridT" data-reference-type="ref" data-reference="thm:gridT">91</a>’s actual coordinates — e.g. the true centre $`r=2520=(35,35)`$ displayed as $`(35,\,35.49)`$. This produced a false “$`2520.5`$ seam pivot,” an artifact of the parametrization, not a grid property. Discrete mode must follow Theorem <a href="chapter-02.md#thm:gridT" data-reference-type="ref" data-reference="thm:gridT">91</a> exactly: diagonal fixed points at multiples of $`72`$, anti-diagonal at multiples of $`70`$, centre at $`r=2520`$, separated from any continuous exploratory mode.*

</div>

<div class="remark">

**Remark 127** (audit summary). *Nothing in Entries 93–105 is promoted to Theorem. Logged stays Logged until a mechanism is shown; Refuted stays on file, not deleted. The two new Computational Results (the $`17`$-cell; $`53`$’s dual membership) are the only items from this audit ready for full registry inclusion at Computational-Result tier, and they are so included. The surviving core of Remark <a href="#rem:core" data-reference-type="ref" data-reference="rem:core">104</a> is not enlarged by the August 19 audit. September 10 additions that meet the promoted bar are listed in Remark <a href="chapter-06.md#rem:core2" data-reference-type="ref" data-reference="rem:core2">181</a>.*

</div>

# September 10 session

Ring: $`\mathbb{Z}`$ and rectangular coverings of $`5040`$ vertices. This section records geometry of the $`+1`$ defect, the sandwich operator, cell incidence, the Heegner split, Wagstaff landings, and the New Mersenne census. Classification is the same as the rest of the document. Session shorthand holds $`/`$ open $`/`$ failed maps onto Computational Result or Theorem $`/`$ Logged Observation $`/`$ Refuted Claim; “coincidence” is not used as a verdict.

## Leading edge (orientation, 11 September)

The arithmetic of $`5040`$ is no longer only a residue ring; it is a constructible surface. Four points of contact, none of them new theorems, all of them already classified below.

**The crystal.** $`\mathrm{GP}(12,6)`$ has $`V=20T=5040`$ vertices (Registry <a href="chapter-04.md#res:gp126" data-reference-type="ref" data-reference="res:gp126">128</a>, face-count Correction <a href="chapter-04.md#cor:gpfaces" data-reference-type="ref" data-reference="cor:gpfaces">129</a>). The parameter $`12`$ is the same integer as the $`12`$-lock $`w\equiv12\pmod{71}`$ (Registry <a href="chapter-05.md#res:w12" data-reference-type="ref" data-reference="res:w12">167</a>). That numerical agreement is logged, not a map from Goldberg parameters to the CRT clocks.

**The defect.** A walk of $`71`$ steps of stride $`71`$ has displacement $`5041`$, so on any $`5040`$-torus it lands at $`(1,0)`$ (Theorem <a href="chapter-04.md#thm:walk" data-reference-type="ref" data-reference="thm:walk">130</a>). A perfect $`5040`$-crystal cannot absorb $`5041`$. The $`+1`$ is a physical defect. This is why $`71`$ is the framework anchor: it is the unique Brocard defect of this crystal, not because of moonshine.

**The Brocard–Ogg gap (Open Problem <a href="#op:71" data-reference-type="ref" data-reference="op:71">110</a>).** Brocard proves $`71`$ from $`7!`$. Ogg proves $`71`$ is the largest supersingular prime. There is no mechanism linking Brocard’s problem to the Monster. Logged, not a theorem. Geometry locks the framework side; it does not close the gap.

**The probe $`S(N)`$.** $`S(7!)`$ odd part is $`\{11,13,17,19,29,41,71\}`$ (Registry <a href="chapter-05.md#res:SN" data-reference-type="ref" data-reference="res:SN">163</a>). Doubling to $`2\cdot7!`$ catches exactly one new prime, $`31`$ (Registry <a href="chapter-06.md#res:thirtyone" data-reference-type="ref" data-reference="res:thirtyone">176</a>), which is a full NMC triple and $`f_{11}(4)`$ on the Euler-$`11`$ spine (Registry <a href="chapter-06.md#res:eulerspine" data-reference-type="ref" data-reference="res:eulerspine">177</a>).

---

**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 3 of 6** · [← Chapter 2](chapter-02.md) · [Chapter 4 →](chapter-04.md)
