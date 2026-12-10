**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 14 of 19** · [← Chapter 13](chapter-13.md) · [Chapter 15 →](chapter-15.md)

---

## 49. Supplement, 17 October 2026: the open problems, seen together

D. F. asked to step back and look at every open problem at once, in case one crosses over to another. This supplement lists them by cluster, records three crossings, and closes two lattice items. In short:
- **Open 17.6 is a Brocard-type problem.** The distance from $`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ to the next square is a square exactly when $`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ has a divisor very close to its square root. Brocard asks the same of $`n!`$, with a far narrower window. One divisor-counting model fits both stops (Logged 49.1).
- **The 5040 twists of no. 9 are the class $`2B`$ of $`J_2.2`$, twice** (Proposition 49.2). This closes Open 41.5(5); the $`7!`$ is $`|J_2|=5!\cdot7!`$, with no connection to Brocard's $`7!`$.
- **No $`\sqrt{-7}`$ structure on the Leech lattice reaches the primes 11 and 23** (Corollary 49.4). This closes Open 39.11(3).
- **Residue classes cannot decide Open 48.5(b).** The parity of $`\nu_2(n!)`$ is $`n`$ plus the Thue–Morse sequence, which is not periodic modulo anything (Remark 49.3).
- **An external gap review (Review 49.6)** proposed seven forward paths. None is both new and workable; two of the checks behind that verdict are recorded as 49.7 and 49.8.
- The central problems (7.3, 45.8, 48.5, the case $`j=1`$, the $`[72,36,16]`$ code) are unchanged. Open 49.5 lists the quick wins left.

Programs: `research/brocard/square_distance_model.py`, `research/nebe72/f7codes/twist9_centralizer.py` and `research/brocard/review_49_6_checks.py` (standard library; logs beside them).

### Part A. The open problems, by cluster

| Cluster | Open items | What kind of problem |
|---|---|---|
| Brocard, the core | 7.3 (Brocard itself); 45.8 $`=`$ 47.2 ($`g_n<G_n`$); 46.6 $`=`$ 48.5(a)–(c); the case $`j=1`$ | 45.8 needs a regulator or class-number bound no known method gives. 48.5 needs (a) primes in short intervals, (b) digit sums in many bases, (c) Legendre symbols of factorials. $`j=1`$ is untouched |
| Brocard, around it | 17.6 (see 49.1); 43.10(1), 44.8(2), 44.8(3) (read Naciri 2025 and Matson 2017); 44.8(1) (searching further) | Reading. A further search buys little (45.6) |
| Lattices, construction | 29.5 (a symmetric $`\Lambda'`$, its generator matrix over $`\mathbb Z[\alpha]`$, rank 216) | Explicit construction |
| Lattices, identification | 36.8 ($`P_b\otimes A_6`$, rank 18); 39.11(1) (two extremal rank-32 lattices); 41.5(1), 41.5(3) (Harada–Östergård, Niemeier types); 41.5(5) (the 5040 twists; closed by 49.2) | Lookups and isometry tests |
| Lattices, reach | 39.11(3) (primes 11, 23; closed by 49.4); 40.6(2) (codes at $`\sqrt{-7}`$); 41.5(2) (the same over $`\mathbb Z[\omega]`$) | Literature, and a finite code classification |
| Codes | 31.5, 32.6 (a $`[72,36,16]`$ code) | A famous open problem; 32.6 lists routes that avoid brute force |
| Applications, process | 33.3 (decoder); 42.8(2) (claims index for numbers); 42.8(3) (signal decay); the human check of 46.3 | Engineering and review |

### Part B. Three crossings

**Logged 49.1 (Open 17.6 and Brocard are one kind of problem).** Let $`L=\mathop{\mathrm{lcm}}\nolimits (1..n)`$ and $`a=\lceil\sqrt L\rceil`$.
- **The reformulation.** $`a^2-L=b^2`$ if and only if $`L=xy`$ with $`x\le y`$, both even, and $`(x+y)/2=a`$. Since $`(x+y)/2-\sqrt L=(\sqrt L-x)^2/(2x)`$, this asks for a divisor $`x`$ of $`L`$ within about $`\sqrt{2f}\,L^{1/4}`$ of $`\sqrt L`$, where $`f=a-\sqrt L`$. Brocard's $`n!=x(x+2)`$ asks for a divisor of $`n!`$ within about $`1`$ of $`\sqrt{n!}`$.
- **The model.** The logarithms of the divisors of $`N`$ are roughly Gaussian. Their mean is $`\ln\sqrt N`$ and their variance is $`\sum(\ln p)^2k(k+2)/12`$ over $`p^k\,\|\,N`$. The expected number of hits is the density at the centre, times the width of the window in log scale, times the share of divisor pairs that are both even.
- **The numbers.**
  - Of the 16 jumps of $`L`$ up to $`36`$, 14 give a square, against 8.2 expected by the model.
  - After $`36`$ the model expects $`0.76`$ hits on $`37`$–$`60`$, $`0.11`$ on $`61`$–$`100`$, and $`0.002`$ on $`101`$–$`4000`$. There are none.
  - The same model for Brocard expects $`0.34`$, $`0.23`$ and $`0.11`$ solutions at $`n=4,5,7`$, and $`0.13`$ for all $`n\ge8`$ together.
- **Reading.**
  - The stop is where the divisor count, growing like $`2^{\pi(n)}`$, falls behind the window, which shrinks like $`L^{-1/4}\approx e^{-n/4}`$. So no local rule at $`37`$ is expected; that answers the question 17.6 asked, heuristically.
  - The model underestimates small $`n`$ by a factor of about $`1.7`$. Scaled up, it still expects only about $`1.5`$ hits after $`36`$, almost all before $`60`$. So the stop at $`36`$ is unremarkable rather than forced, and a hit beyond $`100`$ would be a genuine surprise.
  - The three Brocard solutions followed by none are the same phenomenon with a far narrower window.
- **Grade.** Logged (heuristic). A proof would be of the same kind as a proof of Brocard, and none is expected.

**Proposition 49.2 (the 5040 twists of no. 9 are the class $`2B`$ of $`J_2.2`$, twice).** Let $`c`$ be a twist of structure no. 9. Conjugation by $`c`$ induces on $`J_2.2`$ the conjugation by an involution $`\bar\tau`$ of class $`2B`$. The map $`c\mapsto\bar\tau`$ is two-to-one, with $`c`$ and $`-c`$ giving the same $`\bar\tau`$. So the $`5040`$ twists are $`2\times2520`$, one pair for each of the $`2520`$ involutions of class $`2B`$.

*Proof.*
- **Setting.** By Nebe's Table 1 (quoted in Supplement 28), $`\mathrm{Aut}_{\mathbb Z[\alpha]}(\text{no. }9)=2.J_2.2`$, whose quotient by its centre $`\{\pm1\}`$ is $`J_2.2=\mathrm{Aut}(J_2)`$ (Cited).
- **An involution $`\bar\tau`$.** The twist $`c`$ normalizes $`2.J_2.2`$, so conjugation by $`c`$ induces an automorphism of $`J_2.2`$. Since $`J_2`$ is simple with outer automorphism group of order $`2`$, $`J_2.2`$ is complete. So that automorphism is conjugation by a unique $`\bar\tau\in J_2.2`$. Since $`c^2=1`$, $`\bar\tau^2=1`$, and $`\bar\tau\ne1`$ because $`C(c)`$ is not the whole group.
- **Its centralizer.** Let $`\tilde C`$ be the preimage of $`C_{J_2.2}(\bar\tau)`$. On $`\tilde C`$, $`g\mapsto cgc^{-1}g^{-1}\in\{\pm1\}`$ is a homomorphism with kernel $`C(c)`$. So $`|C(c)|`$ is $`|\tilde C|`$ or $`|\tilde C|/2`$, that is, $`|C_{J_2.2}(\bar\tau)|\in\{240,480\}`$, since $`|C(c)|=480`$ (41.4).
- **The class.** The involutions of $`J_2.2`$ have centralizer orders $`3840`$ ($`2A`$), $`480`$ ($`2B`$) and $`672`$ ($`2C`$, outer) (ATLAS, Cited). Only $`2B`$ fits, with $`|C_{J_2.2}(\bar\tau)|=480`$, so $`C(c)`$ has index $`2`$ in $`\tilde C`$.
- **The count.** The twists form one class of $`5040`$ elements (41.4), and $`c\mapsto\bar\tau`$ commutes with conjugation. So its image is the whole class $`2B`$, with $`1209600/480=2520`$ elements, and each fibre has $`5040/2520=2`$ elements: $`c`$ and $`-c`$. □

