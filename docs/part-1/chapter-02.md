**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 2 of 6** · [← Chapter 1](chapter-01.md) · [Chapter 3 →](chapter-03.md)

---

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

**Cited Theorem 51** (Registry 37 and 38). *For a Heegner number $`d`$ (class number $`1`$), $`j`$ is an algebraic integer at the CM point, in fact a rational integer; e.g. $`j\!\left(\tfrac{1+\sqrt{-163}}2\right)=-640320^3`$. The Rabinowitsch primes $`\{11,17,41\}`$ of Cited Theorem <a href="chapter-01.md#cited:rab" data-reference-type="ref" data-reference="cited:rab">24</a> correspond to the three largest Heegner numbers $`\{-43,-67,-163\}`$. The $`j`$-function is the Monster’s graded character (monstrous moonshine, Borcherds 1992), so the framework’s Heegner cells connect to the Monster through $`j`$.*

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

**Computational Result 65** (Registry 56 and 57). *In $`\mathbb{Z}/720720\mathbb{Z}`$ the residue $`11`$ is a wheel divisor, so the cell $`C_{11}=\{11,23,41,53\}`$ cannot anchor and is structurally absent; the cells $`C_{29}=\{29,41,59,71\}`$ and $`C_{41}=\{41,53,71,83\}`$ have all members coprime to $`13\#`$ and survive. The offset pattern $`\{0,12,30,42\}`$ is an admissible quadruple (checked modulo $`2,3,5,7,11,13`$). Moreover $`\varphi(720720)=138240`$ exactly, and the $`13\#`$ wheel sieve on those lanes reproduces the primes up to $`10{,}090{,}080`$ (count consistent with $`\pi(10^7)=664579`$). General mechanism: each primorial step converts the newly absorbed prime into a wall and removes every cell anchored on it, while multiplying the admissible count by $`p-\nu_p(H)`$ (Theorem <a href="chapter-01.md#thm:box" data-reference-type="ref" data-reference="thm:box">21</a>).*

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

**Correction 70** (Registry 59). *An `AdmissibleBox` implementation multiplied the axis product by a spurious “fibre” of $`24`$, reporting $`8640`$ twin-admissible residues modulo $`5040`$. The axes are computed at prime-power level, so their product is already the full count, $`8\cdot3\cdot3\cdot5=360`$, matching Theorem <a href="chapter-01.md#thm:box" data-reference-type="ref" data-reference="thm:box">21</a> and direct enumeration. The corrected tool carries the direct-count cross-check inline.*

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

Ring: $`\mathbb{O}`$. This addresses whether Wilson’s PL(7) multiplication table and the Cayley–Dickson table of Definition <a href="chapter-01.md#def:octavian" data-reference-type="ref" data-reference="def:octavian">26</a> are the same algebra, and whether his $`\mathrm{Co}_0`$ generators transfer.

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

**Remark 78**. *The consequence for Open Problem <a href="chapter-03.md#op:c6" data-reference-type="ref" data-reference="op:c6">105</a> is that the geometric $`96`$ cannot supply the residue-side fiber involution: the stabilizer types differ. The residual freedom in $`t`$ must be resolved within the residue arithmetic or against a geometric model whose point-stabilizer is $`C_6\times C_2`$ rather than $`D_6`$.*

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

**Computational Result 83** (Registry 69: the anchors carry no hexagon). *For every anchor prime $`p\in\{11,17,29,41,53,71,83\}`$, $`3\nmid(p-1)`$; equivalently $`(\mathbb{Z}/p\mathbb{Z})^\times`$ contains no subgroup $`C_3`$ or $`C_6`$, so no anchor prime individually supports a hexagonal (order-$`6`$) multiplicative rotation. The two $`C_6`$ factors of the framework (Theorem <a href="chapter-01.md#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>) arise from the mod-$`9`$ and mod-$`7`$ components of $`5040`$, not from the anchor primes; the anchors sit inside the hexagonal structure without generating it. The value $`p\bmod3`$ is $`2`$ for all seven anchors.*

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

**Remark 86** (four convergent routes to $`71`$). *The prime $`71`$ enters the framework by four independent characterizations: (i) $`71=41+30`$, an Euler-corner member of the $`41`$-cell; (ii) $`71=29+42`$, an Euler-corner member of the $`29`$-cell; (iii) $`71^2=7!+1`$, the Brocard relation, giving the involution; (iv) $`71`$ is the largest supersingular prime (Cited Theorem <a href="#cited:ogg" data-reference-type="ref" data-reference="cited:ogg">48</a>). Routes (i)–(iii) are facts about $`7!`$-arithmetic with no modular input; route (iv) is independent of all three. The empirical observation (Registry <a href="chapter-03.md#res:fiber" data-reference-type="ref" data-reference="res:fiber">106</a> and §<a href="#sec:cells" data-reference-type="ref" data-reference="sec:cells">4</a>) that $`71`$ is the unique anchor of order $`2`$ is therefore *forced* by (iii): it is not a coincidence but a consequence of the base modulus being a Brown factorial.*

</div>

<div id="log:sandwich" class="logged">

**Logged Observation 87** (Registry 87: the factorial-prime sandwich and the Brown lane). *The base modulus is bracketed by two special integers: $`\displaystyle 7!-1=5039=\text{prime (a factorial prime)},\qquad 7!+1=5041=71^2\text{ (Brocard)}.`$ The “prime below” condition reduces exactly to $`71^2-2`$ being prime, since $`7!-1=(7!+1)-2=m^2-2`$ whenever Brocard holds. This sandwich holds for two of the three known Brocard solutions — $`n=4`$ ($`4!-1=23`$ prime, $`4!+1=5^2`$) and $`n=7`$ — and fails at $`n=5`$ for a single reason: $`11^2\equiv2\pmod7`$, so $`7\mid11^2-2=119=7\cdot17`$, whereas $`5^2\equiv4`$ and $`71^2\equiv1\pmod7`$ keep $`m^2-2`$ free of the factor $`7`$. The sandwich is thus a *consequence* layered on a Brocard solution (governed by whether $`m^2-2`$ is prime), not evidence bearing on how many Brocard solutions exist; it is logged, not promoted. Two structural facts do survive. First, all three Brown numbers $`\{5,11,71\}`$ satisfy $`m\equiv-1\pmod6`$: for $`n\ge3`$, $`6\mid n!`$ forces $`m^2=n!+1\equiv1\pmod6`$, hence $`m\equiv\pm1\pmod6`$, and oddness with $`m>3`$ lands them on $`5\bmod6`$ — the framework’s live hexagonal ($`C_6`$) lane, the same residue class as $`71`$ in the modulus. Second, the Erdős heuristic that $`n!+1`$ is a square with “probability” $`\sim1/\sqrt{n!}`$ gives $`\sum_{n\ge8}1/\sqrt{n!}\approx7.4\times10^{-3}`$, and no solution exists for $`8\le n\le10^9`$ (Berndt–Galway and later); so $`7!`$ is almost certainly the *largest* Brown factorial, though Brocard’s problem remains open. This strengthens Theorem <a href="#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>: $`71`$ is not merely a Brown partner but, heuristically, the terminal one, which sharpens the coincidence of Open Problem <a href="chapter-03.md#op:71" data-reference-type="ref" data-reference="op:71">110</a>.*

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

---

**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 2 of 6** · [← Chapter 1](chapter-01.md) · [Chapter 3 →](chapter-03.md)
