**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 15 of 18** · [← Chapter 14](chapter-14.md) · [Chapter 16 →](chapter-16.md)

---

## 52. Supplement, 28 October 2026: the two twist classes of no. 7 are the two glues

Open 50.6(3) asked which of the two classes of twists of structure no. 7 (Proposition 50.3) is the $`(D_{12}^+,C)`$ row of Theorem 41.4 and which is the $`(D_{12}^-,C)`$ row. In short:
- **$`\sigma`$'s class is the $`D_{12}^-`$ row; the other class is the $`D_{12}^+`$ row (Theorem 52.1).** Both classes have the same code, the code $`C_{39}`$ of 41.4, with minimum distance 4. They differ only in the glue of $`D_{12}^\pm`$ relative to that code.
- **Explicit isometries.** For each class, the certificate builds an isometry from $`\Lambda_{\mathbb O}`$, with the structure $`L_s`$ and the twist, onto the model lattice $`\Lambda(D_{12}^\mp,C_{39})`$ of `scripts/twisted_structures.py`. It carries $`L_s`$ to $`\alpha`$ and the twist to complex conjugation. Aimed at the model with the other glue, the same map fails.
- **What tells the classes apart (Proposition 52.2).** Two invariants do, with proofs: the parity of the glue relative to the code, and $`\det(\Lambda^c\cap\Lambda^g)`$, which is 392 or 56. Two do not: the code itself, and the numbers of short vectors in the fixed and anti-fixed lattices.
- **With 40.3.** The twist $`\sigma`$ is the $`D_{12}^-`$ row for both structures it twists, no. 8 and no. 7.

Certificate: `scripts/k3_order7.py`, now covering Supplements 50–52 (standard library, exact, 44 checks, about 40 seconds). Exploration: `research/nebe72/k3/twist_rows.py`.

### Part A. The code and the glue of each class