- **Checked.** `research/nebe72/f7codes/twist9_centralizer.py` builds $`C(c)`$ as the automorphism group of the Paley code (order $`480`$, centre $`\{\pm1\}`$, derived subgroup $`2\times A_5`$). The element orders of $`C(c)/\{\pm1\}`$ are those of $`2\times S_5`$, an index-2 subgroup of order $`240`$ in $`C_{J_2.2}(2B)`$, as the proof requires.
- **Where $`7!`$ comes from.** $`|J_2|=604800=5!\cdot7!`$, and $`2520=|J_2|/240`$. So $`5040=2\,|J_2|/|C_{J_2}(2B)|`$. The $`7!`$ is this arithmetic.
- **What it answers.** Open 41.5(5), and the question 41.6 left: the twist class is the class $`2B`$ of $`J_2.2`$, doubled by the sign. It is not a class of size $`5040`$ inside $`J_2.2`$, and it has no relation to the $`2{\cdot}A_7`$ of no. 8, which belongs to a different structure. No mechanism connects this $`7!`$ with Brocard's $`7!+1=71^2`$.
- **Grade.** Proposition, given Nebe's group (Cited) and the ATLAS centralizer orders (Cited). The check is exploration.

**Remark 49.3 (residue classes cannot decide Open 48.5(b)).**
- **The parity.** $`\nu_2(n!)=n-s_2(n)`$, where $`s_2`$ is the binary digit sum. So its parity is $`n+t(n)\bmod2`$, where $`t`$ is the Thue–Morse sequence. That is not eventually periodic modulo any fixed modulus.
- **In general.** $`\nu_p(n!)=(n-s_p(n))/(p-1)`$ depends on all the base-$`p`$ digits of $`n`$.
- **Consequence.** The framework's modular tools ($`\mathbb Z/5040\mathbb Z`$, the classes modulo $`210`$ and $`630`$, the Chinese remainder theorem) cannot settle 48.5(b).
- **What it really is.** A question about the joint distribution of digit sums in several bases: Gelfond (1968), and the joint distribution of $`q`$-additive functions that Berend–Kolesnik (2007) build on. Open 48.5(b) needs that uniformity while the number of bases grows with $`n`$. No known result gives it.
- **Grade.** Remark; the parity identity is exact.

**Already crossed; nothing new.**
- **Størmer–Lehmer and Brocard** (7.27–7.32, 17.1, 45.2). A Brocard solution gives the consecutive smooth pair $`((m-1)/2,(m+1)/2)`$: for $`n=7`$ it is $`(35,36)`$. The prime $`71`$ is in Theorem 17.1's list because $`71^2-1=7!`$. So the record's starting point, $`71^2\equiv1\pmod{5040}`$, and the Brocard–Pell work are one equation.
- **Genus theory (47) and Nebe's classification.** This is an analogy only. Definite lattices have mass formulas that count the classes in a genus. For the indefinite forms of discriminant $`4K_n`$, the zeta function gives only $`h^+R^+`$, and that is why 45.8 is hard. No method transfers.

### Part C. Two closures, and the quick wins left

**Corollary 49.4 (Open 39.11(3) closes in the negative).** No Hermitian $`\mathbb Z[\alpha]`$-structure on the Leech lattice has a symmetry, linear or a twist, of order $`11`$ or $`23`$.

*Proof.*
- **The nine orders.** Every such structure is one of Nebe's nine. Their groups (28, 41.4) have orders:
  - $`15600=2^43\cdot5^213`$ (no. 1);
  - $`5760=2^73^25`$ (no. 2);
  - $`4368=2^43\cdot7\cdot13`$ (no. 3);
  - $`14400=2^63^25^2`$ (nos. 4, 5);
  - $`13824=2^93^3`$ (no. 6);
  - $`7056=2^43^27^2`$ (no. 7);
  - $`846720=2^73^35\cdot7^2`$ (no. 8);
  - $`2419200=2^93^35^27`$ (no. 9).
- **None reaches them.** No order is divisible by $`11`$ or $`23`$. A twist enlarges the group by a factor $`2`$ only.
- **For $`23`$, a reason independent of the table.** An element of order $`23`$ in $`\mathrm{GL}_{12}(\mathbb Q(\sqrt{-7}))`$ would need an eigenvalue $`\zeta_{23}`$. Its degree over $`\mathbb Q(\sqrt{-7})`$ is $`22>12`$, because the only quadratic subfield of $`\mathbb Q(\zeta_{23})`$ is $`\mathbb Q(\sqrt{-23})`$. □

- **Reading.** Every element of order $`11`$ or $`23`$ in $`\mathrm{Co}_0`$ is conjugate into $`M_{24}`$, the symmetry of the Golay-code picture, and none of them respects a $`\sqrt{-7}`$ structure. No choice of $`s`$ changes that. Reaching them would take a Hermitian structure over another ring, one in which $`\zeta_{11}`$ or $`\zeta_{23}`$ has small degree, such as $`\mathbb Q(\sqrt{-11})`$ or $`\mathbb Q(\sqrt{-23})`$. Whether the Leech lattice carries such structures with those symmetries is not addressed here.
- **Grade.** Corollary of Nebe's table (Cited) and an elementary degree count. With 49.2 it closes 39.11(3) and 41.5(5).

**Open 49.5 (quick wins left).**
1. **36.8.** Look up the rank-18 lattice (determinant $`7^3`$, minimum $`4`$, kissing number $`5418`$) in the Nebe–Sloane catalogue.
2. **43.10(1), 44.8(2).** Read Naciri (2025) and Matson (2017).
3. **46.3.** The human check.
4. **The ring question of 49.4.** Does the Leech lattice carry Hermitian structures over the integers of $`\mathbb Q(\sqrt{-11})`$ or $`\mathbb Q(\sqrt{-23})`$ whose symmetries contain elements of order $`11`$ or $`23`$, and do they have an octonionic description like Wilson's $`s`$? This is a literature question first, and not quick.

### Part D. An external gap review, read against the record

**Review 49.6 (17 October 2026).** D. F. supplied a review of Masters 11 and 12 by another AI system. It names four gaps and proposes seven forward paths. Each claim was checked against the record.
- **The status lines are mostly right.**
- **No forward path is both new and workable.** Two are already in the record and do not suffice. Three fail for reasons given below. Two are too vague to test.

