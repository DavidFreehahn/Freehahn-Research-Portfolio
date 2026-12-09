**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 4 of 6** · [← Chapter 3](chapter-03.md) · [Chapter 5 →](chapter-05.md)

---

## Goldberg geometry and the $`71`$-walk

Ring: the Goldberg polyhedron and the torus $`C_W\times C_H`$ with $`WH=5040`$.

<div id="res:gp126" class="computation">

**Computational Result 128** (Registry 106: Goldberg $`\mathrm{GP}(12,6)`$). *The Goldberg–Coxeter polyhedron $`\mathrm{GP}(m,n)`$ of icosahedral type has triangulation number $`T=m^2+mn+n^2`$ and vertex count $`V=20T`$. For $`(m,n)=(12,6)`$, $`\displaystyle T=144+72+36=252,\qquad V=20\cdot252=5040.`$ Vertices are $`3`$-valent, so $`2E=3V=15120`$, $`E=7560`$, and Euler gives $`F=E-V+2=2522`$: $`12`$ pentagons and $`2510`$ hexagons. The dual geodesic icosahedron has $`V^*=10T+2=2522`$ vertices and $`F^*=20T=5040`$ triangles. This is a constructible spherical packing; it is not an optical illusion. The parameter $`12`$ is the same integer as the $`12`$-lock ($`71\equiv83\equiv11 \pmod{12}`$) and as $`w\equiv12\pmod{71}`$ (Registry <a href="chapter-05.md#res:w12" data-reference-type="ref" data-reference="res:w12">167</a>).*

</div>

<div id="cor:gpfaces" class="correction">

**Correction 129** (Registry 129: face count of $`\mathrm{GP}(12,6)`$). *An earlier typesetting of Registry <a href="#res:gp126" data-reference-type="ref" data-reference="res:gp126">128</a> (master-11, 10 September) gave $`F=5042`$ faces of which $`5030`$ hexagons. That is the dual’s triangle count misread as Goldberg faces. The $`3`$-valent count is $`F=2522=12`$ pentagons $`+2510`$ hexagons, matching the lab occupancy table and the mesh certificate. $`V=5040`$ is unchanged. The walk theorem does not depend on $`F`$.*

</div>

<div id="thm:walk" class="theorem">

**Theorem 130** (Registry 107: the walk terminates at $`(1,0)`$). *Let $`W,H`$ be positive integers with $`WH=5040`$. On the torus $`(\mathbb{Z}/W)\times(\mathbb{Z}/H)`$, the walk of $`71`$ steps of stride $`71`$ has displacement $`71^2=5041=5040+1`$, hence ends at $`\displaystyle x=5041\bmod W=1,\qquad y=\bigl\lfloor5041/W\bigr\rfloor\bmod H=H\bmod H=0.`$ The terminus is $`(1,0)`$ on every rectangular covering of $`5040`$ vertices. The loop fails to close by exactly one unit on the $`x`$-axis. This is the geometric form of Theorem <a href="chapter-02.md#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>: a perfect $`5040`$-crystal cannot absorb $`5041`$; the $`+1`$ is the Brocard defect.*

</div>

<div class="proof">

*Proof.* $`71^2=5041`$ by Theorem <a href="chapter-02.md#thm:brocard" data-reference-type="ref" data-reference="thm:brocard">85</a>. Then $`5041=WH+1`$, so the displayed remainders are immediate and independent of the aspect ratio $`(W,H)`$. ◻

</div>

<div id="res:coverings" class="computation">

**Computational Result 131** (Registry 108: three coverings). *Three fundamental domains of $`5040`$ used in the session: $`\displaystyle 12\times420,\qquad 144\times35,\qquad 72\times70.`$ On each, Theorem <a href="#thm:walk" data-reference-type="ref" data-reference="thm:walk">130</a> gives terminus $`(1,0)`$. A second walk — the $`x`$-orbit of stride $`71`$ — lands at $`(0,1)`$ on $`72\times70`$ (verified). The $`144\times35`$ covering is the one in which $`t_0=4159`$ sits at $`(127,28)`$: $`4159=28\cdot144+127`$.*

</div>

<div id="res:crtlat" class="computation">

