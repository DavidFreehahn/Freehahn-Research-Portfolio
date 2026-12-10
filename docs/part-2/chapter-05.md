**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 5 of 19** · [← Chapter 4](chapter-04.md) · [Chapter 6 →](chapter-06.md)

---

## 21. Supplement, 29 September 2026, third pass

Rows 16, 32, 34–35, 37–38, 60, 61, 66, from the working notes supplied after Supplement 20, regenerated.

**Computation 21.1 (Registry 16, with base rate).** $`3991=13\cdot307`$, a unit modulo $`5040`$. The quadratic characters of $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ form $`\mathbb{F}_2^5`$ (two from modulo $`16`$, one each from $`9,5,7`$). Exactly $`4`$ of the $`32`$ are constant on $`\{41,53,71,83,3991\}`$: a Klein four-group, so the five residues lie in one coset of an index-$`4`$ subgroup. The statement stands. Base rate, $`20000`$ random $`5`$-sets of units: $`2`$ constant characters $`60.0\%`$, $`4`$ constant $`37.2\%`$, $`8`$ constant $`2.8\%`$, $`16`$ constant $`0.02\%`$. About $`40\%`$ of random $`5`$-sets localize at least this far. Grade as Logged with that base rate, not as a signal.

**Remark 21.2 (Registry 32, arithmetic of the note).** The matrix $`A`$ is not in the file, so the $`179`$ is not regenerated. The note's other figures are internally consistent: $`179\cdot 128=22912`$, and $`759\cdot 128=97152`$ is exactly the count of Leech minimal vectors of shape $`(\pm2^8,0^{16})`$ (Computation 19.10). Correction 20.1 (pure circulants can work) still applies to the general wording.

**Computation 21.3 (Registry 34–35).** Largest prime dividing the order: $`\lvert W(F_4)\rvert=2^7 3^2`$ gives $`3`$; $`\lvert W(E_8)\rvert=2\cdot8\cdot12\cdot14\cdot18\cdot20\cdot24\cdot30=696729600=2^{14}3^5 5^2 7`$ gives $`7`$; $`\lvert M_{24}\rvert`$ and $`\lvert\mathrm{Co}_0\rvert=2^{22}3^9 5^4 7^2\cdot11\cdot13\cdot23`$ give $`23`$; $`\lvert\mathbb{M}\rvert`$ gives $`71`$. $`196883=47\cdot59\cdot71`$, the three largest supersingular primes. The ladder $`3\to7\to23\to71`$ stands as stated. It is a list of four orders, not a chain of maps.

**Computation 21.4 (Registry 37–38).** To $`60`$ digits, $`j\bigl(\tfrac{1+\sqrt{-163}}{2}\bigr)=-640320^3`$, $`j\bigl(\tfrac{1+\sqrt{-67}}{2}\bigr)=-5280^3`$, $`j\bigl(\tfrac{1+\sqrt{-43}}{2}\bigr)=-960^3`$ (imaginary parts below $`10^{-46}`$). Rabinowitsch as in 20.8. The cited chain stands. "Connects to the Monster through $`j`$" is the cited theorem (Borcherds 1992); no new map is claimed.

**Computation 21.5 (Registry 60).** Of the $`360`$ twin-admissible residues modulo $`5040`$, all are $`\equiv 5\pmod 6`$, all have digital root in $`\{1,2,4,5,7,8\}`$, and exactly $`120`$ have digital root in $`\{1,4,7,8\}`$, all of them $`\equiv 8\pmod 9`$. Lemma stands.

**Computation 21.6 (Registry 61).** Residues of $`41,53,71,83,3991`$ modulo $`23`$: $`18,7,2,14,12`$. Signed Legendre symbols $`+1,-1,+1,-1,+1`$, sum $`+1`$. Euler's criterion unsigned gives $`1,22,1,22,1`$, sum $`47`$: the reported defect, reproduced exactly. Correction stands; null standard deviation $`\sqrt5`$.

**Correction 21.7 (Registry 66, not reproduced; superseded by 23.3).** On $`\Lambda_{\mathbb O}`$ as built in 20.5 (pair sums in $`Ls`$, triple in $`L\bar s`$), with all $`196560`$ minimal vectors checked (they span the lattice, so this decides preservation):

| map | preserves $`\Lambda_{\mathbb O}`$ |
|---|---|
| $`(x,y,z)\mapsto(y,z,x)`$, $`(y,x,z)`$ | yes |
| sign changes on any slots | yes |
| one slot $`\mapsto`$ $`xu`$ or $`ux`$, $`1136`$ integral units $`u`$ | only $`u=\pm1`$ |
| $`(xu,yv,zw)`$, $`(ux,vy,wz)`$, $`u,v,w\in J=\{\pm1,\pm i_t\}`$ | only sign changes |
| $`x\mapsto uxu`$ on one slot or all three; $`x\mapsto ux\bar u`$ on all three | only $`u=\pm1`$ |

So the 3-cycle holds, and permutations with sign changes give a monomial group of order $`48`$. "One-slot right multiplication by suitable units yields further symmetries" is not reproduced for any integral unit. The native construction may use other units or non-monomial maps; those are not in this file. A relabelling by any of the $`1344`$ dictionaries (20.4) carries this result across, so a different Fano table does not change it; a lattice with the same bar on both conditions (20.5) would.

**Computation 21.8 (Registry 32, journal code recovered, 29 September).** The construction recovered from the working journals: $`C`$ the $`11\times11`$ circulant with $`C_{ij}=1`$ iff $`i=j`$ or $`j-i\bmod 11\in\{1,3,4,5,9\}`$; $`A`$ the $`12\times12`$ matrix of ones with $`A_{00}=0`$ and $`A_{[1..11],[1..11]}=C`$; $`G=[I_{12}\mid A]`$. Its rows:

    011111111111
    111011100010
    101101110001
    110110111000
    101011011100
    100101101110
    100010110111
    110001011011
    111000101101
    111100010110
    101110001011
    110111000101

