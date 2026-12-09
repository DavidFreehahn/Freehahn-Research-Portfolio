**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 7 of 18** · [← Chapter 6](chapter-06.md) · [Chapter 8 →](chapter-08.md)

---

## 32. Supplement, 3 October 2026: an automorphism of order 5, and where the search wall is

The goal was to narrow Open 31.5 further without a supercomputer. The automorphism group of a putative $`[72,36,16]`$ code is $`1,C_2,C_3,C_5`$ or $`C_2\times C_2`$ (31.4), and the literature fixes the cycle type of each prime-order automorphism:

- order $`2`$: $`36`$ transpositions, no fixed points;
- order $`3`$: $`24`$ three-cycles, no fixed points;
- order $`5`$: $`14`$ five-cycles and $`2`$ fixed points.

The order-5 case is the one handled at nearby lengths on ordinary hardware (Yankov–Anev 2021, lengths 60–64, 12 cycles), so it is the case tried here. Certificate: `scripts/code72_order5.py` (standard library, exact, under a minute).

**Setup.** Let $`\sigma`$ have type 5-(14,2), with fixed points $`p`$ and $`q`$. By Huffman's decomposition $`C=F\oplus E`$:

- $`F`$ is the $`\sigma`$-fixed subcode. Read on the $`16`$ orbits, it gives a self-dual code $`\pi(F)`$ of length $`16`$.
- $`E`$ is a Hermitian self-dual $`[14,7]`$ code over the 16-element field $`P=(1+x)\mathbb F_2[x]/(x^5-1)`$. The conjugation is $`x\mapsto x^{-1}`$, and nonzero symbols have binary weight $`2`$ (ten of them) or $`4`$ (five).

**Lemma 32.1.** $`\pi(F)\cong e_8\oplus e_8`$, with $`p`$ and $`q`$ in different components.

*Proof.*

- A word of $`\pi(F)`$ with $`w_1`$ cycle coordinates and $`w_2`$ fixed points has weight $`5w_1+w_2\equiv w_1+w_2\pmod 4`$ in $`C`$. So $`\pi(F)`$ is doubly even, hence $`e_8\oplus e_8`$ or $`d_{16}^+`$.
- A weight-4 word through both fixed points would give a word of weight $`5\cdot2+2=12`$ in $`C`$.
- In $`d_{16}^+`$ every pair of coordinates lies in a weight-4 word, which rules it out.
- In $`e_8`$ every pair of points lies in exactly $`3`$ weight-4 words, so $`p`$ and $`q`$ must lie in different copies.

□ (Standard; we expect it is in the literature on this case.)

**Computation 32.2.** The $`\sigma`$-fixed words of $`C`$ number:

| weight | $`16`$ | $`20`$ | $`24`$ | $`28`$ | $`32`$ | $`36`$ |
|---|---:|---:|---:|---:|---:|---:|
| fixed words | $`14`$ | $`14`$ | $`0`$ | $`0`$ | $`49`$ | $`100`$ |

Each count agrees with the extremal $`A_w`$ of 31.2 modulo $`5`$, as Burnside requires.

**Computation 32.3 (design congruences; no contradiction).** In an extremal code every weight class is a 5-design (Assmus–Mattson). So for a $`\sigma`$-invariant set $`T`$ with $`|T|\le5`$, the number of weight-$`w`$ words meeting $`T`$ in $`j`$ points is determined, and Burnside forces it to agree with the fixed count modulo $`5`$. The following were checked for every $`w`$ and $`j`$, and all hold:

- order $`5`$: $`T`$ a five-cycle, $`T=\{p,q\}`$, $`T=\{p\}`$;
- order $`3`$, using the fixed code $`G_{24}\otimes(1,1,1)`$ (Feulner–Nebe): $`T`$ a three-cycle.

So this cheap route gives no contradiction, consistent with these cases being open.

**Computation 32.4 (the word-level filter is weak).** A vector of $`P^{14}`$ can lie in $`E`$ only if it and its $`255`$ translates by words of $`F`$ all have weight $`\ge16`$ and $`\equiv0\pmod4`$.

- Every admissible vector has at least $`4`$ nonzero coordinates.
- At exactly $`4`$, only $`7/1287`$ of vectors pass.
- From Hamming weight $`9`$ on, the share is $`\tfrac12`$, which is just the mod-4 condition and holds automatically in a self-dual code.

Extremality is a global property of the code, not something individual vectors can be screened for.

**Computation 32.5 (size).** There are $`\prod_{i=0}^{6}(4^{2i+1}+1)\approx4.03\times10^{29}`$ Hermitian self-dual $`[14,7]`$ codes over $`\mathbb F_{16}`$. The symmetries compatible with Lemma 32.1 are:

- permutations of the cycles fixing $`e_8\oplus e_8`$ and the fixed points: at most $`2\cdot168^2`$;
- independent rotations of the cycles: $`5^{14}`$;
- the multipliers of $`\sigma`$: $`4`$.

So there are at least $`2.9\times10^{14}`$ classes before extremality is imposed. With the filter of 32.4 keeping half of all candidates, a direct search over this case is not feasible on modest hardware. That is the supercomputer wall, made explicit.

**Computation 32.7 (the split Jacobi test at seven points; no contradiction).** This is route 1 of Open 32.6, tried at the smallest size it allows. Take $`T=\Omega\cup\{p,q\}`$, with $`\Omega`$ a five-cycle.

- *Unknowns.* For each weight, the number of words containing a given set of up to $`5`$ points of $`T`$ is a 5-design number. That leaves four unknown counts per weight: words containing $`\Omega\cup\{p\}`$, $`\Omega\cup\{q\}`$, $`(\Omega\setminus\{i\})\cup\{p,q\}`$ (equal for all $`i`$, by $`\sigma`$), and all of $`T`$.
- *Equations.* Self-duality gives the MacWilliams identity for the weight enumerator split by $`\Omega`$, $`p`$, $`q`$ and the remaining $`65`$ coordinates. That is $`1462`$ linear equations in $`44`$ unknowns, of rank $`41`$, so $`3`$ free parameters remain.
- *Conditions.* Every count must be a nonnegative integer, and every $`\sigma`$-invariant count must agree with the fixed count modulo $`5`$. These confine the free parameters to a box and to $`125`$ of the $`25^3`$ residue classes modulo $`25`$.
- *Result.* **Exactly $`815`$ integer solutions survive.** So the order-5 case is consistent at seven points.

**Grade and scope.**

- **Grade.** 32.1 is a Lemma; 32.2–32.5 and 32.7 are certified Computations. None narrows the list in 31.4. 32.4–32.5 are a feasibility result: they show where a search without new ideas must spend its time.
- **Open 32.6 (routes that avoid brute force).** Each would need a genuinely new idea.
    1. *Jacobi polynomials beyond 5 points.* Done at seven points in 32.7: $`815`$ solutions survive. The next sizes are $`\sigma`$-invariant sets of $`10`$–$`12`$ points (two five-cycles, with or without the fixed points). They bring more unknowns but many more equations, since MacWilliams can be split cycle by cycle. A contradiction at some size would rule out $`C_5`$ with no search.
    2. *The short words of $`E`$.* Words of Hamming weight $`4`$–$`7`$ in $`E`$ are heavily restricted (32.4). If they force $`E`$ to have Hamming distance $`\ge8`$, then $`E`$ is a Hermitian self-dual MDS $`[14,7,8]`$ code over $`\mathbb F_{16}`$. That is a much smaller family.
    3. *Order 3.* The order-3 case reduces to Hermitian self-dual $`[24,12,8]`$ codes over $`\mathbb F_4`$, glued to $`G_{24}\otimes(1,1,1)`$. It falls if those codes are classified.