Theorem 40.1 is applied with $`\alpha=L_s`$ (structure no. 7) and a twist $`c`$. Its ingredients are the fixed lattice $`F=\Lambda_{\mathbb O}^c`$; $`E=(F,\tfrac12b)\cong D_{12}^+`$ by 40.1(5); $`w=1+2\alpha`$; and the code $`C=\{u\bmod7F:\ u\in F,\ w^{-1}u\in\Lambda_{\mathbb O}\}`$. For one representative of each class ($`\sigma`$, and the first twist $`\sigma pf`$ of the other class in the certificate's order), the steps are:
1. **The frame.**
   - The 264 vectors of $`F`$ with $`b`$-norm 4 are $`\sqrt2`$ times the roots $`\pm e_i\pm e_j`$ of $`D_{12}`$.
   - The sums of two orthogonal roots whose products with every root lie in $`\{0,\pm4\}`$ are the 24 vectors $`\pm2e_i`$.
   - The exploration finds them. The certificate is given 12 of them, $`a_1,\dots,a_{12}`$, and checks that they are fixed by $`c`$ and satisfy $`b(a_i,a_j)=8\delta_{ij}`$.
2. **The coordinates.** Put $`x_i(v)=b(v,a_i)/4`$. The signs are chosen so that the glue is $`(\tfrac12)^{12}`$. The certificate checks that $`x`$ maps $`F`$ onto $`D_{12}^+`$, isometrically for $`\tfrac12b`$:
   - each basis vector goes to a vector with all coordinates in $`\mathbb Z`$, or all in $`\mathbb Z+\tfrac12`$, with even sum;
   - inner products are preserved;
   - $`\det(F,\tfrac12b)=1`$, so the image is all of $`D_{12}^+`$.
3. **The code.** $`C=\{x(u)\bmod7:\ u\in F,\ uw\equiv0\bmod7\Lambda_{\mathbb O}\}`$, read with $`\tfrac12\mapsto4`$ as in 41.2. It is self-dual of dimension 6.
4. **The match.** A signed permutation carries $`C`$ onto $`C_{39}`$. For $`\sigma`$'s class it has an odd number of sign changes; for the other class, an even number.

**Theorem 52.1.** Up to isometry of pairs (40.1(4)):
1. $`(\Lambda_{\mathbb O},L_s,\sigma)\cong(\Lambda(D_{12}^-,C_{39}),\alpha,\text{complex conjugation})`$. So $`\sigma`$'s class is the $`D_{12}^-`$ row of 41.4.
2. For a twist $`c`$ of the other class, $`(\Lambda_{\mathbb O},L_s,c)\cong(\Lambda(D_{12}^+,C_{39}),\alpha,\text{complex conjugation})`$.

*Proof.*
- **The pair.** In the coordinates of step 2, $`E=D_{12}^+`$ and $`(E,C)`$ is the pair of Theorem 40.1.
- **The permutation.** Applying the signed permutation $`\pi`$ of step 4 to the coordinates carries $`C`$ onto $`C_{39}`$, and carries $`D_{12}^+`$ onto $`D_{12}^{\pm}`$ with the sign of $`\pi`$'s parity. Changing the sign of one coordinate exchanges the two glues, since $`(\tfrac12)^{12}-((\tfrac12)^{11},-\tfrac12)=e_{12}\notin D_{12}`$. An even number of sign changes preserves both. By 40.1(4) the pairs are isometric.
- **The explicit map.** Write $`v=f+\alpha g`$ with $`f,g\in F\otimes\mathbb Q`$. Since $`c(f+\alpha g)=f+\bar\alpha g`$, we get $`g=w^{-1}(v-cv)`$ and $`f=v-\alpha g`$. Put $`\Phi(v)=(\pi x(f),\pi x(g))`$ in the coordinates of `twisted_structures.py`.
- **What the certificate checks for $`\Phi`$.** $`\Phi(\Lambda_{\mathbb O})=\Lambda(D_{12}^\pm,C_{39})`$: the coefficients over a Hermite-normal-form basis of the model are integral, with determinant $`\pm1`$. $`\Phi`$ is an isometry. $`\Phi\circ L_s=\alpha\circ\Phi`$, and $`\Phi\circ c`$ is complex conjugation after $`\Phi`$. □

- **Checks that can fail.**
  - Aimed at the model with the other glue, $`\Phi`$ is not onto, for both classes.
  - With one sign of $`\sigma`$'s permutation flipped, the code no longer matches.
  - In each case the run exited 1.

### Part B. What tells them apart

**Proposition 52.2.**
1. **The glue relative to the code.** Take a twisted structure whose code is equivalent to $`C_{39}`$, and work in a frame where $`E=D_{12}^+`$. The parity of a signed permutation carrying $`C`$ onto $`C_{39}`$ is an invariant of the pair under isometry. It is odd for $`\sigma`$'s class and even for the other.
2. **The determinant.** $`D(c)=\det(\Lambda_{\mathbb O}^c\cap\Lambda_{\mathbb O}^g)`$ is constant on each class of twists of no. 7. It is 392 for $`\sigma`$'s class and 56 for the other.
3. **What does not tell them apart.**
   - Both classes have the code $`C_{39}`$.
   - Their fixed lattices and $`(-1)`$-eigenlattices have the same numbers of vectors of norm 4, 6 and 8 in both classes: 264, 2048 and 7944 (exploration).

*Proof.*
- **1.**
  - An isometry of pairs restricts to an isometry $`E\to E'`$ carrying $`C`$ onto $`C'`$ (40.1(4)).
  - The frame of $`D_{12}`$ is determined by its roots. So two frames in which $`E=D_{12}^+`$ differ by an automorphism of $`D_{12}^+`$: a permutation with an even number of sign changes, because an odd number exchanges the glues.
  - Two signed permutations carrying $`C`$ onto $`C_{39}`$ differ by an automorphism of $`C_{39}`$. By 41.4, certified in `twisted_structures.py`, every automorphism of $`C_{39}`$ has an even number of sign changes.
  - So the parity depends on none of the choices.
- **2.**
  - An isometry of pairs between two twists of no. 7 is an element $`a\in\mathrm{Aut}(\text{no. }7)`$ with $`c'=aca^{-1}`$. Then $`\Lambda^{c'}=a\Lambda^c`$.
  - $`\langle g\rangle`$ is normal in $`\mathrm{Aut}(\text{no. }7)`$, so $`a\Lambda^g=\Lambda^{aga^{-1}}=\Lambda^g`$. Hence $`\Lambda^{c'}\cap\Lambda^g=a(\Lambda^c\cap\Lambda^g)`$, with the same determinant.
  - $`\langle g\rangle`$ is also the only normal subgroup of order 7 of $`\mathrm{Aut}(\text{no. }7)=\pm\mathrm{PSL}_2(7)\times7{:}3`$. A normal subgroup of order 7 maps to a normal subgroup of $`\pm\mathrm{PSL}_2(7)`$ of order 1 or 7. There is none of order 7, because $`\mathrm{PSL}_2(7)`$ is simple and $`\pm1`$ has order 2. So the subgroup lies in $`7{:}3`$, whose only subgroup of order 7 is $`\langle g\rangle`$. So $`D`$ does not depend on how $`g`$ is chosen.
  - The values are certified three ways in 50.3 and Review 51.5. □

- **Reading.** The two classes share their code, and their fixed and anti-fixed lattices have the same short-vector counts. They differ in one sign of the glue, and in how the twist meets the order-7 symmetry: its fixed lattice cuts $`\Lambda_+`$ in determinant 392 or 56.

### Grade and scope
- **Grades.**
  - 52.1 is a Theorem: explicit isometries (certificate), given Theorem 40.1 and the model lattices of 41.
  - 52.2 is a Proposition. Items 1 and 2 are proved, with 41.4's certified fact about $`\mathrm{Aut}(C_{39})`$ and Nebe's $`|\mathrm{Aut}(\text{no. }7)|`$ (Cited, regenerated in 50.3). Item 3 is exploration.
- **New here, as far as we know:** which twist class is which glue, with explicit isometries.
- **Not new.** The classification of 41 rests on Harada and Östergård's codes and Nebe's table.
- **For the framework.** The twist $`\sigma`$ of Supplement 38, built from $`\tau`$ (reflect in $`s`$, then reverse the indices), is the $`D_{12}^-`$ row both for no. 8 (40.3) and for no. 7 (52.1).

**Floor, 28 October 2026 (lattices).** Open 50.6(3) is closed by Theorem 52.1. Open 50.6(1), the second half of Open 36.8, and Opens 29.5, 31.5, 39.11(1), 40.6(2) and 41.5(1)–(3) are unchanged.

---

## 53. Supplement, 8 November 2026: Adinkra codes, the lattices they build, and what 1152 does and does not do

The Adinkra programme of S. J. Gates and collaborators (one-dimensional supersymmetry) classifies its graph topologies by doubly-even binary codes $`C`$ of length $`N`$: the graph is the Cayley graph of $`\mathbb F_2^N/C`$ with the $`N`$ unit vectors as generators (Doran–Faux–Gates–Hübsch–Iga–Landweber, arXiv 0806.0051, §2.2). The same codes build lattices by Construction A. This supplement computes what that dictionary gives and tests the 1152 and 675 coincidences that came up with it. In short:
- **Classification facts (Computational Results 53.1–53.3).** A doubly-even code of dimension $`\kappa(N)`$ exists for every $`N\le 24`$ ($`\kappa=0`$ for $`N<4`$; $`\lfloor (N-4)^2/4\rfloor+1`$ for $`4\le N\le 7`$; $`\kappa(N-8)+4`$ beyond), matching Eq. (13) of the paper; maximal codes are self-dual only when $`8\mid N`$. Doubly-even self-dual codes: one class at $`N=8`$ (Hamming; 30 labelled codes), two at $`N=16`$ ($`e_8\oplus e_8`$ and $`d_{16}^+`$; 9 845 550 labelled codes, exhausted by the two classes by the mass formula), nine at $`N=24`$ (cited, Pless–Sloane; the explicit Golay, $`e_8^3`$ and $`d_{24}^+`$ codes are built). The root count of Construction A is $`2n+16A_4`$; at $`N=24`$ it gives $`24h`$ for nine of the 24 Niemeier lattices.
- **$`N=16`$: cospectral and not isomorphic (Computational Result 53.4).** The two Adinkra graphs for $`e_8\oplus e_8`$ and $`d_{16}^+`$ have 256 vertices, 16-regular, and the same spectrum $`\{16-2\,\mathrm{wt}(c)\}`$ (all 256 characters checked as exact eigenvectors); they are not isomorphic (distance layers $`1,16,78,112,49`$ versus $`1,16,57,112,70`$). The $`E_8\oplus E_8`$ and $`D_{16}^+`$ lattices that the codes build are the two even unimodular lattices of rank 16, which is the shared classification. It is a structural dictionary, not a physical bridge: 16 supercharges and lattice rank 16 arise for different reasons (see Refuted).
- **$`N=4`$ is the framework's $`D_4`$ (Computational Result 53.5).** Construction A of $`\{0000,1111\}`$ is the Hurwitz order doubled, 24 roots, $`|\mathrm{Aut}|=1152=|W(F_4)|`$ with the element census of Logged 1.8. The 4-cube lattice (code $`\{0\}`$) has stabiliser $`W(B_4)`$ of order 384, so $`D_4`$ has exactly 3 frames. The framework's $`W`$, right multiplication by $`q_H=(1+i+j+k)/2`$, has order 6, $`W^3=-1`$, and permutes the 3 frames cyclically (it lies outside $`W(B_4)`$, its cube inside).
- **$`N=8`$ (Computational Result 53.7).** $`E_8`$ has 2025 frames (sets of 8 mutually orthogonal root pairs), $`2025=3^4 5^2=45^2=135\cdot15`$; $`W(E_8)`$ is transitive on them with stabiliser $`2^8\cdot1344`$.
- **The 1152 on both sides is arithmetic, not a group link (Logged 53.8; Correction 20.2 stands).** $`\varphi(5040)=1152=|W(F_4)|=|\mathrm{Aut}(K_{4,4})|`$, but $`W(F_4)\not\cong\mathrm{Aut}(K_{4,4})`$ (centres 2 and 1). The match is explained by 3-smoothness: $`p-1`$ is 3-smooth for $`p=2,3,5,7`$, and $`\varphi(m!)`$ is 3-smooth exactly for $`m\le 9`$ (5 enters $`10!`$ squared and brings a factor 5). $`\varphi(m!)`$ equals an irreducible Weyl order only at $`m=3,4,6,7`$ ($`A_1,B_2,D_4,F_4`$). $`9216=8\cdot1152`$ is $`|F_4+3A_1|`$, one of 13 reducible matches; 53 of the 101 numbers $`2^a3^b\le10^5`$ are Weyl orders of rank $`\le8`$, so this is a weak coincidence.
- **The dual-module twist (Proposition 53.6, Observation 53.6.1).** $`W(D_4)=E\rtimes S_4`$ ($`E`$ = even-weight vectors of $`\mathbb F_2^4`$) and the colour-permuting Adinkra group $`Q\rtimes S_4`$ ($`Q=\mathbb F_2^4/\langle1111\rangle`$, the dual module) have the same order census $`\{1\!:\!1,2\!:\!43,3\!:\!32,4\!:\!84,6\!:\!32\}`$ but not the same centre (2 versus 1) or class structure (13 versus 14 classes). Proposition: for faithful $`V\rtimes S_4`$ with $`Z(S_4)=1`$, the centre is $`V^{S_4}`$; $`E^{S_4}=\{0,1111\}`$, $`Q^{S_4}=0`$. Observation: $`Q\rtimes S_4`$ and the stabiliser in $`\mathrm{Aut}(\text{Hamming})`$ of one complementary pair of weight-4 words (order $`1344/7=192`$) agree in census, centre and class sizes; isomorphism is not proved. The dual twist does not explain the order-1152 groups.
- **The octavian replication and its control (Computational Result 53.8–53.9).** For the 56 units of real part $`\tfrac12`$ of an octavian ring (7 of the 30 labelled Hamming codes close under the octonion product), right multiplication $`R_q`$ has order 6 and every one of them has frame orbits $`\{3:675\}`$. That is generic: three of the four order-3 classes of $`W(E_8)`$ (traces 5, $`-1`$, $`-4`$; products of 1, 3, 4 reflections-pairs in orthogonal $`A_2`$'s) fix no frame and give $`\{3:675\}`$ with $`675=2025/3`$. The fourth, $`2A_2`$ (trace 2), fixes exactly 27 frames. Anatomy: the fixed roots are two $`A_2`$ (6+6, no orthogonal pair inside an $`A_2`$); each fixed frame has exactly 2 pairs in the fixed lattice, forced by $`a+3b=8`$, $`a\le 2`$; $`27=9`$ anchors (a pair from each $`A_2`$, $`3\times3`$) $`\times\,3`$ completions each (computed, not derived).

Certificate: `scripts/adinkra_codes.py` (standard library, exact, 81 checks, about 10 seconds). Checks that can fail are included (a code with a weight-2 word; an octonion table with one sign flipped).

### Addendum, 12–13 November 2026: results from the week of 8 November, now certified

These were chat-only until now. Each is a Computational Result with a check in the certificate (sections 53.11–53.15) unless marked Logged.

- **$`Q\rtimes S_4\cong`$ the Hamming stabiliser (Proposition 53.11; closes Open 3).** The colour-permuting Adinkra group $`Q\rtimes S_4`$ (order 192, centre 1) is isomorphic to the stabiliser, in $`\mathrm{Aut}(\mathrm{Hamming})=2^3{:}\mathrm{GL}(3,2)`$, of a complementary pair of weight-4 words (order 192). The certificate maps two generators of orders 4 and 4 into the stabiliser, extends the map over the whole Cayley graph, and verifies bijectivity and the homomorphism law on all $`192\times192`$ products. The twist of 53.6 is therefore a statement about $`W(D_4)`$ versus this group, not about the Adinkra group versus the code side. For a faithful $`V\rtimes S_4`$ the centre is $`V^{S_4}`$ because $`Z(S_4)=1`$, which is why the centres are 2 and 1.
- **$`\langle R_q\rangle=W(E_8)^+`$ (Computational Result 53.12; closes Open 2).** The 240 right multiplications $`R_q`$ by the octavian units permute the 240 roots, each has determinant $`+1`$ (computed exactly), and a randomised Schreier–Sims run reaches order $`348{,}364{,}800=|W(E_8)|/2`$. That number is the proved upper bound (det $`+1`$, index exactly 2 since $`W(E_8)`$ contains reflections), so the group is the whole rotation subgroup. The run gives a lower bound by construction, and the upper bound closes it.
- **The 3 completions are derived (Computational Result 53.13; closes Open 1).** For each of the 9 $`2A_2`$ anchors ($`27=9\cdot3`$) the roots orthogonal to the anchor form $`D_6`$ (30 root pairs, 15 frames through the anchor); the order-3 element $`u`$ moves the 30 pairs in ten 3-cycles and acts on the 6 axes as $`(123)(456)`$. A frame is $`u`$-invariant exactly when its matching of the two triples commutes with the 3-cycle, and there are 3 such bijections. So the 3 is the number of bijections between two 3-cycles commuting with the cycle, and the 27 is $`9\times3`$ by counting. It is not an octonion fact (see Refuted).
- **An order-7 element of $`\mathrm{Aut}(\mathrm{Hamming})`$ (Computational Result 53.13).** It acts as $`1+7`$ on the 8 coordinates, as two 7-cycles on the 14 weight-4 words, with 2 fixed points and 34 seven-cycles on the 240 roots, and fixes exactly 2 of the 2025 frames ($`2025\equiv2\bmod7`$).
- **$`\chi(T^4/W(F_4))=1`$ (Computational Result 53.14).** Four reflections generate a group of order 1152 that permutes the 24 Hurwitz units, so it acts on $`\mathbb R^4/\text{Hurwitz order}`$. By $`\chi=\tfrac1{|W|}\sum_g|\det(1-g)|`$ (fixed sets of positive dimension contribute 0) the sum is 1152 and $`\chi=1`$: the quotient is the 4-simplex alcove, with 5 corners (the nodes of affine $`F_4`$), not a sphere. This refutes the idea that the quotient costs "$`+2`$" in the Euler characteristic or that 12 or 14 is forced by it.
- **The 71×71 grid (Computational Result 53.15).** $`71^2=7!+1`$. Numbered from 0, exactly 1152 squares are coprime to 5040 (1153 numbered from 1, where the lane set is not transpose-symmetric). The 0-based lane set is invariant under transpose, half-turn and anti-diagonal reflection, and not under quarter-turn or the two axis flips. Multiplication by 71 mod 5040 sends square $`71r+c`$ to $`71c+r`$, the transpose, on all squares $`0..5039`$; the centre is 2520. $`|\mathrm{PSL}(2,71)|=71\cdot5040/2=178920`$.
- **What remains after the lanes (Computational Result 53.15).** 3889 squares remain; by how many of the gear primes 2, 3, 5, 7 divide the number they split 2208, 1344, 312, 25 (the 25 are the multiples of 210). The 5041st prime is 49037 and the 5041st composite is 5803; the only primes not coprime to 5040 are 2, 3, 5, 7. Of the composites up to 5803, 568 are coprime to 5040 and 4473 are not (least prime factor 2, 3, 5, 7: 2900, 966, 386, 221), with the identity $`1326=1+757+568`$ for the numbers up to 5803 coprime to 5040. The reason a number remains is its least prime factor, which is arithmetic and not a new structure.
- **720720 (Logged 53.15).** $`\mathrm{lcm}(1..n)`$ first becomes a multiple of $`7!`$ at $`n=16`$, where it is $`720720=7!\cdot143=7!\cdot11\cdot13`$; $`720720\equiv-1\bmod71`$ and $`\varphi(143)=120`$. The coincidences with 13 and 31 as Fibonacci and Euler primes are not tested.
- **Bridge growth (Logged; numerical, not in the certificate).** On the grid, the bridge slope $`s=(P-C)/(2k)`$ fits $`0.582\ln k-0.67`$ ($`R^2\approx0.9994`$), close to the prime-number-theorem model $`(\ln k+\ln\ln k-2)/2`$. The angle never reaches $`90^\circ`$; reaching $`80^\circ`$ is projected near $`k\approx10^{4.7}`$–$`10^{4.8}`$ from the fit and the model, which is an extrapolation.
- **A generator test, recorded as a null result (Computational Result 53.15 for the part certified).** Testing $`p\cdot c\pm1`$ for primality over grid squares $`c`$: an odd composite $`c`$ never gives a prime (0 of 2141, forced by parity), even $`c`$ gives a prime at 23.0% of 2900 squares. Rotations of the grid match a random control (12.8% ± 0.4% against 13.0–13.2%), and lane squares against blocked squares is noise. The lane structure does not produce primes; the test is closed.
- **Literature check, 15 November (both papers read; Logged).** (i) *Codes and Supersymmetry in One Dimension* (Doran–Faux–Gates–Hübsch–Iga–Landweber–Miller, arXiv 1108.4124): its $`\kappa(N)`$ (Eq. 1.2) is the recursion certified in 53.1; Theorem 4.3 (a connected chromotopology is the quotient of the colored $`N`$-cube by its code), Theorem 4.4 (the code is doubly even) and Theorem 7.1 (one-hooked Adinkras of different codes give non-isomorphic supermultiplets) are the setting of the whole supplement. It names the lattices $`e_7,e_8,d_N`$ by Construction A (its Ref. 20, Conway–Sloane). Its Table 2 lists 30 labelled copies of $`e_8`$, matching 53.2, and its Table 6 lists the minimal $`N=8,16,24`$ topologies as 1, 2 ($`E_{16}`$ and $`E_8\times E_8`$) and 9, matching 53.2. It states that whether non-equivalent codes can give the same uncoloured Adinkra topology is "not clear" (§5.2); the pair $`e_8\oplus e_8`$, $`d_{16}^+`$ of 53.4 gives non-isomorphic graphs, so for that one pair the answer is no. In the pages returned it does not go beyond the root lattices $`e_7,e_8,d_N`$ and does not mention Niemeier lattices, $`W(F_4)`$ or $`W(E_8)`$ (the reader returned selected pages only). (ii) *Error correcting codes and heterotic Narain CFTs* (Mizoguchi–Oikawa, arXiv 2602.16269): the heterotic Narain lattice of signature $`(16+d,d)`$ is the Construction A lattice of a doubly-even self-dual $`[2d+16,d+8]`$ binary code with generator $`\begin{pmatrix}I_d&B^T-\tfrac12A'A'^T&A'\\0&0&G_{16}\end{pmatrix}`$, with $`G_{16}`$ the generator of $`e_8\oplus e_8`$ ($`E_8\times E_8`$ string) or of the indecomposable $`d_{16}^+`$ (Spin(32)/$`\mathbb Z_2`$; Pless's $`E_{16}`$ code, Appendix A.2). They note the two codes share a weight enumerator and hence a theta function but give different lattices; Appendix A ties the codes to NSR fermions with GSO (all 16 fermions for $`d_{16}^+`$, two groups of 8 for $`e_8\oplus e_8`$). The paper does not mention Adinkras (none in its reference list). **Reading:** the two programs meet at the same pair of length-16 codes, since the doubly-even self-dual codes of length 16 are exactly these two, and the shared weight enumerator is the reason the two Adinkra graphs of 53.4 are cospectral. The 16 there are supercharge colours and here are internal left-moving fermions, so this is a coincidence of the classification and not a physical identification. No mechanism linking the two is claimed. The reader returned all but a few pages of 2602.16269 (pages 9, 10, 13 and 16 of the PDF were not in the result), so the statement that it never mentions Adinkras rests on the pages and reference list seen.
- **Order 7 in $`\mathrm{PSL}(2,71)`$ (Computational Result 53.16; closes Open 4).** $`z\mapsto az`$ with $`a`$ of order 7 (a square, since $`7\mid35=(71-1)/2`$) has cycle type $`1^2\,7^{10}`$ on the 72 points of the projective line. It sits in the split torus and is forced by $`72=2+7\cdot10`$. The order-7 element of $`\mathrm{Aut}(\mathrm{Hamming})`$ is $`1+7`$ on 8 points, where 7 equals $`p`$ (for $`\mathrm{PSL}(2,7)`$), so the two 7's play different roles and no identification follows.
- **Pisano periods (Computational Result 53.16; closes Open 3).** $`\pi(11)=10`$, $`\pi(13)=28`$, $`\pi(31)=30`$, $`\pi(71)=70`$, $`\pi(143)=140`$, $`\pi(5040)=240`$, $`\pi(720720)=1680=\mathrm{lcm}(24,20,16,10,28)`$. They follow the standard rules ($`p\equiv\pm1\bmod5`$: divides $`p-1`$; $`p\equiv\pm2`$: divides $`2(p+1)`$). The Fibonacci and golden-ratio connection of 13 and 31 is ordinary and gives no link to 720720.
- **The half-turn pairing is null (Computational Result 53.16; closes Open 5).** The lane set is closed under $`r\mapsto-r`$ because the gcd is unchanged; that is the whole of the half-turn symmetry. The test $`p_k+p_{5042-k}`$ in a lane carries no information (two odd primes sum to an even number: 2 of 5041 hit, the pairs containing 2). Primes in residue $`r`$ against $`-r`$ give $`\chi^2=319.5`$ on 576 pairs, below the Poisson value because each residue has at most 10 chances (binomial under-dispersion); there is no imbalance. Logged, not certified: after removing the slope fit, the residuals at $`k`$ and $`5042-k`$ correlate at $`-0.098`$, within what their strong autocorrelation (0.92 at lag 1, 0.20 at lag 100, $`-0.007`$ at lag 1000) produces.

### Refuted or not supported
- The 3 frames of $`D_4`$ as chiral, vector and tensor multiplets: the symmetry argument does not support it (no group-theoretic reason distinguishes the three).
- "Triality scales natively to $`E_8`$ as an octonion-specific fact": the 675 is generic to order-3 elements of $`W(E_8)`$ without a fixed frame; $`R_q`$ shows nothing the control does not.
- Links of 675 or 9216 to the 5040 mod-9 and mod-7 gears: none found; 675 is forced by counting, 9216 by 3-smoothness.
- A "full sweep" of a group of order 9216: only Weyl products and computed orders were checked.
- An Euler-characteristic "cost" of $`+2`$ (or 12 to 14) for the quotient by $`W(F_4)`$: $`\chi=1`$ exactly (53.14).
- Prime generation by the lane structure ($`p\cdot c\pm1`$): null against random control (53.15).
- A review's claim that dual modules give the same census in general: false for the centre and classes (53.6). A review's claim that 3-smoothness lasts to $`m=10`$: false, $`m\le 9`$.

### Open
None from this supplement. The two reading items (Open 53.4 and 53.5 of 8 November) were done on 15 November; see the literature bullet in the addendum.

### Grade and scope
- **New here:** the exact checks 53.1–53.16 as one certificate (including the isomorphism $`Q\rtimes S_4\cong`$ Hamming stabiliser, $`\langle R_q\rangle=W(E_8)^+`$, the derivation of the 3, $`\chi(T^4/W(F_4))=1`$, the grid facts, order 7 in $`\mathrm{PSL}(2,71)`$, Pisano periods and the half-turn null result); the $`N=4`$ identification of the Adinkra code $`\{1111\}`$ with the Hurwitz order and the framework's $`W`$ with an order-3 map on its 3 frames; the cospectral non-isomorphic pair at $`N=16`$; the centre proposition 53.6; the control showing 675 is generic.
- **Not new:** the codes, Construction A, the mass formula, the Niemeier classification, and the $`N=16`$ remark that $`E_8\times E_8`$ and $`D_{16}`$ arise (cited to 0806.0051 §2.2).
- **For the framework:** the $`N=4`$ tie is the only structural one. The 1152 and 675 matches are arithmetic; the grid facts ($`71^2=7!+1`$, transpose as multiplication by 71, $`\chi=1`$) are exact but arithmetic or topological, and the generator test is null. Medical or physical claims are not made.

**Floor, 8 November 2026 (Adinkra codes).** The dictionary between Adinkra topologies and Construction A lattices is exact and certified, and it meets the framework at $`D_4`$ and $`W`$. The 1152 and 675 coincidences are explained by 3-smoothness and by counting, and do not link the two sides.

**Floor, 15 November 2026 (addendum).** The three algebraic gaps left on 8 November are closed (isomorphism, generation, the 3), and the five open items raised since are settled: order 7 in PSL(2,71), Pisano periods and the half-turn pairing give standard arithmetic or null results. The grid, bridge and 720720 observations are recorded as exact arithmetic or as numerical fits; none of them generated primes. The two reading items are done: the Adinkra and heterotic programs share the same two length-16 codes by classification, with no mechanism found. Nothing is open from this supplement.

---

## 54. Supplement, 15 November 2026: the Logged entries of Master 11, regenerated with controls

D. F. asked for the open and next routes under the whole master. The largest pile is the registry: 86 of its 157 numbered entries had no regeneration check in Master 12. The first batch is the 14 entries graded Logged (12 Logged, 2 Logged+Refuted), because each one is a coincidence with a base rate that can be computed. Certificate: `scripts/registry_logged_sweep.py` (standard library, exact except for one seeded estimate, 31 checks, about 2 seconds). The sets quoted from Master 11 (the anchors $`11,17,29,41,53,71,83`$, the cell gap set $`\{12,18,30,42\}`$, the list of supersingular primes) are inputs, not regenerated. In short:
- **Every number recorded in Master 11 for these entries reproduces.** The facts are as recorded.
- **Three statements in Master 11 are wrong or incomplete and are corrected below** (Corrections 54.1, 54.2, 54.3): the claim that $`m\equiv5\bmod6`$ follows for Brown numbers (Registry 87), the stated explanation of the $`73^2-5040=17^2`$ count (Registry 97), and the base rate for 561 (Registry 98).
- **One entry gets an explanation** (Proposition 54.4, Registry 123): the remainder 24 is $`744\equiv24\bmod720`$, plus a cubic residue modulo 7.
- **Six entries have base rates that show no evidence either way** (Registry 36, 100, 101, 125, and the corrected 97 and 98).
- **No entry is promoted, and none is refuted beyond what Master 11 already recorded.**

### Part A. The entries, with controls

| Registry | What was regenerated | Control or base rate | Reading |
|---|---|---|---|
| 36, the 53 tell | The 15 supersingular primes (Cited) sit among the 20 primes up to 71; five of the six anchors at most 71 are supersingular, 53 is not, and 83 exceeds 71. | Six primes drawn from the 20 primes up to 71 are at least 5-of-6 supersingular with probability $`1001/1938=0.517`$. | Five of six is the typical outcome, so 53 failing is expected. The tell does not discriminate. |
| 58, 911 → 1823 → 196884 | $`196884=2^23^3\cdot1823=108\cdot1823`$; $`1823=2\cdot911+1`$; $`911\equiv71`$, $`1823\equiv143\bmod210`$; the Sophie Germain primes below 4000 that are $`71\bmod210`$ are $`281,491,911,3851`$, and only 911 has its safe prime dividing 196884. | For $`N\in[190000,200000]`$, a safe-prime factor with Germain prime $`\equiv71\bmod210`$ occurs for 47 of 10001 (0.47%); any safe-prime factor for 3644 (36.4%). | As Master 11 said: the rule that selects 911 is chosen after seeing 196884. The control puts a number on it. Stays Logged. |
| 80, the lanes race | Primes below $`10^7`$: 664579, of which 664575 are in the 1152 lanes. Mean 576.9, range 537–616, standard deviation 12.2. Anchor counts $`603,552,567,572,556,590,584`$ for $`11,17,29,41,53,71,83`$; ranks $`21,1130,890,736,1098,162,310`$ of 1152. The latest lane to open its first prime does so at 75539. | The 36 lanes with 32 square roots modulo 5040 average 569.8, the other 1116 average 577.1 (the Chebyshev direction, exact). Every anchor is a non-square lane. Seven random lanes average at least the anchors' 574.9 with probability about 0.67 (seeded estimate). | The record is right (11, 71, 83 above the mean; 17, 29, 41, 53 below; "spread $`\sim50`$" is a range of 79 and a standard deviation of 12.2). The anchors are an ordinary sample of the lanes. A Poisson count would have standard deviation 24; the observed 12.2 is the binomial effect of about ten candidates per prime and lane. |
| 87, the sandwich | $`7!-1=5039`$ and $`4!-1=23`$ are prime, $`5!-1=119=7\cdot17`$ is not ($`11^2\equiv2\bmod7`$); $`\sum_{n\ge8}1/\sqrt{n!}=7.4\times10^{-3}`$. | See Correction 54.1. | Facts as recorded; one inference is not forced. |
| 97, $`73^2-5040=17^2`$ | $`n^2-5040`$ is a square for $`n=71,72,73,81,83,88`$. | See Correction 54.2. | Master 11's explanation does not hold. |
| 98, 561 | Carmichael numbers below 5041: $`561,1105,1729,2465,2821`$. Of the 60 divisors of 5040 only 560 has $`d+1`$ Carmichael. | See Correction 54.3. | Unique among the divisors, but not rare among divisor-rich numbers. |
| 99, 13 and Carmichael numbers | 43 Carmichael numbers below $`10^6`$; 13 divides 22, 7 divides 17, 17 and 19 divide 10 each, 31 divides 7. | None needed; this is a census. | As recorded. Mechanism only partial, as Master 11 said. |
| 100, Coxeter overlap | $`\{12,18,30,42\}\cap\{6,12,18,30\}=\{12,18,30\}`$, both sets inside the 7 multiples of 6 up to 42. | Exactly 3 shared: $`12/35=34\%`$; at least 3: $`13/35=37\%`$. | Not significant, as recorded. |
| 101, 17, 53, 71 mod 9 | The anchor residues mod 9 are $`2,8,2,5,8,8,2`$. | Seven primes in six unit classes put at least three in one class with probability $`701/1296=54\%`$. Classes 2 and 8 both hold three. | Ordinary. |
| 122, 123, $`640320`$ and 24 | $`640320=2^6\cdot3\cdot5\cdot23\cdot29`$; $`c^3+744\equiv24\bmod5040`$ for $`d=-43,-67,-163`$ and for no other of the nine Heegner values. | See Proposition 54.4. | Explained apart from one divisibility. |
| 124, Mills | $`P=2,11,1361,2521008887`$; $`w=1361`$ is the CRT solution of $`1,2,1,3`$ modulo $`16,9,5,7`$ and $`1361=17\cdot80+1`$. | None computable: the number of targets the framework would count as a hit is not defined. | Arithmetic as recorded; no mechanism either way. |
| 125, 167 | $`41\to83\to167`$ is a Sophie Germain chain; 167 is a Wagstaff exponent (probable prime, matching the published list). | 17 of the 45 odd primes below 200 (37.8%) are Wagstaff exponents. | Ordinary. |
| 135, Chaitin and Liouville | Nothing to test: the Chaitin entry is refuted as a geometric map, and $`L`$ has a 1 at every position $`n!`$ by definition. | | Definitional. |

### Part B. Corrections and one proposition

**Correction 54.1 (Registry 87: "lands on $`5\bmod6`$").** Master 11 argues that for $`n\ge3`$, $`6\mid n!`$ forces $`m^2\equiv1\bmod6`$, "hence $`m\equiv\pm1\bmod6`$, and oddness with $`m>3`$ lands them on $`5\bmod6`$". The first step is right and the second does not follow: $`m`$ odd and prime to 3 allows both 1 and 5. What is forced is $`m\equiv\pm1\bmod6`$. The three Brown numbers $`5,11,71`$ are all $`5\bmod6`$, which is an observation, and three of three has probability $`1/8`$ if the two classes were equally likely. The registry line (the sandwich) is unaffected. The statement that the sandwich is a consequence of a Brocard solution and not evidence about how many there are stands. *Checked in 54.4.*

**Correction 54.2 (Registry 97: the explanation of $`6/18`$).** Master 11 reads the six hits among $`n=71,\dots,88`$ as "a generic consequence of sitting adjacent to $`71^2=5041`$" and the base rate as "not rare". Both are wrong for a random $`N`$. The same count for the 18 values starting at $`\lceil\sqrt N\rceil`$, over all $`N\in[4000,6000]`$, is 0, 1, 2, 3, 4, 5, 6 for 1487, 381, 89, 33, 6, 4, 1 values of $`N`$; 5040 is the only one with six. The cause is the number of divisor pairs $`(d,e)`$, both even, with $`de=N`$ and $`e-d`$ small. Among the 12 numbers in that range with at least 48 divisors the counts are 3, 5, 2, 3, 6, 5, 3, 2, 3, 5, 3, 2 (for $`N=4200,\ldots,5940`$); 5040 is the extreme of a divisor-rich family and nothing about $`71^2`$ enters. The entry stays Logged and explained by divisor richness, not by the adjacency to $`71^2`$. *Checked in 54.5.*

**Correction 54.3 (Registry 98: the base rate of 561).** Master 11 gives about 6% (Poisson, five Carmichael numbers below 5041 against 60 divisors). For numbers with at least 48 divisors the proportion that have some divisor $`d`$ with $`d+1`$ Carmichael is 316 of 2652 (11.9%) over $`[1000,100000]`$, and 5 of 33 over $`[3000,8000]`$ ($`N=3360,5040,6600,6720,7392`$). The reason the Poisson figure is low is that $`C-1`$ is divisible by $`\mathop{\mathrm{lcm}}\nolimits (p-1)`$ over the prime factors $`p`$ of $`C`$ (Korselt), so $`C-1`$ leans towards numbers with many small divisors, and $`560=2^4\cdot5\cdot7`$ divides $`5040`$. The uniqueness among the 60 divisors is true and the coincidence is ordinary. *Checked in 54.6.*

**Proposition 54.4 (Registry 123: the remainder 24).** Let $`c`$ be divisible by 240 and write $`c=240k`$. Then $`c^3+744\equiv24\pmod{720}`$, and $`c^3+744\equiv24\pmod{5040}`$ if and only if $`k^3\equiv1\pmod7`$.

*Proof.*
- **Modulo $`720=16\cdot9\cdot5`$.** $`240=2^4\cdot3\cdot5`$, so $`240^3`$ is divisible by $`16`$, $`9`$ and $`5`$, hence so is $`c^3`$. Then $`c^3+744\equiv744=24+720\equiv24`$.
- **Modulo 7.** $`240\equiv2`$, so $`c^3\equiv8k^3\equiv k^3`$, and $`744\equiv2`$. So $`c^3+744\equiv k^3+2`$, which is $`24\equiv3`$ exactly when $`k^3\equiv1`$. □

- **Applied.** The nonzero values $`c=|j|^{1/3}`$ (Cited) at the nine Heegner discriminants that are divisible by 240 are exactly $`960=240\cdot4`$, $`5280=240\cdot22`$ and $`640320=240\cdot2668`$, for $`d=-43,-67,-163`$. Their $`k`$ are $`4,1,1\bmod7`$, so $`k^3\equiv1`$ in all three. The other six values ($`c=0`$ for $`d=-3`$, and $`12,15,20,32,96`$) give remainders other than 24. If $`k\not\equiv0`$, the chance that all three have $`k^3\equiv1`$ is $`1/8`$.
- **What is left.** Why $`240\mid c`$ for $`d=-43,-67,-163`$ and not for $`-19`$ or $`-11`$ is not explained here.
- **Grade.** Proposition, exact, given the Heegner values (Cited). The registry entry stays Logged: the arithmetic is now explained, and the "map from $`j`$ to the 24-cell" is not supported by it. *Checked in 54.10.*

### Grade and scope
- **Grades.** Part A rows are Computational Results (exact) with their controls. Corrections 54.1–54.3 correct statements of Master 11. Proposition 54.4 is exact. The anchor sample in the lanes row is a seeded estimate and is marked as such.
- **New here, as far as we know:** the base rates and controls themselves; the correction of three Master 11 statements; Proposition 54.4.
- **Not new:** the Chebyshev bias direction, Korselt's criterion, $`744=24+720`$, and the Wagstaff exponent list.
- **For the framework.** Of the 14 entries, none gains support. Three lose a stated explanation, one gains a real one, and the rest are shown to be ordinary at their base rate. This is the same result as for the 1152 and 675 coincidences in Supplement 53: what looked like structure was counting and smoothness.
- **Not done.** The other 72 untested registry entries (47 Computational, 11 Correction, 9 Refuted and a few mixed); regenerating the cell gap set and the anchor list from their definitions; the human check of Theorem 46.3.

**Floor, 15 November 2026 (registry).** The 14 Logged entries of Master 11 are regenerated with controls (31 checks). Registry 87, 97 and 98 carry corrections; 123 is explained by $`744=24+720`$ and a cubic residue modulo 7; the others are ordinary at their base rates.

## 55. Supplement, 29 November 2026: the 71/127 lock tested to $`n=55`$, and what it adds to the Brocard route

D. F. asked whether the route through $`n!+1=m^2`$ (the pronic form, the Pell unit, $`5040`$) is a common area of research, and then to run "the 127 test" and add it. This supplement records the test. It is a consistency check of Proposition 43.7 on a larger range than Computation 2.9, and a comparison with the constraints already in the master and in the literature. **It adds no new way to exclude an $`n`$**: the conductor bound of Proposition 45.2 is stronger than the lock on every $`n`$ tested. Certificate: `scripts/brocard_lock127.py` (standard library, exact, 260 checks, about 5 seconds). The divisor-lattice, spiral and nested-box discussion of the same days is not filed (exploratory; nothing in it is needed here).

### Part A. What is tested

For $`n\ge 4`$ write $`n!=S^2K`$ with $`K`$ square-free, and let $`\varepsilon=u+v\sqrt K`$ be the least unit of $`\mathbb{Z}[\sqrt K]`$. With $`\varepsilon^k=U_k+V_k\sqrt K`$ and $`k`$ least with $`S\mid V_k`$, the Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ is $`x+y\sqrt{n!}`$, $`x=U_k`$, $`y=V_k/S`$ (Theorem 4.1, 43.2). $`n!+1`$ is a square iff $`y=1`$. So **for a Brocard solution and every prime $`p>n`$, $`p\nmid y`$.** By Proposition 43.7, $`p\mid y`$ iff the rank $`r`$ of $`p`$ divides $`k`$. Say the *lock fires* at $`(n,p)`$ when $`p\mid y`$. Firing at $`p=71`$ or $`p=127`$ excludes $`n`$ (both exceed $`n`$ for $`n\le 55`$).

**Proposition 55.1 (the rank divides $`p\mp1`$).** Let $`p>n`$ be prime, so $`p\nmid K`$. The rank $`r`$ of $`p`$ divides $`p-1`$ if $`K`$ is a square modulo $`p`$, and $`p+1`$ if not.

*Proof.* If $`K`$ is a square, $`\mathbb{F}_p[\sqrt K]\cong\mathbb{F}_p^2`$ and $`\varepsilon^{p-1}=1`$, so $`V_{p-1}\equiv0`$. If not, $`\mathbb{F}_p[\sqrt K]\cong\mathbb{F}_{p^2}`$ and $`\varepsilon^{p+1}=N(\varepsilon)=\pm1\in\mathbb{F}_p`$, so $`V_{p+1}\equiv0`$. The set of $`k`$ with $`p\mid V_k`$ is the preimage of the subgroup $`\mathbb{F}_p^\times`$ in $`\langle\varepsilon\rangle`$, hence the set of multiples of $`r`$, and $`r`$ divides $`p\mp1`$. □ (Classical, Lucas.) *Checked in 55.4.*

The conductor $`k`$ is computed as the lcm of the ranks of the prime powers $`q^e\parallel S`$ (same argument), which makes $`n\le55`$ instant. This fast method is checked against direct iteration for $`4\le n\le25`$ and $`n=29`$, and against the exact Pell unit of $`n!`$ (integer continued fraction, no modular shortcut) for $`4\le n\le16`$. For every $`n\le55`$ it is also checked minimal by a second route: $`S\mid V_k`$, and $`S\nmid V_{k/\ell}`$ for each prime $`\ell\mid k`$ (valid because the set of $`k`$ with $`S\mid V_k`$ is the set of multiples of one number). The hypotheses of Proposition 43.7 ($`p>n`$, $`p\nmid v`$) are asserted on every row. These two additions and the integer form of the 45.2 comparison ($`4j\le n+2`$) follow an outside review of this supplement (29–30 November).

### Part B. The census

| $`n`$ | $`K_n`$ | $`k`$ | rank of 71, fires (sign of $`x`$) | rank of 127, fires (sign of $`x`$) |
|---|---|---|---|---|
| 8 | 70 | 4 | 36, no | 63, no |
| 9 | 70 | 12 | 36, no | 63, no |
| 10 | 7 | 6 | 9, no | 4, no |
| 11 | 77 | 2 | 5, no | 16, no |
| 12 | 231 | 24 | 35, no | 63, no |
| 13 | 3003 | 48 | 12, yes (+1) | 9, no |
| 14 | 858 | 12 | 7, no | 16, no |
| 15 | 1430 | 30 | 35, no | 8, no |
| 16 | 1430 | 60 | 35, no | 8, no |
| 17 | 24310 | 1440 | 36, yes (+1) | 32, yes (-1) |
| 18 | 12155 | 2880 | 9, yes (+1) | 32, yes (+1) |
| 19 | 230945 | 1080 | 36, yes (+1) | 64, no |
| 20 | 46189 | 144 | 2, yes (+1) | 21, no |
| 21 | 969969 | 362880 | 35, yes (+1) | 63, yes (+1) |
| 22 | 176358 | 362880 | 36, yes (+1) | 63, yes (+1) |
| 23 | 4056234 | 241920 | 35, yes (+1) | 64, yes (+1) |
| 24 | 676039 | 290304 | 35, no | 21, yes (+1) |
| 25 | 676039 | 1451520 | 35, yes (+1) | 21, yes (+1) |
| 26 | 104006 | 14515200 | 4, yes (+1) | 21, yes (+1) |
| 27 | 312018 | 43545600 | 36, yes (+1) | 32, yes (+1) |
| 28 | 44574 | 87091200 | 35, yes (+1) | 7, yes (+1) |
| 29 | 1292646 | 2332800 | 35, no | 64, yes (+1) |
For $`30\le n\le55`$, both primes fire at every $`n`$ (the table of the certificate, computed exactly; $`K_n`$ reaches $`1.4\cdot10^{14}`$ at $`n=55`$, where the continued fraction becomes slow in Python, so the census stops there).

- **Reproduces the master.** The entries for $`13\le n\le23`$ are those of Computation 2.9 (including the single $`-1`$ sign, $`n=17`$, $`p=127`$, and the rank 63 of 127 at $`n=21`$).
- **The three Brown numbers pass.** At $`n=4,5,7`$, neither prime divides $`y`$ and $`x\equiv m`$ modulo both primes ($`x=5,11,71`$). At $`n=6`$, not a solution, the lock also passes, so passing excludes nothing.
- **40 of the 48 values $`8\le n\le55`$ are excluded.** The values that pass are exactly $`n=8,\dots,12`$ and $`14,15,16`$. Prime 71 fires at 38 values and 127 at 37.
- **When a prime fires, $`x\equiv\pm1`$.** (Proposition 2.5.) $`x\equiv-1\pmod{127}`$ occurs only at $`n=17`$.
- **The only non-firing cases with $`n\ge17`$ are four.** $`(n,p)=(19,127),(20,127),(24,71),(29,71)`$. In each the rank has a prime-power factor that $`k`$ lacks: $`64`$ against $`k=1080=2^3\cdot135`$; $`21`$ against $`k=144`$; $`35`$ against $`k=290304=2^9\cdot3^4\cdot7`$; $`35`$ against $`k=2332800=2^8\cdot3^6\cdot5^2`$.

### Part C. Why it fires so often, and what it is compared with

**Reading (Census, not proved).** By 55.1 the rank of 71 divides 70 or 72, and the rank of 127 divides 126 or 128. The numbers $`70,72,126`$ divide $`5040`$; 128 does not; and $`\mathop{\mathrm{lcm}}\nolimits (70,72,126,128)=40320=8!`$. Once $`k`$ is divisible by high powers of 2 and 3 and by 5 and 7, the rank divides $`k`$ and the lock fires. That is why 71 and 127 recur in Computation 2.9: they are primes with $`p\mp1`$ smooth, not primes with a special relation to $`7!+1`$ or to $`M_7`$. A prime with $`p\mp1`$ not 8!-smooth would not behave this way. It is a statement about the size of $`k`$, not about arithmetic at 127.

**Against Proposition 45.2.** A solution needs $`j\in\{1,2\}`$ or $`3\le j\le(n+2)/4`$, where $`j`$ is the conductor of the $`+1`$ unit ($`j=k`$ if $`\varepsilon`$ has norm $`+1`$, $`k/2`$ if $`-1`$). On $`8\le n\le55`$ the only $`n`$ that survives 45.2 is $`n=11`$ ($`j=2`$); every $`n`$ the lock excludes is excluded by 45.2. At $`n=11`$ the lock passes, and $`11!+1=39916801`$ is not a square (it is a non-residue modulo 13). So **the lock is strictly weaker than 45.2.**

**Against the quadratic-residue sieve** (Berndt–Galway 2000, Matson 2017, Epstein–Glickman 2020; Supplement 44). For every $`n`$ in $`8\le n\le55`$ there is a prime $`q>n`$ with $`q\le71`$ for which $`n!+1`$ is a non-residue; the sieve at 71 alone excludes 23 of the 48 values and at 127 alone 28 of 48, against 38 and 37 for the lock. The sets differ in both directions. The sieve needs one factorial modulo $`q`$ and a Jacobi symbol per $`n`$; the lock needs a unit of $`\mathbb{Z}[\sqrt K]`$, whose cost grows with $`\sqrt{K_n}`$.

**Against the local constraint modulo 5040.** For $`n\ge7`$, $`5040\mid n!`$, so a solution has $`m^2\equiv1\pmod{5040}`$. This has exactly 32 solutions (1 of order 1 and 31 of order 2 in $`(\mathbb{Z}/5040)^\times`$; Registry 157), and 71 is one of them. 127 is not ($`127^2\equiv1009`$, order 4). The 32 classes $`\lambda=m-71\bmod5040`$ listed in Table 1 of Cerdá (arXiv:1504.06694) are exactly $`\{m-71: m^2\equiv1\}`$ (checked, all 32 residues). That paper is recorded as withdrawn in `PROGRAM.md`; this session could not re-read its arXiv page, and nothing here depends on its argument, only on its list of residues, which the certificate regenerates. The pronic form $`n!/4=b(b+1)`$, equivalently $`n!=8T_b`$ with $`b=(m-1)/2`$, appears there and in Peixoto (arXiv:2606.23485, June 2026, unrefereed); it is elementary and is not claimed here. Peixoto's argument that $`b`$ and $`b+1`$ are coprime and $`n`$-smooth is, as far as the abstract shows (the paper itself was not read in full here), the $`\pm1`$ rule at each prime $`p\le n`$ ($`m\equiv\pm1\bmod p^{\nu_p(n!)}`$) in other words; the lock is not part of it, and the paper does not mention divisor counts, Ulam spirals or 5040.

### Grade and scope
- **Grades.** 55.1 is a Proposition (classical, proved above). The census, the comparison with 45.2 and the QR sieve, and the 32 classes are Computational Results (exact, certificate). The smoothness reading is a Census, not a proof.
- **New here, as far as we know:** the census to $`n=55`$, the identification of the four non-firing cases, and the comparison that shows the lock is weaker than 45.2.
- **Not new:** Proposition 43.7, Lucas rank divisibility, the quadratic-residue sieve, the pronic and triangular forms (Cerdá, Peixoto), $`5040\mid n!`$.
- **Not done.** The census beyond $`n=55`$; the lock at primes $`p\le n`$ (127 divides $`n!`$ from $`n=127`$, where the statement changes); a proof that the lock fires for all $`n\ge30`$; the stronger question of whether any prime $`p>n`$ with rank at most $`(n+2)/4`$ can add to 45.2 for large $`n`$.

**Floor, 29 November 2026 (71/127 lock).** The lock was run for $`4\le n\le55`$ (260 checks): it reproduces Computation 2.9, passes the three Brown numbers, excludes 40 of the 48 values of $`n`$ in $`8\le n\le55`$, and fires mostly because $`p\mp1`$ divides $`8!`$-smooth numbers. It is weaker than Proposition 45.2 and adds no exclusion.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 15 of 18** · [← Chapter 14](chapter-14.md) · [Chapter 16 →](chapter-16.md)