Run exactly as written, it gives $`4096`$ codewords with enumerator $`1+759x^8+2576x^{12}+759x^{16}+x^{24}`$: the Golay code. $`AA^{T}\equiv I\pmod 2`$, so $`GG^T\equiv 0`$ and the code is self-dual, as it must be. This is the bordered double circulant of Correction 20.1. Nearby variants were checked: dropping the diagonal of $`C`$, or setting $`A_{00}=1`$, gives minimum weight $`7`$ and $`506`$ weight-$`8`$ words; using non-residues $`\{2,6,7,8,10\}`$ with the diagonal also gives the Golay code; transposing $`C`$ changes nothing. None of the $`32`$ variants gives $`179`$. Truncated enumeration of the correct code does not give $`179`$ either (messages of weight $`\le k`$ give $`11,77,242,517,682,748,759`$).

Consequence for Registry 32. The generator in the journal code is correct. The statement "the defect is in the block $`A`$" does not match the recovered code, so the $`179`$ came from a different matrix or a different routine, not from this one. The Correction's operative conclusion stands: anything computed over the $`179`$-word object is void, and the recomputation runs over $`759\cdot128=97152`$. The matrix above is now in the file and can serve as the repaired standard alongside the cyclic construction.

**Floor.** From the Master 10 block, not regenerated: the units of 66. (The $`179`$ is resolved in Supplement 22.)

---

## 22. Supplement, 30 September 2026: the Golay standard, and corrections cleanup

The original Registry 32 matrix could not be recovered. This supplement replaces it with a certified standard and records why the lost object behaved as it did. It then applies the corrections that were still outstanding across the companion files and indexes every correction in this file.

**Theorem 22.0 (where a weight-8 count of 179 can come from).** Let $`C`$ be a binary self-dual $`[24,12]`$ code with every weight $`\equiv 0\pmod 4`$. Gleason's theorem gives
```math
W_C=(x^8+14x^4y^4+y^8)^3+a\,x^4y^4(x^4-y^4)^4,
```
so $`A_4=a+42`$, $`A_8=591-4a`$, and therefore
```math
A_8 = 759 - 4A_4 .
```
Checked on $`e_8^3`$ ($`A_4=42`$, $`A_8=591`$) and on $`d_{24}^+`$ ($`A_4=66`$, $`A_8=495`$), both built here. The nine such codes at length $`24`$ (Pless–Sloane, *J. Combin. Theory A* **18** (1975)) have $`A_4\le 66`$, attained by $`d_{24}^+`$. Hence $`A_8\ge 495`$ for every self-dual doubly-even $`[24,12]`$ code, and $`A_8=179`$ (which would need $`A_4=145`$) is impossible. The lost matrix did not satisfy $`AA^T\equiv I\pmod 2`$.

**Computation 22.0.1 (forensics on the lost object).**

| object | weight-8 words |
|---|---|
| standard $`A`$ below | $`759`$ |
| any single bit of $`A`$ flipped (all $`144`$) | $`506`$ |
| any two bits flipped (all $`10296`$ pairs) | $`362`$, $`407`$ or $`618`$ |
| random $`12\times 12`$ matrix, $`4000`$ samples | mean $`179.65`$, median $`179`$, s.d. $`12.7`$ |
| random, exact expectation $`\sum_{k\ge1}\binom{12}{k}\binom{12}{8-k}/2^{12}`$ | $`179.44`$ |

None of $`20000`$ random matrices was self-dual. A near-miss of the Golay matrix never drops below $`362`$. The count $`179`$ is the median of a code with no structure at all. The most likely history is a garbled block (wrong array, misindexed fill), not a nearly-correct circulant. This is a fingerprint, not a proof of what the lost file held.

**Definition 22.1 (Golay standard).** $`A_{00}=0`$; the rest of row $`0`$ and column $`0`$ are $`1`$; for $`1\le i,j\le 11`$, $`A_{ij}=1`$ iff $`i=j`$ or $`j-i\bmod 11\in\{1,3,4,5,9\}`$. $`G=[I_{12}\mid A]`$. Rows of $`A`$:

    011111111111
    111011100010
    101101110001
    110110111000
    101011011100
    100101101110
    100010110111
    110001011011
    111000101101
    111100010110
    101110001011
    110111000101

**Certificate 22.1.1.** Four gates, each one line of arithmetic:

1. $`AA^T\equiv I\pmod 2`$: the code is self-dual.
2. Every row of $`G`$ has weight $`8`$ or $`12`$, so $`0\bmod 4`$: with gate 1, every word has weight $`0\bmod 4`$.
3. $`A_8=759`$, equivalently $`A_4=0`$ by Theorem 22.0: minimum weight $`8`$. The $`[24,12,8]`$ binary code is unique up to coordinate permutation (Pless 1968), so this is the Golay code.
4. Explicit equivalences. Coordinate $`i`$ of the standard goes to
   - cyclic code (generator $`x^{11}+x^{10}+x^6+x^5+x^4+x^2+1`$, parity-extended): $`(0,1,2,3,4,5,14,18,23,16,13,9,21,7,22,10,15,19,17,11,12,20,8,6)`$;
   - MOG code (Computation 19.8): $`(0,1,2,3,4,5,10,21,16,14,18,9,20,17,7,23,13,15,22,6,11,19,12,8)`$.

   Each map carries all $`4096`$ words onto the target code. Three independent constructions, one code.

`scripts/golay_standard.py` (standard library only) runs gates 1–4 and exits $`0`$ on success. Tested: the standard passes; one flipped bit fails gates 1–4; a random matrix fails and reports the $`179.44`$ baseline. Gates 1–2 alone exclude the Registry 32 failure mode before any enumeration.

**Correction 22.1.2 (Registry 32, resolved).** Correction 20.1 and Computation 21.8 are superseded by 22.0–22.1. The $`179`$-word object was not self-dual and behaved like an unstructured code. Everything computed over it stays void. The recomputation over $`759\cdot128=97152`$ vectors of shape $`(\pm2^8,0^{16})`$ (Computation 19.10) stands. The registry row now points here.