| Proposed path | Verdict | Why |
|---|---|---|
| Linear forms in logarithms (Baker, Shorey–Tijdeman) on $`n!=P_k(u)`$ | In the record already; insufficient (7.27) | The primes of $`n!`$ grow with $`n`$, so this is not an $`S`$-unit equation for a fixed $`S`$. Shorey–Tijdeman gives only $`P(4u^2-1)\gg\log\log u`$. |
| 2-adic and 3-adic congruences on $`u`$, modulo $`3^m`$ for large $`m`$ | Fails (45.1) | For a fixed modulus $`M`$ and large $`n`$, $`M\mid n!`$, and $`u\equiv1\pmod M`$ gives $`P_k(u)\equiv0`$. No fixed modulus excludes a large $`n`$. Moduli that grow with $`n`$ are the sieve of 44: a computation, not an asymptotic argument. |
| A reduction homomorphism $`\mathbb Z[\sqrt{n!}]\to\mathbb Z/5040\mathbb Z`$ | Exists, and sees nothing (49.7) | It is the same map for every $`n\ge7`$. |
| Heegner discriminants, CM lifts of modular curves | Too vague to test | $`\mathbb Q(\sqrt{K_n})`$ is real quadratic, not CM, and no map is named. |
| Character degrees of $`W(F_4)`$ from Dirichlet characters | Fails (49.8) | Dirichlet characters are linear; $`W(F_4)`$ has only 4 linear characters. |
| Leech constructions as modules whose prime norms reflect factorial valuations | Too vague to test | No ring and no map is named. |
| Bounds for $`L(1,\chi_D)`$, $`D=4K_n`$, to force the genus structure | In the record already; insufficient (45.8, 47.4) | An upper bound on $`L(1,\chi_D)`$ bounds $`h^+R^+`$ from above. 45.8 needs $`R^+`$ large, which is the split between $`h^+`$ and $`R^+`$, and the zeta function does not see the split. Genus theory already fixes the factor $`2^{\mu-1}`$; the open part is $`g_n`$. |

**Proposition 49.7 (reduction modulo 5040 sees no $`n`$).**
- **Statement.** Let $`n\ge7`$. The ring homomorphisms $`\mathbb Z[\sqrt{n!}]\to\mathbb Z/5040\mathbb Z`$ are exactly the maps $`\sqrt{n!}\mapsto t`$ with $`420\mid t`$. There are 12 of them, and they are the same for every $`n`$. A Brocard unit $`m+\sqrt{n!}`$ maps to $`m+t`$, where $`m`$ is one of the 32 square roots of $`1`$ modulo $`5040`$; $`71`$ is one of them. To such a map every $`n\ge7`$ looks like $`n=7`$.
- *Proof.* A homomorphism is fixed by the image $`t`$ of $`\sqrt{n!}`$. It must satisfy $`t^2\equiv n!\equiv0\pmod{5040}`$. Since $`5040=2^4\cdot3^2\cdot5\cdot7`$, this means $`2^2\cdot3\cdot5\cdot7=420`$ divides $`t`$. Then $`m^2=n!+1\equiv1`$. □
- **Reading.** This is 45.1(2) in the language of rings. The bridge the review asks for exists, but it carries only the solution at $`7`$.
- **Checked.** Both counts by enumeration, in `research/brocard/review_49_6_checks.py`.

**Remark 49.8 (no character-table bridge for $`\varphi(5040)=|W(F_4)|`$).**
- **The two groups.** $`(\mathbb Z/5040\mathbb Z)^\times`$ is abelian, with $`1152`$ linear characters and $`1152`$ classes. $`W(F_4)`$ has a derived subgroup of order $`288`$, so only $`4`$ linear characters. It has $`25`$ classes and element orders $`1,2,3,4,6,8,12`$.
- **Why there is no bridge.** Dirichlet characters are all linear, so they cannot produce the degrees $`2`$–$`16`$ of $`W(F_4)`$. The groups share only their order, as Correction 20.2 found.
- **Checked.** By generating $`W(F_4)`$ from its simple reflections (the same program).

**Corrections to the review's text.**
- **"Conductor index $`k`$".** Theorem 46.3 restricts the exponent of the unit ($`m+S_n\sqrt{K_n}=\eta^j`$). The record keeps that apart from the conductor ("cond $`k`$", Section 8 and 9.10).
- **"Type C, $`3\le k\le(n+2)/4`$, lacks an obstruction for large $`n`$."** For $`n\ge2\cdot10^6`$, which covers all of the open range, 46.3 leaves only $`k\in\{3,6\}`$. That is two fixed equations, not a range.
- **"No solution for $`8\le n\le10^{15}`$" from Epstein–Glickman and the hunter.** The hunter covers $`n\le10^9`$ and the window $`[10^{15}-10^6,10^{15}+10^8)`$. With Epstein–Glickman, there is none below $`10^{15}+10^8`$.
- **"1001 as the base-10 pattern $`10^6-1`$."** In fact $`1001=10^3+1`$, which divides $`10^6-1`$ (Identity 9.11).
- **Omitted.** The lattice track's open items, the $`[72,36,16]`$ code and the split of Open 48.5. The review also predates the closures of 49.2 and 49.4.

### Grade and scope
- **Grades.**
  - 49.1 is Logged (heuristic).
  - 49.2 is a Proposition, given Nebe's group and the ATLAS (Cited).
  - 49.3 is a Remark, exact.
  - 49.4 is a Corollary.
  - 49.5 is Open.
  - Review 49.6 is a review. 49.7 is a Proposition and 49.8 a Remark, both exact and checked.
- **New here, as far as we know:**
  - reading Open 17.6 as a divisor-near-the-root problem, with one model for it and Brocard;
  - the identification of the 5040 twists of no. 9 with the class $`2B`$ of $`J_2.2`$;
  - the closure of 39.11(3).
- **Not new.**
  - The heuristic that $`n!+1`$ is a square with probability about $`1/\sqrt{n!}`$.
  - Fermat's reading of $`N=a^2-b^2`$.
  - Legendre's formula.
  - The digit-sum literature.
  - The ATLAS data and Nebe's table.
- **For the framework.**
  - Stepping back joined one stray item, 17.6, to the main Brocard line.
  - It explained one coincidence, 41.6, and closed two lattice items, 39.11(3) and 41.5(5).
  - It confirms that the hard core is a few problems of known kinds: regulators (45.8), short intervals and digit sums (48.5), and the $`[72,36,16]`$ code. None of the framework's own tools reaches them yet.

---

## 50. Supplement, 18 October 2026: structure no. 7 and the K3 surfaces with a symmetry of order 7

Open 36.8 asked to identify $`\Lambda_-=P_b\otimes A_6`$. That is the rank-18 part of $`\Lambda_{\mathbb O}`$ on which structures no. 7 and no. 8 are Galois conjugate. A discussion of "twists" on K3 surfaces, raised by D. F. on 17 October, pointed to where it lives. In short:
- **$`\Lambda_-`$ is a K3 lattice.** It is isometric to $`\Omega_7(-1)`$, the lattice moved by a symplectic automorphism of order 7 of a K3 surface (Garbagnati–Sarti). The certificate contains the isometry explicitly. This closes the first half of Open 36.8.
- **The symmetry behind it is the octonion index shift.** $`g:i_t\mapsto i_{t+1}`$ fixes $`s`$. On $`\Lambda_{\mathbb O}`$ it has frame shape $`1^37^3`$, the order-7 type that occurs on K3 surfaces: it fixes $`\Lambda_+`$ and moves $`\Lambda_-`$. On $`\Lambda_-`$, structure no. 8 is multiplication by the Gauss period $`g^3+g^5+g^6`$, and no. 7 by $`g+g^2+g^4`$.
- **Every twist of no. 7 inverts $`g`$.** All 392 twists are found explicitly, confirming the count $`196+196`$ of 41.4 by a second method. The two classes act alike on $`\Lambda_-`$ and differ on the Barnes part $`\Lambda_+`$.
- **The K3 side.** No symplectic automorphism of a K3 surface can invert one of order 7 (Mukai, and the classes of $`M_{23}`$). So the counterpart of a twist is not symplectic. The Klein quartic K3 surface carries the whole configuration, with complex conjugation in the role of $`\sigma`$.