**Floor, 3 October 2026.** The automorphism group list of 31.4 is unchanged. The seven-point Jacobi test (32.7) is consistent. Open 32.6 records the three non-search routes and the next size to try.

---

## 33. Supplement, 4 October 2026: a use-case test, Leech quantization from octonions

Experiment: `experiments/leech-quantizer/` (numpy; results in `results.txt`).

**Computation 33.1 (an exact octonionic Leech decoder).** $`2L^3\subseteq\Lambda_{\mathbb O}\subseteq L^3`$, and Wilson's conditions are linear mod $`2L`$. So $`\Lambda_{\mathbb O}`$ is a union of $`4096`$ cosets of $`2L^3`$, indexed by the triples of classes in $`L/2L`$ with equal labels in $`L/Ls`$ and labels in $`L/L\bar s`$ summing to $`0`$. The nearest point is found with:

- $`3\times256`$ exact E8 decodes (one per slot and class);
- a minimum over the $`4096`$ admissible triples.

Checks:

- all decoded points satisfy Wilson's conditions;
- an independent closest-vector search never beat the decoder ($`0`$ of $`150`$);
- the Monte Carlo normalized second moments match the known constants: $`G=0.0717`$ for E8 and $`0.0658`$ for Leech.

**Computation 33.2 (benchmark).** On Gaussian data at equal density, the octonionic Leech quantizer has $`21\%`$ lower mean-squared error than scalar rounding and $`8.3\%`$ lower than E8, the lattice of the QuIP# codebook. It runs at about $`1/280`$ of the E8 decoder's speed per dimension on CPU.

**Assessment.**

- **Prior art.** Leech-lattice quantization of language models is already published, with Golay-based decoders and GPU kernels: arXiv 2603.11021 (March 2026), 2609.02652 and 2609.35465 (September 2026).
- **New here, as far as we can find:** only the octonionic form of the exact decoder. It is simple and certifiably correct, but slower than the Golay-based ones.
- **Open 33.3.** A bounded-distance octonionic decoder needing far fewer than $`768`$ coset decodes, or a GPU kernel, competitive with the published ones.