**Correction 22.2 (Proposition 2.0, $`\delta=1`$).** Proposition 2.0 read "period 2 iff $`\delta\mid 2a_0`$". When $`\delta=1`$ ($`D=a_0^2+1`$) the CF is $`[a_0;\overline{2a_0}]`$, period $`1`$. Corrected statement: period $`2`$ iff $`\delta\ge 2`$ and $`\delta\mid 2a_0`$. On every non-square $`D\le 200000`$, the old wording fails exactly $`447`$ times (all $`\delta=1`$); the corrected wording never fails. For factorials only $`n=2`$ is affected ($`\sqrt2=[1;\overline2]`$, A064025(2) $`=1`$); for $`n\ge 4`$, $`n!-1\equiv 3\pmod 4`$ is not a square. Nothing about Brocard changes. Applied in §2 here, in the lemma record, in the proofs file and in the Program table. First flagged in audit, 18 September.

**Correction 22.3 (instrument briefing).** The Explorer briefing still carried three statements this file had already retracted:

1. §15 listed bare $`\mathrm{period}(\sqrt{n!})=2`$ as equivalent to Brocard. That is Correction 2.1.1; the equivalence is removed and $`\sqrt6`$ is cited.
2. §1, §12 and §13 called multi-classification "the signal". This contradicts the Premise and §10. Reworded as a count, not a test.
3. §3 wrote $`\varphi(5040)=\lvert W(F_4)\rvert`$ and a "totient tower" of Weyl groups without qualification. These are now marked as equal integers, with the groups not isomorphic (Correction 20.2).

The file index line "period 2 ⇔ Brocard" now reads "$`[a_0;\overline{1,2a_0}]`$ ⇔ Brocard".

**Index 22.4 (every correction in this file, 30 September).**

| Correction | Subject | Where the fix now lives |
|---|---|---|
| Front, Registry 157 | $`\lambda(720720)=60`$, not $`5!`$ | front matter; 9.1.3; §R row 157 |
| 2.1.1 | Theorem 2.1 drops bare period 2 | §2; lemma record; proofs; Program; briefing §15 (22.3) |
| 2.1.2 | $`\mathrm{period}(\sqrt{35})=2`$ | §2 |
| 9.1.3 | $`\lambda(720720)=60`$ | §9; §13 |
| 9.26 | the "unique 53" is the selection of the set | §9 |
| 16.6 | $`41\equiv 9\pmod{16}`$ has order 2 | Supplement 16 |
| 17.4 | square gap is not a pure power of 3 | Supplement 17; floor ledger G.1 |
| 19.1 | PARI one-liners | front matter; Appendix P |
| 19.6 | Registry 22 has five order-12 classes | Supplement 19; §R row 22 |
| 20.1 | Registry 32 scope | superseded by 22.1.2 |
| 20.2 | $`1152`$: integers equal, groups not isomorphic | §8; §14; Prop. 7.14; §R rows 10, 24, 158; lemma record; briefing §3 |
| 21.7 | Registry 66 not reproduced | superseded by 23.3 |
| 22.1.2 | Registry 32 resolved by the Golay standard | §R row 32 |
| 22.2 | Prop. 2.0 needs $`\delta\ge 2`$ | §2; lemma record; proofs; Program |
| 22.3 | briefing out of step with the Premise | Explorer briefing |
| §R note | Registry 10 vs 158 | §R header |

**Floor.** Open from the Master 10 block at this point: Registry 66. Closed in Supplement 23.

---

## 23. Supplement, 1 October 2026: native symmetries of $`\Lambda_{\mathbb O}`$, and closing note

Closes Registry 66, the last open row of the Master 10 block.

**Setup.** $`\Lambda_{\mathbb O}=\{(x,y,z)\in L^3:\ x+y,\ y+z,\ z+x\in Ls;\ x+y+z\in L\bar s\}`$, the version that gives the Leech lattice (Computation 20.5). In Wilson's coordinates $`L=\{x\in\mathbb{Z}^8:\sum x_i\ \text{even}\}\cup\{x\in(\mathbb{Z}+\tfrac12)^8:\sum x_i\ \text{odd}\}`$, and $`s=\tfrac12(-1+i_0+\cdots+i_6)\in L`$. Because $`s\bar s=2`$ and the octonions are alternative, $`y\in Ls\iff \tfrac12 y\bar s\in L`$, and $`y\in L\bar s\iff\tfrac12 ys\in L`$.

**Lemma 23.0 (why diagonal maps are the right place to look).** If an $`\mathbb{R}`$-linear $`g`$ satisfies $`gL=L`$, $`g(Ls)=Ls`$ and $`g(L\bar s)=L\bar s`$, then $`(x,y,z)\mapsto(gx,gy,gz)`$ maps $`\Lambda_{\mathbb O}`$ onto itself. *Proof.* The three defining conditions are membership of linear combinations of $`x,y,z`$ in $`L`$, $`Ls`$, $`L\bar s`$, and $`g`$ commutes with sums. □

**Computation 23.0.1 (single octonion products do not reach it).** No map of the following forms satisfies Lemma 23.0 except $`\pm1`$:

- $`x\mapsto a(xb)`$ or $`(ax)b`$, with or without $`x\mapsto\bar x`$, over all $`240^2`$ pairs of octavian units;
- $`ux`$, $`xu`$, $`uxu`$, $`ux\bar u`$, $`\bar uxu`$, $`-u\bar xu`$, with $`u`$ a root of $`L`$ or $`R`$ divided by $`\sqrt2`$;
- $`sx\bar s/2`$, $`\bar sxs/2`$, $`sxs/2`$.

This is why one-slot and simultaneous unit multiplications failed in 20.5 and 21.7.

**Theorem 23.1 (the stabilizer $`H`$).** Let $`H=\{g\in O(8): gL=L,\ g(Ls)=Ls,\ g(L\bar s)=L\bar s\}`$. Then:

1. $`\lvert H\rvert=40320`$, with centre $`\{\pm1\}`$.
2. $`Ls/2L`$ and $`L\bar s/2L`$ are complementary $`4`$-dimensional subspaces of $`L/2L\cong\mathbb{F}_2^8`$, and $`H/\{\pm1\}`$ acts on $`Ls/2L`$ as $`GL_4(2)\cong A_8`$.
3. The extension does not split. $`H`$ has $`211`$ involutions, where $`2\times A_8`$ would have $`631`$. So $`H\cong 2{\cdot}A_8`$, the double cover of $`A_8`$.
4. Element orders: $`1^{1}\,2^{211}\,3^{1232}\,4^{2940}\,5^{1344}\,6^{7952}\,7^{5760}\,8^{5040}\,10^{1344}\,12^{3360}\,14^{5760}\,15^{2688}\,30^{2688}`$.
5. By Lemma 23.0, every $`g\in H`$ acts diagonally on $`\Lambda_{\mathbb O}`$.