Certificate: `scripts/k3_order7.py` (standard library, exact, about 30 seconds, 31 checks). Exploration: `research/nebe72/k3/`.

### Part A. The order-7 symmetry

**Proposition 50.1.** Let $`g`$ be the index shift $`i_t\mapsto i_{t+1}`$ and $`d`$ the doubling $`i_t\mapsto i_{2t}`$, with indices mod 7.
1. $`g`$ and $`d`$ are automorphisms of the octonion algebra. They fix $`s`$, map $`L`$ onto $`L`$, and generate $`\langle g,d\rangle\cong7{:}3`$.
2. On $`V_-`$ (the $`A_6`$ of 36.3), $`R_s=g^3+g^5+g^6`$ and $`L_s=g+g^2+g^4`$.
3. Applied in every slot, $`g`$ and $`d`$ preserve $`\Lambda_{\mathbb O}`$ and commute with $`L_s`$ and $`R_s`$. So they lie in the symmetry groups of both structure no. 7 and structure no. 8.
4. $`\mathop{\mathrm{tr}}\nolimits g^k=3`$ on $`\Lambda_{\mathbb O}`$ for $`k=1,\dots,6`$. So the characteristic polynomial is $`(x-1)^6\Phi_7(x)^3`$, and the frame shape is $`1^37^3`$.
5. The fixed lattice of $`g`$ is $`\Lambda_+`$ (rank 6, determinant $`7^3`$). The lattice it moves, the kernel of $`1+g+\cdots+g^6`$, is $`\Lambda_-`$ (rank 18, determinant $`7^3`$).

*Proof.* Every item is an exact computation in the certificate. For 2: $`V_-\otimes\mathbb Q`$ is a one-dimensional $`\mathbb Q(\zeta_7)`$-space on which $`g`$ acts as $`\zeta_7`$. $`R_s`$ commutes with $`g`$ and satisfies $`x^2+x+2=0`$, so it is one of the two Gauss periods; the computation says which. □

- **Two notes.**
  - The frame shape $`1^37^3`$ is that of a permutation of cycle type $`1^37^3`$ in $`M_{24}`$. It is the order-7 class of $`\mathrm{Co}_0`$ with a rank-6 fixed lattice; the other class, $`1^{-4}7^4`$, fixes nothing.
  - The order-7 elements of the PSL$`_2(7)`$ factor (the Barnes side) are of that other kind (50.4 of the certificate: trace $`-4`$, no fixed vectors). So among the order-7 symmetries of no. 7, the octonionic one is the one with a fixed lattice.
- **Reading.** Corollary 36.6 said that no. 7 is no. 8 with the Galois twist applied on $`\Lambda_-`$. In terms of $`g`$, the two structures on $`\Lambda_-`$ are the two Gauss periods of one automorphism of order 7: $`g`$ and $`g^{-1}`$ give the two structures.

### Part B. Open 36.8: $`\Lambda_-`$ is $`\Omega_7`$

**Theorem 50.2.** $`\Lambda_-\cong\Omega_7(-1)`$. Here $`\Omega_7`$ is the coinvariant lattice of a symplectic automorphism of order 7 of a K3 surface: the orthogonal complement of the invariant lattice in $`H^2(X,\mathbb Z)`$.

*Proof.* Garbagnati and Sarti (*J. Algebra* 318, 2007, Prop. 4.6) give $`\Omega_7`$ as a negative definite lattice of rank 18 with Gram matrix $`M_{GS}`$ in their basis $`b_1,\dots,b_{18}`$ (Cited, as printed). Its discriminant is $`7^3`$, and its discriminant form is $`(\mathbb Z_7(4/7))^{\oplus3}`$. The certificate gives 18 vectors of $`\Lambda_-`$ with Gram matrix $`-M_{GS}`$. Since $`\det M_{GS}=343=\det\Lambda_-`$, they are a basis of $`\Lambda_-`$. □

- **How it was found.**
  - A lattice-reduction (LLL) basis of each lattice consists of 18 vectors of norm 4.
  - Both lattices have exactly 5418 vectors of norm 4 and 133056 of norm 6.
  - A backtracking search over the minimal vectors then matched the two bases.
  - The certificate checks only the result: membership, the Gram matrix, and the determinant.
- **What it adds.**
  - **An octonionic model of $`\Omega_7`$.** $`\Omega_7(-1)`$ is the part of Wilson's Leech lattice moved by the octonion index shift, that is, $`P_b\otimes_{\mathbb Z[\alpha]}A_6`$. There $`A_6`$ is $`\mathbb Z[\zeta_7]`$ with its trace form, which matches Garbagnati–Sarti's description of $`\Omega_7`$ as a $`\mathbb Z[\zeta_7]`$-lattice of rank 3.
  - **Its kissing number.** $`\Omega_7`$ has $`5418`$ vectors of norm $`-4`$ and no roots.
- **Open.** The second half of Open 36.8 is unchanged: whether this split explains the norm-6 count of no. 7 from that of no. 8.

### Part C. The twists of no. 7

**Proposition 50.3.**
1. **$`\tau`$ and $`\sigma`$.** The map $`\tau`$ of 38.1 inverts $`g`$, commutes with $`d`$, and turns $`L_s`$ into $`L_{\bar s}`$ as well as $`R_s`$ into $`R_{\bar s}`$. So $`\sigma=\kappa\otimes\tau`$ (38.3) is a twist of structure no. 7 as well as of no. 8, and $`\sigma g\sigma=g^{-1}`$.
2. **The group.** $`\mathrm{Aut}_{\mathbb Z[\alpha]}(\text{no. }7)=\pm\mathrm{PSL}_2(7)\times\langle g,d\rangle`$: the PSL$`_2(7)`$ acts on the Barnes side, and the 7056 elements are distinct and preserve the structure. The order $`7056`$ is Nebe's (Cited).
3. **All the twists.** The twists of no. 7 are the 392 maps $`\sigma pf`$. Here $`p`$ runs over the 56 Barnes-side elements with $`(\sigma p)^2=1`$, and $`f`$ over the seven powers of $`g`$.
   - They form two classes of 196 under conjugation, which confirms 41.4 by a second method.
   - Every one of them inverts $`g`$.
   - Every one is also a twist of no. 8.
4. **What they fix.** Each twist fixes a lattice of rank 12 and determinant $`2^{12}`$, the $`\sqrt2\,D_{12}^+`$ of 40.1(5). The part fixed by $`g`$ as well has rank 3. Its determinant is $`392`$ in $`\sigma`$'s class and $`56`$ in the other, so the two classes are not conjugate.

*Proof.*
- **The factorization.** $`\sigma`$ normalizes both factors: $`\kappa\,\mathrm{PSL}_2(7)\,\kappa=\mathrm{PSL}_2(7)`$, and $`\tau\langle g,d\rangle\tau=\langle g,d\rangle`$. For $`a=pf`$,
```math
(\sigma pf)^2=(\sigma p\sigma p)(\sigma f\sigma f).
```
  The first factor lies on the Barnes side and the second on the octonion side. These commute and meet only in $`1`$: a common element would be a scalar $`\pm1`$, and $`-1\notin\langle g,d\rangle`$. So $`\sigma pf`$ is an involution exactly when both factors are $`1`$.
