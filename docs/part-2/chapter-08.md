**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 8 of 19** · [← Chapter 7](chapter-07.md) · [Chapter 9 →](chapter-09.md)

---

## 39. Supplement, 9 October 2026: the maximal subgroup, the twist of $`\Lambda'`$, and the Lab certified

This supplement closes all three items of Open 38.5.

- **Part A.** $`H/\{\pm1\}`$ is conjugate to the maximal subgroup $`(A_7\times L_2(7)){:}2`$ of $`\mathrm{Co}_1`$. The proof rests on two exact centralizer counts and three cited facts.
- **Part B.** The Leech lattice $`\Lambda'`$, which carries the extremal structure, has its own Galois twist $`\sigma'`$. It normalizes Nebe's $`\mathrm{SL}_2(25)`$, and the image in $`\mathrm{Co}_1`$ is $`\mathrm{P\Sigma L}_2(25)`$. The frame shapes there reach three Monster classes that $`H`$ misses: 10B, 13B and 26B.
- **Part C.** Every Lab observation of 37.8 is now certified. The code map of 27.3 also gets a root criterion that holds at every length.

Certificates (standard library, exact):
- `scripts/co1_maximal.py` covers 39.1–39.4 and takes about 75 seconds.
- `scripts/lab_certify.py` covers 39.6–39.10 and takes about 35 seconds.

The frame shapes of 39.5 come from `research/nebe72/lambda_prime_frames.py`, which uses numpy and is not in CI. It rebuilds the group from the certified generators.

### Part A. $`H/\{\pm1\}`$ is the maximal subgroup

Write $`\bar g`$ for the image of $`g`$ in $`\mathrm{Co}_1=\mathrm{Co}_0/\{\pm1\}`$. Suppose $`g`$ has odd order $`m`$. Then $`-g`$ has order $`2m`$, so no element of $`\mathrm{Co}_0`$ conjugates $`g`$ to $`-g`$. Hence $`C_{\mathrm{Co}_1}(\bar g)=C_{\mathrm{Co}_0}(g)/\{\pm1\}`$.

**Computation 39.1 (the centralizer of a 7A element).** Let $`x`$ be an element of order 7 in the $`\mathrm{PSL}_2(7)`$ factor of $`G`$. Its frame shape is $`7^4/1^4`$, which is $`\mathrm{Co}_0`$ class 7A. Exactly $`35280`$ automorphisms of $`\Lambda_{\mathbb O}`$ commute with $`x`$. That is the order of $`\langle x\rangle\times2{\cdot}A_7`$, so
```math
C_{\mathrm{Co}_0}(x)=\langle x\rangle\times2{\cdot}A_7,\qquad C_{\mathrm{Co}_1}(\bar x)=\langle\bar x\rangle\times A_7\quad(\text{order }17640).
```

**Computation 39.2 (the centralizer of a 7B element).** Let $`z`$ be an element of order 7 in $`2{\cdot}A_7`$. Its frame shape is $`1^37^3`$, which is $`\mathrm{Co}_0`$ class 7B. Exactly $`2352`$ automorphisms of $`\Lambda_{\mathbb O}`$ commute with $`z`$.
- The ones we can name already account for all of them. $`\pm\mathrm{PSL}_2(7)`$ (order 336) commutes with $`z`$, and $`z`$ has a centralizer of order 14 in $`2{\cdot}A_7`$. The two meet in $`\pm1`$, giving $`336\cdot14/2=2352`$.
- So $`C_{\mathrm{Co}_1}(\bar z)=\langle\bar z\rangle\times L_2(7)`$, of order $`1176`$. That is too small to contain an $`A_7`$.

*Method (both counts).* An automorphism that commutes with $`x`$ is determined by where it sends a few minimal vectors whose $`x`$-orbits span $`\mathbb Q^{24}`$. Four vectors suffice for $`x`$, six for $`z`$.
- The images must be minimal vectors with the same inner products against every $`x`$-translate. Call such a tuple of images admissible.
- Different automorphisms give different admissible tuples, so the number of admissible tuples is an upper bound for $`|C(x)|`$. The known subgroup $`K\le C(x)`$ is a lower bound.
- To cut the work, $`K`$ acts on the candidates for the first vector: 6720 for $`x`$, 588 for $`z`$, each in two $`K`$-orbits. The certificate counts admissible tuples for one first vector per orbit and multiplies by the orbit size. This needs $`K\le C(x)\cap\mathrm{Aut}(\Lambda_{\mathbb O})`$, which the certificate checks generator by generator.

Both totals equal $`|K|`$, so $`K`$ is the whole centralizer. The certificate also checks the 196560 minimal vectors, both frame shapes, and the closures of orders 5040 and 336.

**Theorem 39.3.** The group $`H/\{\pm1\}=(\mathrm{PSL}_2(7)\times2{\cdot}A_7){:}2/\{\pm1\}`$ of Supplement 38 is conjugate in $`\mathrm{Co}_1`$ to the maximal subgroup $`(A_7\times L_2(7)){:}2`$.