$`H`$ is generated by $`g_1=\tfrac12 G_1`$ and $`g_2=\tfrac12 G_2`$, in coordinates $`(1,i_0,\ldots,i_6)`$:

$`G_1`$:

     1  1  0 -1  0  0  0 -1
     1 -1  0 -1  0  0  0  1
     0  0  1  0  1 -1  1  0
     0  0 -1  0  1 -1 -1  0
     0  0 -1  0  1  1  1  0
    -1  1  0 -1  0  0  0  1
     1  1  0  1  0  0  0  1
     0  0  1  0  1  1 -1  0

$`G_2`$:

     1  0  0 -1  1  0  1  0
     1  0  0 -1 -1  0 -1  0
     0 -1 -1  0  0 -1  0 -1
    -1  0  0 -1 -1  0  1  0
     0 -1  1  0  0  1  0 -1
     0  1  1  0  0 -1  0 -1
     0 -1  1  0  0 -1  0  1
    -1  0  0 -1  1  0 -1  0

How it was found: a random walk of $`3.6\times10^6`$ steps through $`W(E_8)`$, keeping the elements that fix $`Ls/2L`$ and $`L\bar s/2L`$; the group was then closed exactly. Checks:

- Each $`g_i`$ fixes $`L`$, $`Ls`$, $`L\bar s`$ (exact rational arithmetic).
- $`(g_1,g_1,g_1)`$ permutes the $`196560`$ minimal vectors.
- $`(g,g,g)`$ keeps all $`196560`$ minimal vectors in $`\Lambda_{\mathbb O}`$ for both generators and for $`25`$ random elements of $`H`$.

**Corollary 23.2 (a frame-preserving group of order $`967680`$).** Together with the sign changes $`(\varepsilon_1x,\varepsilon_2y,\varepsilon_3z)`$ and the six permutations of the slots (all verified in 21.7), $`H`$ gives the group
```math
\bigl(H_{\mathrm{diag}}\cdot 2^3\bigr)\rtimes S_3,\qquad \lvert\,\cdot\,\rvert = 40320\cdot 8/2\cdot 6 = 967680 .
```
The $`/2`$ is $`-1`$, which lies in both $`H_{\mathrm{diag}}`$ and the signs. Maximality among frame-preserving symmetries is not claimed.

**Correction 23.3 (Registry 66, resolved).** The registry's route, "one-slot right multiplication by suitable units", is not reproduced: only $`u=\pm1`$ works, for every integral unit (21.7, 23.0.1). The native route does work, but it is not a unit multiplication. It is the stabilizer of the three lattices $`L`$, $`Ls`$, $`L\bar s`$ that $`s`$ defines: $`H\cong 2{\cdot}A_8`$, acting diagonally. With the 3-cycle the registry already had, it gives 23.2. Correction 21.7 is superseded.

`scripts/octoleech_symmetry.py` (standard library only) checks Lemma 23.0's three conditions for $`g_1,g_2`$ in exact arithmetic. With `--order` it regenerates $`H`$: $`40320`$ elements, centre of size $`2`$, in about ten seconds. A perturbed generator fails.

**Closing note (1 October 2026).** Every Master 10 certificate row whose statement can be read from its title has now been regenerated or corrected: Supplements 19–23, with the index in 22.4 and the additions below. Open from this block: nothing. Open in the program: Brocard–Ramanujan for $`n\ge 8`$ (Open 7.3), and the Logged rows of §R.

| Correction | Subject | Where the fix now lives |
|---|---|---|
| 21.7 | Registry 66 not reproduced | superseded by 23.3 |
| 23.3 | Registry 66 resolved: $`H\cong 2{\cdot}A_8`$ acting diagonally | §R row 66 |

---

## 24. Supplement, 1 October 2026: Mersenne/Golay, the Gross–Zagier predictor, and the archive audit

Two parts. Part A files the results that came out of the work after Supplement 23 closed. Part B records an audit of 22 older framework documents (December 2025 – July 2026). Every number in Part B is regenerated by `scripts/archive_checks.py` (standard library only, exit $`0`$ on success; `--full` sieves to $`10^7`$).

### Part A. New results

**Identity 24.A1 ($`M_{11}`$ and the Golay code).** $`M_{11}=2^{11}-1=2047=23\cdot 89`$, and $`\mathop{\mathrm{ord}}\nolimits _{23}(2)=\mathop{\mathrm{ord}}\nolimits _{89}(2)=11`$. Of the $`186`$ irreducible binary polynomials of degree $`11`$, $`176`$ are primitive (order $`2047`$), $`8`$ have order $`89`$, and exactly $`2`$ have order $`23`$: $`x^{11}+x^{10}+x^6+x^5+x^4+x^2+1`$ and its reciprocal. These two are the generator polynomials of the cyclic Golay code $`[23,12,7]`$. At degrees $`5,7,13`$, where $`M_d`$ is prime, every irreducible polynomial is primitive. So the Golay code lives in the one place where the first composite Mersenne number splits. The perfect-code sphere condition says the same thing in counting form: $`1+23+253+1771=2048=2^{11}`$. The Hamming codes, by contrast, are perfect exactly at lengths $`2^m-1`$. Proved by enumeration (`mers_golay.py` in the working set).

**Computation 24.A2 (the quadratic-residue family, $`p\equiv 7\pmod 8`$).** The extended QR code of length $`p+1`$ is doubly-even and self-dual. It meets the extremal bound $`4\lfloor n/24\rfloor+4`$ at $`p=7,23,31,47`$: $`[8,4,4]`$, $`[24,12,8]`$, $`[32,16,8]`$, $`[48,24,12]`$. At $`p=71`$ (length $`72`$) the QR code has minimum weight $`12`$. The bound is $`16`$, and whether any $`[72,36,16]`$ code exists is a known open problem. This is the one place the framework prime $`71`$ meets an open coding question. It is recorded as a pointer, not a framework result. *(Certified and extended in Supplement 31.)*