- **The rest is computed.** The certificate finds the 56 and the 7 and checks every twist. It also computes the classes as orbits under generators of $`\mathrm{Aut}(\text{no. }7)`$, and finds the fixed lattices.
- **Why every twist inverts $`g`$, without computation.**
  - $`\langle g\rangle`$ is the only normal subgroup of order 7 of $`\pm\mathrm{PSL}_2(7)\times7{:}3`$, so every twist normalizes it.
  - A twist is antilinear, so it exchanges the two Gauss periods. Hence $`cgc=g^k`$ with $`k`$ a non-residue mod 7.
  - $`c^2=1`$ forces $`k^2\equiv1`$. So $`k=-1`$. □

- **The double twist.**
  - **Where they agree.** Both classes have octonion part a power of $`g`$, so on $`\Lambda_-=\Omega_7(-1)`$ they act alike, as inversions of $`g`$.
  - **Where they differ.** On the Barnes part $`\Lambda_+`$ they cut out real forms of determinant $`392`$ and $`56`$.
  - **Not settled here.** Which class is the $`D_{12}^+`$ row of 41.4's table and which is the $`D_{12}^-`$ row. *(Settled by Theorem 52.1: $`\sigma`$'s class is the $`D_{12}^-`$ row, the other the $`D_{12}^+`$ row.)*

### Part D. The K3 reading

**Corollary 50.4.**
1. **The automorphism and the lattice.** $`\Lambda_-`$ is $`\Omega_7(-1)`$, the lattice moved by a symplectic automorphism $`\varphi`$ of order 7 (50.2). $`g`$ moves it without fixed vectors, as $`\varphi`$ moves $`\Omega_7`$.
   - **Not checked here.** That $`g`$ corresponds to $`\varphi`$ itself, that is, that the isometry can be chosen to carry $`g`$ to $`\varphi^*`$, is expected from the K3–Conway correspondence for elements of $`M_{23}`$ (Kondo; Huybrechts). It is Open 50.6(4). *(Proved in Theorem 51.1, for every K3 surface with a symplectic automorphism of order 7.)*
   - **Where that would lead.** $`\langle g,d\rangle=7{:}3`$ would then correspond to a symplectic $`7{:}3`$, one of the groups on Mukai's list, inside $`\mathrm{PSL}_2(7)`$. *(It does: Corollary 51.3(2).)*
2. **The two structures.** They are the two $`\mathbb Z[\alpha]`$-structures that $`\varphi`$ gives $`\Omega_7`$, through $`\varphi+\varphi^2+\varphi^4`$ or through $`\varphi^3+\varphi^5+\varphi^6`$. They are exchanged by anything that inverts $`\varphi`$.
3. **No symplectic inversion.** No K3 surface has a symplectic automorphism $`\iota`$ of finite order with $`\iota\varphi\iota^{-1}=\varphi^{-1}`$.
   - The group $`\langle\varphi,\iota\rangle`$ would be a finite group of symplectic automorphisms, so by Mukai it embeds in $`M_{23}`$ (Cited).
   - In $`M_{23}`$ no element of order 7 is conjugate to its inverse: the classes $`7A`$ and $`7B`$ are inverse to each other (ATLAS, Cited).
   - So the counterpart of a twist is not symplectic.
4. **The same on the lattice side.** $`\langle g,d,\sigma\rangle=7{:}6`$ fixes only a rank-3 sublattice of $`\Lambda_{\mathbb O}`$. Groups that come from symmetries of K3 surfaces in this way fix rank at least 4 (Gaberdiel–Hohenegger–Volpato; Huybrechts 2016, Cited).

- **Grade.**
  - **Item 1.** Proved for the lattices (50.2); for the action, open (50.6(4)).
  - **Items 2 and 4.** They rest on 50.1–50.3 and the citations. Item 2 reads the structures through $`\varphi`$, so it assumes the correspondence of item 1, which Theorem 51.1 now proves.
  - **Item 3.** Classical, given Mukai and the ATLAS.

**Remark 50.5 (the Klein quartic K3 surface).** Let $`X:\ x^3y+y^3z+z^3x+w^4=0`$, Mukai's example of a K3 surface with a symplectic $`\mathrm{PSL}_2(7)`$.
- **A symplectic $`7{:}3`$.**
  - $`\varphi=\mathop{\mathrm{diag}}\nolimits (\zeta,\zeta^4,\zeta^2,1)`$, with $`\zeta=e^{2\pi i/7}`$, preserves every monomial and has determinant 1. So it is a symplectic automorphism of order 7.
  - The cyclic permutation $`\psi`$ of $`x,y,z`$ is symplectic too, and $`\psi\varphi\psi^{-1}=\varphi^2`$.
- **The antiholomorphic involutions.**
  - The coefficients are real, so complex conjugation $`c`$ is an antiholomorphic involution of $`X`$, and $`c\varphi c=\varphi^{-1}`$. So $`\langle\varphi,\psi,c\rangle`$ has the shape $`7{:}6`$, with its outer half antiholomorphic. That is the shape of $`\langle g,d,\sigma\rangle`$, and $`\sigma`$ is complex conjugation in suitable coordinates (40).
  - With $`e:w\mapsto iw`$, which is non-symplectic of order 4, $`ce`$ is a second antiholomorphic involution that inverts $`\varphi`$ and commutes with $`\psi`$.
- **The parallel.** $`c`$ and $`ce`$ agree on $`x,y,z`$, where $`\varphi`$ acts, and differ on $`w`$, which $`\varphi`$ fixes. Their real forms are $`x^3y+y^3z+z^3x\pm t^4=0`$. This parallels the two twist classes, which agree on $`\Lambda_-`$ and differ on $`\Lambda_+`$.
- **Grade.** Remark. The certificate checks the exponent arithmetic; the parallel is an analogy, not an identification. *(For the holomorphic part, Corollary 51.3(2) makes it one: $`\langle\varphi,\psi\rangle`$ acts on its coinvariant lattice as $`\langle g,d\rangle`$ on $`\Lambda_-`$.)*

**Open 50.6.**
1. Make the parallel precise. Do the two twist classes correspond to two classes of real structures on K3 surfaces with a symplectic $`7{:}3`$? Compare what each fixes.
2. The second half of Open 36.8.
3. *(Closed by Theorem 52.1.)* Match the two twist classes with the $`D_{12}^\pm`$ rows of 41.4.
4. *(Closed by Theorem 51.1.)* Show that the isometry of 50.2 can be chosen to carry $`g`$ to $`\varphi^*`$. One route is to compare $`(\Lambda_-,g)`$, as a $`\mathbb Z[\zeta_7]`$-lattice of rank 3, with Garbagnati–Sarti's description of $`\Omega_7`$ (their 4.7).

### Grade and scope
- **Grades.**
  - 50.1 is a Proposition, exact.
  - 50.2 is a Theorem: an explicit isometry, given Garbagnati–Sarti's matrix (Cited).
  - 50.3 is a Proposition, exact, with $`|\mathrm{Aut}|`$ Cited from Nebe.
  - 50.4 is a Corollary, with Mukai, the ATLAS and the K3–Conway correspondence Cited.
  - 50.5 is a Remark.
  - 50.6 is Open.
- **Checks that can fail.** Two wrong expected values were planted in a copy of the certificate: 57 Barnes-side elements, and determinant 393. Both were reported with the values found, and the run exited 1.
- **New here, as far as we know:**
  - the identification of $`\Lambda_-`$ with $`\Omega_7`$, and through it an octonionic model of $`\Omega_7`$ with its kissing number;
  - the Gauss-period description of structures no. 7 and no. 8 on $`\Lambda_-`$;
  - the explicit list of the twists of no. 7, all inverting the K3-type symmetry.