Cited inputs:
- (i) $`\mathrm{Co}_1`$ has exactly two classes of elements of order 7 (ATLAS; also the $`\mathrm{Co}_1`$ column of Duncan–Mack-Crane, Table 1, as transcribed in `s_to_monster.py`).
- (ii) $`\mathrm{Co}_1`$ has a maximal subgroup $`M\cong(A_7\times L_2(7)){:}2`$, of order $`846720`$, in which $`A_7\times L_2(7)`$ is a direct product of index 2 (R. A. Wilson, *The maximal subgroups of Conway's group $`\mathrm{Co}_1`$*, J. Algebra 85 (1983); ATLAS).
- (iii) $`\mathrm{Co}_1`$ is simple (Conway 1969).

*Proof.*
1. $`\bar x`$ and $`\bar z`$ have centralizers of orders 17640 and 1176 (39.1, 39.2), so they are not conjugate. By (i) they represent the two classes of elements of order 7.
   Let $`y\in M`$ have order 7 in the $`L_2(7)`$ factor. It commutes with the $`A_7`$ factor, so $`|C_{\mathrm{Co}_1}(y)|\ge7\cdot2520>1176`$. So $`y`$ is not conjugate to $`\bar z`$, and it is conjugate to $`\bar x`$. Replace $`M`$ by a conjugate so that $`y=\bar x`$.
2. The $`A_7`$ factor of $`M`$ now lies in $`C_{\mathrm{Co}_1}(\bar x)=\langle\bar x\rangle\times A_7`$ (39.1). A simple group of order 2520 inside $`C_7\times A_7`$ projects trivially to $`C_7`$, so it is the $`A_7`$ factor. Call it $`A`$. It is the image of the $`2{\cdot}A_7`$ of 27.8.
3. $`A`$ is normal in $`M`$. Indeed $`A_7\times L_2(7)`$ has index 2 in $`M`$, so it is normal. Its factors are non-isomorphic simple groups, so $`A`$ is its only normal subgroup of order 2520. So $`A`$ is characteristic in it, hence normal in $`M`$.
   So $`M\le N_{\mathrm{Co}_1}(A)`$. By (iii) this normalizer is a proper subgroup. By maximality, $`M=N_{\mathrm{Co}_1}(A)`$.
4. $`H`$ normalizes $`2{\cdot}A_7`$. In $`G`$ it is a direct factor, and $`\sigma`$ acts on it by $`g\mapsto\tau g\tau`$ (38.3, checked on all 5040 elements). So $`H/\{\pm1\}\le N_{\mathrm{Co}_1}(A)=M`$. Both groups have order $`846720`$, so they are equal. □

This closes Open 38.5(1), which was Open 37.7(2). The two classes of order 7 are now explicit inside $`H`$:
- $`C(7A)=7\times A_7`$, with the $`A_7`$ from 27.8;
- $`C(7B)=7\times L_2(7)`$, with the $`L_2(7)`$ from the Barnes lattice.

The orders $`17640`$ and $`1176`$ are computed here, not cited.

### Part B. The twist of $`\Lambda'`$

**Proposition 39.4.** Let $`\Lambda'`$ be the Leech lattice of Theorem 29.4, which carries the extremal structure (Nebe no. 1). Let $`R_s`$ and $`R_{\bar s}`$ act on it slot by slot.
1. Two explicit automorphisms of $`\Lambda'`$ commute with $`R_s`$. Together they generate a group of order $`15600=|\mathrm{SL}_2(25)|`$ that contains $`-1`$. Nebe's Table 1 gives $`\mathrm{SL}_2(25)`$ as the full $`\mathbb Z[\alpha]`$-automorphism group of structure no. 1, so this is all of it. ("All of it" is Cited.)
2. An explicit automorphism $`\sigma'`$ of $`\Lambda'`$ satisfies $`\sigma'^2=1`$ and $`\sigma'R_s=R_{\bar s}\sigma'`$, and it normalizes that group.
3. So $`\langle\mathrm{SL}_2(25),\sigma'\rangle=\mathrm{SL}_2(25){:}2`$ has order $`31200`$ in $`\mathrm{Co}_0`$. Its image in $`\mathrm{Co}_1`$ has order $`15600`$ and contains $`L_2(25)`$ with index 2. Computation 39.5 identifies this image as $`\mathrm{P\Sigma L}_2(25)`$.

*How $`\sigma'`$ was found.* A backtrack over images of minimal vectors, with $`R_{\bar s}`$ in place of $`R_s`$ on the target side.
- At each level the search took the vector with the fewest admissible images (Plesken–Souvignier ordering).
- The candidate counts were $`196560`$, then $`7`$, then $`1`$ at every later level. The first complete branch gave the map in about 7 seconds.
- An involution was then chosen from its coset.

Unlike $`\sigma`$ on $`\Lambda_{\mathbb O}`$ (38.3), $`\sigma'`$ has no short octonion formula yet. It is an integer matrix in the basis of $`\Lambda'`$. $`\sigma`$ itself does not preserve $`\Lambda'`$ (38.3).

This closes Open 38.5(2). It also explains Logged 37.8(1): $`R_s`$ and $`R_{\bar s}`$ give the same structure, no. 1, because $`\sigma'`$ carries one to the other.

**Computation 39.5 (frame shapes on $`\Lambda'`$).** The group and its twisted coset, element by element. This uses numpy and is not in CI; traces are exact integers, and it takes 6 seconds.

The element orders of the group are those of $`\mathrm{SL}_2(25)`$:

| order | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 13 | 24 | 26 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| elements | 1 | 1 | 650 | 650 | 624 | 650 | 1300 | 624 | 1300 | 3600 | 2600 | 3600 |

The table below has 21 rows but only 18 distinct frame shapes, because $`4^{12}/2^{12}`$, $`8^6/4^6`$ and $`12^4/6^4`$ occur in both parts. All 18 are $`\mathrm{Co}_0`$ frame shapes in Duncan–Mack-Crane, Table 1.

| part | order | frame shape | elements | $`\mathrm{Co}_0`$ | $`\mathrm{Co}_1`$ | Monster |
|---|--:|---|--:|---|---|---|
| $`\mathrm{SL}_2(25)`$ | 1 | $`1^{24}`$ | 1 | 1A | 1A | |
| | 2 | $`2^{24}/1^{24}`$ | 1 | 2A | 1A | 2B |
| | 3 | $`3^{8}`$ | 650 | 3D | 3D | |
| | 4 | $`4^{12}/2^{12}`$ | 650 | 4A | 2B | 4D |
| | 5 | $`1^{4}5^{4}`$ | 312 | 5B | 5B | |
| | 5 | $`5^{6}/1^{6}`$ | 312 | 5A | 5A | 5B |
| | 6 | $`6^{8}/3^{8}`$ | 650 | 6D | 3D | 6F |
| | 8 | $`8^{6}/4^{6}`$ | 1300 | 8A | 4E | 8F |
| | 10 | $`1^{6}10^{6}/2^{6}5^{6}`$ | 312 | 10A | 5A | 10D |
| | 10 | $`2^{4}10^{4}/1^{4}5^{4}`$ | 312 | 10B | 5B | **10B** |
| | 12 | $`12^{4}/6^{4}`$ | 1300 | 12B | 6H | 12J |
| | 13 | $`13^{2}/1^{2}`$ | 3600 | 13A | 13A | **13B** |
| | 24 | $`24^{2}/12^{2}`$ | 2600 | 24B | 12L | 24J |
| | 26 | $`1^{2}26^{2}/2^{2}13^{2}`$ | 3600 | 26A | 13A | **26B** |
| $`\sigma'\,\mathrm{SL}_2(25)`$ | 2 | $`2^{12}`$ | 130 | 2D | 2C | |
| | 4 | $`4^{12}/2^{12}`$ | 130 | 4A | 2B | 4D |
| | 6 | $`6^{4}`$ | 2600 | 6P | 6I | |
| | 8 | $`8^{6}/4^{6}`$ | 3900 | 8A | 4E | 8F |
| | 10 | $`2^{2}10^{2}`$ | 3120 | 10J | 10F | |
| | 12 | $`12^{4}/6^{4}`$ | 2600 | 12B | 6H | 12J |
| | 20 | $`2^{3}20^{3}/4^{3}10^{3}`$ | 3120 | 20A | 10B | 20E |

Twelve Monster classes are reached. Three of them, in bold, are not reached by $`H`$: 10B, 13B and 26B. Together the two structures reach **49** Monster classes.

**The image in $`\mathrm{Co}_1`$ is $`\mathrm{P\Sigma L}_2(25)`$.** Call the image $`X`$. It contains $`L=L_2(25)`$ with index 2.
- In $`\mathrm{Co}_1`$ the coset has 7800 elements: 130 of order 2, 1950 of order 4, 2600 of order 6 and 3120 of order 10. An element $`g`$ maps to an element of order $`m/2`$ when $`g^{m/2}=-1`$, as for $`4^{12}/2^{12}`$, $`8^6/4^6`$, $`12^4/6^4`$ and $`2^320^3/4^310^3`$.
- If $`X`$ were $`L\times2`$, the coset would contain elements of order 26. It does not, so $`C_X(L)=1`$ and $`X`$ embeds in $`\mathrm{Aut}(L)=\mathrm{P\Gamma L}_2(25)`$. That leaves three candidates.
- Their outer cosets have orders as follows (`research/nebe72/l2_25_cosets.py`, standard library):
  - $`\mathrm{PGL}_2(25)`$: orders 2, 8, 24, 26;
  - the third group $`L_2(25).2_3`$: orders 4, 8, 12, with no involutions;
  - $`\mathrm{P\Sigma L}_2(25)`$: exactly $`130,1950,2600,3120`$ of orders $`2,4,6,10`$.

So $`X=\mathrm{P\Sigma L}_2(25)`$. Up to inner automorphisms, $`\sigma'`$ acts on $`\mathrm{SL}_2(25)`$ as the field automorphism $`a\mapsto a^5`$, which is what a Galois twist should do.

A direct check agrees. Conjugation by $`\sigma'`$ preserves traces on $`\Lambda'`$. The two classes of elements of order 5 have different traces, $`4`$ ($`1^45^4`$) and $`-6`$ ($`5^6/1^6`$), so $`\sigma'`$ cannot swap them, as the diagonal automorphism would.

**Reading.** $`|H|`$ involves only the primes $`2,3,5,7`$, and $`\mathrm{SL}_2(25)`$ brings in $`13`$. Of the primes dividing $`|\mathrm{Co}_0|=2^{22}3^95^47^2\cdot11\cdot13\cdot23`$, only $`11`$ and $`23`$ have not appeared yet. As in 37.5, this is a statement about which Monster classes are met, not a new embedding.

### Part C. The Lab observations, certified

**Computation 39.6 (Logged 37.8(1), and the count of 28.4).** Each slot takes left or right multiplication by one of the 128 elements $`t=\tfrac12(-1\pm i_0\pm\cdots\pm i_6)`$, giving $`256^3`$ operators.
- Exactly $`1026`$ of them preserve $`\Lambda_{\mathbb O}`$. In 1024 of these every slot is a left multiplication; the other 2 are $`R_s`$ and $`R_{\bar s}`$ in every slot.
- Exactly 2 preserve $`\Lambda'`$: $`R_s`$ and $`R_{\bar s}`$.

The count $`1026=1024+2`$ of 28.4, and its split into left and right, were numpy exploration until now; they are now in CI. That all 1024 left-handed operators give structure no. 7 is still certified only for $`L_s`$ (28.3, 39.8).

**Computation 39.7 (Logged 37.8(2)).** Take the same $`t`$ in all three slots.
- Diagonal $`L_t`$ preserves $`\Lambda_{\mathbb O}`$ for exactly 16 values of $`t`$: those whose minus-sign pattern is a word of the $`[7,4]`$ Hamming code. Its words are $`0`$; the seven Fano lines $`\{t,t+1,t+3\}`$ (weight 3); their complements (weight 4); and the all-ones word.
- Diagonal $`R_t`$ preserves $`\Lambda_{\mathbb O}`$ only for $`t=s`$ and $`t=\bar s`$.

**Computation 39.8 (Logged 37.8(3)).** Norm-6 counts of the Barnes product, taken over the 4095 non-zero classes of $`\Lambda_{\mathbb O}/\Lambda_{\mathbb O}A`$:
- $`R_s`$: $`2625\times384=1008000`$, and 1470 classes contribute $`0`$;
- $`L_s`$: $`7\times3072+196\times768+1960\times192+1344\times48=612864`$, and 588 classes contribute $`0`$.

Each minimal vector is labelled by its class mod $`\Lambda_{\mathbb O}A`$ (12 functionals mod 2) and its class mod $`\Lambda_{\mathbb O}\bar A`$ (12 more). Each non-zero class mod $`\Lambda_{\mathbb O}A`$ holds 48 minimal vectors, and the zero class holds none. The count for a class is computed from the second labels of its vectors. This is data for Open 36.8.

**Computation 39.9 (Logged 37.8(4)).** The code map $`\Lambda(C)`$ of 27.3 at length 4. The 67 binary codes of length 4 fall into 16 classes under permutations of the coordinates. Vectors of norm 2:

| $`\dim C`$ | codes per class | roots |
|--:|---|---|
| 0 | 1 | 960 |
| 1 | 1 (repetition), 4, 4, 6 | **0**, 240, 960, 960 |
| 2 | 3, 4, 4, 6, 6, 12 | 960, 240, 240, **0**, 960, 960 |
| 3 | 1 (even weight), 4, 4, 6 | **0**, 240, 960, 960 |
| 4 | 1 | 960 |

Exactly 8 codes, in 3 classes, give lattices without roots:
- the repetition code;
- the even-weight code;
- the six two-dimensional codes with one word of weight 2 and two of weight 3.

Each of these lattices has $`146880`$ vectors of norm 4.

*Method.* The lattice conditions are linear in the labels $`(x_i\bmod s,\ x_i\bmod\bar s)`$. So the theta series up to norm 4 is a character sum over $`(L/Ls\times L/L\bar s)^4`$, taken from the shells of $`L`$ up to $`|x|^2=8`$. The certificate also checks that every lattice has no vectors of norm 1 or 3.

The number 146880 is forced. A rank-32 even unimodular lattice without roots has minimum 4, which is extremal, and its theta series is then determined because weight-16 modular forms form a 2-dimensional space (Cited: Conway–Sloane, SPLAG, ch. 7).

**Proposition 39.10 (the code map at every length).** For every binary code $`C\subseteq\mathbb F_2^n`$:
1. $`\Lambda(C)`$ is even unimodular of rank $`8n`$.
2. $`\Lambda(C)\cong\Lambda(C^\perp)`$.
3. $`\Lambda(C)`$ has vectors of norm 2 if and only if $`C`$ or $`C^\perp`$ contains a word of weight 1, or $`C\cap C^\perp`$ contains a word of weight 2.
4. $`\Lambda(C)`$ always contains $`(2r,0,\dots,0)`$ for a root $`r`$, which has norm 4. So a rootless $`\Lambda(C)`$ has minimum exactly 4. Hence $`\Lambda(C)`$ is extremal exactly when $`n\le2`$, or $`3\le n\le5`$ and it is rootless. It is never extremal for $`n\ge6`$.

*Proof.*
1. **Index.** By 27.2 the label map $`x\mapsto(x\bmod s,\ x\bmod\bar s)`$ sends $`L`$ onto $`\mathbb F_2^4\times\mathbb F_2^4`$ with kernel $`2L`$. With $`k=\dim C`$, the two conditions have codimension $`4(n-k)`$ and $`4k`$, so $`[L^n:\Lambda(C)]=2^{4n}`$. Under $`N=\tfrac12\sum|x_i|^2`$, $`L^n`$ has determinant $`2^{-8n}`$, so $`\Lambda(C)`$ has determinant $`1`$ once it is integral.
   - **Evenness.** $`|x|^2\bmod4`$ depends only on $`x\bmod2L`$, since $`|x+2y|^2=|x|^2+4\langle x,y\rangle+4|y|^2`$. It vanishes on $`Ls`$ and on $`L\bar s`$, since $`|ys|^2=2|y|^2`$ and $`|y|^2`$ is even. So $`q(x)=\tfrac12|x|^2\bmod2`$ is a quadratic form on $`L/2L`$ that vanishes on both summands of 27.2. Hence $`q(u,v)=b(u,v)`$, a bilinear pairing of the two labels.
   - For $`x\in\Lambda(C)`$, write $`u=\sum_jc_j\otimes a_j`$ with $`c_j\in C`$, and $`v=\sum_kd_k\otimes b_k`$ with $`d_k\in C^\perp`$. Then $`\sum_iq(x_i)=\sum_{j,k}(c_j\cdot d_k)\,b(a_j,b_k)=0`$. So $`N(x)`$ is even, and integrality follows by polarization.
2. $`\tau`$, applied slot by slot, is an isometry of $`L^n`$ with $`\tau(Ls)=L\bar s`$ (38.1). It exchanges the two conditions.
3. A vector of norm 2 has $`\sum|x_i|^2=4`$. There are two cases.
   - **One slot with $`|x_i|^2=4`$.** If $`x_i\in Ls`$, its label is $`(0,v)`$ with $`v\ne0`$, and the condition needs $`e_i\in C^\perp`$. If $`x_i\in L\bar s`$, it needs $`e_i\in C`$. Otherwise it needs both, which is impossible. Vectors of the first two kinds exist ($`ys`$ and $`y\bar s`$ for a root $`y`$), so this case occurs exactly when $`C`$ or $`C^\perp`$ has a word of weight 1.
   - **Roots $`r,r'`$ in slots $`i,j`$.** Roots lie in neither $`Ls`$ nor $`L\bar s`$, whose minima are 4, so both labels are non-zero in both slots. If the labels mod $`s`$ differ, they are linearly independent, and the condition forces $`e_i,e_j\in C`$; the same holds mod $`\bar s`$. With no words of weight 1, the labels must agree in both slots. Then $`r\equiv r'\pmod{2L}`$, so $`r'=\pm r`$, and the conditions say exactly $`e_i+e_j\in C\cap C^\perp`$.
4. $`2r\in2L`$ has label $`(0,0)`$ and $`N=\tfrac12\cdot8=4`$. The extremal minimum for rank $`8n`$ is $`2\lfloor8n/24\rfloor+2`$. This is 2 for $`n\le2`$, where every even lattice reaches it. It is 4 for $`n=3,4,5`$, and at least 6 for $`n\ge6`$. □

**Checks.** At length 3, item 3 leaves only the repetition and even-weight codes, matching 27.5. At length 4 the certificate checks that the criterion picks out exactly the 3 rootless classes of 39.9.

**Consequences.**
- By item 2, $`\Lambda(\text{rep}_4)\cong\Lambda(\text{even}_4)`$. The six two-dimensional codes form one class that is closed under $`C\mapsto C^\perp`$. So the eight rootless lattices of 39.9 fall into at most two isometry classes.
- The repetition code passes item 3 for every $`n\ge3`$. So $`\Lambda(\text{rep}_n)`$ is rootless and even unimodular of rank $`8n`$ for all $`n\ge3`$; $`n=3`$ is Wilson's Leech lattice.
- Every $`\Lambda(C)`$ carries the diagonal $`2{\cdot}A_7`$, which commutes with $`R_s`$, and the permutation automorphisms of $`C`$.

### Grade and scope

- **Grade.**
  - 39.1 and 39.2 are Computations, certified.
  - 39.3 is a Theorem. Its cited inputs are (i) and (ii).
  - 39.4 is a Proposition, certified. That the group is all of $`\mathrm{Aut}_{\mathbb Z[\alpha]}`$ is Cited from Nebe.
  - 39.5 is a Computation (exploration, not in CI), and so is the identification of the image as $`\mathrm{P\Sigma L}_2(25)`$. The class labels are Cited.
  - 39.6–39.9 are Computations, certified. Logged 37.8 is promoted.
  - 39.10 is a Proposition, proved by hand; the length-4 instance is certified.
- **Not new.**
  - $`(A_7\times L_2(7)){:}2`$, its maximality and the centralizers of 7A and 7B are in Wilson (1983) and the ATLAS.
  - $`\mathrm{SL}_2(25)`$ for structure no. 1 is Nebe's.
  - That $`\Lambda(C)`$ is even unimodular is Quebbemann's construction (1984) in this language.
  - The theta series of an extremal rank-32 lattice is classical.
- **New here, as far as we know** (not yet searched):
  - the conjugacy proof from two exact centralizer counts in the octonionic model;
  - the explicit twist $`\sigma'`$ of $`\Lambda'`$. A conjugating isometry is Nebe's (2012, §2.1), and she notes the extension is split for the rank-72 $`\Gamma_1`$. That one can be chosen as an involution on the Leech lattice is shown here (Credit note 40.5);
  - the frame-shape census of $`\mathrm{SL}_2(25){:}2`$ on $`\Lambda'`$, the three Monster classes it adds, and $`\mathrm{P\Sigma L}_2(25)`$ as the image of the twist;
  - the root criterion 39.10(3) as stated. It may well be folklore and must be searched before any claim.
- **Open 39.11.**
  1. Are $`\Lambda(\text{rep}_4)`$ and the lattice of the two-dimensional class isometric? Place them among the known extremal rank-32 lattices: Quebbemann 1984, and King 2003 (more than $`10^7`$ classes).
  2. *(Formula found in 40.2: $`\sigma'`$ is complex conjugation.)* Find a short formula for $`\sigma'`$, like 38.3's for $`\sigma`$. Put 39.5 in CI; it needs a faster exact way to get element orders than 24×24 matrix powers in pure Python.
  3. *(Closed in the negative by 49.4: no $`\mathbb Z[\alpha]`$-structure reaches them.)* Prime 11 and 23: find an $`s`$-structure whose automorphisms reach them.

**Floor, 9 October 2026.** Open 38.5 is closed: item 1 by 39.3, item 2 by 39.4, item 3 by 39.6–39.9. Logged 37.8 is certified. Open 36.8, Brocard $`n\ge8`$, and Open Problems 105A, 110 and 111 are unchanged.

---


## 40. Supplement, 9 October 2026: the twists are complex conjugation

Open 39.11(2) asked for a short formula for $`\sigma'`$. Here it is: in the right coordinates, $`\sigma'`$ is complex conjugation, and so is $`\sigma`$.

Both lattices have the same shape: a real form $`\sqrt2\,D_{12}^+`$, tensored with $`\mathbb Z[\alpha]`$ and glued at the prime $`\sqrt{-7}`$ by a self-dual code of length 12 over $`\mathbb F_7`$. The whole Hermitian structure sits in that code.
- Wilson's $`\Lambda_{\mathbb O}`$ (structure no. 8) and the extremal $`\Lambda'`$ (no. 1) differ only in their codes, and in one sign of the glue of $`D_{12}^\pm`$.
- A third code, the Paley-type double circulant, gives no. 9.

Certificate: `scripts/twist_codes.py` (standard library, exact, about 40 seconds).

### Part A. The general shape

Throughout, $`\alpha=\tfrac12(-1+\sqrt{-7})`$ acts as $`x\mapsto xs`$, and $`w=1+2\alpha=\sqrt{-7}`$, which is right multiplication by $`i_0+\cdots+i_6`$ (37.1). Write $`b`$ for the integral form, which is the trace of the Hermitian form.

**Theorem 40.1 (twisted Hermitian lattices are codes over $`\mathbb F_7`$).** Let $`\Lambda`$ be a $`\mathbb Z[\alpha]`$-lattice whose form $`b`$ is even unimodular of rank 24. Let $`c`$ be an isometry of $`\Lambda`$ with $`c^2=1`$ and $`c\,\alpha=\bar\alpha\,c`$ (a *twist*). Put $`F=\Lambda^c`$, the fixed lattice. An isometry of pairs $`(\Lambda,c)\to(\Lambda',c')`$ means a $`\mathbb Z[\alpha]`$-linear isometry carrying $`c`$ to $`c'`$.

1. $`E=(F,\tfrac12b)`$ is a unimodular lattice of rank 12.
2. $`C=\{u\bmod 7F:\ u\in F,\ w^{-1}u\in\Lambda\}`$ is a self-dual code in $`F/7F\cong\mathbb F_7^{12}`$ for the form $`b\bmod7`$ (equivalently $`\tfrac12b`$). In $`D_{12}`$ coordinates this is the standard dot product, since $`E\otimes\mathbb Z_7=\mathbb Z_7^{12}`$.
3. $`\Lambda=F\otimes\mathbb Z[\alpha]+w^{-1}F_C`$, where $`F_C`$ is the preimage of $`C`$ in $`F`$. Writing each $`x\in\Lambda\otimes\mathbb Q`$ as $`x=f+g\alpha`$ with $`f,g\in F\otimes\mathbb Q`$,
```math
c(f+g\alpha)=f+g\bar\alpha,\qquad\text{that is,}\qquad c(f+g\,s)=f+g\,\bar s .
```
4. Conversely, take any unimodular $`E`$ of rank 12, odd or even, and any self-dual $`C\subset E/7E`$. Then $`\Lambda(E,C)=E\otimes\mathbb Z[\alpha]+w^{-1}E_C`$ is even unimodular, and complex conjugation preserves it. Two pairs $`(\Lambda,c)`$ are isometric exactly when their pairs $`(E,C)`$ are: restrict an isometry to the fixed lattices, or extend one $`\mathbb Z[\alpha]`$-linearly.
5. If $`\Lambda`$ is a Leech lattice, then $`E\cong D_{12}^+`$. Every twist has frame shape $`2^{12}`$, which is $`\mathrm{Co}_0`$ class 2D (label Cited, Duncan–Mack-Crane, Table 1).

*Proof.* Compare both sides of 3 one prime at a time.
- **At 2.** The prime 2 splits: $`\mathbb Z_2[\alpha]=\mathbb Z_2e\times\mathbb Z_2\bar e`$.
  - The summands $`e\Lambda`$ and $`\bar e\Lambda`$ are isotropic, since $`b(ex,ey)=b(x,\bar e e y)=0`$. Because $`\Lambda`$ is unimodular, $`b`$ pairs them perfectly.
  - $`c`$ carries $`e\Lambda`$ onto $`\bar e\Lambda`$, so $`F_2=\{y+cy:\ y\in e\Lambda_2\}`$, and $`\tfrac12b(y+cy,y'+cy')=b(y,cy')`$. That is a perfect pairing, so $`E_2`$ is unimodular.
  - Also $`e(y+cy)=y`$, so $`F_2\otimes\mathbb Z_2[\alpha]=\Lambda_2`$.
- **At an odd prime $`p`$.** $`\Lambda_p=\Lambda_p^+\oplus\Lambda_p^-`$, the eigenspaces of $`c`$, and both are unimodular. $`w`$ anticommutes with $`c`$, so $`w\Lambda^+\subseteq\Lambda^-`$ and $`w\Lambda^-\subseteq\Lambda^+`$.
  - **For $`p\ne7`$,** $`w`$ is a unit, so $`\Lambda^-=wF_p`$ and $`\Lambda_p=F_p\otimes\mathbb Z_p[\alpha]`$. Also $`F_C\otimes\mathbb Z_p=F_p`$, since $`[F:F_C]`$ is a power of 7. So the right side of 3 agrees with $`\Lambda`$ at $`p`$, and likewise at 2.
  - **For $`p=7`$,** $`wF_7\subseteq\Lambda^-\subseteq w^{-1}F_7`$. So $`\Lambda^-=w^{-1}F_C`$ with $`7F\subseteq F_C\subseteq F`$. Since $`b(w^{-1}u,w^{-1}u')=b(u,u')/7`$, unimodularity of $`\Lambda^-`$ says exactly that $`C=F_C/7F`$ is self-dual.

The same local computation, read backwards, shows that $`\Lambda(E,C)`$ in 4 is unimodular. It is even even when $`E`$ is odd, as $`D_{12}^+`$ is: $`b(x,x)=2b(y,z)`$ for $`x=y+z`$ with $`y\in e\Lambda_2`$, $`z\in\bar e\Lambda_2`$.

For 5: a vector of norm 1 in $`E`$ is a root of $`\Lambda`$. The unimodular lattices of rank 12 are $`\mathbb Z^{12}`$, $`E_8\oplus\mathbb Z^4`$ and $`D_{12}^+`$ (Cited: Conway–Sloane, SPLAG, Table 16.7), and only $`D_{12}^+`$ has no vectors of norm 1. The eigenvalues of $`c`$ are $`\pm1`$, each 12 times, so its frame shape is $`(x^2-1)^{12}`$, which is $`2^{12}`$. □

So any twist is complex conjugation over its own real form. The content is in which real form, and which code.

### Part B. The three codes

Index the 12 coordinates by two copies of $`\{\infty,0,1,2,3,4\}`$, and write each code as $`C=[\,I_6\mid M\,]`$ over $`\mathbb F_7`$. The real form is $`E=D_{12}\cup(D_{12}+g)`$, with glue $`g=\tfrac12(1,\dots,1,\pm1)`$.

| code | $`M`$ | glue | lattice | structure |
|---|---|---|---|---|
| $`C_1`$ | bordered circulant: corner $`0`$, border $`2`$, circulant row $`(-1,1,-2,3,-1)`$ | $`+`$ | $`\Lambda'`$ (29.4) | no. 1, $`\mathrm{SL}_2(25)`$, extremal |
| $`C_8`$ | negacirculant with first row $`(3,-1,-3,-3,-2,3)`$ | $`-`$ | Wilson's $`\Lambda_{\mathbb O}`$ | no. 8, $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ |
| $`C_9`$ | $`2S_6`$, with $`S_6`$ the Paley conference matrix of order 6 | $`+`$ | (new model) | no. 9, $`2.J_2.2`$ |

**Computation 40.2 ($`\sigma'`$ is complex conjugation).**
- The fixed lattice of $`\sigma'`$ in $`\Lambda'`$ has 12 mutually orthogonal vectors of norm 8, the $`2e_i`$ of $`D_{12}^+`$. They give a map $`\Lambda'\to\Lambda(D_{12}^+,C_1)`$. That they are orthogonal of norm 8 follows from the certified isometry.
- The certificate checks that this map is onto and isometric, and carries $`x\mapsto xs`$ to multiplication by $`\alpha`$ and $`\sigma'`$ to complex conjugation.
- So on $`\Lambda'`$, $`\sigma'(f+g\,s)=f+g\,\bar s`$, with $`f,g`$ in the span of those 12 vectors.

**Computation 40.3 ($`\sigma`$ is complex conjugation).** In the same way, the fixed lattice of $`\sigma`$ (38.3) gives an isometry $`\Lambda_{\mathbb O}\to\Lambda(D_{12}^-,C_8)`$. It carries $`R_s`$ to $`\alpha`$ and $`\sigma`$ to complex conjugation.

So the long formula of 38.3, $`\sigma(x,y,z)=(\tau x,\tfrac12(\tau y+\tau z)s,\tfrac12(\tau y-\tau z)s)`$, is complex conjugation written in octonion coordinates.

**Computation 40.4 (the codes and their lattices, from scratch).** The certificate builds each $`\Lambda(E,C)`$ from the code alone.
- **Lattices.** Each is even unimodular, with no roots and $`196560`$ minimal vectors, so each is a Leech lattice. The norm-6 counts of the Barnes product (Lemma 28.1) are $`0`$, $`1008000`$ and $`2419200`$: Nebe's nos. 1, 8 and 9.
- **Codes.** All three are self-dual $`[12,6,6]`$ codes with the same weight distribution, beginning $`1+432y^6+2160y^7+\cdots`$. They are still pairwise inequivalent, because the weight-6 supports cover pairs of coordinates differently (16/20, 16/18 and 14/18/20 times).
- **Symmetries.** Each code is invariant under a group of signed permutations with an even number of sign changes, which therefore preserves $`D_{12}^\pm`$:
  - $`C_1`$: order 120, with one involution. It acts on the 12 coordinates as $`A_5`$ on the cosets of $`C_5`$, so the coordinates are the vertices of an icosahedron and the group is the binary icosahedral group $`\mathrm{SL}_2(5)`$.
  - $`C_8`$: order 144.
  - $`C_9`$: order 480.

  By 40.1(4), the $`\mathbb Z[\alpha]`$-linear symmetries of each structure that commute with its twist are exactly the isometries of $`E`$ that preserve $`C`$. For $`D_{12}^\pm`$, these are the even signed permutations.
  - **Certified:** these groups are contained in those symmetry groups.
  - **Exploration** (`research/nebe72/code_auts.py`, not in CI): the groups are equal to them, with orders 120, 144 and 480.
  - **Consistency:** $`846720/5880=144`$, the order of $`G`$ over the number of twists of type 2D in 38.4. Likewise $`15600/130=120`$ from 39.5.

**Reading.**
- **The icosahedron.** The symmetry group of $`C_1`$ has order 120, its only involution is $`-1`$, and its permutation image has order 60 and is transitive with point stabilizer $`C_5`$.
  - A group of order 60 with more than one Sylow 5-subgroup is $`A_5`$, and a double cover of $`A_5`$ with a unique involution is $`\mathrm{SL}_2(5)`$, the binary icosahedral group.
  - $`A_5`$ acting on the cosets of $`C_5`$ is $`A_5`$ on the 12 vertices of an icosahedron.
  - The six antipodal pairs are the pairs of coordinates covered 20 times by weight-6 supports (certified): $`A_\infty B_\infty`$ and $`A_iB_{i+1}`$. So each block is one end of each of the six axes.
  - This matches 39.5 (exploration): the twist acts on $`\mathrm{SL}_2(25)`$ as the field automorphism, up to inner automorphisms, and its fixed points are, up to conjugacy, $`\mathrm{SL}_2(5)`$.
- **Nebe's extremal lattice.** $`P_b`$ is projective over $`\mathbb Z[\alpha]`$, so tensoring 40.2 gives $`\Gamma=P_b\otimes\Lambda'\cong (D_{12}^+\otimes P_b)+w^{-1}(E_{C_1}\otimes P_b)`$. This is not separately certified. Its gluing code is three copies of $`C_1`$, so it adds nothing new at 7. The extremality of $`\Gamma`$ comes from the prime 2, through $`P_b`$.
- **The parallel with $`\mathbb Z[\omega]`$.** The same proof works over $`\mathbb Z[\omega]`$, where 2 is inert, with $`\sqrt{-3}`$ and $`\mathbb F_3`$ in place of $`\sqrt{-7}`$ and $`\mathbb F_7`$. In both rings it is rootlessness that forces the real form $`D_{12}^+`$: a real form with vectors of norm 1 puts roots into the lattice.
  - An exploration check, not in CI, shows that $`\Lambda(D_{12}^+,[I\mid S_6])`$ over $`\mathbb Z[\omega]`$, built from the ternary Golay code, is a Leech lattice. With glue $`D_{12}^-`$ it has roots.
  - So $`C_9=[I\mid 2S_6]`$ is the exact $`\mathbb F_7`$ analogue of the ternary Golay code $`[I\mid S_6]`$.

### Grade and scope

- **Grade.**
  - 40.1 is a Theorem, proved by hand. The list of unimodular lattices of rank 12 is Cited.
  - 40.2–40.4 are Computations, certified. The structure numbers come from Nebe's Table 1 (Cited), as in 28 and 29.
  - That the code groups are the full automorphism groups is exploration here; it is certified in 41.1.
- **Not new.**
  - Describing a lattice by a real form and a discriminant code is standard. Theorem 40.1 is Galois descent plus the gluing of the two eigenlattices of an involution, and is probably folklore. We have not found it stated for $`\mathbb Z[\alpha]`$.
  - Code constructions of the complex Leech lattice over $`\mathbb Z[\omega]`$ are classical. Hentschel, Krieg and Nebe (arXiv:0903.4334) classify the $`\mathbb Z[\omega]`$-structures.
  - The self-dual codes over $`\mathbb F_7`$ up to length 12 are classified (Harada–Östergård, Discrete Math. 256 (2002)), so $`C_1`$, $`C_8`$ and $`C_9`$ are in that list.
  - Nebe's table and the structure groups are hers and Hentschel's.
  - **Credit note 40.5.** Nebe (2012, §2.1, and the paragraph after Remark 2.2) gives an isometry onto the Galois conjugate for every structure except nos. 4 and 5, and notes that for the rank-72 $`\Gamma_1`$ the extension is split. So the existence of Galois-conjugating isometries for nos. 1 and 8 is hers. That they can be chosen as involutions on the Leech lattice is 38.3 and 39.4, and 41.4 does this for all seven structures. 40.2–40.3 give their explicit form. The "New here" lists of 38 and 39 are read with this credit.
- **New here, as far as we know** (still to be checked against Harada–Östergård and the literature on $`\mathbb Q(\sqrt{-7})`$):
  - which three codes give Nebe's nos. 1, 8 and 9, with the glue sign of $`D_{12}^\pm`$;
  - that $`C_1`$, the code of the extremal structure, has binary icosahedral symmetry;
  - the explicit isometries from the octonionic lattices to these models, under which $`\sigma'`$ and $`\sigma`$ become complex conjugation. This last point is 40.1 applied to two concrete lattices.
- **Closes.** The formula part of Open 39.11(2); putting 39.5 in CI is still open. It also partly answers Open 29.5: in $`\Lambda(D_{12}^+,C_1)`$ the subgroup $`\mathrm{SL}_2(5)`$ of $`\mathrm{SL}_2(25)`$ is visible as signed permutations, though the rest of $`\mathrm{SL}_2(25)`$ is not.
- **Open 40.6.**
  1. *(Closed by 41.4: all seven Galois-invariant structures do; no. 7 has two classes of twists, 392 twists in all.)* Which of Nebe's structures admit a twist that is an involution? Nebe's isometries $`Y_i`$ exist for nos. 1, 2, 3, 6, 7, 8 and 9, but not for nos. 4 and 5. Nos. 1, 8 and 9 have involutions (40.2–40.4). For nos. 2, 3, 6 and 7, decide whether the coset $`Y_i\,\mathrm{Aut}_{\mathbb Z[\alpha]}`$ contains one. Equivalently, run through the Harada–Östergård classes on $`D_{12}^+`$ and $`D_{12}^-`$, and identify each rootless $`\Lambda(E,C)`$.
  2. Search the literature for code constructions at $`\sqrt{-7}`$.
  3. Carried forward: Open 39.11(1) on the two rank-32 lattices, and 39.11(3) on the primes 11 and 23.

**Floor, 9 October 2026.** The formula part of Open 39.11(2) is closed by 40.2. Credit note 40.5 is added. The rest is as in 39.

---


## 41. Supplement, 10 October 2026: every twistable Hermitian Leech lattice, and all its twists

Open 40.6(1) asked which of Nebe's nine Hermitian structures on the Leech lattice admit a twist that is an involution. By Theorem 40.1, such a structure with its twist is a pair $`(E,C)`$, with $`E=D_{12}^\pm`$ and $`C`$ a self-dual code of length 12 over $`\mathbb F_7`$. So the question becomes a finite one about codes, and this supplement settles it.
- **All of them.** Every Galois-invariant structure (nos. 1, 2, 3, 6, 7, 8, 9) has an involutive twist. Nos. 4 and 5 cannot have one.
- **Exactly eight.** Up to isometry there are exactly 8 twisted Hermitian Leech lattices: one for each structure, except no. 7, which has two.

Certificate: `scripts/twisted_structures.py` (standard library, exact, about three minutes). Exploration code: `research/nebe72/f7codes/`.

### Part A. The codes

**Computation 41.1 (self-dual codes of length 12 over $`\mathbb F_7`$).** Under signed permutations, the self-dual $`[12,6]`$ codes over $`\mathbb F_7`$ fall into exactly **64** classes.
- **Completeness, by the mass formula.** There are $`2\prod_{i=1}^{5}(7^i+1)=11110598963200`$ self-dual codes. Summing $`1/|\mathrm{Aut}(C)|`$ over the 64 listed codes gives exactly $`11110598963200/(2^{12}\,12!)=9863813/1741824`$. So no class is missing.
- **Automorphism groups.** The certificate computes each group by backtracking (orbit and stabilizer along a base) and checks it against nauty in exploration. The orders run from 2 to 82944. The largest is $`C_4\oplus C_4\oplus C_4`$, three copies of the unique code of length 4, with $`24^3\cdot3!`$ automorphisms.
- **Distinct classes.** Invariants separate 62 of the 64 codes. For the remaining pair, an exhaustive search finds no signed permutation between them.
- **How they were found** (exploration). Uniform random sampling of 5551 codes found 62 classes. The hit counts of the small-group classes match $`1/|\mathrm{Aut}|`$, and a few large-group classes were hit by luck. Codes built to have a prescribed symmetry found the last two, of orders 82944 and 504. Completeness rests on the mass formula, not on the search.

The classification itself is not new (Harada–Östergård 2002 classify these codes up to length 12). The count of 64 is to be compared with theirs.

### Part B. Which lattices have roots

**Proposition 41.2 (root criterion).** Let $`E=D_{12}^\pm`$ and let $`C\subset\mathbb F_7^{12}`$ be self-dual. Reduce $`E\subset\tfrac12\mathbb Z^{12}`$ mod 7 with $`\tfrac12\mapsto4`$. Then $`\Lambda(E,C)`$ has a vector of norm 2 exactly when some $`t\in E`$ with $`t\bmod7\in C`$ satisfies one of:
1. $`|t|^2=7`$. These $`t`$ have two entries $`\pm\tfrac32`$ and ten entries $`\pm\tfrac12`$.
2. $`|t|^2=14`$ and $`t\equiv r \pmod{2E}`$ for a root $`r`$ of $`E`$. These are the integer vectors of shapes $`(3,2,1)`$, $`(2,2,2,1,1)`$ and $`(2,1^{10})`$.

*Proof.* Write $`x=e_1+e_2\alpha+w^{-1}u`$ as $`p+wq`$ with $`p,q\in E\otimes\mathbb Q`$. Then $`b(x,x)=2(|p|^2+7|q|^2)`$.
- Put $`t=7e_2-2u`$. Then $`q=t/14`$, $`t\bmod7\in C`$, and $`p`$ runs over $`t/2+E`$.
- A root needs $`|p|^2+|t|^2/28=1`$. Since $`C`$ is isotropic, $`|t|^2\in\{0,7,14,21,28\}`$.
- Since $`2p\in t+2E\subset E`$ and $`|2p|^2=4-|t|^2/7`$, the case $`|t|^2=14`$ makes $`2p`$ a root $`r`$ with $`t\equiv r\pmod{2E}`$.
- $`E`$ has no vectors of norm 1. That rules out $`|t|^2=0`$ ($`p\in E`$ of norm 1) and $`|t|^2=21`$ ($`2p`$ of norm 1).
- For $`|t|^2=28`$, $`p=0`$ forces $`t\in2E`$, so $`t=2t'`$ with $`|t'|^2=7`$ and $`t'\bmod7\in C`$. That is case 1. □

In each case the certificate builds the root explicitly. Case 1 gives $`x=w^{-1}t`$. Case 2 gives $`x=\tfrac12(r-t)-t\alpha-4w^{-1}t`$. The certificate then checks each root's membership and norm directly, so the conclusions do not depend on this proof.

**Computation 41.3.** Of the 128 lattices $`\Lambda(D_{12}^\pm,C)`$, 120 contain an explicit root. The other 8 are Leech lattices (196560 minimal vectors, no roots, certified by enumeration).

**Weights.** Exactly 8 of the 64 classes have minimum distance 6 (certified).
- The six of these with 432 words of weight 6 are precisely the codes of nos. 1, 2, 3, 6, 8 and 9.
- The two with 480 words of weight 6 give no Leech lattice.
- The code of no. 7 has minimum distance 4, with 18 words of weight 4.

### Part C. The eight twisted Hermitian Leech lattices

**Theorem 41.4.** Up to isometry of pairs (Theorem 40.1(4)), the twisted Hermitian $`\mathbb Z[\alpha]`$-structures on the Leech lattice are exactly these eight:

| Nebe no. | $`\mathrm{Aut}_{\mathbb Z[\alpha]}`$ | code $`C`$ (form $`[I_6\mid M]`$) | $`E`$ | $`\lvert\mathrm{Aut}(C)\rvert`$ | twists in the coset |
|--:|---|---|---|--:|--:|
| 1 | $`\mathrm{SL}_2(25)`$ | bordered circulant $`0;2;(-1,1,-2,3,-1)`$ (40.2) | $`D_{12}^+`$ | 120 | 130 |
| 2 | $`2.A_6\times D_8`$ | listed in the certificate | $`D_{12}^+`$ | 48 | 120 |
| 3 | $`\mathrm{SL}_2(13).2`$ | negacirculant $`(3,2,3,-1,2,0)`$ | $`D_{12}^-`$ | 24 | 182 |
| 6 | soluble, order $`2^93^3`$ | negacirculant $`(3,2,-2,-1,-3,0)`$ | $`D_{12}^-`$ | 96 | 144 |
| 7 | $`\pm\mathrm{PSL}_2(7)\times(C_7{:}C_3)`$ | one code, minimum distance 4, both glues | $`D_{12}^+`$, $`D_{12}^-`$ | 36, 36 | 196 + 196 |
| 8 | $`\mathrm{PSL}_2(7)\times2.A_7`$ | negacirculant $`(3,-1,-3,-3,-2,3)`$ (40.3) | $`D_{12}^-`$ | 144 | 5880 |
| 9 | $`2.J_2.2`$ | Paley $`[I\mid2S_6]`$ (40.4) | $`D_{12}^+`$ | 480 | 5040 |

- **Identification.** Each row is identified by the norm-6 count of its Barnes product: $`0`$, $`40320`$, $`104832`$, $`354816`$, $`612864`$, $`1008000`$ and $`2419200`$. These are Nebe's Table 1, Cited, and they are exactly the counts of the seven Galois-invariant structures.
- **Distinct pairs.**
  - The eight pairs are pairwise non-isometric.
  - The automorphism groups of all seven codes involve only even numbers of sign changes, so each $`(D_{12}^+,C)`$ differs from $`(D_{12}^-,C)`$.
  - The two twists of no. 7 come from one code with the two glues.
- **The readable forms.** The certificate checks that the five forms in the table are carried onto its listed codes by signed permutations of the right sign parity.

*Proof.* By Theorem 40.1, pairs (structure, twist) correspond to pairs $`(E,C)`$ with $`\Lambda(E,C)`$ free of roots. The rank-12 real form is $`D_{12}^\pm`$ (40.1(5)), and $`\mathrm{Aut}(D_{12}^\pm)`$ is the group of signed permutations with an even number of sign changes. So up to isometry the pairs are (a class of 41.1, a glue sign), counted once if the class has an automorphism with an odd number of sign changes. Computation 41.3 leaves eight pairs, from seven code classes, and none of the seven has such an automorphism. □

**Reading.**
- **The extension splits everywhere.** Nebe (2012) gives the conjugating isometries $`Y_i`$ in §2.1. In the paragraph after Remark 2.2 she notes that the extension is split for the extremal $`\Gamma_1`$, the rank-72 lattice. Theorem 41.4 shows that the extension of $`\mathrm{Aut}_{\mathbb Z[\alpha]}(\Lambda_i)`$ by the Galois automorphism is split for **all seven** structures, already on the Leech lattice.
  - The rank-72 statement follows for all seven too. The Barnes lattice has the antilinear involution $`\kappa`$ of 38.2, so $`\kappa\otimes c`$ is an involution of $`\Gamma_i=P_b\otimes\Lambda_i`$ that normalizes $`1\otimes\mathrm{Aut}_{\mathbb Z[\alpha]}(\Lambda_i)`$.
- **Counting twists.** The twists in the coset fall into $`\mathrm{Aut}_{\mathbb Z[\alpha]}`$-conjugacy classes, one for each isometry class of pairs. A class has $`|\mathrm{Aut}_{\mathbb Z[\alpha]}|/|C(c)|`$ elements.
  - $`C(c)\cong\mathrm{Aut}(E,C)`$ by 40.1(4). This equals $`\mathrm{Aut}(C)`$ because no code here has an automorphism with an odd number of sign changes.
  - So the last column counts all the involutions in the coset, using Nebe's group orders (Cited). For no. 7 that is 392.
  - For nos. 1 and 8 it agrees with the counts computed directly in 39.5 (exploration) and 38.4 (certified).
- **No. 7 is the exception twice over.** It is the only structure with two twist classes, and its code is the only one that is not near-MDS, with 18 words of weight 4. The others all share the weight distribution $`1+432y^6+2160y^7+\cdots`$.
- **Identity 41.6 (5040 = 7!, observed by D. F.).** No. 9 has exactly $`2419200/480=5040=7!`$ twists. The other counts factor as follows:
  - $`130=2\cdot5\cdot13`$;
  - $`120=5!`$;
  - $`182=2\cdot7\cdot13`$;
  - $`144=12^2`$;
  - $`196=14^2`$ for each of the two classes of no. 7;
  - $`5880=2^3\cdot3\cdot5\cdot7^2`$.

  Each count is an index: the order of the structure's symmetry group divided by the order of the centralizer of one twist.
  - **The centralizer for no. 9.** It has order 480. Its derived subgroup is $`2\times A_5`$, so modulo $`\pm1`$ it is $`A_5`$ extended by a Klein four-group, of order 240 (computed from the code, exploration). The icosahedral $`A_5`$ of no. 1 thus appears again.
  - **No $`S_7`$ inside.** $`J_2.2`$ has no subgroup of order 2520 or 5040 (Cited: none of the ATLAS maximal subgroups of $`J_2`$ has order divisible by $`2^2\cdot3^2\cdot5\cdot7`$). So no group of order $`7!`$ inside the structure's own symmetries permutes the 5040 twists simply transitively. The equality is arithmetic, not a visible $`S_7`$.
  - **Logged.** The record meets 5040 elsewhere: $`|2{\cdot}A_7|=|\mathrm{Aut}(E_8,s)|`$ (27.8), and $`\mathbb Z/5040\mathbb Z`$ (§9). No map between these and the twists is known. Open 41.5 gains item 5: is the twist class of no. 9 a known class of $`J_2.2`$ (a class of size 5040), and does it relate to the $`2{\cdot}A_7`$ of no. 8?
- **Two shapes.** The codes for nos. 3, 6 and 8 are double negacirculant on $`D_{12}^-`$. The codes for nos. 1 and 9 are bordered double circulant on $`D_{12}^+`$, with symmetry $`\mathrm{SL}_2(5)`$ (no. 1) and a group of order 480 (no. 9).

### Grade and scope

- **Grade.**
  - 41.1 and 41.3 are Computations, certified. The count of self-dual codes behind the mass formula is Cited (Pless 1965).
  - 41.2 is a Proposition, proved by hand. The certificate builds every root explicitly, so the conclusions do not rest on the proof.
  - 41.4 is a Theorem. Its inputs are 40.1, the certified computations, and Nebe's Table 1 for the structure labels (Cited).
  - The "twists in the coset" column uses Nebe's group orders (Cited).
- **Not new.**
  - The code classification is Harada–Östergård's (2002), and our count of 64 is still to be compared with theirs.
  - The existence of Galois-conjugating isometries is Nebe's (Credit note 40.5).
- **New here, as far as we know** (not yet searched):
  - that the Galois extension splits for all seven structures, on the Leech lattice;
  - the complete list of eight twisted Hermitian Leech lattices, with their codes, and that no. 7 has two;
  - the root criterion 41.2 as stated. It is a routine lemma of Construction-A type and may well be folklore; search before any claim.
- **Closes.** Open 40.6(1).
- **Open 41.5.**
  1. Compare the 64 classes with Harada–Östergård's table.
  2. The same question over $`\mathbb Z[\omega]`$: which $`\mathbb Z[\omega]`$-structures on Leech have twists? This is a classification of self-dual ternary codes of length 12 on $`D_{12}^\pm`$, and the Golay code gives one (40, Reading).
  3. Identify the 120 lattices with roots, that is, their Niemeier types.
  4. Carried forward: Opens 39.11(1) and 39.11(3), and 40.6(2).
  5. *(Closed by 49.2: the class $`2B`$ of $`J_2.2`$, twice.)* Identify the 5040 twists of no. 9 inside $`J_2.2`$ (Identity 41.6).

**Floor, 10 October 2026.** Open 40.6(1) is closed by 41.4. The rest is as in 40.

---


## 42. Supplement, 12 October 2026: an external review, and what it changed

On 10 October D. F. supplied an adversarial review of the repository by another AI system (GPT). It recomputed the central arithmetic, read the two machine-learning components of the signal-decay experiment against their documentation, read the lattice-drift statistics, and looked at the CI. Each of its findings was checked against the code before anything was changed. In short:
- **The arithmetic held.** Its independent recomputation of the 5040/71 identities, the Brocard range and the Geometric Sorting counts agrees with the certificates (42.1).
- **Both machine-learning findings held.** The dual-path checksum could never fail and could not recover (Correction 42.2). The contraction layer did not implement the recurrence its documentation described (Correction 42.3).
- **Checking them found three more problems.** The models compared in the experiment did not share their weights (Correction 42.4). A helper named for the digital-root identity returned False for 71 and 83 (in 42.2). Two programs the documents cite were missing from the branch (42.7).
- **The ablation the review asked for was run** (Computation 42.5). The Lattice's slower SSIM decay is real at matched initialisation, but it comes from the scale of the last normalisation, not from the contraction.

Code: `experiments/iterative-signal-decay/` (corrected modules, `tests/test_core.py`, `ablation_norm.py`, `results/`). Certificates: `scripts/claims_index.py`, `scripts/verify_pari.py`. The ablation is numerical (float32, CPU, seeded), not an exact certificate.

### Part A. What held

**42.1 (the arithmetic).** The review recomputed $`\varphi(5040)=1152`$, $`\lambda(5040)=12`$, the order census of the 1152 units, 71 as the smallest unit of order 2, the Brocard solutions in its tested range, Geometric Sorting's 40 of 144 classes and its 30 of the 45 Sophie Germain classes. All agree with `scripts/ring5040.py`, `scripts/brocard_pell.py` and `scripts/gs_rotation.py`, which CI runs. The review says, rightly, that a finite census confirms the solutions in its range and says nothing beyond it. The record already grades Brocard for $`n\ge8`$ as Open (7.3).

### Part B. The signal-decay experiment

**Correction 42.2 (the dual-path checksum).**
- *Claimed.* `DualPathChecksum` splits the hidden state into two paths weighted $`8/9`$ and $`2/9`$ (the digital roots of 71 and 83), checks signal integrity, and recovers from the loss of a path.
- *Found* (reproduced before any change).
  - The check accepted when $`1\le \mathrm{DR}(n)\le 9`$. That holds for every positive integer $`n`$, so it could never fail. Every reported checksum pass rate was 1.0 for that reason.
  - The merge layer was initialised to rebuild the input from path A alone, with zero weight on path B. Erasing path A therefore gave 0.
  - The helper `verify_checksum_identity`, named for $`\mathrm{DR}(71n)+\mathrm{DR}(83n)\equiv n\pmod 9`$, returned False for $`(71,83)`$. The identity itself is true: it holds for a pair $`(p_1,p_2)`$ exactly when $`p_1+p_2\equiv1\pmod9`$, and $`71+83=154=17\cdot9+1`$.
- *Now.*
  - Each path is decoded back separately.
  - Two linear digests of each decoded path, the plain sum and a fixed $`\pm1`$-weighted sum, are compared with the same digests of the input.
  - If both paths pass, the output is their average. If one fails, the output is rebuilt from the other. If both fail, the block reports it.
  - The helper now tests the identity it is named for.
- *Tested.* `tests/test_core.py` injects faults: an erased path, a corrupted path, NaNs, single-entry errors above the tolerance, and both paths corrupted. Detection and recovery hold in each case. The fault-free block is still the identity up to float rounding, so no SSIM result changes.
- *Scope.* Detection rests on the linear digests, as in ordinary algorithm-based fault tolerance (compare Supplement 34). The digital roots supply only the path weights. Recovery needs each path to decode back to the input, which holds at the initialisation used here (the models are never trained).

**Correction 42.3 (the contraction layer).**
- *Claimed.* `FreehahnContraction` "applies the recurrence $`V(k+1)=cV(k)+\sigma^2`$", with $`c=1.013^8/2\approx0.5544`$ and $`\sigma^2=0.01`$, so that "the variance trajectory carries information across depth" towards $`V^*=\sigma^2/(1-c)\approx0.022443`$. The experiment's README added that $`c<1`$ "places the system in the ordered phase" of Poole et al. (2016).
- *Found.* The code computed $`\text{target}=c\,\mathrm{Var}(x)+\sigma^2`$, with $`\mathrm{Var}(x)`$ the variance of the layer's own input, once per call. The stored variance was a record of the last target, not a state that drives the next one. So nothing was iterated, and $`V^*`$ was never approached.
  - The review's numbers reproduce exactly: inputs of variance 1, 0.2, 2, 0.2 give targets 0.564429, 0.120886, 1.118857, 0.120886.
  - The target was read out with `.item()`. That forces a host synchronisation on a GPU and cuts $`\mathrm{Var}(x)`$ out of the gradient.
- *What the layer does.* It equalises the tokens' variances and scales them by about $`\sqrt c\approx0.745`$ relative to its input. It does **not** reset the stream to unit variance. It equals LayerNorm times $`\sqrt{c+\sigma^2}=0.751`$ only for inputs of variance near 1.
- *Now.* There are three modes.
  - `input`, the default, computes what the layer always computed, now with tensor operations: no synchronisation, and gradients flow through $`\mathrm{Var}(x)`$.
  - `iteration` keeps a per-layer state, advanced once per call.
  - `depth` gives the layer at position $`p`$ the fixed target $`V(p)`$, with $`V(0)=1`$, as the README described.

  Tests check each mode against the map.
- *Withdrawn.*
  - "Carries information across depth" (the `input` rule has no state).
  - The ordered-phase sentence. In mean-field theory the phase is set by the weight and bias variances and the nonlinearity, not by a rule for a target variance.

**Correction 42.4 (the models did not share their weights; found in checking).** The experiment compares architectures that are meant to be "identical except the normalisation".
- *Found.* With the original code, built in sequence as the runner builds them, only 63 of the 169 tensors that Standard and Lattice share were equal.
  - A single random stream ran through the parameters in order. The Lattice's dual-path parameters shifted it, so attention and feed-forward weights differed from the second block on.
  - The patch embedding kept a draw made from the global random state at construction.
- *Now.* Each parameter is drawn from its own generator, seeded by (seed, parameter name), and the patch embedding from its own seeded generator. All 169 shared tensors agree, Standard with Lattice and Standard with DyT (tested).
- *Consequence.* Every Standard–Lattice comparison made before the fix differed in weights as well as in normalisation.
- *A second limitation, not fixed but now stated.* The batch runner uses the same weights for every experiment seed; the seed only adds input noise of standard deviation 0.001. Its five seeds therefore replicate input noise, not initialisation. The ablation below varies the weight seed.

**Computation 42.5 (a controlled ablation of the SSIM effect).** The experiment's headline was that the Lattice "degrades approximately 2× slower" than LayerNorm. The review asked for an ablation with everything but the normalisation matched.
- *Design.*
  - Four scikit-image test images (astronaut, coffee, chelsea, rocket) and three weight seeds (42, 7, 2026) make 12 units. Depth is 27, with 100 feedback iterations, measured by SSIM against the original.
  - In every unit all variants share their weights wherever parameter names agree (169 of 169 tensors, checked).
  - The variants are: Standard (LayerNorm); the Lattice as reported (`input`); the modes `iteration` and `depth`; the Lattice with every contraction replaced by LayerNorm (`gain1`) or by LayerNorm times $`0.751`$ (`gain_c`); the contraction in the block norms only (`lattice_blocks`) or in the final norm only (`lattice_final`); and LayerNorm with a constant gain $`g`$ on the final norm only (`final_g`).
  - AUC is the mean SSIM over the 100 iterations. Differences are paired by unit, with bootstrap 95% intervals.
  - Two commands reproduce it (`ablation_norm.py`, about 25 minutes each on two CPU cores). Results are identical bit for bit across runs and thread counts.
- *Results* (means over 12 units):

  | Variant | SSIM, iteration 1 | 10 | 100 | AUC |
  |---|--:|--:|--:|--:|
  | Standard | 0.615 | 0.071 | 0.006 | 0.032 |
  | Lattice (`input`) | 0.856 | 0.164 | 0.009 | 0.061 |
  | `iteration` | 0.711 | 0.262 | 0.040 | 0.121 |
  | `depth` | 0.978 | 0.476 | 0.042 | 0.181 |
  | `gain1` | 0.615 | 0.071 | 0.006 | 0.032 |
  | `gain_c` | 0.711 | 0.101 | 0.008 | 0.042 |
  | `lattice_blocks` | 0.611 | 0.070 | 0.006 | 0.032 |
  | `lattice_final` | 0.531 | 0.051 | 0.005 | 0.025 |
  | `final_0.75` | 0.712 | 0.101 | 0.008 | 0.043 |
  | `final_0.5` | 0.827 | 0.160 | 0.012 | 0.063 |
  | `final_0.15` | 0.978 | 0.476 | 0.043 | 0.181 |

- *Findings.*
  1. **Only the normalisation differs.** `gain1` equals Standard to within $`3\times10^{-6}`$ in SSIM. So the dual path is inert, and the matched initialisation holds.
  2. **The effect is real.** The Lattice is ahead of Standard in all 12 units at every checkpoint. $`\Delta\mathrm{AUC}=+0.0285`$ [$`+0.0246,+0.0329`$], and its AUC is about 1.9 times Standard's.
  3. **A constant gain of 0.751 explains about a third of it.** `gain_c` gives $`+0.0102`$ [$`+0.0083,+0.0123`$].
  4. **All of it sits in the final norm, before the decoder.**
     - The contraction in the 54 block norms alone changes nothing: `lattice_blocks` gives $`-0.0003`$ [$`-0.0007,+0.0002`$].
     - A LayerNorm network whose only change is a gain of 0.5 on its final norm matches the Lattice: `final_0.5` gives $`+0.0022`$ [$`-0.0030,+0.0076`$].
     - A gain of 0.15 reproduces the `depth` mode: `final_0.15` gives $`+0.0009`$ [$`-0.0024,+0.0038`$], with the largest difference in SSIM $`0.024`$.
     - A gain of 0.75 reproduces `gain_c`.
  5. **The preliminary table does not reproduce.** The experiment's README reported SSIM 0.987 (Standard) and 0.996 (Lattice) after one iteration, from one unrecorded image. Here the values are 0.45–0.71 and 0.81–0.89.
- *Why (exact at initialisation).*
  - The final norm's affine map is the identity and the decoder is linear with zero bias. So a gain $`g`$ on the final norm is the same model as Standard with its decoder scaled by $`g`$, up to the normalisation's $`\varepsilon`$.
  - Each iteration adds the residual step $`\mathrm{decoder}(\mathrm{encoder}(x))`$, and its size sets the decay rate.
  - The `input` rule passes on the stream's own scale. The Lattice's stream reaches the final norm with variance about $`0.36`$, against $`2.9`$ in the LayerNorm network. Its final gain is therefore $`0.45`$ at iteration 1 ($`0.32`$–$`0.54`$ across units), rising to $`0.76`$ by iteration 100.
  - On a LayerNorm stream the same rule gives a gain of $`1.3`$, and a faster decay than Standard: `lattice_final` gives $`-0.0074`$ [$`-0.0092,-0.0058`$].
  - The two recurrence modes decay more slowly still, for the same reason: their final targets are smaller. In `depth` mode the final target is $`V(55)\approx V^*`$, a gain of $`0.150`$.
- *Reading.*
  - As built, the experiment measures the decoder's step size.
  - The contraction coefficient, its fixed point and the digital-root weights play no part beyond setting that step.
  - A smaller decoder initialisation, or any normalisation with a small output scale, gives the same curves.

**Correction 42.6 (lattice drift).** The review read the lattice-drift results correctly. None of the eight paired comparisons has a 95% confidence interval that excludes zero at 5 seeds. The double difference is positive in all eight (mean $`+0.046`$), but below seed-level significance. The repository README and `results/masterresults.md` §14.2 had presented this as an advantage for divisor-rich dimensions. Both now say that it is not distinguishable from noise at 5 seeds.

### Part C. Keeping the record and the certificates in step

**42.7 (the claims index).** The certificate workflow skips changes that touch only text or pictures, to save the Actions minutes of a private repository. The review pointed out the cost: a claim can change in a document without any check running.
- *Fix.* `scripts/claims_index.py` (standard library, under a second) runs on every change, text included (`claims.yml`), and also inside the certificate workflow. It fails if:
  - a document cites a program under `scripts/` that does not exist and is not listed as absent;
  - CI runs a program that does not exist, or does not run one that does;
  - a supplement of this file cites a program that CI does not run.
- *It found something at once.* Appendix P and the lemma record cite `verify.gp` and its standard-library twin `verify_pari.py`, which were missing from this branch. Both were restored from `main`. The twin runs in CI (`FAILS 0`), and the docs README no longer lists them as absent.
- *The index.* It prints, for each supplement, the programs it cites. This is the claim-to-certificate map the review asked for, at the level of programs:

  | Supplement | Programs (all run in CI) |
  |--:|---|
  | 22 | `golay_standard.py` |
  | 23 | `octoleech_symmetry.py` |
  | 24 | `archive_checks.py`, `gross_zagier.py` |
  | 25 | `gs_rotation.py` |
  | 26 | `master11_checks.py`, `octoleech_bars.py`, `supp26_checks.py` |
  | 27 | `octoleech_tensor.py` |
  | 28 | `nebe72_counts.py` |
  | 29 | `nebe72_extremal.py` |
  | 30 | `lab_observations.py`, `nebe72_extremal.py` |
  | 31 | `code72.py` |
  | 32 | `code72_order5.py` |
  | 35 | `nebe72_counts.py`, `nebe72_extremal.py` |
  | 36 | `left_right_split.py` |
  | 37 | `s_to_monster.py` |
  | 38 | `s_twist.py` |
  | 39 | `co1_maximal.py`, `lab_certify.py` |
  | 40 | `twist_codes.py` |
  | 41 | `twisted_structures.py` |
  | 42 | `brocard_pell.py`, `claims_index.py`, `gs_rotation.py`, `ring5040.py`, `verify_pari.py` |

  Supplements 15–21 cite no program under `scripts/` (16 cites a test of the explorer, whose source is not in this repository). Supplements 33 and 34 cite their experiment folders (`experiments/leech-quantizer/`, `experiments/sdc-abft/`), which are not certificates.

- *Unit tests.* `ml-tests.yml` runs `tests/test_core.py` (CPU PyTorch) whenever the experiment's code changes.
- *Scope.* The index checks citations and coverage. It does not check that a number printed in a document equals the number a program prints; that is Open 42.8(2).

### Grade and scope

- **Grade.**
  - 42.2, 42.3, 42.4 and 42.6 are Corrections.
  - 42.5 is a Computation: numerical, float32 on CPU, seeded and reproducible by two commands, with bootstrap intervals over 12 units. It is not an exact certificate.
  - 42.1 adds nothing new: it is an independent agreement with existing certificates.
  - **Regraded.** The experiment README's reading that the Lattice "degrades approximately 2× slower" because of the contraction is Refuted as evidence for that mechanism (42.5, finding 4). The slower decay itself stands as a Computation, about 1.9× in AUC.
- **The mathematics is unaffected.** No theorem, identity or census of §§0–41 depends on either experiment.
- **Credit.** The two machine-learning defects, the CI blind spot and the reading of the lattice-drift statistics are the review's. The weight mismatch (42.4), the identity helper, the missing programs and the ablation were found or run in checking it.
- **Open 42.8.**
  1. A line-by-line audit of the Brocard–Pell reduction: Theorems 2.1 and 4.1, Propositions 2.0 and 2.5, and Corollary 4.3, each implication checked by hand rather than by census. The review recommends it. *Closed by Supplement 43.*
  2. Extend the claims index from programs to numbers: for each supplement, the key numbers matched against the checks its program prints.
  3. The signal-decay experiment: decide what the Lattice arm is for, given 42.5. If it stays, the GPU protocol needs weight seeds and a decoder-step control. DyT was not part of the ablation.

**Floor, 12 October 2026.** Nothing in the mathematical record changes. The signal-decay experiment's two components now do what they say. Its headline result is explained by a normalisation scale, not by the contraction.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 8 of 19** · [← Chapter 7](chapter-07.md) · [Chapter 9 →](chapter-09.md)
