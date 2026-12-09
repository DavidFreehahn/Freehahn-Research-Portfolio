**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 5 of 6** · [← Chapter 4](chapter-04.md) · [Chapter 6 →](chapter-06.md)

---

<div id="res:816" class="computation">

**Computational Result 143** (Registry 142: circulation, $`168`$, and the $`816`$ tail). *Digital root is $`n\bmod9`$. A prime $`p>3`$ is coprime to $`9`$, hence a unit: its DR lies in $`(\mathbb{Z}/9\mathbb{Z})^\times=\{1,2,4,5,7,8\}`$, which is the $`C_6`$ $`9`$-clock already in Theorem <a href="chapter-01.md#thm:crt" data-reference-type="ref" data-reference="thm:crt">16</a>. DR $`3,6,9`$ means $`3\mid n`$. The “vortex extinction” in the binary-insertion run is this filter, not an experimental discovery. Count $`140{,}598`$ unverified, logged.*

*$`6\times28=168=24\times7=|\Phi|(A_6^4)`$. Product of the first two even perfects; also the Niemeier $`h=7`$ root count. Two constructions, no map. $`168`$ is not a $`\mathrm{mod}\,1000`$ tail of $`2^{p-1}(2^p-1)`$ for $`p<120`$.*

*Euclid–Euler form (Mersenne or not) $`\displaystyle N(p)=2^{p-1}(2^p-1)\equiv816\pmod{1000} \quad\text{iff}\quad p\equiv9\text{ or }26\pmod{100}`$ ($`p\ge9`$). CRT: $`N\equiv0\pmod8`$ and $`N\equiv66\pmod{125}`$. Verified at $`p=9,26,109,126,209,226`$. $`N(9)=130816`$ and $`2^9-1=511=7\times73`$ is composite, so $`N(9)`$ is *not* a perfect number. $`816=16\times3\times17`$. $`\bmod8`$ vs $`\bmod125=5^3`$ splits a $`2`$-power from a $`5`$-power, analogous to the $`5`$ that blocks $`5040`$ from being a hex period, not identical to gears $`16,9,5,7`$.*

</div>

<div id="cor:n9" class="correction">

**Correction 144** (Registry 143: $`N(9)`$ is not perfect). *Write $`N(p)=2^{p-1}(2^p-1)`$ for the Euclid–Euler *form*, for any odd $`p`$. The Euclid–Euler *theorem* says this is even perfect if and only if $`2^p-1`$ is Mersenne prime. At $`p=9`$, $`\displaystyle 2^9-1=511=7\times73,\qquad N(9)=256\times511=130816.`$ $`130816`$ is not perfect ($`\sigma(130816)\ne 2\cdot130816`$). The $`816`$ tail and the class $`p\equiv9,26\pmod{100}`$ are properties of the form, including composites. Same hygiene as Correction <a href="chapter-03.md#cor:t0notM" data-reference-type="ref" data-reference="cor:t0notM">99</a>: do not call a formula output by the name of the theorem’s conclusion. Even perfects in this range remain $`6,28,496,8128`$ ($`p=2,3,5,7`$).*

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

*Theorem <a href="chapter-01.md#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a> is therefore two identities and an open equality. The $`24`$-cell totient tower (Registry 72) is a census of further matches ($`\varphi(1680)=|W(B_4)|`$, etc.). It does not supply the map. Pull Euler when the ring needs units. Park $`F_4`$ until a map exists.*

</div>

<div id="res:coxeter" class="computation">

**Computational Result 160** (Registry 159: Coxeter degrees). *Degrees $`d_i`$ of a finite Coxeter group are the degrees of a homogeneous invariant basis. $`|W|=\prod d_i`$. Exponents $`e_i=d_i-1`$. Coxeter number $`h=\max d_i`$.*

*$`F_4`$: $`2,6,8,12`$. Product $`1152`$. Exponents $`1,5,7,11`$. $`h=12`$. Euler gears of $`\mathbb{Z}/5040`$: $`\varphi(16),\varphi(9),\varphi(5),\varphi(7)=8,6,4,6`$. Same product, different parts. That is the test that there is no map.*

*$`A_6`$: $`2,3,4,5,6,7`$. Product $`7!`$. Tautology $`|W(A_n)|=(n+1)!`$. Not a discovery. “Every degree divides $`5040`$” holds for $`E_8`$ and $`H_4`$ too — highly composite, not Coxeter.*