- **Not new.**
  - $`\Omega_7`$ and its properties (Garbagnati–Sarti, Nikulin).
  - Mukai's theorem and his examples.
  - The K3–Conway correspondence (Kondo, Gaberdiel–Hohenegger–Volpato, Huybrechts).
  - The automorphisms of the octonions and of the Klein quartic.
- **For the framework.** The lattice track now touches K3 geometry at a precise point. Wilson's $`s`$ sees a symplectic automorphism of order 7: its two Hermitian structures are the two Gauss periods of that automorphism, and its twists are the inversions, which a K3 surface can realize only antiholomorphically.

**Floor, 18 October 2026 (lattices).** Open 36.8, first half, is closed by Theorem 50.2. Open 50.6 is added. Opens 29.5, 31.5, 39.11(1), 40.6(2) and 41.5(1)–(3) are unchanged.

---

## 51. Supplement, 24 October 2026: the index shift is the K3 automorphism

Open 50.6(4) asked whether the isometry of Theorem 50.2 can be chosen to carry the octonion index shift $`g`$ to the symplectic automorphism itself. It can. In short:
- **$`g`$ is the K3 automorphism (Theorem 51.1).** Garbagnati and Sarti's symplectic automorphism $`\sigma^*`$ of order 7, rebuilt from their elliptic K3 surface, is carried to $`g`$ by an explicit isometry. By Nikulin's uniqueness theorem the same holds on every K3 surface with a symplectic automorphism of order 7. This closes Open 50.6(4). Items 1 and 2 of Corollary 50.4 now hold without "expected".
- **All the symmetries of $`\Omega_7`$ (Computation 51.2, with PARI).**
  - $`O(\Lambda_-)`$ has order $`14112`$. It is generated by the symmetries of structure no. 7 and the twist $`\sigma`$.
  - Its elements of order 7 fall into four classes. Only the class of $`g`$ acts trivially on the discriminant group, as a K3 automorphism must.
  - The isometries that act trivially there are exactly $`\langle g,d\rangle=7{:}3`$.
- **The symplectic $`7{:}3`$ (Corollary 51.3).** On every K3 surface with a symplectic group $`7{:}3`$, for example the Klein quartic K3 surface, that group acts on its coinvariant lattice as the octonion index maps $`i_t\mapsto i_{at+b}`$, $`a\in\{1,2,4\}`$.
- **A note on the source (51.4).** In Garbagnati and Sarti's list of basis vectors, $`b_{13}`$ must be $`C^{(1)}_6-C^{(2)}_1`$ for their matrix $`M`$ to be the Gram matrix. Theorem 50.2 cites the matrix, so it is unaffected.

Certificate: `scripts/k3_order7.py`, now covering Supplements 50 and 51 (standard library, exact, about 30 seconds). Exploration: `research/nebe72/k3/k3_action.py` (numpy; PARI through `cypari` for 51.2).

### Part A. The automorphism of Garbagnati and Sarti

Their example (GS, §3.1 and §4.6, Cited) is an elliptic K3 surface with three fibres of type $`I_7`$, three of type $`I_1`$, and a section $`t_1`$ of order 7. Write $`s`$ for the zero section, $`t_k=k\,t_1`$, $`F`$ for the fibre class, and $`C^{(j)}_i`$ ($`j=1,2,3`$, $`i\in\mathbb Z/7`$) for the components of the reducible fibres, with $`C^{(j)}_0`$ the one meeting $`s`$.
- **The configuration.** $`t_1`$ meets $`C^{(1)}_1`$, $`C^{(2)}_2`$ and $`C^{(3)}_3`$ (GS 4.6), so $`t_k`$ meets $`C^{(j)}_{kj}`$.
- **The intersection numbers.**
  - The sections are $`(-2)`$-curves meeting $`F`$ once, and they are pairwise disjoint. A torsion section has height $`0=4+2\,t_k\cdot s-\sum_j a_j(7-a_j)/7`$, where $`a_j=kj\bmod7`$ is the component it meets. The sum is $`4`$ for every $`k`$, so $`t_k\cdot s=0`$, and translation makes every pair disjoint.
  - The components of each fibre form a 7-gon of $`(-2)`$-curves and add up to $`F`$.
- **The automorphism.** $`\sigma`$ is translation by $`t_1`$: $`s\mapsto t_1\mapsto\cdots\mapsto t_6\mapsto s`$, $`F\mapsto F`$, and $`C^{(j)}_i\mapsto C^{(j)}_{i+j}`$.

**Proposition 51.0 ($`\sigma^*`$ on $`\Omega_7`$).**
1. **The basis.** The classes
   - $`b_1,\dots,b_6=s-t_1,\ t_1-t_2,\ \dots,\ t_5-t_6`$,
   - $`b_7=F-7C^{(2)}_6`$,
   - $`b_8,\dots,b_{12}=C^{(1)}_i-C^{(1)}_{i+1}`$ for $`i=1,\dots,5`$,
   - $`b_{13}=C^{(1)}_6-C^{(2)}_1`$,
   - $`b_{14},\dots,b_{18}=C^{(2)}_i-C^{(2)}_{i+1}`$ for $`i=1,\dots,5`$

   are orthogonal to $`F`$ and to $`s+t_1+\cdots+t_6`$, which span the invariant part, and their Gram matrix is $`M_{GS}`$. So they are Garbagnati and Sarti's basis of $`\Omega_7`$.
2. **The action.** In this basis $`\sigma^*`$ has an integral matrix. It is an isometry of order 7 with $`1+\sigma^*+\cdots+\sigma^{*6}=0`$ and trace $`-3`$, and it acts trivially on $`\Omega_7^\#/\Omega_7`$.

*Proof.* Exact computation from the intersection numbers (certificate). □

- **Cross-check (exploration).** Garbagnati and Sarti also describe $`\Omega_7`$ as a $`\mathbb Z[\omega]`$-lattice of rank 3 on which $`\sigma^*`$ is multiplication by $`\omega=e^{2\pi i/7}`$ (their Theorem 4.5). On the 18 classes that description names, it gives the same Gram matrix as the intersection numbers, and the same action.

**Note 51.4 (the printed basis).** Garbagnati and Sarti print $`b_{13}=C^{(1)}_1-C^{(2)}_1`$, and $`b_i=C^{(2)}_{i-13}-C^{(2)}_{i-8}`$ for $`14\le i\le18`$.
- With the first, seven entries of row 13 differ from their matrix $`M`$.
- With $`b_{13}=C^{(1)}_6-C^{(2)}_1`$, and $`b_i=C^{(2)}_{i-13}-C^{(2)}_{i-12}`$ as in their order-5 case, the Gram matrix is $`M`$ exactly.
- Theorem 50.2 uses only $`M`$ (Cited, as printed), so it is unaffected.

### Part B. The isometry

**Theorem 51.1.**
1. There is an isometry $`\iota':\Lambda_-\to\Omega_7(-1)`$ with $`\iota'\circ g=\sigma^*\circ\iota'`$.
2. Let $`X`$ be any K3 surface and $`\varphi`$ a symplectic automorphism of $`X`$ of order 7. Then there is an isometry from the coinvariant lattice $`H^2(X,\mathbb Z)_\varphi`$ onto $`\Lambda_-(-1)`$ carrying $`\varphi^*`$ to $`g`$.