**Computational Result 132** (Registry 131: CRT lift and covering cyclicity). *Write $`5040=16\cdot9\cdot5\cdot7`$. Under $`\mathbb{Z}/5040\cong\mathbb{Z}/16\times\mathbb{Z}/9\times\mathbb{Z}/5\times\mathbb{Z}/7`$ the signatures are $`\displaystyle 127\equiv(15,1,2,1),\qquad 4159\equiv(15,1,4,1).`$ Only the $`5`$-component changes. Equivalently $`4159\equiv127\pmod{1008}`$ with $`1008=\mathrm{lcm}(16,63)=N(16)=5040/5`$, and $`4159=127+N(64)=127+4032`$. Hence on a $`W\times H`$ covering of $`5040`$ points, $`t_0(80)`$ and the freeze share an $`x`$-column if and only if $`W\mid4032`$. Among the session domains: $`144\times35`$ is cyclic ($`\gcd=1`$) and displays the column as the integer $`127`$; $`72\times70`$ locks too but wraps $`127\equiv55\pmod{72}`$; $`12\times420`$ wraps to $`7`$. The coprime covering $`80\times63`$ puts the $`5`$-gear on the width, so the columns split ($`47`$ vs $`79`$). On $`1008\times5`$ the lift is exactly $`(127,0)\mapsto(127,4)`$, the four $`1008`$-steps of the $`5`$-gear hunt. This is ring CRT (Theorem <a href="chapter-01.md#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>) plus Smith classification of index-$`5040`$ sublattices of $`\mathbb{Z}^2`$. Kneser gluing of unimodular lattices is a CRT on discriminant groups; no map from these gears to Leech is claimed.*

</div>

<div id="res:niemeier" class="computation">

**Computational Result 133** (Registry 132: Niemeier gluing census). *There are $`24`$ even unimodular lattices in dimension $`24`$ (Niemeier). Twenty-three have roots; all irreducible components share a Coxeter number $`h`$, and Venkov’s formula is $`|\Phi|=24h`$ (cited). Glue is a self-dual code on the discriminant group of the root lattice — Kneser gluing, a CRT, not the ring CRT of Theorem <a href="chapter-01.md#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>. The Leech lattice is the unique Niemeier with no roots; Conway–Sloane give $`23`$ “holy” constructions of Leech, one from each rooted Niemeier, matching the $`23`$ orbits of deep holes.*

*The unique lattice with $`h=7`$ is $`A_6^4`$: glue order $`7^2=49`$, $`|\Phi|=168`$, Weyl group of the root system $`(7!)^4`$. Identity, from the classification, not derived from $`\mathbb{Z}/5040`$.*

*Leech kissing number: $`196560=39\cdot7!=3\cdot13\cdot5040`$. Extra prime powers versus $`7!`$ are one $`3`$ and the $`13`$-gear. Identity. Already cited as the $`196560`$ minima of Registry <a href="chapter-02.md#res:leechbin" data-reference-type="ref" data-reference="res:leechbin">45</a>; the factor $`39`$ is the $`7!`$ rewrite.*

*$`S(7!)\cap\{\text{Niemeier }h\}=\{2,3,5,7,13\}`$. The odd sandwich primes $`\{11,17,19,29,41,71\}`$ are *not* Coxeter numbers. In particular the cell/Heegner primes $`\{11,17,41,71\}`$ miss the list. $`13`$ is both in $`S(7!)`$ and $`h`$ ($`A_{12}^2`$, glue order $`13`$), and is not a cell vertex. $`D_{24}`$ has $`h=46`$, not the supersingular $`47`$ of the $`17`$-cell (Registry <a href="chapter-03.md#res:17cell" data-reference-type="ref" data-reference="res:17cell">123</a>).*

*Covering integers as root counts, two constructions, no map: $`|\Phi|(A_2^{12})=72=|G_\infty|(A_5^4D_4)`$; $`|\Phi|(A_3^8)=96`$ (the cell count) with $`G_2=1344`$ already Registry <a href="chapter-02.md#res:transfer" data-reference-type="ref" data-reference="res:transfer">73</a>; $`|\Phi|(h=6)=144`$. Golay glue $`|G_\infty|(A_1^{24})=2^{12}=4096`$ is the same power as the leading term of $`t_0=2^{12}+2^6-1`$. Logged, not a map.*

*No map from $`\langle w,t_0\rangle`$ or the gears $`16,9,5,7`$ to a Niemeier glue code is claimed.*

</div>

<div id="res:bezout" class="computation">

**Computational Result 134** (Registry 133: Bézout of the $`12`$-lock). *$`\displaystyle 6\cdot83-7\cdot71=1.`$ This is Euclidean algorithm on the $`12`$-lock pair $`83=71+12`$: $`\displaystyle 1=6\cdot12-71=8\cdot9-71,`$ i.e. $`72-71=1`$ with the two factorizations $`72=6\cdot12=8\cdot9`$. The $`6`$ is the common order of both $`C_6`$ clocks and $`\varphi(7)`$; the $`12`$ is the lock; $`8=\varphi(16)`$ and $`9`$ is the other clock modulus. Expanding $`12=83-71`$ produces the coefficient $`7=6+1`$, which equals the remaining clock modulus. That matching is the same integer $`7`$, two constructions: Euclidean $`6+1`$, and $`(\mathbb{Z}/7\mathbb{Z})^\times`$.*

*The claim that $`6\cdot83-7\cdot71=1`$ *is* the intersection of the two $`C_6`$ clocks is retracted as a reading of this one form. The $`9`$-clock does not appear as a coefficient there; it appears as $`8\cdot9-71=1`$, a second writing of $`72-71`$. Both writings hold. The hexagon talking through the anchors is $`71+1=72`$ carrying $`6\cdot12`$ and $`8\cdot9`$.*

*Companion Eisenstein norms (not a map): $`\displaystyle 127=6^2+6\cdot7+7^2,\qquad 4159=57^2+57\cdot13+13^2.`$ The freeze is the hex period of the same $`(6,7)`$ pair. $`t_0(80)`$ uses the $`13`$-gear. Anchors $`71,83\equiv2\pmod3`$ are themselves not hex periods (Registry <a href="chapter-02.md#res:nohex" data-reference-type="ref" data-reference="res:nohex">83</a>).*

</div>

<div id="res:hex1008" class="computation">

**Computational Result 135** (Registry 134: the $`1008`$ hex torus). *$`1008=5040/5=2^4\cdot3^2\cdot7`$ is an Eisenstein norm: $`\displaystyle T(24,12)=24^2+24\cdot12+12^2=1008=4\cdot T(12,6).`$ The generator $`(24,12)`$ is $`2\cdot(12,6)`$, the Goldberg seed scaled by $`2^2`$. It is also the pair of integers $`24`$ (Hurwitz units / $`24`$-cell) and $`h(F_4)=12`$. Two constructions of the same pair; the scale identity is the one forced by $`T(km,kn)=k^2T(m,n)`$. $`\mathbb{Z}/1008\cong\mathbb{Z}/16\times\mathbb{Z}/63`$ since $`\gcd(16,63)=1`$. The base $`63=N(6,3)`$ is itself a hex period; the fiber $`16=N(4,0)`$ is a hex period as a lattice, while $`(\mathbb{Z}/16)^\times\cong C_2\times C_4`$ has no $`C_6`$. Product, not a nontrivial bundle.*

*The ring operator $`w=1361`$ satisfies $`w\equiv1\pmod{16}`$ (so it is the identity on the $`16`$-fiber), has order $`6`$ modulo $`9`$ and modulo $`7`$, and order $`6`$ on $`\mathbb{Z}/1008`$ where it acts as $`\times353`$. The spatial map $`(a,b)\mapsto(-b,a+b)`$ on $`\mathbb{Z}[\omega]`$ also has order $`6`$ and preserves the $`1008`$-norm (the orbit of $`(24,12)`$). Same order, two arrows. An $`\omega`$-DFT is the spatial kernel, not yet built. Square DFT on Brocard is the $`j=1728`$ radar (Theorem <a href="chapter-02.md#thm:gridT" data-reference-type="ref" data-reference="thm:gridT">91</a>); this torus is the $`j=0`$ radar (Registry <a href="chapter-02.md#res:omega" data-reference-type="ref" data-reference="res:omega">93</a>).*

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

**Computational Result 142** (Registry 141: Eisenstein census). *The ring is $`\mathbb{Z}[\zeta]`$, $`\zeta=e^{\pi i/3}`$, $`N(a,b)=a^2+ab+b^2`$. Units $`C_6`$. $`3`$ ramifies ($`N(1,1)=3`$). $`p\equiv1\pmod3`$ splits; $`p\equiv2\pmod3`$ is inert and is a norm iff its exponent is even. This is the Heegner field $`d=-3`$, $`j=0`$ (Registry <a href="chapter-02.md#res:omega" data-reference-type="ref" data-reference="res:omega">93</a>).*

*Split among the spine: $`7,13,19,31,37,43,73,127`$. Inert anchors: $`41,53,71,83`$. Sandwich $`S(7!)`$ odds split only $`13,19`$; the rest ($`11,17,29,41,71`$) are inert. $`w=1361\equiv2\pmod3`$ is inert and is *not* a hex period, while it has order $`6`$ as a unit of $`\mathbb{Z}/5040`$. Two $`C_6`$s.*

*Hex periods: $`\displaystyle \begin{align*} 5040 &\text{ is not a norm (the $5^1$ block)},\\ 5041=N(71,0) &\text{ is: Brocard is the inert prime on the axis},\\ 1008=N(24,12),\quad 127=N(6,7),\quad 4159=N(57,13),\quad 37=N(3,4). \end{align*}`$ The $`\omega`$-orbit of $`(71,0)`$ is the six axis vectors. $`7!+1`$ is a degenerate hex period (square axis of the $`60^\circ`$ form). $`7!`$ is not.*

*Even perfects: $`P(2)=6`$ is not a norm ($`2^1`$). From $`p=3`$ on, $`P=2^{p-1}M_p`$ has even power of $`2`$ and $`M_p\equiv1\pmod3`$, hence is a norm. $`28=N(4,2)`$, $`8128=N(8,0)N(6,7)`$. Euclid–Euler in this ring, not $`5040`$-specific. $`72`$ and $`96`$ are not norms; $`144=N(12,0)`$ is.*

*$`7!\times5=25200=N(5,0)N(24,12)`$ is a norm (the pentagon squared times the hex torus). Logged, not a $`5040`$ operator.*

</div>

---

**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 4 of 6** · [← Chapter 3](chapter-03.md) · [Chapter 5 →](chapter-05.md)