*Exponents of $`F_4`$ equal $`(\mathbb{Z}/12\mathbb{Z})^\times`$. That set is also the residue classes of primes $`>3`$, hence of Mersenne exponents after $`3`$. Three constructions of $`\{1,5,7,11\}`$. $`F_4`$ is not required for the prime classes. $`B_4`$ exponents $`\{1,3,5,7\}=(\mathbb{Z}/8)^\times`$; $`E_8`$ exponents $`=(\mathbb{Z}/30)^\times`$. The pattern “exponents $`=(\mathbb{Z}/h)^\times`$” is not universal ($`D_4,H_3,E_6`$ fail).*

*Third $`1152`$: $`|W(A_3)\times W(B_3)|=24\times48`$, the occupancy shape on $`72\times70`$. Another construction, no map.*

</div>

<div id="res:occupancy" class="computation">

**Computational Result 161** (Registry 109: occupancy; tiling claims fail). *The unit group $`(\mathbb{Z}/5040)^\times`$ has order $`\varphi(5040)=1152`$ (Theorem <a href="chapter-01.md#thm:totient" data-reference-type="ref" data-reference="thm:totient">14</a>). On the $`72\times70`$ torus the $`1152`$ units occupy a $`24\times48`$ mosaic, not a $`16\times72`$ tiling: $`16\times72=1152`$ is a factorization of $`\varphi`$, not a covering of $`5040`$ ($`16\nmid5040`$). After the $`11`$-gear, $`11520=\varphi(55440)`$ does not tile as $`160\times72`$ either ($`160\nmid55440`$); occupancy on width $`72`$ is $`24\times480`$. Both tiling claims are refuted by occupancy. The $`24`$ is $`4!`$, the rotation-side stabilizer already in the $`F_4`$ tower.*

</div>

## Cell incidence

Ring: $`\mathbb{Z}`$. Completes the picture of Theorem <a href="chapter-01.md#thm:corner" data-reference-type="ref" data-reference="thm:corner">5</a> and Registry <a href="chapter-03.md#res:17cell" data-reference-type="ref" data-reference="res:17cell">123</a>: which corners share which vertices.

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

*Pairwise intersections: $`11\cap29=\{41\}`$, $`11\cap41=\{41,53\}`$, $`29\cap41=\{41,71\}`$, $`11\cap29\cap41=\{41\}`$. Hub $`41`$ sits in all three offset-cells. The $`17`$-cell uses the same offsets and is entirely prime (Registry <a href="chapter-03.md#res:17cell" data-reference-type="ref" data-reference="res:17cell">123</a>), but $`47`$ is supersingular and not in $`S(7!)`$, so $`17`$ is Heegner/Fermat and not a fourth origin. Additive structure of the parallelogram: $`12+30=42`$.*

</div>

## The sandwich operator

Ring: $`\mathbb{Z}`$. Twin-pivots of Registry <a href="chapter-02.md#res:brocardpivot" data-reference-type="ref" data-reference="res:brocardpivot">90</a> are the special case $`N=5040`$; the operator is defined for every $`N`$.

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

Ring: $`\mathbb{Z}/5040`$. The operator $`w=1361`$ is Registry <a href="chapter-02.md#res:omega" data-reference-type="ref" data-reference="res:omega">93</a> / Open Problem <a href="chapter-03.md#op:c6" data-reference-type="ref" data-reference="op:c6">105</a>; the identities below layer Fermat and Mills onto that existing unit.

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

Ring: $`\mathbb{Z}`$ and imaginary quadratic orders. Extends Cited Theorems <a href="chapter-01.md#cited:rab" data-reference-type="ref" data-reference="cited:rab">24</a>, <a href="chapter-02.md#cited:heegner" data-reference-type="ref" data-reference="cited:heegner">51</a> and Correction <a href="chapter-03.md#cor:f81" data-reference-type="ref" data-reference="cor:f81">100</a>.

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

**Correction 173** (Registry 126: Correction 82 stands). *$`f(81)=163\cdot41`$ remains the identity $`f((4c-1-1)/2)=c(4c-1)`$ for every quadratic $`n^2+n+c`$. It is not $`163`$-discovery. $`5040\equiv-13\pmod{163}`$ is a remainder. The framework inherits Euler’s $`163`$, which is classical throughout (Correction <a href="chapter-03.md#cor:f81" data-reference-type="ref" data-reference="cor:f81">100</a>).*

</div>

The cited Monster bridge is unchanged: $`41`$-cell $`\to-163\to`$ class number $`1\to j\in\mathbb{Z}\to j`$-function $`\to\mathbb{M}`$, each link a theorem. That is contact at the hub, not a new moonshine proof.

---

**[Research record](../README.md) › [Part 1: Foundations](README.md) › Chapter 5 of 6** · [← Chapter 4](chapter-04.md) · [Chapter 6 →](chapter-06.md)