*Proof.*
- **The basis.** Let $`\iota`$ be the isometry of 50.2, which sends the vector $`W_i`$ of the certificate to $`b_i`$. In the basis $`W`$ the Gram matrix of $`\Lambda_-`$ is $`Q=-M_{GS}`$. Through $`\iota`$, $`\sigma^*`$ becomes an isometry $`h`$ of $`\Lambda_-`$ with the matrix of 51.0.
- **The matrix.** The certificate gives an integer matrix $`X_{51}`$ with $`X_{51}QX_{51}^{t}=Q`$ and $`g\,X_{51}=X_{51}\,\sigma^*`$ as matrices (rows are images). So $`X_{51}`$ is an isometry of $`\Lambda_-`$ with $`X_{51}\circ g=h\circ X_{51}`$, and $`\iota'=\iota\circ X_{51}`$ proves item 1.
- **Every K3 surface.** By Nikulin's theorem (Nikulin 1979, Thm. 4.7; GS Theorem 4.1, Cited), there is an isometry $`H^2(X,\mathbb Z)\to H^2(X_{GS},\mathbb Z)`$ carrying $`\varphi^*`$ to $`\sigma^*`$. It maps coinvariant lattice onto coinvariant lattice, which gives item 2 with item 1. □

- **How $`X_{51}`$ was found** (exploration).
  - The search is the same kind as in 50.2. $`g`$ makes $`\Lambda_-`$ a free $`\mathbb Z[\zeta_7]`$-module of rank 3.
  - Three minimal vectors $`v_1,v_2,v_3`$ are chosen whose $`g`$-orbits give a basis. An isometry carrying $`g`$ to $`h`$ is fixed by the images $`w_i`$ of the $`v_i`$. These must be minimal vectors with $`\langle h^kw_i,w_j\rangle=\langle g^kv_i,v_j\rangle`$ for all $`i,j,k`$.
  - The first candidate succeeded.
  - Run to exhaustion with $`h`$ replaced by $`g`$, the same search counts the centralizer of $`g`$ in $`O(\Lambda_-)`$: $`2352`$ elements, the order of $`\pm\mathrm{PSL}_2(7)\times\langle g\rangle`$.
- **For Supplement 50.**
  - Item 1 of Corollary 50.4 is proved.
  - Item 2 holds without assumption. The two Hermitian structures on $`\Lambda_-`$ are the two structures $`\mathbb Z[\alpha]\to\mathrm{End}(\Omega_7)`$ through $`\varphi+\varphi^2+\varphi^4`$ and through $`\varphi^3+\varphi^5+\varphi^6`$. Which is which depends on the choice of $`\varphi`$ or $`\varphi^{-1}`$, and the twist $`\sigma`$ exchanges them.

### Part C. The symmetries of $`\Omega_7`$

**Computation 51.2 (with PARI).**
1. **The group.** $`|O(\Lambda_-)|=14112=2^5\cdot3^2\cdot7^2`$, by PARI's `qfauto` (Plesken–Souvignier). The group generated by $`\pm\mathrm{PSL}_2(7)`$ (the Barnes side), $`g`$, $`d`$ and the twist $`\sigma`$, restricted to $`\Lambda_-`$, has 14112 elements, so it is all of $`O(\Lambda_-)`$. In other words, every isometry of $`\Omega_7`$ comes from Wilson's lattice, as a symmetry of structure no. 7 or as one of its twists.
2. **Elements of order 7.** There are 342, in four classes:

   | Size | Trace on $`\Lambda_-`$ | Trivial on the discriminant group | Contains |
   |--:|--:|:-:|---|
   | 48 | $`-3`$ | no | the Barnes-side elements of order 7 |
   | 144 | $`4`$ | no | |
   | 144 | $`-3`$ | no | |
   | 6 | $`-3`$ | **yes** | $`g`$ and its powers; $`\sigma^*`$ |

3. **The discriminant kernel.** Exactly 21 isometries of $`\Lambda_-`$ act trivially on $`\Lambda_-^\#/\Lambda_-\cong(\mathbb Z/7)^3`$: the group $`\langle g,d\rangle\cong7{:}3`$, the octonion index maps $`i_t\mapsto i_{at+b}`$ with $`a\in\{1,2,4\}`$.

- **Checks.**
  - The closure of PARI's three generators has 14112 elements.
  - The independent search of Part B gives $`|C(g)|=2352=14112/6`$, which matches the class of size 6.
  - The certificate checks the parts that need no group computation. $`g`$ and $`d`$ act trivially on the discriminant group, and $`d`$ has trace 0 on $`\Lambda_-`$. The twist $`\sigma`$, $`-1`$ and a Barnes-side element of order 7 do not act trivially; that element has trace $`-3`$, so it also fixes no vector of $`\Lambda_-`$.
- **Grade.** Computation (PARI); the group computation is not in the standard-library certificate.

**Corollary 51.3.**
1. **Every identification.** Let $`\varphi`$ be a symplectic automorphism of order 7 of a K3 surface $`X`$. Every isometry $`H^2(X,\mathbb Z)_\varphi\to\Lambda_-(-1)`$ carries $`\varphi^*`$ to a power $`g^k`$, $`k\ne0`$.
2. **The symplectic $`7{:}3`$.** Let $`G\cong7{:}3`$ be a group of symplectic automorphisms of a K3 surface $`X`$. Such groups exist: $`\langle\varphi,\psi\rangle`$ on the Klein quartic K3 surface (50.5; Mukai, Cited). Then $`H^2(X,\mathbb Z)_G=H^2(X,\mathbb Z)_\varphi`$ for each element $`\varphi\in G`$ of order 7. Every isometry of it onto $`\Lambda_-(-1)`$ carries $`G`$ onto $`\langle g,d\rangle`$.

*Proof.*
- **The discriminant action.** A symplectic group acts trivially on the invariant lattice, and $`H^2(X,\mathbb Z)`$ is unimodular. So it acts trivially on the discriminant group of the coinvariant lattice (Nikulin, Cited).
- **Item 1.** Transported to $`\Lambda_-`$, $`\varphi^*`$ lies in the kernel of 51.2(3) and has order 7.
- **The rank, for item 2.**
  - A symplectic automorphism of order 7 has 3 fixed points, and one of order 3 has 6 (Nikulin, Cited). By the Lefschetz formula, their traces on $`H^*(X,\mathbb Q)`$, which has rank 24, are 3 and 6.
  - $`7{:}3`$ has 6 elements of order 7 and 14 of order 3. So $`\dim H^*(X,\mathbb Q)^G=(24+6\cdot3+14\cdot6)/21=6`$.
  - Hence $`H^2(X,\mathbb Z)^G`$ has rank 4, and $`H^2(X,\mathbb Z)_G`$ has rank 18.
- **Item 2.**
  - $`H^2(X,\mathbb Z)_G`$ contains $`H^2(X,\mathbb Z)_\varphi`$. Both are primitive of rank 18, so they are equal.
  - $`G`$ acts faithfully on $`H^2(X,\mathbb Z)`$ (Cited) and trivially on its invariant part. So it acts faithfully on the coinvariant lattice, and trivially on its discriminant group.
  - Transported to $`\Lambda_-`$, $`G`$ is a subgroup of order 21 of the kernel of 51.2(3), which has order 21. □

- **Reading.**
  - On the Klein quartic K3 surface, the symplectic $`7{:}3=\langle\varphi,\psi\rangle`$ acts on its coinvariant lattice exactly as the octonion index maps act on $`\Lambda_-`$.
  - So the holomorphic half of Remark 50.5 becomes an identification. The antiholomorphic half (Open 50.6(1)) remains open.
  - Every other isometry of $`\Omega_7`$ acts nontrivially on the discriminant group, so none extends to $`H^2(X,\mathbb Z)`$ by the identity on the invariant lattice. Examples are the Barnes-side $`\mathrm{PSL}_2(7)`$, $`-1`$ and the twists.
- **Grade.** Corollary of 51.2 (PARI), with Nikulin and Mukai (Cited).