**Theorem 24.A3 (Gross–Zagier as a predictor).** For coprime fundamental discriminants $`d_1,d_2<0`$ with $`D=d_1d_2`$, Gross–Zagier (1985) give the full factorization of $`J(d_1,d_2)^2=\prod(j(\tau_1)-j(\tau_2))^{8/(w_1w_2)}`$ through $`F(m)=\prod_{nn'=m}n^{\varepsilon(n')}`$ summed over $`m=(D-x^2)/4`$. Consequences used here:

1. A prime $`p`$ can divide $`J`$ only if $`p\le D/4`$ and $`\varepsilon(p)=-1`$ ($`p`$ non-split in the relevant field).
2. The exponent is computed in advance, without evaluating any $`j`$-value.

`scripts/gross_zagier.py` implements the formula. It agrees with direct high-precision evaluation in $`102`$ of $`102`$ cases (`gz_verify.py`, up to $`1500`$ digits).

**Computation 24.A4 (the framework's numbers under the predictor).**

1. **First appearances.** $`1361`$ first divides $`J^2`$ at $`(-24,-227)`$, with exponent $`2`$. $`4159`$ first divides at $`(-127,-131)`$, exponent $`2`$. These were confirmed by direct evaluation: $`178`$ digits and $`474`$ digits respectively, and the whole factorization matches.
2. **The base rate.** Over the $`35`$ coprime pairs of class number $`1`$, the cell primes $`\{11,17,23,29,41,47,53,59,71,83\}`$ appear on average $`1.30`$ times, against $`4.56`$ for the other primes from $`11`$ to $`83`$. Small primes dominate because condition 1 admits them more often. So the cell is not enriched.
3. **Supersingular overlap.** Eight of the ten cell primes are supersingular (Ogg), $`P=0.055`$ against random primes of the same size. This is not independent evidence: the cells come from the Euler/Heegner polynomials, which already tie them to class number $`1`$.

**Logged 24.A5.** The supersingular and singular-modulus appearances of framework numbers recorded since Master 10 (Registry 33–39, 48–50, 89, 122–123) are explained by 24.A3. Each is a prime that condition 1 admits for the pair in question. No further mechanism is needed, and none is claimed.

### Part B. Archive audit (older documents)

The audit covered the illustrated LaTeX edition (July 2026), the Monster/Leech teardown, the 31 seed row, the Numbers Chart, the Speculum instrument, the Auxin Cascade explorer, both Faraday Bridge drafts (April 2026), COMPLETE_UNIFIED_THEORY_V5 (Dec 2025), COMPLETE_PRIME_DISCOVERIES (Jan 2026), the Euler Framework Validation Report (Jan 2026), both Plato/5040 lattice papers and the Plato research note, the cartographers essay, the prime-architecture text, the entanglement visualization, the E8 Gosset component, the factorial-depth repository, `cell_structure_lift_corrected.py`, the classification-overlap heatmap, and the May 3 session notebook.

**Computation 24.1 (the GS density is a class count).** Among the residues mod $`630`$ coprime to $`630`$, exactly $`40`$ lie in $`S_{210}=\{13,19,37,53,67,79,97,109,127,139,157,169,187,199\}`$ with digital root in $`\{1,4,7,8\}`$. Thirteen of the fourteen residues of $`S_{210}`$ are $`\equiv1\pmod 3`$; each lifts to $`3`$ admissible classes mod $`9`$, and the fourteenth ($`53`$) lifts to $`1`$. So $`13\cdot3+1=40`$, and $`40/144=5/18`$. Dirichlet's theorem then gives density exactly $`5/18`$ among primes: observed $`0.27744`$ to $`10^6`$ and $`0.27770`$ to $`10^7`$. The number is fixed by the choice of $`S_{210}`$. It is not a property of the primes, and "validation over $`11{,}000`$ primes" is equidistribution.

**Correction 24.2 (GS enrichment is depletion).** The Plato/5040 lattice paper (§2.3, §12) reports GS classes enriched $`1.56\times`$ for twins and $`1.58\times`$ for Sophie Germain primes. To $`10^7`$ the ratios GS/non-GS are $`0.66`$ (twins) and $`0.06`$ (Sophie Germain). The reason is mod $`3`$: for $`p\equiv1\pmod3`$, both $`p+2`$ and $`2p+1`$ are divisible by $`3`$. Same mechanism as Correction 9.26 and Registry 60 (Lemma 21.5).

**Correction 24.3 (71 and 83 are not GS; 71 is not Sophie Germain).** $`71\bmod 210=71`$ and $`83\bmod 210=83`$, neither in $`S_{210}`$. $`2\cdot71+1=143=11\cdot13`$. This removes "71 is the GS hub" (Plato lattice paper §2.4, §3.2) and "both are Sophie Germain" (entanglement visualization). Still true: $`83`$ is Sophie Germain ($`167`$), and $`41\to83\to167`$ is a Cunningham chain.

**Correction 24.4 (the 5040-lattice runs).** $`71+5040=5111=19\cdot269`$ and $`83+5040=5123=47\cdot109`$ are composite. Of $`k=0,\dots,3`$, only $`k=0,2`$ give primes for either base. The claimed runs of four (Plato lattice paper §3.2) are false.

**Correction 24.5 (the $`\alpha`$ value).** $`(84+\ln2)\varphi=137.036391`$, $`2.86`$ ppm above CODATA 2022 ($`137.035999177`$). The Euler Validation Report states the product as $`137.03599908`$ with error $`2.9\times10^{-11}`$. That value is wrong, and the report's "0.00000066%" compares the rounded $`137.036`$, not the formula. The Plato lattice paper's version, $`\alpha=(1/N_{\mathrm{eff}})(4\pi^2/c^2)`$, is not dimensionally meaningful and is withdrawn. Since $`\alpha^{-1}`$ is known to $`0.15`$ ppb, the formula is excluded at roughly $`2\times10^4`$ standard errors. Status: **Logged (near miss)**. The physical claims built on it (cartographers essay, E8 component, Faraday drafts) inherit that status.

**Correction 24.6 (the Faraday bridge).** $`\ln2/4`$ and $`5/(18\varphi)`$ differ by $`0.94\%`$. Three further problems:

- the same quantity is used as a phase in radians and as a percentage;
- the source result (Assouline–Capua, *Sci. Rep.* 15, 39566, 2025) is a theoretical LLG calculation giving about $`17\%`$ (visible) and $`70\%`$ (infrared), not a measurement of $`17.5\%`$ and $`75\%`$;
- the Jupiter ratio moves from $`3.2\%`$ to $`0.33\%`$ off $`1/\varphi^3`$ between drafts only because the input was rounded differently.

Nothing in a constant Aharonov–Bohm flux on a torus selects modes coprime to $`630`$. **Refuted as a derivation**; the near-equality is **Logged**.

**Correction 24.7 (V5 arithmetic).**

- $`5040\bmod71=70`$ and $`5040\bmod83=60`$, not $`0`$.
- $`853\bmod71=1`$. $`853=71\cdot83-5040`$ and is a Perrin prime; both stand.
- "$`2p+1\equiv11\pmod6`$" reads $`\equiv5`$.
- The repunit list gives lengths, not primes.
- The $`5040`$ citation is *Laws*, not *Republic*.
- $`186`$ is a noncototient (no $`m\le186^2`$ with $`m-\varphi(m)=186`$): holds.

**Lemma 24.8 (the 31-cell is unique).** If $`p,p+16,p+40,p+56`$ are all prime then $`p=3`$. *Proof.* Modulo $`3`$ the offsets are $`1,1,2`$, so $`p,p+1,p+2`$ all appear; one is $`0\bmod3`$. □ So $`\{3,19,43,59\}`$ is the only all-prime cell of that shape. By contrast, three-term $`12`$-step prime runs are common: $`8`$ of the $`24`$ primes below $`100`$ start one.

**Correction 24.9 (Mersenne exponents mod 9).** Over the $`51`$ known exponents other than $`3`$, the six admissible classes give $`\chi^2=4.41`$ on $`5`$ degrees of freedom, $`p=0.49`$: no signal. The figure $`p=0.00024`$ (COMPLETE_PRIME_DISCOVERIES §5) counted the impossible classes as expected.

**Correction 24.10 (the prime–zeta correlation).** A correlation of $`r=0.995`$ between the first $`50`$ primes and the first $`50`$ zeta ordinates is what any two increasing sequences give. The primes against $`n\log n`$ give $`r=0.9994`$. Filtering the sample cannot test structure this way. **Refuted** as evidence.

**Correction 24.11 (superseded statements in older files).** These older statements are now replaced:

- "$`\varphi(5040)=\lvert W(F_4)\rvert`$ is not a coincidence" (illustrated edition; teardown, graded green) → Correction 20.2.
- "Order $`12`$ only in $`\Phi_3^2\Phi_{12}`$" → Correction 19.6.
- "Native $`Co_0`$ generators" listed as open → Correction 23.3.
- `cell_structure_lift_corrected.py` concludes that "the octonionic mechanism cannot reach order $`12`$". Its computation is right: it builds the $`240`$ octavian units, finds $`R_h=\{6{:}40\}`$, unit orders $`\{1,2,3,4,6\}`$, and the $`96`$ Coxeter elements in one $`\zeta_{12}`$-regular class. But the conclusion holds only for right-multiplication by one unit. Bimultiplication does reach order $`12`$ (19.6).

**Logged 24.12 (no data behind the depth table).** The factorial-depth-scaling repository is a template (toy classifier, empty report). The convergence and gradient table in the Plato lattice paper (§10.3) therefore has no recorded source. It is withdrawn until a run exists.

**Note 24.13 (out of scope).** The medical and therapeutic claims in V5 (healing frequencies, binaural treatment of PTSD/ADHD/depression, "pilot studies") have no supporting evidence and are excluded from the corpus. The physics, consciousness and entanglement readings in V5, the architecture text, the cartographers essay and the entanglement visualization are interpretation, not results.

**Status 24.14 (what holds in the older files).**

| File | Status |
|---|---|
| Plato research note; Plato lattice v0.1 | Accurate and correctly scoped |
| Speculum | Accurate; already carries 60°, refuted strong quotient, scope notes |
| Auxin Cascade v2.1 | Sound null design; caveats: near-duplicate targets, hand-built ratios |
| 31 seed row | Holds; add Lemma 24.8 and the 12-step base rate |
| Numbers Chart | Residues correct (5040 mod 71 = 70) |
| E8 component | Arithmetic correct ($`\lvert W(E_8)\rvert=1152\cdot120\cdot5040`$); ring radii are illustrative |
| Flip-816 sieve | Mask $`\{9,26\}`$ mod $`100`$ correct |
| CRT construction | $`138102499`$ is prime and $`\equiv73`$ mod $`3,7,11,37`$ |
| Overlap heatmap | Brightest cells are mod-3 forced; scale saturates at $`0.5`$ |

**Index 24.15 (corrections added by this supplement).**

| Correction | Subject | Where the fix now lives |
|---|---|---|
| 24.2 | GS enrichment is depletion | Plato lattice paper §2.3, §12 |
| 24.3 | 71, 83 not GS; 71 not SG | Plato lattice paper §2.4, §3.2; entanglement visualization |
| 24.4 | 5040-lattice runs false | Plato lattice paper §3.2 |
| 24.5 | $`\alpha`$ value; Logged near miss | Validation report; Plato paper §6; E8 component; cartographers |
| 24.6 | Faraday bridge | both Faraday drafts |
| 24.7 | V5 arithmetic | V5 |
| 24.9 | Mersenne mod 9 | COMPLETE_PRIME_DISCOVERIES §5 |
| 24.10 | prime–zeta correlation | COMPLETE_PRIME_DISCOVERIES §6 |
| 24.11 | superseded statements | illustrated edition; teardown; lift script |

**Floor, 1 October 2026.** Open in the program: Brocard–Ramanujan for $`n\ge8`$ (Open 7.3), and the Logged rows of §R. New pointer: the $`[72,36,16]`$ problem at $`p=71`$ (24.A2), which is open in the literature and not claimed here.

---

## 25. Supplement, 1 October 2026: Geometric Sorting, rotated

Adopted from the proposal in [GS-DERIVATION.md](../GS-DERIVATION.md), which stays as the long-form companion. Every count is regenerated by `scripts/gs_rotation.py` (standard library only, exit $`0`$ on success; `--full` to $`10^7`$).

**Why.** Supplement 24 found that the GS classes as written repel Sophie Germain primes (24.2) and exclude $`71`$ and $`83`$ (24.3), and that the GS density is a class count (24.1). All three have one cause: $`13`$ of the $`14`$ residues of $`S_{210}`$ are $`\equiv1\pmod3`$, and a Sophie Germain prime $`p>3`$ is $`\equiv2\pmod3`$. The half-turn $`r\mapsto-r`$ turns the set over.

**Naming (adopted 1 October 2026).** $`\mathrm{GS}_+=\mathrm{GS}^*=-\mathrm{GS}`$, the first-kind set $`(p,\,2p+1)`$. $`\mathrm{GS}_-=`$ the original GS, the second-kind set $`(p,\,2p-1)`$ (Lemma 25.8). In future records "GS" without a sign means $`\mathrm{GS}_+`$. Records before this supplement, including Corrections 24.1–24.3, use "GS" for $`\mathrm{GS}_-`$ and are left as written.

### Definitions

Work modulo $`630=2\cdot3^2\cdot5\cdot7`$, with $`S_{210}=\{13,19,37,53,67,79,97,109,127,139,157,169,187,199\}`$.

```math
\mathrm{GS}=\{r\in(\mathbb Z/630\mathbb Z)^\times:\ r\bmod 210\in S_{210},\ r\bmod 9\in\{1,4,7,8\}\}
```

**Definition 25.0 (GS\*, the half-turn of GS).**
```math
\mathrm{GS}^*=-\mathrm{GS}=\{-r\bmod 630:\ r\in\mathrm{GS}\}
=\{r:\ r\bmod 210\in -S_{210},\ r\bmod 9\in\{1,2,5,8\}\}.
```
A prime $`p>7`$ is a **GS\* prime** if $`p\bmod 630\in\mathrm{GS}^*`$.

The map $`r\mapsto -r`$ is the half-turn of the residue circle, the same symmetry as Cayley's $`(n-a)(n-b)\equiv ab`$ (Identity 9.7).

### Results

**Lemma 25.1 (same size, same density).** $`r\mapsto -r`$ is an automorphism of $`(\mathbb Z/630\mathbb Z)^\times`$. Hence $`\lvert\mathrm{GS}^*\rvert=\lvert\mathrm{GS}\rvert=40`$ of $`144`$, and by Dirichlet both have density $`40/144=5/18`$ among primes. □

**Lemma 25.2 (the mod-3 side).** $`13`$ of the $`14`$ residues of $`S_{210}`$ are $`\equiv1\pmod3`$; hence $`13`$ of the $`14`$ residues of $`-S_{210}`$ are $`\equiv2\pmod3`$. □

**Identity 25.3 (the framework primes come back).**
```math
-S_{210}=\{11,23,41,53,71,83,101,113,131,143,157,173,191,197\}.
```
The primes below $`100`$ in $`\mathrm{GS}^*`$ are exactly $`11,23,41,53,71,83`$: the corners of the Euler cells (Identity 9.5), the Brocard prime $`71`$, and the chain $`41\to83\to167`$. Correction 24.3 stands for GS; for GS\* the statement is reversed: **71 and 83 are GS\* primes.**

**Lemma 25.4 (Sophie Germain admissibility).** If $`p>7`$ and $`2p+1`$ are both prime, then $`\gcd(2r+1,630)=1`$ for $`r=p\bmod630`$. Exactly $`45`$ of the $`144`$ unit classes satisfy this. GS contains $`1`$ of them. GS\* contains $`30`$. *Proof.* $`2p+1>7`$ is prime, so it is coprime to $`2,3,5,7`$; the count is a direct enumeration. □

**Prediction 25.5 (conditional).** Under the Hardy–Littlewood / Bateman–Horn heuristic, the Sophie Germain primes are shared equally among the $`45`$ admissible classes. Then:

| quantity | GS | GS\* |
|---|---|---|
| SG ratio, class vs. the rest | $`\dfrac{1/40}{44/104}=\dfrac{13}{220}\approx0.059`$ | $`\dfrac{30/40}{15/104}=\dfrac{26}{5}=5.2`$ |
| share of all SG primes in the class | $`1/45`$ | $`30/45=2/3`$ |
| lower-twin ratio ($`p+2`$ prime) | $`0`$ | $`\dfrac{18/40}{27/104}=\dfrac{26}{15}\approx1.733`$ |

The infinitude of Sophie Germain primes is itself open, so this is graded a prediction, not a theorem.

**Computation 25.6 (the prediction holds).** On primes $`11\le p<10^7`$:

| quantity | predicted | observed |
|---|---|---|
| density of GS\* | $`0.27778`$ | $`0.2778`$ |
| SG ratio, GS\* | $`5.200`$ | $`5.24`$ |
| SG ratio, GS | $`0.059`$ | $`0.060`$ |
| share of SG primes in GS\* | $`0.6667`$ | $`0.669`$ |
| lower-twin ratio, GS\* | $`1.733`$ | $`1.754`$ |

The earlier "enrichment" figures for GS (1.56×, 1.58×, Plato lattice paper) were wrong in sign (24.2). For GS\* the enrichment is real, and its size is fixed in advance by the class count.

**Scope 25.7 (what is not claimed).**

1. $`-1`$ is the natural rotation, not the optimal one. Of all $`144`$ unit multipliers $`u`$, the best $`u\cdot\mathrm{GS}`$ captures $`33`$ admissible classes ($`15`$ multipliers reach it, among them $`17`$ and $`47`$); $`21`$ more tie with $`-1`$ at $`30`$. So $`-1`$ sits in the top quarter, not at the top. No other multiplier is promoted, because choosing one after seeing the data is selection.
2. $`71`$ is also an involution mod $`630`$ ($`71^2=5041\equiv1`$), but $`71\cdot\mathrm{GS}`$ captures only $`18`$ admissible classes and does not contain $`71`$. The rotation that works is the half-turn, not multiplication by $`71`$.
3. The enrichment is a local (mod $`2,3,5,7`$) effect, the same mechanism as 9.26 and 24.2. It says GS\* is the Sophie-Germain-compatible half of the classes. It does not say the primes "sort themselves geometrically".
4. GS\* was defined after the audit had shown which side of the circle the Sophie Germain primes live on. Its enrichment confirms the class count; it is not independent evidence for the set.

### Expansion: the two Cunningham kinds, and the chain lanes

**Lemma 25.8 (duality: GS was the second-kind set).** For every $`r`$, $`2(-r)+1=-(2r-1)`$. Hence $`-r`$ is admissible for the first kind ($`p,\,2p+1`$) iff $`r`$ is admissible for the second kind ($`p,\,2p-1`$), and the half-turn swaps the two $`45`$-class sets exactly. Consequently the original GS holds $`30`$ of the $`45`$ second-kind classes, and the same class count predicts a $`2p-1`$ ratio of $`26/5`$ and a share of $`2/3`$ for GS. On primes to $`10^7`$: ratio $`5.17`$, share $`0.666`$. □

So the original set was not empty of meaning. It was pointed at the second kind ($`p,\,2p-1`$) while being named for the first ($`p,\,2p+1`$). Corrections 24.2 and 24.3 stand as written, because the documents claimed the first kind. The pair GS / GS\* is the pair second kind / first kind, exchanged by the half-turn.

**Lemma 25.9 (doubling depth mod 210, and the chain lanes).** Let $`\sigma(r)=2r+1`$ act on $`\mathbb Z/210\mathbb Z`$, and let the depth of a unit $`r`$ be the number of terms $`r,\sigma r,\sigma^2r,\dots`$ that stay coprime to $`210`$. The $`48`$ units split $`33/7/4/4`$ by depth $`1,2,3,\infty`$. The four classes of infinite depth are
```math
\{89,\,149,\,179,\,209\}\pmod{210},
```
that is, $`p\equiv-1\pmod{30}`$ and $`p\bmod 7\in\{2,4,5,6\}`$.

*Proof.* $`\sigma`$ fixes $`-1`$ modulo every odd modulus and is conjugate to multiplication by $`2`$ via $`r\mapsto r+1`$ (the Speculum's Chamber I). Mod $`3`$: from $`r\equiv1`$ the next term is $`0`$. Mod $`5`$: the orbit $`0\to1\to3\to2\to0`$ reaches $`0`$ within three steps from any $`r\not\equiv4`$. Mod $`7`$: the orbits are $`\{0,1,3\}`$, $`\{2,5,4\}`$ and the fixed point $`6`$, so only $`\{2,4,5,6\}`$ avoid $`0`$ forever. Combining by CRT gives $`1\cdot1\cdot1\cdot4`$ classes of infinite depth, and every other unit fails within three terms. □

**Corollary.** If $`p>7`$ and $`p,\,2p+1,\,4p+3,\,8p+7`$ are all prime, then $`p\bmod210\in\{89,149,179,209\}`$. Checked on all $`890`$ such $`p<10^7`$. **Neither GS nor GS\* contains any lane class.** GS\* is the home of Sophie Germain *pairs*. Long Cunningham chains ($`89\to179\to359\to719\to1439\to2879`$, length $`6`$, is the first) live in four lanes outside both sets. The mod-$`5`$ "death clock" in the Speculum is the depth-$`3`$ bound of this lemma.

**Correction 25.9.1 (2 October 2026).** The count was recorded as $`319`$. The certificate sieved only to $`2\cdot10^7+3`$ and treated $`4p+3`$ and $`8p+7`$ beyond that bound as composite, so it counted only the $`p`$ with $`8p+7\le2\cdot10^7+3`$. With every term tested exactly, there are $`890`$ such $`p<10^7`$ (and $`157`$ below $`10^6`$); all lie in the four lanes, so the corollary is unchanged. By lane $`89,149,179,209`$: $`224,223,234,209`$, consistent with equal shares ($`\chi^2=1.42`$, 3 d.f., $`p=0.70`$), as Bateman–Horn predicts, since the local factors above $`7`$ do not depend on the class mod $`210`$.

### Grade summary

| Item | Grade |
|---|---|
| 25.0 | Definition |
| 25.1, 25.2, 25.4 | Lemma |
| 25.3 | Identity |
| 25.5 | Prediction (conditional on Hardy–Littlewood) |
| 25.6 | Computation, $`p<10^7`$ |
| 25.7 | Scope |
| 25.8 | Lemma (class count); ratio Prediction/Computation as in 25.5–25.6 |
| 25.9 | Lemma; Corollary checked to $`10^7`$ |

**Naming (decided).** $`\mathrm{GS}_+=\mathrm{GS}^*`$ is the first-kind set: two thirds of all Sophie Germain primes, and it contains $`71`$ and $`83`$. $`\mathrm{GS}_-`$ is the original GS, the second-kind set: two thirds of the pairs $`(p,2p-1)`$ (Lemma 25.8). The half-turn $`r\mapsto-r`$ exchanges them. Corrections 24.1–24.3 refer to $`\mathrm{GS}_-`$ and stay as written.

**Index 25.10 (status changes from this supplement).**

| Item | Change |
|---|---|
| Correction 24.2 | Stands for $`\mathrm{GS}_-`$ and the first kind. $`\mathrm{GS}_+`$ is enriched $`26/5`$ (25.5–25.6); $`\mathrm{GS}_-`$ is enriched $`26/5`$ for the second kind (25.8). |
| Correction 24.3 | Stands for $`\mathrm{GS}_-`$. $`71`$ and $`83`$ are $`\mathrm{GS}_+`$ primes (25.3). |
| Computation 24.1 | Unchanged: both sets have density $`5/18`$ by class count. |
| Registry 60 (GS–DR mod-9 collapse) | Read with 25.2: the mod-3 side of the set decides its behaviour. |

**Floor.** Open in the program: Brocard–Ramanujan for $`n\ge8`$ (Open 7.3), the Logged rows of §R, and the infinitude of Sophie Germain primes, on which 25.5 and 25.8 are conditional.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 5 of 19** · [← Chapter 4](chapter-04.md) · [Chapter 6 →](chapter-06.md)