**Floor, 4 October 2026.** A first use case is tested. The quality gain is real (it is the Leech lattice's), the speed is not yet competitive, and the application area is already occupied.

---

## 34. Supplement, 4 October 2026: a market-gap test, silent data corruption in INT8 AI arithmetic

Experiment: `experiments/sdc-abft/` (numpy; results in `results.txt`). This was a falsifiable one-shot test of a gap found on 4 October by surveying where machine learning currently needs coding theory. The survey found model-weight and KV-cache lattice quantization, code-based watermarking and lattice hashing already occupied.

**The gap.** INT8 tensor-core GEMMs accumulate into INT32 registers with no error correction. The newest fix, SProbe (arXiv 2609.19743), uses Reed–Solomon decoding over 61-bit prime fields. It reports about $`30\%`$ deployed throughput cost, and repair $`4`$–$`22\times`$ slower than recomputation.

**Computation 34.1 (exact checksums with a power-sum decoder).**

- *Syndromes.* Every row and column of $`C=AB`$ carries three: the plain sum (exact), and the sums weighted by $`i+1`$ and $`(i+1)^2`$ modulo $`P=1048573`$. All are precomputed from $`A`$ and $`B`$ at $`O(mk+kn)`$ cost.
- *Decoder.* It peels single faults off rows and columns, accepting $`i`$ only when $`S_1/S_0=i+1`$ and $`S_2=S_0(i+1)^2`$ modulo $`P`$. It declares success only after a full re-verification.
- *Fault injection.* Random bit flips in the INT32 accumulators, $`1000`$ trials per setting:
    - detection was $`100\%`$ for $`1`$ to $`100`$ faults per GEMM, with no false alarms;
    - repair was exact up to $`20`$ faults, and $`99.6\%`$ exact at $`100`$ faults, the rest being flagged for recomputation;
    - there were no silent mis-repairs.
- *Cost.* The extra arithmetic is $`0.29\%`$ of the GEMM at $`N=4096`$, and falls as $`1/N`$.

The test also caught a decoder bug: a wrong repair in an untracked row. The final re-verification now rules that out.

**Assessment.**

- **Technically, the test passes on paper.** Exact checksums beat SProbe's cost by two orders of magnitude in arithmetic. A wall-clock claim needs a fused GPU kernel, which this machine cannot test. Fused online ABFT for GPUs is published at about $`8.9\%`$ (Wu et al. 2023).
- **Not proprietary.** The method is Huang–Abraham ABFT (1984) with a standard power-sum decoder. Any value is engineering (a fused INT8 kernel for inference servers) or credibility (a published comparison), not ownership.
- **Not the framework's own mathematics.** What carried over is the discipline (exact arithmetic, certificates, adversarial testing), not the lattices.

**Floor, 4 October 2026.** Two use cases have now been tested (Supplements 33 and 34). Each confirms the method and finds the area already occupied, or the idea already in the literature.

---

## 35. Supplement, 7 October 2026: prior-art review of Supplements 27–29

A literature review (arXiv and alphaXiv search, the OpenAlex and OpenCitations citation graphs, publisher and author PDFs, talk slides, OEIS, blogs, and German-language queries; through October 2026) asked whether the octonionic construction of Nebe's lattice is already published. The full report is kept outside the repository. Its findings narrow what Supplements 28–29 can claim.

**Finding 35.1 (the second step is Nebe's).** Nebe's Remark 2.7 shows that for any Hermitian $`\mathbb Z[\alpha]`$-lattice $`L`$, the tripling $`L(\alpha L,\beta L,3)`$ is isometric to the Barnes tensor product $`P_b\otimes_{\mathbb Z[\alpha]}L`$. $`\Gamma`$ is the case where $`L`$ is the Leech lattice with the $`\mathrm{SL}_2(25)`$ structure (G. Nebe, J. reine angew. Math. 673 (2012), arXiv:1008.2862; Remark 2.7, §2.1, Table 1).

Nebe–Parker define the tripling as $`L(M,N)=\lbrace(a,b,c): a+b+c\in M;\ a+b,\ a+c\in N\rbrace`$, which is Wilson's shape. They apply it to $`E_8`$ (Example 1.3) and then to Leech, and prove that every extremal tripling of Leech is Nebe's (Math. Comp. 83 (2014), Theorem 1.4). Griess (arXiv:0910.2055) and Corlay et al. (arXiv:2012.06894) state the same $`E_8\to`$ Leech $`\to`$ rank-72 pattern.

So "Wilson's rule applied twice" is Nebe's construction. Theorem 29.4 is that construction realised in octonionic coordinates, not a new construction. Once $`W(\Lambda')`$ has minimum 8, its identification with $`\Gamma`$ needs no classification: Nebe–Parker's Theorem 1.4 gives it.

**Finding 35.2 (the octonionic first step predates Wilson).** Bachoc–Nebe (J. reine angew. Math. 494 (1998)) record Gross's octonionic $`E_8\otimes_{\mathbb Z[\alpha]}P_6\cong\Lambda_{24}`$ and $`\mathrm{Aut}_{\mathbb Z[\alpha]}(E_8)=2.A_7`$. Elkies–Gross (IMRN 1996) used $`\beta=\tfrac12(-1+\varepsilon_1+\dots+\varepsilon_7)`$, the same element as $`s`$; this is reported secondhand by Günaydin–Kidambi (arXiv:2209.05004) and Höhn (arXiv:2609.27550). Wilson (J. Group Theory 14 (2011)) writes $`s=\tfrac12(-1+\sqrt{-7})`$. Wilson's $`\Lambda_{\mathbb O}`$ is $`P_b\otimes(E_8,R_s)`$.

**Finding 35.3 (what appears new, graded).**

- **The explicit model.** No source found gives a Leech lattice of octonion triples on which right multiplication by $`s`$ is the $`\mathrm{SL}_2(25)`$ structure, that is, an octonionic model of $`\Gamma`$. This is the contribution of Theorem 29.4.
  - Some octonionic model must exist, because all orthogonal complex structures on $`\mathbb R^{24}`$ are conjugate. So what is new is the explicit model $`\Lambda'`$ (with $`y_1,y_2`$) and its certificate, not the existence of one.
  - Its weight depends on what it explains.
- **28.4, right multiplication (structure no. 8).** This follows from published facts. Wilson (2011) gives $`L_3(2)\times2\cdot A_7`$, of order 846,720, commuting with $`R_s`$, and in Nebe's Table 1 only no. 8 has that order. It is a remark crediting Wilson and Nebe, not a new result.
- **28.4, left multiplication (structure no. 7).** Not in print. It is certified here: `scripts/nebe72_counts.py`, checks 28.2 and 28.4, shows that $`L_s`$ preserves $`\Lambda_{\mathbb O}`$ and that the tensor product has 612,864 norm-6 vectors. This is the most octonion-specific item. The stability now has a written proof (35.6).
- **Computation 29.3 (all nine rows).** An octonionic re-derivation of Hentschel's classification, which used Kneser neighbours and a mass formula. It confirms a known result.
- **29.1–29.2 (the obstruction).** Correct, elementary, and unpublished as stated. It constrains only $`s`$-commuting symmetries of the Leech factor: $`\Gamma`$ itself has automorphisms of order 7 (from $`\mathrm{PSL}_2(7)`$ mixing the slots) and Galois-type symmetries.
  - The published structural reason why only no. 1 works is Coulangeon–Nebe's criterion (arXiv:1201.1832): $`P_b\otimes P_i`$ has norm-6 vectors exactly when $`P_i`$ contains a copy of $`P_b`$.
  - The obstruction's value is explaining why the symmetric octonionic Leech models in print could not reach $`\Gamma`$.

**Correction 35.4 (convention).** This record writes the rule with the pairwise sums in $`Ms`$ and the total in $`M\bar s`$, and cites Wilson 2009 for it; Wilson's preprint has the pairwise sums in $`L\bar s`$ and the total in $`Ls`$.

The two differ by exchanging $`s`$ and $`\bar s`$, that is, by Galois conjugation. Up to isometry this changes nothing: structure no. 1 is Galois-invariant (only nos. 4 and 5 are conjugate), and $`E_8`$ carries one structure. Any write-up must state its convention.

**Correction 35.5 (credit).** The "New" lines of Supplements 28 (Part C) and 29 are superseded by 35.3. The construction scheme is Nebe's (Remark 2.7), Nebe–Parker's (2014) and Griess's (2010). The octonionic $`E_8\to`$ Leech step is Gross's (1996, in Bachoc–Nebe 1998), Elkies–Gross's (1996) and Wilson's (2009, 2011). The classification is Hentschel's (2009), and the table is Nebe's. The record's own share is:
- the explicit octonionic model $`\Lambda'`$;
- the octonionic realisation of structures no. 7 (new) and no. 8 (implicit in the literature);
- the obstruction, as an elementary remark;
- an independent octonionic re-derivation of the nine rows.

**Proposition 35.6 (left multiplication preserves $`\Lambda_{\mathbb O}`$).** $`x\mapsto sx`$, applied in every slot, maps $`\Lambda_{\mathbb O}`$ into itself.

*Proof.* $`sL\subseteq L`$: this is checked on a basis of $`L`$ (a hand proof is Proposition 36.1). Both `scripts/nebe72_extremal.py` and `scripts/nebe72_counts.py` compute $`s\cdot b`$ for each basis vector $`b`$ and stop unless it lies in $`L`$. The flexible law gives $`s(xs)=(sx)s`$, and with $`\bar s=-1-s`$ also $`s(x\bar s)=(sx)\bar s`$. So $`s(Ls)=(sL)s\subseteq Ls`$ and $`s(L\bar s)\subseteq L\bar s`$. For $`(a,b,c)\in\Lambda_{\mathbb O}`$, the entries of $`(sa,sb,sc)`$ lie in $`L`$, the pairwise sums $`s(a+b)`$ lie in $`Ls`$, and the total $`s(a+b+c)`$ lies in $`L\bar s`$. □

*(Found in the referee pass on the two-page note, 8 October 2026.)*

**Note 35.7 (completeness of the short-vector enumeration).** The certificate for 29.4 enumerates short vectors with floating-point pruning and recomputes every norm exactly. Completeness does not rest on the floating point. An even unimodular lattice of rank 24 has theta series $`E_4^3+c\Delta`$, so $`N_4+24N_2=196560`$. Finding 196,560 distinct vectors of norm 4 therefore shows that there are no others and no roots. The same count closes the Leech check in 28.1.

**Floor, 8 October 2026.** Theorem 29.4 stands as certified, now graded as an explicit octonionic model of Nebe's lattice. Stability under $`L_s`$ is proved (35.6). Open:
- an octonionic account of $`\Gamma`$'s 6,218,175,600 minimal vectors, in the way $`3\times240\times(1+16+16\times16)`$ explains Leech's 196,560;
- reading the sources not yet opened: Elkies–Gross (1996) and Gross's "Groups over $`\mathbb Z`$" (1996) in full, Hentschel's thesis, and Wilson's GTM 251 §5.6.12;
- showing a draft to Nebe and Wilson before any posting.

---

## 36. Supplement, 8 October 2026: left and right multiplication by $`s`$

Proposition 35.6 shows that left multiplication $`L_s:x\mapsto sx`$ preserves $`\Lambda_{\mathbb O}`$. Its one computed step is $`sL\subseteq L`$. This supplement does four things:

- **Part A** proves $`sL\subseteq L`$ and $`Ls\subseteq L`$ by hand.
- **Part B** shows how $`L_s`$ and $`R_s`$ are related on $`L`$. They commute. They agree on a rank-2 part and are Galois conjugates on an $`A_6`$.
- **Part C** lifts that to $`\Lambda_{\mathbb O}`$. There is a Barnes lattice on which the two structures agree, and a rank-18 complement on which they are conjugate. So Hentschel–Nebe structure no. 7 is no. 8 with a Galois twist on that complement.
- **Part D** shows that $`L_s`$ does not preserve the extremal model $`\Lambda'`$.

Certificate: `scripts/left_right_split.py` (standard library, exact, about 30 seconds).

### Part A. A hand proof that $`sL\subseteq L`$

Write $`x=(x_\infty;x_0,\dots,x_6)`$ in Wilson's coordinates. Recall that $`L`$ is the set of integer vectors with even coordinate sum together with the vectors in $`(\mathbb Z+\tfrac12)^8`$ with odd coordinate sum. A vector with all coordinates $`\pm\tfrac12`$ has coordinate sum $`4-m`$, where $`m`$ is its number of minus signs. So it lies in $`L`$ exactly when $`m`$ is odd.

**Proposition 36.1.** $`sx\in L`$ and $`xs\in L`$ for every $`x\in L`$.

*Proof.* There are four steps.

1. **Integrality.** $`2s`$ and $`2x`$ are integer vectors, and the multiplication table has structure constants $`\pm1`$. So $`4(sx)=(2s)(2x)\in\mathbb Z^8`$, and $`8(sx)\in2\mathbb Z^8\subseteq L`$.
2. **A split of $`7x`$.** Put $`\sigma=x_0+\cdots+x_6`$ and $`u=i_0+\cdots+i_6=2s+1`$. Then $`7x=y+z`$ with
```math
y=7x_\infty+\sigma u=(7x_\infty+\sigma)+2\sigma s,\qquad z=(0;\,7x_0-\sigma,\dots,7x_6-\sigma).
```
   - $`z`$ is an integer vector with $`z_\infty=0`$ and coordinate sum $`0`$, so $`z\in A_6\subset L`$.
   - $`2\sigma\in\mathbb Z`$. Also $`7x_\infty+\sigma`$ is even. If $`x`$ is integral, it is congruent to the coordinate sum mod 2. If $`x`$ is half-integral, it is the odd coordinate sum plus the odd integer $`6x_\infty`$.
   - So $`y\in\mathbb Z\cdot2+\mathbb Z\cdot s`$.
3. **The products.** $`s\cdot2=2s\in L`$ and $`s\cdot s=-s-2\in L`$. For an imaginary unit $`i_a`$,
```math
s\,i_a=\tfrac12\Big(-1-i_a+\textstyle\sum_{t\ne a}i_ti_a\Big).
```
   The six products $`i_ti_a`$ are $`\pm`$ the six other units, each once. On each of the three lines through $`a`$, one product has sign $`+`$ and the other $`-`$. So $`s\,i_a`$ has all coordinates $`\pm\tfrac12`$ and $`2+3=5`$ minus signs, and it lies in $`L`$. The same count holds for $`i_as`$. Since $`z`$ is an integer combination of $`i_0,\dots,i_6`$, $`sz\in L`$.
4. **Conclusion.** $`7(sx)=sy+sz\in L`$, so $`sx=8(sx)-7(sx)\in L`$. The argument for $`xs`$ is identical. □

This replaces the basis check in the proof of 35.6. That proposition now rests only on the flexible law and Proposition 36.1. $`\bar sL\subseteq L`$ follows, because $`\bar s=-1-s`$.

**Computation 36.2.** All $`128`$ elements $`t=\tfrac12(-1\pm i_0\pm\cdots\pm i_6)`$ multiply $`L`$ into $`L`$ on both sides. So the stability is not special to $`s`$. What is special to $`s`$ is the symmetric split of Part B.

### Part B. How $`L_s`$ and $`R_s`$ are related on $`L`$

**Proposition 36.3.** Put $`V_+=\mathbb Q\cdot1+\mathbb Q\cdot s`$ and $`V_-=\{x: x_\infty=0,\ x_0+\cdots+x_6=0\}`$. Then $`\mathbb Q^8=V_+\perp V_-`$, and:

1. $`L_s`$ and $`R_s`$ commute. This is the flexible law $`s(xs)=(sx)s`$.
2. On $`V_+`$, $`sx=xs`$. On $`V_-`$, $`sx=x\bar s`$: the elements of $`V_-`$ are imaginary and orthogonal to $`\mathop{\mathrm{Im}}\nolimits s`$, so they anticommute with it.
3. $`L\cap V_+=\mathbb Z\cdot2+\mathbb Z\cdot s\cong\mathbb Z[\alpha]s`$ and $`L\cap V_-=A_6`$, both of determinant $`7`$. By step 2 of 36.1, $`7L`$ lies in their sum, which has index $`7`$ in $`L`$.
4. Let $`D=L_s-R_s`$, so $`Dx=sx-xs`$. Then $`D=0`$ on $`V_+`$, $`D^2=-7`$ on $`V_-`$, and $`D^3=-7D`$. The split in 36.1 is $`7x=(7x+D^2x)+(-D^2x)`$.
5. Modulo $`2L`$, the four index-16 sublattices $`sL,\ \bar sL,\ Ls,\ L\bar s`$ each have dimension $`4`$. $`sL`$ meets $`Ls`$ in dimension $`1`$ and $`L\bar s`$ in dimension $`3`$. This is the shadow of the $`1+3`$ split over $`\mathbb Z[\alpha]`$ in item 3.

So **left multiplication is right multiplication with the Galois automorphism $`\alpha\mapsto\bar\alpha`$ applied on the $`A_6`$ part.** As Hermitian $`\mathbb Z[\alpha]`$-lattices, $`L\supseteq\mathbb Z[\alpha]s\perp A_6`$ with index $`7`$, and $`A_6`$ has rank $`3`$ over $`\mathbb Z[\alpha]`$. □

**Logged 36.4.** The Weyl group of $`A_6`$ is $`S_7`$, of order $`7!=5040`$. This $`A_6`$ arises because $`s`$ treats the seven imaginary units symmetrically. No further meaning is claimed.

### Part C. The split on $`\Lambda_{\mathbb O}`$

**Computation 36.5.** Let $`\Lambda_+=\Lambda_{\mathbb O}\cap V_+^3`$ and $`\Lambda_-=\Lambda_{\mathbb O}\cap V_-^3`$.

| | rank | determinant | vectors of norm 4 | $`L_s`$ acts as |
|---|--:|--:|--:|---|
| $`\Lambda_+`$ | 6 | $`7^3`$ | 42 | $`R_s`$ |
| $`\Lambda_-`$ | 18 | $`7^3`$ | 5418 | $`R_{\bar s}=-1-R_s`$ |

$`\Lambda_+\perp\Lambda_-`$ has index $`7^3`$ in $`\Lambda_{\mathbb O}`$.

- $`\Lambda_+`$ and $`\sqrt7`$ times its dual have the same counts ($`42`$ of norm $`4`$, $`56`$ of norm $`6`$), consistent with a $`7`$-modular lattice.
- Since $`\Lambda_{\mathbb O}=P_b\otimes_{\mathbb Z[\alpha]}(L,R_s)`$ (Finding 35.2) and $`L\cap V_+=\mathbb Z[\alpha]s`$ is free of rank $`1`$, $`\Lambda_+`$ is $`P_b\otimes\mathbb Z[\alpha]s`$, a copy of the Barnes lattice $`P_b`$.
- $`\Lambda_-`$ is $`P_b\otimes A_6`$.

**Corollary 36.6 (structure no. 7 from no. 8).** On $`\Lambda_{\mathbb O}`$, the left structure $`L_s`$ (Hentschel–Nebe no. 7) equals the right structure $`R_s`$ (no. 8) on the Barnes sublattice $`\Lambda_+`$, and equals its Galois conjugate $`R_{\bar s}`$ on the rank-18 complement $`\Lambda_-`$. $`\Lambda_{\mathbb O}`$ is not the orthogonal sum of the two parts. That the twisted operator still preserves it is exactly Proposition 35.6.

### Part D. The extremal model

**Computation 36.7.** $`L_s`$ does not preserve $`\Lambda'`$ of Theorem 29.4: its matrix on a basis of $`\Lambda'`$ has denominators $`4`$. So $`\Lambda'`$ carries the right structure only, and the left structure is particular to Wilson's lattice.

### Grade and scope

- **Grade.**
  - 36.1 and 36.3 are Propositions. The certificate checks every ingredient.
  - 36.2, 36.5 and 36.7 are Computations.
  - The identification of $`\Lambda_+`$ with $`P_b`$ follows from 35.2. The invariants agree.
  - 36.4 is Logged.
- **Classical.** That $`L_s`$ and $`R_s`$ commute (flexibility), and that left and right multiplication by an octonion differ by conjugation on the orthogonal complement of its complex line, are standard octonion algebra. $`E_8\supseteq A_6\perp(\text{rank }2,\det 7)`$ is a standard sublattice.
- **New here, as far as we know** (not yet searched):
  - the hand proof 36.1;
  - the Barnes/rank-18 split of $`\Lambda_{\mathbb O}`$;
  - its reading of structure no. 7 as no. 8 twisted on $`P_b\otimes A_6`$.
- **Open 36.8.** Identify $`\Lambda_-=P_b\otimes A_6`$: rank 18, determinant $`7^3`$, minimum $`4`$, kissing number $`5418`$. Then see whether the same split explains the norm-6 count $`612864`$ of structure no. 7 from that of no. 8. *(First half closed by Theorem 50.2: $`\Lambda_-\cong\Omega_7(-1)`$, the lattice moved by a symplectic automorphism of order 7 of a K3 surface. The second half is open.)*

**Floor, 8 October 2026.** As in 35, with 35.6 now proved by hand (36.1) and Open 36.8 added.

---

## 37. Supplement, 8 October 2026: from $`s`$ to the Monster

Three questions came up in discussion on 8 October. Does left-versus-right multiplication hide an "$`i`$"? What happens when you step back and forth? Does the $`2{\cdot}A_7`$ of Computation 27.8 sit inside the Monster in a recognisable way? This supplement records the answers that hold up.

- **Part A** finds the octonion $`i`$ inside $`s`$. It also finds the exact angle of the back-and-forth step.
- **Part B** builds $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ from $`s`$ inside $`\mathrm{Co}_0=\mathrm{Aut}(\Lambda_{\mathbb O})`$. It computes the frame shape of every element and follows the fixed-point-free ones to 39 classes of the Monster.

Certificate: `scripts/s_to_monster.py` (standard library, exact, about 20 seconds). The interactive companion is the s-Structure Lab, `tools/s-structure-lab/`.

### Part A. The octonion $`i`$ inside $`s`$

**Proposition 37.1.** Put $`w=i_0+i_1+\cdots+i_6`$.

1. $`w=2s+1`$ and $`w^2=-7`$. So $`u=w/\sqrt7`$ is a unit imaginary octonion, and $`s=\tfrac12(-1+\sqrt7\,u)`$. This is $`\alpha=\tfrac12(-1+\sqrt{-7})`$ with $`i`$ replaced by $`u`$.
2. $`L_w^2=R_w^2=-7`$ on all of $`\mathbb O`$. So left and right multiplication by $`u`$ are both complex structures, both "an $`i`$".
3. On $`V_+=\mathbb Q1+\mathbb Qs`$, $`wx=xw`$: left and right multiplication give the same $`i`$. On $`V_-`$, $`wx=-xw`$: they give opposite $`i`$'s, so $`L_u+R_u=0`$ there.
4. $`\tan(\arg s)=-\sqrt7`$. Here $`\mathop{\mathrm{Re}}\nolimits s=-\tfrac12`$ and $`|\mathop{\mathrm{Im}}\nolimits s|^2=\tfrac74`$.

*Proof.* (1) $`(2s+1)^2=4(s^2+s)+1=-7`$. (2) Alternativity: $`w(wx)=(ww)x`$. (3) Imaginary octonions orthogonal to $`w`$ anticommute with it. (4) Divide the imaginary length by the real part. □

So the $`i`$ is $`u`$ itself, and left and right are two copies of it. Where they cancel, on $`V_-`$, they are $`i`$ and $`-i`$. That is the conjugation of 36.3, not a new $`i`$.

**Proposition 37.2 (the back-and-forth step).** Let $`c(x)=s\,x\,s^{-1}=\tfrac12\,s\,x\,\bar s`$. This is well defined by the flexible law.

1. $`c`$ fixes $`V_+`$ pointwise.
2. On $`V_-`$, $`c`$ is a rotation with $`\langle x,c(x)\rangle=-\tfrac34|x|^2`$, so its angle has cosine $`-\tfrac34`$ (about $`138.59^\circ`$). It equals left multiplication by $`s/\sqrt2`$, applied twice. Half a step is a turn through $`\arg s`$ itself.
3. $`c`$ has infinite order. The cosine $`-\tfrac34`$ is rational but not $`0,\pm\tfrac12,\pm1`$, so by Niven's theorem the angle is not a rational multiple of $`\pi`$. Equivalently, $`s^2/2=-1-s/2`$ is not an algebraic integer.

*Proof.* On $`V_-`$, $`sx=x\bar s`$ (36.3), so $`c(x)=\tfrac12x\bar s^{\,2}`$. The real part of $`\bar s^{\,2}/2`$ is $`-\tfrac34`$. The certificate checks the identity $`\langle x,c(x)\rangle=-\tfrac34|x|^2`$ on a basis of $`V_-`$ and on all pair sums, so it holds for every $`x`$. □

Because $`c`$ has infinite order, it is not a symmetry of $`L`$: every lattice symmetry has finite order. The certificate follows the orbit of $`i_0-i_1`$ for 60 steps; it never returns.

**Logged 37.3.**
- $`e^{\pi u}=-1`$. This is the Euler formula, but it holds for every unit imaginary octonion. It is not special to $`s`$.
- The step angle $`138.59^\circ`$ is $`1.08^\circ`$ from the golden angle $`137.51^\circ`$. Their continued fractions, $`[0;2,1,1,2,16,\dots]`$ and $`[0;2,1,1,1,1,\dots]`$, part at the fifth term.
- $`6!+1=721=7\cdot103`$ is an instance of Wilson's theorem (John Wilson, 1770), $`p\mid(p-1)!+1`$.

No mechanism is claimed for any of these. Not filed: $`110.7^\circ\approx90^\circ+21^\circ`$, which depends on degrees and misses by $`0.3^\circ`$.

### Part B. $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ inside $`\mathrm{Co}_0`$, and the Monster

**Proposition 37.4.** Let $`M\subset\mathbb Z[\alpha]^3`$ be the Barnes lattice of 27.3: $`a\bmod\alpha`$ lies in the repetition code and $`a\bmod\bar\alpha`$ in the even-weight code. Its minimum is $`4`$, with 42 minimal vectors.

1. The $`\mathbb Z[\alpha]`$-isometries of $`M`$ form $`\pm\mathrm{PSL}_2(7)`$, of order 336. The element orders are $`1,2,3,4,6,7,14`$, with counts $`1,43,56,84,56,48,48`$.
2. Each acts on $`L^3`$ through right multiplication by $`\mathbb Z[s]`$, by $`x_i\mapsto\sum_jx_j\,c_{ji}`$ with $`\alpha\mapsto s`$. Each such map preserves $`\Lambda_{\mathbb O}=L\otimes_{\mathbb Z[\alpha]}M`$ isometrically.
3. The $`2{\cdot}A_7`$ of 27.8 acts diagonally and commutes with these maps.

Together they give $`G=\mathrm{PSL}_2(7)\times2{\cdot}A_7`$, of order $`846720`$, inside $`\mathrm{Co}_0`$. This is the $`\mathbb Z[\alpha]`$-automorphism group of Hermitian structure no. 8 in Nebe's table (Supplement 28), now built explicitly.

Its image in $`\mathrm{Co}_1`$ is $`A_7\times L_2(7)`$, of order $`423360`$. That is the order and shape of the index-2 subgroup of $`\mathrm{Co}_1`$'s 17th maximal subgroup $`(A_7\times L_2(7)){:}2`$, of order $`846720`$ (ATLAS; GAP character table library). The identification is expected; conjugacy is proved in 39.3.

*Proof.* Everything is checked exactly on generators:
- isometry and $`\mathbb Z[\alpha]`$-linearity;
- that the images of a $`\mathbb Z`$-basis of $`\Lambda_{\mathbb O}`$ satisfy Wilson's rule;
- that the two actions commute;
- the closures, of 336 and 5040 elements, with their element orders. □

**Computation 37.5 (frame shapes and Monster classes).** The $`846720`$ elements of $`G`$ have exactly 54 distinct frame shapes on $`\Lambda_{\mathbb O}\otimes\mathbb Q`$.

- **Method.** Traces of powers $`p^d\otimes g^d`$ are computed over $`\mathbb Q(\alpha)`$, from the 12 classes of $`\pm\mathrm{PSL}_2(7)`$ and the 16 classes of $`2{\cdot}A_7`$. The 24-dimensional trace formula is cross-checked directly on sample pairs.
- **All 54 are $`\mathrm{Co}_0`$ classes.** Every one is the frame shape of a $`\mathrm{Co}_0`$ class in Duncan–Mack-Crane (2014), Table 1, where all 160 frame shapes are distinct. That is an independent consistency check.
- **39 reach the Monster.** 39 of the shapes are fixed-point-free. That covers $`675559`$ elements, or $`79.8\%`$. For these, Conway–Norton's correspondence (Duncan–Mack-Crane, Table 2) gives $`1/\eta_g`$ as, up to a constant, the McKay–Thompson series of a Monster class. The 39 classes are distinct:

| order | frame shape | elements | $`\mathrm{Co}_0`$ | Monster |
|--:|---|--:|---|---|
| 2 | $`2^{24}/1^{24}`$ | 1 | 2A | 2B |
| 3 | $`3^{12}/1^{12}`$ | 70 | 3A | 3B |
| 4 | $`4^{8}/1^{8}`$ | 42 | 4C | 4C |
| 4 | $`4^{12}/2^{12}`$ | 4620 | 4A | 4D |
| 5 | $`5^{6}/1^{6}`$ | 504 | 5A | 5B |
| 6 | $`1^{12}6^{12}/2^{12}3^{12}`$ | 70 | 6A | 6B |
| 6 | $`2^{6}6^{6}/1^{6}3^{6}`$ | 280 | 6B | 6C |
| 6 | $`3^{4}6^{4}/1^{4}2^{4}`$ | 1470 | 6E | 6D |
| 6 | $`1^{4}6^{8}/2^{8}3^{4}`$ | 1470 | 6F | 6E |
| 6 | $`6^{8}/3^{8}`$ | 19656 | 6D | 6F |
| 7 | $`7^{4}/1^{4}`$ | 17328 | 7A | 7B |
| 8 | $`8^{6}/4^{6}`$ | 80640 | 8A | 8F |
| 10 | $`5^{2}10^{2}/1^{2}2^{2}`$ | 10584 | 10D | 10C |
| 10 | $`1^{6}10^{6}/2^{6}5^{6}`$ | 504 | 10A | 10D |
| 10 | $`1^{2}10^{4}/2^{4}5^{2}`$ | 10584 | 10E | 10E |
| 12 | $`2^{4}3^{4}12^{4}/1^{4}4^{4}6^{4}`$ | 2940 | 12C | 12B |
| 12 | $`4^{2}12^{2}/1^{2}3^{2}`$ | 11760 | 12J | 12E |
| 12 | $`2^{6}12^{6}/4^{6}6^{6}`$ | 9240 | 12A | 12F |
| 12 | $`6^{2}12^{2}/2^{2}4^{2}`$ | 17640 | 12F | 12G |
| 12 | $`1^{4}12^{4}/3^{4}4^{4}`$ | 2940 | 12D | 12H |
| 12 | $`12^{4}/6^{4}`$ | 35280 | 12B | 12J |
| 14 | $`2^{3}14^{3}/1^{3}7^{3}`$ | 18000 | 14B | 14B |
| 14 | $`1^{4}14^{4}/2^{4}7^{4}`$ | 17328 | 14A | 14C |
| 15 | $`15^{2}/3^{2}`$ | 28224 | 15C | 15D |
| 20 | $`2^{2}5^{2}20^{2}/1^{2}4^{2}10^{2}`$ | 21168 | 20C | 20C |
| 20 | $`1^{2}20^{2}/4^{2}5^{2}`$ | 21168 | 20D | 20F |
| 21 | $`7\cdot21/1\cdot3`$ | 13440 | 21B | 21B |
| 21 | $`1^{2}21^{2}/3^{2}7^{2}`$ | 3360 | 21A | 21D |
| 24 | $`24^{2}/12^{2}`$ | 70560 | 24B | 24J |
| 28 | $`4\cdot28/1\cdot7`$ | 30240 | 28C | 28C |
| 28 | $`2^{2}28^{2}/4^{2}14^{2}`$ | 10080 | 28A | 28D |
| 30 | $`3^{2}30^{2}/6^{2}15^{2}`$ | 28224 | 30C | 30E |
| 35 | $`1\cdot35/5\cdot7`$ | 24192 | 35A | 35B |
| 42 | $`2^{2}3^{2}7^{2}42^{2}/1^{2}6^{2}14^{2}21^{2}`$ | 3360 | 42A | 42B |
| 42 | $`6\cdot42/3\cdot21`$ | 40320 | 42C | 42C |
| 42 | $`1\cdot3\cdot14\cdot42/2\cdot6\cdot7\cdot21`$ | 13440 | 42B | 42D |
| 56 | $`4\cdot56/8\cdot28`$ | 60480 | 56AB | 56BC |
| 70 | $`2\cdot5\cdot7\cdot70/1\cdot10\cdot14\cdot35`$ | 24192 | 70A | 70B |
| 84 | $`4\cdot6\cdot14\cdot84/2\cdot12\cdot28\cdot42`$ | 20160 | 84A | 84B |

- **The other 15 have fixed points.** Their $`\mathrm{Co}_0`$ classes are 1A, 2B, 2C, 3B, 3D, 4B, 4G, 6K, 6L, 7B, 12I, 14C, 14D, 21C and 28B. The full list is printed by the certificate.

**Reading.** The Monster classes are reached through the centralizer $`2^{1+24}.\mathrm{Co}_1`$ of a 2B involution, where $`\mathrm{Co}_0`$ elements lift. The statement is about which classes are met, not a new embedding.

Only the primes $`2,3,5,7`$ occur, as they must, since $`|G|=2^{7}3^{3}5\cdot7^{2}`$. The Monster primes $`17,19,29,31,41,47,59,71`$ do not divide $`|\mathrm{Co}_0|`$ at all, so no element of the Leech lattice's group can reach them. The 71 of 37.6 lies beyond this route.

**Identity 37.6 (cited arithmetic used in the discussion).**
- $`196883=47\cdot59\cdot71`$.
- $`196884=300+196560+24`$. This is the weight-2 space of the moonshine module built from the Leech lattice (Frenkel–Lepowsky–Meurman 1988). The 196560 is the minimal-vector count of 28.1.
- The shells of $`L`$ with $`|x|^2=2n`$ have $`240\,\sigma_3(n)`$ vectors. Their Dirichlet series is $`240\,\zeta(s)\zeta(s-3)`$.
- The Leech counts are $`\tfrac{65520}{691}(\sigma_{11}(n)-\tau(n))`$. This gives $`0,196560,16773120`$ for $`n=1,2,3`$.
- Cited, not computed here: since $`71`$ divides $`|\mathbb M|`$ exactly once and $`71\mid196883`$, the 196883-dimensional character has 71-defect zero. So an element of order 71 splits that space into $`2773=47\cdot59`$ copies of its regular representation. In each copy, $`70=\varphi(71)`$ directions rotate.

### Grade and scope

- **Grade.**
  - 37.1, 37.2 and 37.4 are Propositions, certified.
  - 37.5 is a Computation, certified. The $`\mathrm{Co}_0`$ and Monster class labels are Cited from Duncan–Mack-Crane, Tables 1 and 2 (transcribed into the certificate), and from Conway–Norton.
  - 37.3 is Logged.
  - 37.6 is Identity / Cited.
- **Not new.** The group $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ as $`\mathrm{Aut}_{\mathbb Z[\alpha]}`$ of structure no. 8 is Nebe's. $`(A_7\times L_2(7)){:}2`$ is a known maximal subgroup of $`\mathrm{Co}_1`$. The frame-shape-to-Monster correspondence is Conway–Norton's and Queen's, tabulated by Duncan–Mack-Crane.
- **New here, as far as we know** (not yet searched):
  - building this subgroup from Wilson's $`s`$ alone, in octonions;
  - its complete class census against the $`\mathrm{Co}_0`$ and Monster tables;
  - the exact step angle $`\cos=-\tfrac34`$.
- **Open 37.7.**
  1. *(Closed by 38.3.)* Find the $`{:}2`$: an isometry of $`\Lambda_{\mathbb O}`$ that normalizes $`G`$ and exchanges $`s`$ with $`\bar s`$ (a Galois-semilinear map). That would complete $`(A_7\times L_2(7)){:}2`$, and it should connect with the left/right twist of Supplement 36.
  2. *(Closed by 39.3.)* Prove that $`G/\{\pm1\}`$ is conjugate to the derived subgroup of that maximal subgroup.
  3. *(Closed by 39.6–39.9.)* Certify the Lab observations of 37.8.

**Logged 37.8 (Lab observations; certified in 39.6–39.9).** These come from the s-Structure Lab (`tools/s-structure-lab/`, whose arithmetic test reproduces 196560, 1008000, 612864, 0 and the 1026 operators of 28.4).
1. Among all $`256^3`$ slot-wise left or right multiplications by the 128 elements $`\tfrac12(-1\pm i_0\pm\cdots\pm i_6)`$, only $`R_s`$ and $`R_{\bar s}`$ preserve $`\Lambda'`$. Both give Nebe row 1.
2. Diagonal $`L_t`$ preserves $`\Lambda_{\mathbb O}`$ for exactly 16 of the 128 values of $`t`$: those whose minus-sign pattern is a word of the $`[7,4]`$ Hamming code. Diagonal $`R_t`$ preserves it only for $`t=s,\bar s`$.
3. The norm-6 counts split over the 4095 non-zero classes as follows:
   - $`R_s`$: $`2625\times384`$, and $`1470`$ classes contribute $`0`$;
   - $`L_s`$: $`7\times3072+196\times768+1960\times192+1344\times48`$, and $`588`$ classes contribute $`0`$.

   This is data for Open 36.8.
4. In the code map of 27.3 at length 4, 8 of the 67 codes give rootless even unimodular lattices of rank 32. These are the repetition code, the even-weight code, and one class of 6 two-dimensional codes; all have 146880 vectors of norm 4. Compare with Quebbemann (1984) before any claim.

**Floor, 8 October 2026.** As in 36, with Open 37.7 added. Brocard $`n\ge8`$ and Open Problems 105A, 110 and 111 are unchanged.

---

## 38. Supplement, 8 October 2026: the Galois twist, and $`(A_7\times L_2(7)){:}2`$

Open 37.7(1) asked for a symmetry of $`\Lambda_{\mathbb O}`$ that normalizes $`G=\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ and exchanges $`s`$ with $`\bar s`$. It exists, and it is an involution with a short formula. Together with $`G`$ it gives a subgroup of $`\mathrm{Co}_0`$ whose image in $`\mathrm{Co}_1`$ has the order and shape of the maximal subgroup $`(A_7\times L_2(7)){:}2`$. The new coset reaches seven more Monster classes.

Certificate: `scripts/s_twist.py` (standard library, exact, about one minute).

**Proposition 38.1 (the twist on $`L`$).** Let $`\rho_s(x)=x-\langle x,s\rangle s`$ be the reflection in $`s`$, and let $`\pi`$ fix the real unit and send $`i_t\mapsto i_{-t}`$ (indices mod 7). Put $`\tau=\pi\circ\rho_s`$: reflect, then reverse the indices. Then:

1. $`\tau`$ is an isometry of $`L`$ with $`\tau^2=1`$.
2. $`\tau(xs)=\tau(x)\,\bar s`$ for all $`x`$: it turns right multiplication by $`s`$ into right multiplication by $`\bar s`$.
3. $`\tau(s)=-s`$ and $`\tau(1)=1+\tfrac12s`$, so $`\tau`$ is not an algebra map.

In coordinates, $`4\tau`$ is the integer matrix with first row $`(3,1,1,1,1,1,1,1)`$. Its other rows are $`1`$ in the real position, $`3`$ in position $`-t`$ and $`-1`$ elsewhere.

The maps $`\tau g`$, for $`g\in2{\cdot}A_7`$, are exactly the 5040 isometries of $`L`$ that turn $`R_s`$ into $`R_{\bar s}`$. If $`\tau'`$ is another, then $`\tau^{-1}\tau'`$ commutes with $`R_s`$, so it lies in $`2{\cdot}A_7`$ by 27.8.

Neither $`\pi`$ nor $`\tau`$ respects the multiplication. $`\pi`$ carries the Fano lines $`\{t,t+1,t+3\}`$ to the complementary plane $`\{t,t+2,t+3\}`$. Plain conjugation $`x\mapsto\bar x`$ does not preserve $`L`$ at all, because it flips the parity of the number of minus signs. $`\tau`$ is the replacement that does.

**Proposition 38.2 (the twist on the Barnes lattice).** Put $`\kappa(a)=\bar a\,C`$ with
```math
C=\begin{pmatrix}1&0&0\\0&\alpha/2&\alpha/2\\0&\alpha/2&-\alpha/2\end{pmatrix}.
```
Then $`\kappa`$ is a conjugate-linear isometry of $`M`$, so $`h(\kappa a,\kappa b)=\overline{h(a,b)}`$. It permutes the 42 minimal vectors and satisfies $`\kappa^2=1`$. The 336 maps $`\kappa p`$, for $`p\in\pm\mathrm{PSL}_2(7)`$, are its coset.

**Proposition 38.3 (the involution $`\sigma`$).** Define
```math
\sigma(x,y,z)=\Big(\tau x,\ \tfrac12(\tau y+\tau z)\,s,\ \tfrac12(\tau y-\tau z)\,s\Big),
```
which is $`\kappa\otimes\tau`$ on $`\Lambda_{\mathbb O}=L\otimes_{\mathbb Z[\alpha]}M`$.

1. $`\sigma`$ maps $`\Lambda_{\mathbb O}`$ onto itself isometrically, and $`\sigma^2=1`$.
2. $`\sigma R_s=R_{\bar s}\sigma`$: it carries Hermitian structure no. 8 to its Galois conjugate.
3. $`\sigma`$ normalizes $`G`$. Conjugation by $`\sigma`$ sends $`p\mapsto\kappa p\kappa`$ on the $`\mathrm{PSL}_2(7)`$ side and $`g\mapsto\tau g\tau`$ on the $`2{\cdot}A_7`$ side. It acts by an outer automorphism on each factor: an element of order 7 has a non-real $`\mathbb Q(\alpha)`$-trace $`t`$, and its conjugate has trace $`\bar t`$, so the two are not conjugate in $`G`$.
4. So $`H=G\rtimes\langle\sigma\rangle=(\mathrm{PSL}_2(7)\times2{\cdot}A_7){:}2`$ has order $`1693440`$ and lies in $`\mathrm{Co}_0`$. Its image in $`\mathrm{Co}_1`$ has order $`846720`$ and the shape $`(A_7\times L_2(7)){:}2`$ of $`\mathrm{Co}_1`$'s 17th maximal subgroup (ATLAS; GAP character table library), and is conjugate to it (39.3).
5. $`\sigma`$ itself has frame shape $`2^{12}`$, which is $`\mathrm{Co}_0`$ class 2D.

*Proof.* Every item is checked exactly. The certificate checks the basis images against Wilson's rule, the Gram matrix, and $`\sigma^2`$ on a basis. It checks normalization on all 336 and all 5040 elements, and computes the traces exactly. □

This answers Open 37.7(1). The Galois twist $`\alpha\mapsto\bar\alpha`$ appeared in 36.6 only on the rank-18 part $`\Lambda_-`$, where left multiplication equals $`R_{\bar s}`$. Here it is realized globally, by a symmetry of the whole lattice. $`\sigma`$ does not preserve $`\Lambda'`$: denominators $`2`$ appear.

**Computation 38.4 (the new coset).** The coset $`\sigma G`$ has $`846720`$ elements with 18 frame shapes.
- **All in the table.** Every one of the 18 is a $`\mathrm{Co}_0`$ frame shape in Duncan–Mack-Crane, Table 1.
- **Classes used.** $`G`$ has 8 twisted conjugacy classes on the $`\mathrm{PSL}_2(7)`$ side (sizes $`28,28,42,42,42,42,56,56`$) and 10 on the $`2{\cdot}A_7`$ side (sizes $`42,210,420,420,420,504,504,840,840,840`$).
- **Element orders.** Every element of the coset has even order, between 2 and 60.

| order | frame shape | elements | $`\mathrm{Co}_0`$ | Monster |
|--:|---|--:|---|---|
| 2 | $`2^{12}`$ | 5880 | 2D | |
| 4 | $`4^{12}/2^{12}`$ | 1176 | 4A | 4D |
| 6 | $`2^{3}6^{3}`$ | 47040 | 6O | |
| 6 | $`6^{4}`$ | 105840 | 6P | |
| 8 | $`8^{4}/2^{4}`$ | 3528 | 8B | **8D** |
| 8 | $`2^{4}8^{4}/4^{4}`$ | 17640 | 8C | |
| 8 | $`8^{6}/4^{6}`$ | 11760 | 8A | 8F |
| 8 | $`4^{2}8^{2}`$ | 35280 | 8I | |
| 12 | $`2^{6}12^{6}/4^{6}6^{6}`$ | 23520 | 12A | 12F |
| 12 | $`12^{4}/6^{4}`$ | 49392 | 12B | 12J |
| 20 | $`2^{3}20^{3}/4^{3}10^{3}`$ | 28224 | 20A | **20E** |
| 24 | $`24^{2}/12^{2}`$ | 70560 | 24B | 24J |
| 24 | $`2\cdot6\cdot8\cdot24/4\cdot12`$ | 141120 | 24H | |
| 24 | $`2^{2}24^{2}/6^{2}8^{2}`$ | 70560 | 24C | **24H** |
| 24 | $`12\cdot24/4\cdot8`$ | 70560 | 24G | **24G** |
| 24 | $`4^{3}24^{3}/8^{3}12^{3}`$ | 23520 | 24A | **24F** |
| 40 | $`2\cdot40/8\cdot10`$ | 84672 | 40AB | **40CD** |
| 60 | $`6\cdot60/12\cdot30`$ | 56448 | 60B | **60F** |

Twelve of the shapes are fixed-point-free. Seven of their Monster classes, in bold, are not reached by $`G`$: 8D, 20E, 24F, 24G, 24H, 40CD and 60F. So $`H`$ reaches **46** Monster classes in all. The Monster labels come from Table 2 of the same paper, by the Conway–Norton correspondence, as in 37.5.

### Grade and scope

- **Grade.** 38.1–38.3 are Propositions, certified. 38.4 is a Computation, certified; the class labels are Cited.
- **Not new.** $`(A_7\times L_2(7)){:}2`$ is a maximal subgroup of $`\mathrm{Co}_1`$ (ATLAS). That structure no. 8 is Galois self-conjugate is in Nebe 2012: §2.1 gives the conjugating isometry, and the paragraph after Remark 2.2 says so (Credit note 40.5).
- **New here, as far as we know** (not yet searched):
  - the explicit octonionic involution $`\sigma`$ (reflect in $`s`$, reverse the indices, mix slots 2 and 3 through $`s/2`$);
  - the complete frame-shape census of the coset;
  - that the twist of 36.6 is realized by a symmetry of $`\Lambda_{\mathbb O}`$.
- **Open 38.5.**
  1. *(Closed by 39.3.)* Prove that $`H/\{\pm1\}`$ is conjugate to the ATLAS maximal subgroup. Order and shape agree; a class-fusion comparison would settle it.
  2. *(Closed by 39.4.)* Find the analogous twist for $`\Lambda'`$, which carries both $`R_s`$ and $`R_{\bar s}`$ (Logged 37.8(1)).
  3. *(Closed by 39.6–39.9.)* Certify the Lab observations of 37.8.

**Floor, 8 October 2026.** Open 37.7(1) is closed by 38.3. Opens 37.7(2–3) carry over as 38.5(1, 3).

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 7 of 18** · [← Chapter 6](chapter-06.md) · [Chapter 8 →](chapter-08.md)