### Part D. Review, 28 October 2026

**Review 51.5.** D. F. supplied a review of Supplements 50 and 51 by another AI system. It made one concrete claim and one general point.

- **The claim: the common fixed lattice in 50.3.** The review read the certificate's line `int_kernel([a + b for a, b in zip(sub(c, I24), sub(G, I24))])` as $`\ker(c+g-2)`$, the kernel of an entrywise sum, rather than $`\ker(c-1)\cap\ker(g-1)`$. It called this the most urgent defect.
  - **Not a defect.** The rows are Python lists, and `+` on lists concatenates them. So the matrix is $`24\times48`$, namely $`[\,c-1\mid g-1\,]`$, and $`x[\,c-1\mid g-1\,]=0`$ says $`xc=x`$ and $`xg=x`$. The kernel is the intersection, as the text states.
  - **The other reading gives the same lattice anyway.** $`c`$ and $`g`$ are isometries of a positive definite lattice. If $`xc+xg=2x`$, then $`|xc+xg|=2|x|=|xc|+|xg|`$. Equality in the triangle inequality forces $`xc=xg=x`$, so $`\ker(c+g-2)`$ is the intersection too.
  - **Checked.** Rerun both ways, the rank is 3 and the determinants are 392 and 56 for each class.
  - **What changed.** The line could be misread, so the certificate now names it: a function `common_fixed` builds $`[\,c-1\mid g-1\,]`$ and asserts 48 columns. A new check computes the lattice a second way, as the part of $`\Lambda_+=\Lambda_{\mathbb O}^g`$ fixed by $`c`$, and finds the same lattice: same rank and determinant, and each vector fixed by both. A copy with that route deliberately computed wrong fails, as it should.
- **The general point: exact arithmetic is not faithfulness.** This is right. Exact arithmetic certifies a computation on the matrices it is given. It does not show that a cited matrix was copied correctly, or that the code represents the intended object. The record's position on each input:
  - **$`M_{GS}`$.** 51.0 rebuilds it entry by entry from Garbagnati and Sarti's surface, which checks the transcription. That check is how the misprint of Note 51.4 was found; it is in their list of basis vectors, not in their matrix.
  - **$`\Lambda_-`$ and the identification of 50.2.** They rest on explicit vectors that the certificate checks lie in $`\Lambda_{\mathbb O}`$, with the Gram matrix checked against $`M_{GS}`$.
  - **The K3 automorphism.** It is rebuilt from the surface and checked against Garbagnati and Sarti's Hermitian model (51.0).
  - **Conventions.** The certificate uses rows as images throughout. The PARI check of 51.2 works with columns, and confirms $`X_{51}gX_{51}^{-1}=\sigma^*`$ in that convention.
  - **Still cited, not verified:** Nebe's group orders (though 50.3 regenerates $`|\mathrm{Aut}(\text{no. }7)|=7056`$), the ATLAS, Mukai, and Nikulin.
- **Agreed:** Theorem 51.1, the explicit intertwining isometry, is the main result of 51.
- **Second round, the same day.** The reviewer withdrew the claim about 50.3 and made two further points.
  - **Both routes use the same integer-kernel routine.** That is true, so the lattice is now also identified with no kernel routine at all.
    - The twist inverts $`g`$, so $`\langle c,g\rangle`$ is dihedral of order 14.
    - The traces of $`g^k`$ are 24 and then six times 3. Each $`cg^k`$ is a twist, of frame shape $`2^{12}`$, so its trace is 0.
    - So the common fixed space has dimension $`(24+6\cdot3+7\cdot0)/14=3`$.
    - The three basis vectors are fixed by $`c`$ and $`g`$, and the gcd of their $`3\times3`$ minors is 1, so they span a primitive sublattice. Hence they span all of $`\Lambda_{\mathbb O}^c\cap\Lambda_{\mathbb O}^g`$.
  - **Silent truncation.** The certificate built its integer Gram matrix as `int(dot(a, b) / 2)`, and `int` truncates a fraction instead of rejecting it.
    - Now the exact values come first, and their integrality is a check.
    - **The same pattern elsewhere.** Silent floor division appeared in four more certificates (`s_twist.py`, `s_to_monster.py`, `co1_maximal.py`, `octoleech_symmetry.py`), in products of doubled $`8\times8`$ matrices, and in the labels of `lab_certify.py`. There an odd entry now raises an error.
    - The model-lattice generators of `twist_codes.py` and `twisted_structures.py` are checked to be integral before conversion.
    - **Tested.** A copy with one basis entry changed by $`\tfrac18`$ fails the new check, and an odd product raises the error.
  - **No result changed.** The certificate for 50 and 51 now has 42 checks. The whole workflow was rerun locally at that commit, under Python 3.11: all 37 steps pass, in 30 minutes.
- **Grade.** Review; the record's statements are unchanged.

### Grade and scope
- **Grades.**
  - 51.0 is a Proposition, exact, given the configuration of Garbagnati and Sarti's surface (Cited).
  - 51.1 is a Theorem: an explicit isometry (certificate), with Nikulin's uniqueness theorem (Cited) for item 2.
  - 51.2 is a Computation (PARI), cross-checked as stated. The parts in the certificate are exact.
  - 51.3 is a Corollary of 51.2, with Nikulin and Mukai (Cited).
  - 51.4 is a note on the source.
  - Review 51.5 is a review. It changes no statement. It adds two more computations of the common fixed lattice of 50.3, and integrality checks in eight certificates.
- **Checks that can fail.** Two wrong values were planted in a copy of the certificate: trace $`-4`$ for $`\sigma^*`$, and one changed entry of $`X_{51}`$. Both were reported with the values found, and the run exited 1 A third copy, with the second route of 51.5 computed from $`g`$ instead of $`c`$, also failed.
- **New here, as far as we know:**
  - the explicit isometry carrying the octonion index shift to the K3 automorphism;
  - $`|O(\Omega_7)|=14112`$, and its generation by the symmetries of structure no. 7 and the twist;
  - the identification of the discriminant kernel with the octonion $`7{:}3`$.
- **Not checked against the literature.** Hashimoto (*Nagoya Math. J.* 206, 2012) classifies the symplectic actions of finite groups on the K3 lattice. We have not checked whether 51.2 or 51.3 is stated there. *(Checked in Review 56.11: his tables imply $`O_0(\Omega_7)=7{:}3`$ and $`|O(\Omega_7)|=21\cdot672=14112`$, neither printed as such; 51.3(2) is implied by his Corollary 4.3.)*
- **Not new.**
  - Nikulin's uniqueness theorem and his fixed-point counts.
  - Mukai's theorem and the Klein quartic example.
  - Garbagnati and Sarti's surface and lattice.
  - The expectation from the K3–Conway correspondence (Kondo, Huybrechts) that $`g`$ is a K3 symmetry.
- **For the framework.** The octonion side now matches the K3 side exactly, for the holomorphic symmetries.
  - The index shift $`g`$ is the K3 automorphism.
  - The index maps $`\langle g,d\rangle`$ are the symplectic $`7{:}3`$.
  - The rest of $`O(\Omega_7)`$, which these generate together with the Barnes-side $`\mathrm{PSL}_2(7)`$ and the twists, cannot be realized this way.

**Floor, 24 October 2026 (lattices).** Open 50.6(4) is closed by Theorem 51.1. Open 50.6(1)–(3), the second half of Open 36.8, and Opens 29.5, 31.5, 39.11(1), 40.6(2) and 41.5(1)–(3) are unchanged.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 14 of 19** · [← Chapter 13](chapter-13.md) · [Chapter 15 →](chapter-15.md)
