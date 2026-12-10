# The Base-Free Kaprekar Map on Prime Factors

**Growth set, cycles and survival — master record**

Perception Research Group · David Freehahn · New Philadelphia, Ohio  
9 December 2026

*This record collects the work of 7–9 December 2026 on the map of Master 12, Supplement 60. It is a standalone document. Master 12 and Supplement 60 are not amended by it. Every statement carries a grade from the classification below, and no statement is made beyond its grade.*

---

## Classification

| Grade | Meaning |
|---|---|
| Theorem / Proposition / Lemma / Corollary | Proved. Proof given here or in the cited supplement. |
| Theorem, computer-assisted | Proved, with a finite step completed by exact computation; the step is stated. |
| Identity | Direct integer equality. |
| Computation (exact) | Exact integer arithmetic on the stated finite range. |
| Computation (recorded) | Arithmetic with non-integer weights, carried to 90 significant decimal digits and rounded to the nearest integer. Reproducible; not exact in the integer sense. |
| Computation (sampled) | Exact arithmetic on a random sample. Sample size and seed are stated. |
| Correction | Repair of a previously recorded figure or claim. The old statement is named. |
| Refuted | A proposed statement shown false by counterexample. |
| Logged | Recorded without promotion. |
| Open | Well-posed, unproved. |

Conventions. Percentages are shares of the stated range. $`z`$ is a difference divided by its binomial standard error. Distribution comparisons use total-variation distance (TV) with a permutation test of 300 shuffles; a p-value below $`1/300`$ is reported as $`p<0.004`$. No floating-point value supports a promoted claim.

---

## Contents

1. Definitions  
2. Results used from Supplement 60  
3. The growth set under capped primorial weights  
4. Survey of orbits under capped primorial weights  
5. Binary weights: collapse time  
6. Basin structure under capped primorial weights  
7. Entry values below 4,096  
8. Geometric weights with ratio $`\varphi`$, $`e`$ and $`\pi`$  
9. Prime pairs and prime gaps  
10. Golay codewords (control)  
11. Literature check  
12. Corrections  
13. Status  
14. Open problems  
15. Computation record  
References

---

## 1. Definitions

**Definition 1.1 (the map; Master 12, Definition 60.1).** For $`n\ge2`$ let $`a_1\le a_2\le\dots\le a_k`$ be the prime factors of $`n`$ with multiplicity. For a prime $`p`$ take $`k=2`$ and $`(a_1,a_2)=(1,p)`$. For non-decreasing place weights $`W_0\le W_1\le\cdots`$,
```math
f_W(n)=\mathop{\mathrm{rd}}\nolimits \Bigl|\sum_{j=1}^{\lfloor k/2\rfloor}\bigl(a_{k+1-j}-a_j\bigr)\bigl(W_{k-j}-W_{j-1}\bigr)\Bigr|,\qquad f_W(0)=f_W(1)=0,
```
where $`\mathop{\mathrm{rd}}\nolimits `$ is rounding to the nearest integer. For integer weights no rounding occurs.

**Definition 1.2 (weight systems).**

| System | Weights |
|---|---|
| Binary | $`W_i=2^i`$ |
| Primorial, capped at $`29\#`$ | $`W_0,\dots,W_{10}`$ = 1, 2, 6, 30, 210, 2310, 30030, 510510, 9699690, 223092870, 6469693230; $`W_i=W_{10}=29\#`$ for $`i\ge10`$ |
| Geometric, ratio $`c`$ | $`W_i=c^i`$, $`c\in\{\varphi,e,\pi\}`$, $`\varphi=(1+\sqrt5)/2`$ |
| Unit-gap geometric, ratio $`c`$ | $`W_i=c^i/(c-1)`$, so that $`W_1-W_0=1`$ |

Here $`p\#`$ is the product of the primes up to $`p`$, and $`29\#=6{,}469{,}693{,}230`$. The capped primorial weights are those of the Shift Perturbation Lab and of the certificate `kaprekar_collapse.py`; Supplement 60 calls them primorial weights. In tables, "Capped primorial", "Geometric $`c`$" and "Unit-gap $`c`$" denote the three families. Unless stated otherwise, $`f`$ denotes $`f_W`$ with capped primorial weights.

**Definition 1.3 (weight gaps).** For $`k\ge2`$ and $`1\le j\le\lfloor k/2\rfloor`$, $`D^{(k)}_j=W_{k-j}-W_{j-1}`$. The outer gap is $`D^{(k)}_1=W_{k-1}-W_0`$. The gap sum is $`C_k=\sum_{j}D^{(k)}_j`$. Where $`k`$ is fixed, $`D_j=D^{(k)}_j`$.

**Definition 1.4 (orbit terms).** A start $`n`$ reaches 0 if some iterate of $`f`$ at $`n`$ equals 0. A start survives if its orbit enters a cycle other than $`\{0\}`$. The survival rate of a set is the share of its members that survive. The growth set is $`G=\{n\ge2: f(n)\ge n\}`$. For $`n`$ with $`\Omega(n)=k\ge2`$, $`P=P(n)`$ is the largest prime factor and $`m=n/P`$ is the cofactor. A cycle is denoted $`Z(v)`$ by its least member $`v`$.

**Definition 1.5 (blocks and entry values).** $`B_b=[2^b,2^{b+1})`$. For a threshold $`T`$, the entry value $`e_T(n)`$ is the first value of the orbit of $`n`$ that is below $`T`$. Throughout, $`T=4096`$.

**Definition 1.6 (gap-$`g`$ pair powers).** For primes $`p`$ and $`q=p+g`$ and integers $`r,s\ge1`$, the number $`p^rq^s`$ is a gap-$`g`$ pair power. Its pattern is $`(k,r)`$ with $`k=r+s`$.

---

## 2. Results used from Supplement 60

**2.1 (closed form; Master 12, Theorem 60.2).** Definition 1.1 equals the Lab's definition (descending weighted sum minus ascending weighted sum). Primes step to $`p-1`$ and products of two primes to $`q-p`$ under capped primorial weights.

**2.2 (collapse criterion; Master 12, Theorem 60.4.1).** Let $`W_0<W_1<\cdots`$. Then $`f(n)<n`$ for every $`n\ge2`$ if and only if
```math
\text{(C)}\qquad W_1-W_0\le1\quad\text{and}\quad W_{m-1}-W_0\le2^{m-1}\ \text{ for every } m\ge3 .
```
When (C) holds, every orbit reaches 0.

**2.3 (anchors; Master 12, Computation 60.4.2).** Under capped primorial weights $`f(1296)=543{,}021`$, $`f(44)=45`$, $`f(24)=29`$. Of $`2\le n\le2{,}000`$, 1,941 reach 0, 52 end in the cycle $`Z(80)=(80,627)`$ and 6 in the cycle $`Z(1900)`$. The programs of §15 assert the first three values, and $`f(80)=627`$, $`f(627)=80`$, before they run.

---

## 3. The growth set under capped primorial weights

**Theorem 3.1 (cofactor identity).** Let the weights be non-decreasing integers and let $`\Omega(n)=k\ge2`$, $`n=mP`$. Then
```math
f(n)-n=P\,(D_1-m)+R(m),\qquad R(m)=\sum_{j=2}^{\lfloor k/2\rfloor}\bigl(a_{k+1-j}-a_j\bigr)D_j\;-\;a_1D_1 ,
```
and $`R(m)`$ depends only on the prime factors of $`m`$.

*Proof.* Since $`k-j\ge j-1`$ for $`j\le\lfloor k/2\rfloor`$ and the weights do not decrease, $`D_j\ge0`$; since $`a_{k+1-j}\ge a_j`$, every term of the sum is $`\ge0`$ and the absolute value may be dropped. The term $`j=1`$ is $`(a_k-a_1)D_1=(P-a_1)D_1`$. For $`j\ge2`$, $`a_{k+1-j}`$ and $`a_j`$ are factors of $`m`$. Subtracting $`n=mP`$ gives the identity. □

- **Grade.** Theorem. Computation (exact): the identity holds with no failure for every $`n<2^{24}`$ with $`\Omega(n)\ge2`$ under capped primorial weights; rechecked for $`n<2^{18}`$.

**Corollary 3.2 (slope).** For fixed $`k`$ and $`m`$, $`mP\in G`$ if and only if $`P(D_1-m)+R(m)\ge0`$. Hence: if $`m<D_1`$, $`mP\in G`$ for every admissible prime $`P\ge -R(m)/(D_1-m)`$; if $`m>D_1`$, $`mP\in G`$ only for admissible primes $`P\le R(m)/(m-D_1)`$; if $`m=D_1`$, $`mP\in G`$ exactly when $`R(m)\ge0`$. Admissible means $`P`$ is at least the largest prime factor of $`m`$.

- **Grade.** Corollary.

**Lemma 3.3.** If $`n\in G`$ and $`\Omega(n)=k\ge2`$, then $`m<C_k`$.

*Proof.* Each difference $`a_{k+1-j}-a_j`$ is at most $`P-2<P`$, and $`D_1\ge1`$. Hence $`f(n)<P\,C_k`$. Growth gives $`mP\le f(n)<P\,C_k`$. □

- **Grade.** Lemma.

**Proposition 3.4 (no cofactor equals the outer gap).** For $`3\le k\le36`$, no integer with exactly $`k-1`$ prime factors equals $`D^{(k)}_1=W_{k-1}-1`$.

*Proof.* The values and their factorizations are:

| $`k`$ | $`D_1`$ | Factorization | Prime factors | Required |
|---|---|---|---|---|
| 3 | 5 | 5 | 1 | 2 |
| 4 | 29 | 29 | 1 | 3 |
| 5 | 209 | 11 · 19 | 2 | 4 |
| 6 | 2,309 | 2309 | 1 | 5 |
| 7 | 30,029 | 30029 | 1 | 6 |
| 8 | 510,509 | 61 · 8369 | 2 | 7 |
| 9 | 9,699,689 | 53 · 197 · 929 | 3 | 8 |
| 10 | 223,092,869 | 37 · 131 · 46027 | 3 | 9 |
| ≥ 11 | 6,469,693,229 | 79 · 81894851 | 2 | ≥ 10 |

In no row does the number of prime factors equal $`k-1`$. □

- **Grade.** Proposition (finite check, exact).

**Theorem 3.5 (growth set, three to five prime factors).** Let $`3\le\Omega(n)=k\le5`$. Then $`n\in G`$ if and only if $`m<D_1`$ and $`P\ge -R(m)/(D_1-m)`$. The cofactors with $`m<D_1`$ are listed in Table 3.1. For $`k=3`$: $`n\in G`$ if and only if $`n=4P`$ with $`P\ge11`$ prime.

*Table 3.1. Cofactors below the outer gap.*

| $`k`$ | $`D_1`$ | $`C_k`$ | Cofactors $`m<D_1`$ with $`k-1`$ prime factors |
|---|---|---|---|
| 3 | 5 | 5 | 4 |
| 4 | 29 | 33 | 8, 12, 18, 20, 27, 28 |
| 5 | 209 | 237 | 16, 24, 36, 40, 54, 56, 60, 81, 84, 88, 90, 100, 104, 126, 132, 135, 136, 140, 150, 152, 156, 184, 189, 196, 198, 204 (26 values) |

*Table 3.2. Cofactors with $`D_1<m<C_k`$.*

| $`k`$ | $`m`$ | Factors | $`R(m)`$ | Bound $`R(m)/(m-D_1)`$ | Largest factor of $`m`$ | Grows |
|---|---|---|---|---|---|---|
| 4 | 30 | 2 · 3 · 5 | −50 | negative | 5 | no |
| 5 | 210 | 2 · 3 · 5 · 7 | −306 | negative | 7 | no |
| 5 | 220 | 2 · 2 · 5 · 11 | −166 | negative | 11 | no |
| 5 | 225 | 3 · 3 · 5 · 5 | −571 | negative | 5 | no |
| 5 | 228 | 2 · 2 · 3 · 19 | 58 | 3.05 | 19 | no |
| 5 | 232 | 2 · 2 · 2 · 29 | 338 | 14.7 | 29 | no |
| 5 | 234 | 2 · 3 · 3 · 13 | −138 | negative | 13 | no |

*Proof.* By Lemma 3.3, $`m<C_k`$. By Proposition 3.4, $`m\ne D_1`$. Table 3.2 lists every cofactor with $`D_1<m<C_k`$ and $`k-1`$ prime factors; none admits a prime $`P`$ with $`P\ge`$ its largest factor and $`P\le R(m)/(m-D_1)`$. The remaining case $`m<D_1`$ is Corollary 3.2. For $`k=3`$: $`D_1=5`$, the only cofactor below 5 with two prime factors is 4, and $`R(4)=-2\cdot5=-10`$, so $`P\ge10`$. □

- **Grade.** Theorem, computer-assisted (Table 3.2 is an exact finite check).

**Theorem 3.6 (finiteness of exceptions).** For each $`k\ge3`$ the set $`E_k=\{n\in G:\Omega(n)=k,\ m>D_1\}`$ is finite.

*Proof.* By Lemma 3.3 the cofactor ranges over the finite interval $`D_1<m<C_k`$. For each such $`m`$, Corollary 3.2 bounds $`P\le R(m)/(m-D_1)`$. □

- **Grade.** Theorem.

**Computation 3.7 (exceptions at six to eight factors).** Exact.

*Table 3.3. Exception sets $`E_k`$.*

| $`k`$ | $`D_1`$ | $`C_k`$ | Cofactors in $`E_k`$ | $`\lvert E_k\rvert`$ | Largest element | Elements below $`2^{24}`$ |
|---|---|---|---|---|---|---|
| 6 | 2,309 | 2,541 | 7 | 247 | 1,855,416 | 247 |
| 7 | 30,029 | 32,541 | 83 | 13,449 | 764,031,776 | 1,874 |
| 8 | 510,509 | 543,021 | 876 | 795,783 | approx. $`9.5\times10^{11}`$ | — |

The counts below $`2^{24}`$ equal the counts found by direct iteration in §4. $`E_9`$ has not been enumerated.

*Table 3.4. The set $`E_6`$ in full ($`D^{(6)}=(2309,208,24)`$).*

| Cofactor $`m`$ | Factors | $`R(m)`$ | Primes $`P`$ | Count | Largest element |
|---|---|---|---|---|---|
| 2,322 | 2 · 3 · 3 · 3 · 43 | 3,702 | 43 to 283 | 48 | 657,126 |
| 2,328 | 2 · 2 · 2 · 3 · 97 | 15,166 | 97 to 797 | 115 | 1,855,416 |
| 2,360 | 2 · 2 · 2 · 5 · 59 | 7,310 | 59 to 139 | 18 | 328,040 |
| 2,384 | 2 · 2 · 2 · 2 · 149 | 25,958 | 149 to 337 | 34 | 803,408 |
| 2,412 | 2 · 2 · 3 · 3 · 67 | 8,902 | 67 to 83 | 5 | 200,196 |
| 2,416 | 2 · 2 · 2 · 2 · 151 | 26,374 | 151 to 241 | 18 | 582,256 |
| 2,424 | 2 · 2 · 2 · 3 · 101 | 15,998 | 101 to 139 | 9 | 336,936 |
| Total | | | | 247 | |

**Theorem 3.8 (density of the growth set).** Under capped primorial weights, every $`n\in G`$ satisfies $`n/P(n)<C^\ast`$, where the cofactor bound is
```math
C^\ast=10\,W_{10}-\sum_{i=0}^{9}W_i=64{,}463{,}596{,}641 .
```
Consequently $`\#\bigl(G\cap[1,x]\bigr)\le(C^\ast-1)\,\pi(x)`$, and $`G`$ has natural density 0. More precisely, $`\#(G\cap[1,x])\le\sum_{m<C^\ast}\pi(x/m)=(H+o(1))\,x/\log x`$, with $`H=\sum_{m<C^\ast}1/m\approx25.47`$.

*Proof.* For $`k\ge20`$ and $`j\le\lfloor k/2\rfloor`$, $`k-j\ge10`$, so $`W_{k-j}=W_{10}`$; for $`j\ge11`$, $`W_{j-1}=W_{10}`$ and $`D_j=0`$. Hence $`C_k=\sum_{j=1}^{10}(W_{10}-W_{j-1})=C^\ast`$ for every $`k\ge20`$. For $`2\le k<20`$, $`C_k<C^\ast`$ (Computation, exact). Primes are not in $`G`$, since $`f(p)=p-1`$. By Lemma 3.3, every $`n\in G\cap[1,x]`$ is $`mP`$ with $`m<C^\ast`$ and $`P\le x/m`$ prime. Counting pairs gives the bounds. □

- **Grade.** Theorem. The value of $`H`$ is computed as $`\ln C^\ast+\gamma`$.

**Corollary 3.9 (factor-count cap).** If $`n\in G`$, then $`\Omega(n)\le36`$.

*Proof.* The cofactor has $`\Omega(n)-1`$ prime factors, so $`2^{\Omega(n)-1}\le m<C^\ast`$. Since $`2^{35}=34{,}359{,}738{,}368<C^\ast<2^{36}=68{,}719{,}476{,}736`$, $`\Omega(n)-1\le35`$. □

- **Grade.** Corollary.

**Lemma 3.10.** Every cycle of $`f`$ other than $`\{0\}`$ contains an element of $`G`$.

*Proof.* If no element $`x`$ of a cycle satisfies $`f(x)\ge x`$, the values strictly decrease around the cycle, which is impossible. □

- **Grade.** Lemma.

**Remark 3.11 (scope).** Theorems 3.1 and 3.6, Corollary 3.2 and Lemmas 3.3 and 3.10 hold for any non-decreasing integer weights. Theorem 3.8 and Corollary 3.9 use $`W_i=W_{10}`$ for $`i\ge10`$. For uncapped primorial weights ($`W_i=p_i\#`$ for every $`i`$), $`C_k`$ is unbounded and the proof of Theorem 3.8 does not apply.

**Proposition 3.12 (parity rule).** Let the weights be integers with $`W_0`$ odd and $`W_i`$ even for $`i\ge1`$; capped primorial and binary weights qualify. Then for every $`n\ge2`$, with $`a_1,a_k`$ as in Definition 1.1,
```math
f(n)\equiv a_k-a_1 \pmod 2 .
```
Hence: if $`n`$ is odd, $`f(n)`$ is even; if $`n`$ is even and not a power of 2, $`f(n)`$ is odd; $`f(2^e)=0`$ for $`e\ge2`$, and $`f(2)=1`$.

*Proof.* The outer gap $`D_1=W_{k-1}-W_0`$ is even minus odd, hence odd, since $`k-1\ge1`$. For $`j\ge2`$, both indices of $`D_j=W_{k-j}-W_{j-1}`$ are at least 1, so $`D_j`$ is even. Taking the sum modulo 2 and dropping the absolute value, which does not change parity, gives $`f(n)\equiv a_k-a_1`$. If $`n`$ is odd, every $`a_i`$ is odd (for a prime, $`a_1=1`$), so $`a_k-a_1`$ is even. If $`n`$ is even and not a power of 2, $`a_1=2`$ and $`a_k`$ is odd. If $`n=2^e`$ with $`e\ge2`$, every $`a_i=2`$ and every term vanishes; $`f(2)=2-1=1`$. □

- **Grade.** Proposition. Computation (exact): no failure for $`3\le n\le10^6`$, for 20,000 random $`n\in[10^{12},10^{18})`$ (seed 20261209), and on all 491,134 consecutive pairs of values in the 24,000 rebuilt orbits of Computation 4.6.

**Corollary 3.13 (cycles alternate parity).** Under the weights of Proposition 3.12, no cycle other than $`\{0\}`$ contains a power of 2, its members alternate between odd and even, and its length is even.

*Proof.* A power $`2^e`$ with $`e\ge2`$ maps to 0, and $`2\mapsto1\mapsto0`$, so a cycle containing a power of 2 contains 0 and is $`\{0\}`$. For the other members, Proposition 3.12 sends odd to even and even to odd. A closed sequence that alternates has even length. □

- **Grade.** Corollary. $`Z(80)`$ has length 2 and $`Z(1900)`$ length 6.

**Lemma 3.14 (least member of a cycle).** Let $`Z`$ be a cycle other than $`\{0\}`$, with least member $`v`$. Then $`v\in G`$, and every iterate of $`f`$ at $`v`$ is at least $`v`$. Consequently, if for some bound $`B`$ every $`v\in G`$ with $`v\ge B`$ has an iterate below $`v`$, then every cycle other than $`\{0\}`$ has its least member below $`B`$.

*Proof.* $`f(v)`$ lies in $`Z`$, so $`f(v)\ge v`$ and $`v\in G`$. Every iterate of $`v`$ lies in $`Z`$, so none is below $`v`$. The last statement is the contrapositive. □

- **Grade.** Lemma. It sharpens Lemma 3.10. With Computation 4.5, Open 14.1 follows if every $`v\in G`$ with $`v\ge2^{25}`$ has an iterate below $`v`$.

**Proposition 3.15 (the family $`4P`$).** Let $`P\ge11`$ be prime. Then $`f(4P)=5(P-2)>4P`$. Moreover:

1. If $`\Omega(P-2)\le3`$, then $`f(f(4P))<4P`$.
2. If $`P-2=27q`$ with $`q\ge7`$ prime, or $`P-2=45q`$ with $`q\ge23`$ prime, then $`f(f(4P))=209q-571>4P`$.

*Proof.* For $`4P`$ the factors are $`(2,2,P)`$ and $`D^{(3)}_1=W_2-W_0=5`$, so $`f(4P)=5(P-2)`$, which exceeds $`4P`$ for $`P\ge11`$. Write $`N=5(P-2)`$; $`P-2`$ is odd and at least 9, so every prime factor of $`N`$ is at least 3. All terms of Definition 1.1 are non-negative (proof of Theorem 3.1).

- $`\Omega(P-2)=1`$: $`P-2=q`$ is a prime at least 11, and $`f(N)=(q-5)\,D^{(2)}_1=q-5<4P`$.
- $`\Omega(P-2)=2`$: $`N`$ has three prime factors, the least at least 3 and the largest at most $`\max\bigl(5,(P-2)/3\bigr)`$. By the outer-gap rule (Proposition 6.1), $`f(N)=5(a_3-a_1)\le5\max\bigl(2,(P-2)/3-3\bigr)<4P`$.
- $`\Omega(P-2)=3`$: $`N`$ has four prime factors and $`D^{(4)}=(29,4)`$, so $`f(N)=29(a_4-a_1)+4(a_3-a_2)\le33a_4-99`$, since $`a_1,a_2\ge3`$ and $`a_3\le a_4`$. Here $`P-2\ge27`$, so $`4P\ge116`$. If $`a_4\le5`$, then $`f(N)\le66`$. Otherwise $`a_4`$ is the largest factor of $`P-2`$, so $`a_4\le(P-2)/9`$ and $`f(N)\le\tfrac{33}{9}(P-2)-99<4P`$.
- $`P-2=27q`$: $`N=3^3\cdot5\cdot q`$ with factors $`(3,3,3,5,q)`$ and $`D^{(5)}=(209,28)`$, so $`f(N)=209(q-3)+28(5-3)=209q-571`$, which exceeds $`4P=108q+8`$ for $`q\ge6`$. $`P-2=45q`$: the factors are $`(3,3,5,5,q)`$ and the same computation gives $`209q-571`$, which exceeds $`4P=180q+8`$ for $`q\ge20`$. □

- **Grade.** Proposition. Example: $`P=270{,}191=27\cdot10{,}007+2`$ gives $`f(4P)=1{,}350{,}945`$ and $`f(f(4P))=2{,}090{,}892=209\cdot10{,}007-571`$. Computation 4.6 tests the proposition at 25 digits.

**Corollary 3.16 (odd elements of the growth set).** Under capped primorial weights, let $`n\in G`$ be odd with $`\Omega(n)=k`$. Then $`k\ge2`$, the cofactor $`m`$ is odd, $`3^{k-1}\le m<C_k`$, and $`k\le23`$.

*Proof.* Primes are not in $`G`$ (§3, proof of Theorem 3.8), so $`k\ge2`$. The cofactor of an odd number is odd, with $`k-1`$ odd prime factors, so $`m\ge3^{k-1}`$. Lemma 3.3 gives $`m<C_k\le C^\ast`$. Since $`3^{22}=31{,}381{,}059{,}609<C^\ast<3^{23}=94{,}143{,}178{,}827`$, $`k-1\le22`$. □

- **Grade.** Corollary.

**Computation 3.17 (odd cofactors below the outer gap).** Exact. By Corollary 3.2, an odd $`mP`$ with $`m<D_1`$ is in $`G`$ for every admissible prime $`P\ge-R(m)/(D_1-m)`$. The number of odd integers with $`k-1`$ prime factors below $`D_1`$ is:

*Table 3.5. Odd cofactors below the outer gap.*

| $`k`$ | $`D_1`$ | Odd cofactors $`m<D_1`$ | $`k`$ | $`D_1`$ | Odd cofactors $`m<D_1`$ |
|---|---|---|---|---|---|
| 2, 3 | 1, 5 | 0 | 12 | 6,469,693,229 | 387,230 |
| 4 | 29 | 1 (27) | 13 | 6,469,693,229 | 112,343 |
| 5 | 209 | 3 (81, 135, 189) | 14 | 6,469,693,229 | 32,012 |
| 6 | 2,309 | 19 | 15 | 6,469,693,229 | 9,004 |
| 7 | 30,029 | 133 | 16 | 6,469,693,229 | 2,464 |
| 8 | 510,509 | 1,111 | 17 | 6,469,693,229 | 661 |
| 9 | 9,699,689 | 9,815 | 18 | 6,469,693,229 | 171 |
| 10 | 223,092,869 | 102,150 | 19 | 6,469,693,229 | 41 |
| 11 | 6,469,693,229 | 1,315,425 | 20 | 6,469,693,229 | 9 |
| | | | 21 | 6,469,693,229 | 2 |

For $`k\ge22`$ there are none, since $`3^{21}>D_1`$. The odd cofactors need not be multiples of 27: for $`k=6`$ they include $`1{,}125=3^2\cdot5^3`$ and $`1{,}875=3\cdot5^4`$, for $`k=7`$ also $`15{,}625=5^6`$. The odd elements of $`G`$ with $`m>D_1`$ lie in the finite sets $`E_k`$ (Theorem 3.6).

---

## 4. Survey of orbits under capped primorial weights

Range $`2\le n<2^{24}`$ unless stated. Computation (exact). The survey was run twice with independent factoring code for values at or above $`2^{24}`$; the results are identical.

**Computation 4.1 (cycles).** The only cycles other than $`\{0\}`$ entered are
```math
Z(80)=(80,\ 627)\qquad\text{and}\qquad Z(1900)=(1900,\ 3637,\ 3636,\ 20719,\ 20718,\ 33321).
```
The largest orbit value visited is approximately $`4.6\times10^{20}`$.

**Computation 4.2 (survival).** 3.2033% of starts survive. Of the survivors, 73.13% end in $`Z(80)`$ and 26.87% in $`Z(1900)`$. The blocks $`B_{20}`$ to $`B_{23}`$ give 3.20%, 3.21%, 3.23% and 3.19%. The share weighted by $`1/n`$ over $`2\le n<2^{24}`$ is 2.35%. A second run to $`2^{22}`$ gives 3.205%, split 73.05% and 26.95%; its block values are Table 6.1.

**Computation 4.3 (survival by property).**

*Table 4.1. Survival rate by property of the start.*

| Property | Survival rate |
|---|---|
| $`\Omega(n)=1,\dots,13`$ | 3.16% to 3.28% |
| Odd / even | 3.18% / 3.22% |
| Primes | 6.41% of survivors are prime; 6.42% of all starts are prime |
| Start in $`G`$ / not in $`G`$, blocks $`B_{16}`$, $`B_{20}`$, $`B_{23}`$ | 3.20%, 3.24%, 3.21% / 3.16%, 3.19%, 3.19% |

**Computation 4.4 (share of the growth set).** The share of $`B_b`$ in $`G`$ is largest near $`b=10`$ (27.9%) and is 18.1% in $`B_{23}`$. The least-squares slope over $`10\le b\le23`$ is −0.7545 percentage points per block (−0.727 over $`16\le b\le23`$). 2.2% of odd $`n<2^{24}`$ are in $`G`$. In $`B_{12}`$, 62.7% of numbers have $`\Omega\ge3`$; in $`B_{23}`$, 75.7%.

*Table 4.2. Share in $`G`$ within each factor count.*

| $`\Omega(n)`$ | $`B_{12}`$ | $`B_{23}`$ |
|---|---|---|
| 3 | 13.3% | 7.0% |
| 4 | 34.7% | 13.6% |
| 5 | 72.2% | 20.8% |
| 6 | 99.5% | 38.4% |

**Computation 4.5 (descent below $`2^{25}`$).** Exact. Range $`2^{24}\le n<2^{25}`$, 16,777,216 starts. Every start has an iterate below itself. The first such iterate is the first step for 13,847,677 starts (82.54%) and comes within 9 steps for 99.961%. The most steps needed is 23, at $`n=22{,}876{,}224`$; next are 21 at 19,481,067 and 20 at 25,726,224. The largest ratio of orbit peak to start is about $`4.77\times10^{16}`$, at $`n=20{,}275{,}029`$. The largest value reached is $`967{,}145{,}114{,}607{,}083{,}321{,}472{,}451\approx9.7\times10^{23}`$, below $`3.3\times10^{24}`$, where the primality test of the program is exact. With Computation 4.1 and induction on $`n`$, every start below $`2^{25}=33{,}554{,}432`$ ends in 0, $`Z(80)`$ or $`Z(1900)`$.

**Computation 4.6 (the family $`4P`$ at 25 digits).** Sampled. Starts $`4P`$, where $`P`$ is the least prime at or above $`10^{24}+r`$ and $`r`$ is a uniform 24-digit string (Kaprekar Orbit Explorer, seed 1209): 381,155 starts. The first 196,423 were exported and rebuilt row for row with the same engine, and the first 24,000 were rebuilt with every step. 210 of the 196,423 orbits passed a value above $`3.3\times10^{24}`$ whose factorization used a probable-prime test.

- Every start has $`f(4P)>4P`$ (Proposition 3.15). The first iterate below $`4P`$ comes at step 2 for 376,061 starts (98.66%), at step 3 for 4,416, step 4 for 613, step 5 for 50, step 6 for 14 and step 7 for 1.
- Of the 196,423 exported starts, 2,619 need 3 or more steps. In every one, $`\Omega(P-2)\ge4`$, as Proposition 3.15 requires. By $`\Omega(P-2)`$ they number 661 (4), 679 (5), 499 (6), 347 (7), 223 (8), 130 (9), 62 (10), 12 (11), 3 (12), 1 (13) and 2 (14). The most frequent cofactors of $`P-2`$ among them are 27 (355), 45 (306), 81 (131), 135 (97), 189 (84) and 225 (65).
- 12,197 starts (3.200%) survive: 8,938 (73.28% of survivors) end in $`Z(80)`$ and 3,259 in $`Z(1900)`$.

The counts for all 381,155 starts are the explorer's summary counts less the 3,577 random starts near $`10^{12}`$ that preceded them in the same run (their rows head the export).

**Computation 4.7 (random starts at 25 digits).** Sampled. 3,000 starts uniform in $`[10^{24},2\cdot10^{24})`$ (explorer generator, seed 1209); values above $`3.3\times10^{24}`$ were tested as probable primes. 87 survive (2.90%; 66 in $`Z(80)`$, 21 in $`Z(1900)`$), $`z=-0.94`$ from 3.2033%. 2,826 (94.2%) have at least one growth step, and 160 (5.33%) reach or pass their start at some step. The 2,913 orbits that reach 0 take 21.2 steps on average and at most 66. Under binary weights the same 2,913 starts take 11.87 steps on average (Computation 5.4).

**Identity 4.8 (step size).** For $`\Omega(n)=k\ge2`$, Theorem 3.1 gives $`f(n)=D_1P(n)+R(m)`$, so
```math
\frac{\log f(n)}{\log n}=\frac{\log P(n)}{\log n}+\frac{\log D_1}{\log n}+\frac{\log\bigl(1+R(m)/(D_1P(n))\bigr)}{\log n}.
```
Under capped primorial weights $`D_1\le29\#-1`$, so the middle term is at most $`22.59/\ln n`$. For random $`n`$ the first term has the Dickman distribution in the limit, with mean $`\lambda=0.624330`$ (the Golomb–Dickman constant) and median $`1/\sqrt e=0.606531`$.

- **Grade.** Identity. The two constants were recomputed from their integrals.

**Computation 4.9 (step size, random numbers and orbits).** Sampled.

*Table 4.3. Random $`n`$ uniform in $`[10^e,2\cdot10^e)`$, seed 20261209; values with $`f(n)\le1`$ dropped. Means.*

| $`n`$ near | Starts | $`\log P/\log n`$ | $`\log f/\log n`$ | $`\log D_1/\log n`$ | Remainder |
|---|---|---|---|---|---|
| $`10^6`$ | 3,000 | 0.644 | 0.878 | 0.236 | −0.001 |
| $`10^{12}`$ | 3,000 | 0.637 | 0.805 | 0.167 | 0.000 |
| $`10^{18}`$ | 2,000 | 0.632 | 0.763 | 0.131 | 0.000 |
| $`10^{24}`$ | 600 | 0.645 | 0.749 | 0.104 | 0.000 |

*Table 4.4. Orbits from 1,500 starts in each of $`[10^e,2\cdot10^e)`$, $`e=9,12,15,18`$ (seed 1210), followed while at or above $`10^6`$, against 1,500 random integers in each size range.*

| Values in | Steps | Growth share, orbit / random | Mean $`\log f/\log x`$, orbit / random |
|---|---|---|---|
| $`[10^6,10^9)`$ | 12,350 | 19.1% / 14.5% | 0.876 / 0.845 |
| $`[10^9,10^{12})`$ | 7,664 | 13.0% / 11.1% | 0.825 / 0.808 |
| $`[10^{12},10^{15})`$ | 4,058 | 10.0% / 8.3% | 0.802 / 0.778 |
| $`[10^{15},10^{18})`$ | 2,520 | 8.1% / 6.7% | 0.782 / 0.771 |
| $`[10^{18},10^{21})`$ | 1,700 | 6.6% / 5.1% | 0.764 / 0.753 |

All 6,000 orbits fell below $`10^6`$. In the 24,000 rebuilt orbits of Computation 4.6, 163,034 ordinary steps start at values of at least $`10^6`$; 3.52% of them are at primes, and the mean of $`\log f(x)/\log x`$ is 0.7737. For composite $`x`$, $`\log P(x)/\log x`$ averages 0.6038 and $`\log D_1/\log x`$ averages 0.1619; their sum, 0.7656, matches the measured 0.7655.

**Computation 4.10 (growth after growth).** Sampled. Pairs of consecutive values both at least $`10^6`$.

- In the run of Computation 4.6 (all 384,732 orbits, including the 3,577 random starts near $`10^{12}`$), the step after a growth step grows in 17,447 of 749,242 cases (2.33%); the step after an ordinary step, in 344,831 of 2,057,614 (16.76%). Of the 749,242 growth points, 718,133 (95.85%) are even. The next step grows after 1.40% of the even growth points and 23.71% of the odd ones.
- Parity accounts for the difference. In the 24,000 rebuilt orbits, among values reached by an ordinary step, 2.13% of the odd values and 25.92% of the even values grow. Matching each image of a growth step with values of the same parity and number of digits predicts growth rates of 1.36% for odd images (observed 1.52%, 55,129 images) and 29.37% for even images (observed 26.87%, 2,166 images). By Proposition 3.12, the image of an even growth point is odd.
- Odd growth points in the run of Computation 4.6 show 3,092 distinct pairs $`(k,m)`$. 3,084 have $`m<D_1`$ (Computation 3.17), and every odd cofactor below $`D_1`$ for $`k=4,5,6,7`$ occurs (1, 3, 19 and 133 of them), as do 771 of the 1,111 for $`k=8`$. The other 8 have $`m>D_1`$ and so lie in the finite sets $`E_k`$: $`m=30{,}051`$ ($`k=7`$); 511,029, 511,515, 514,431 and 520,425 ($`k=8`$); 224,784,315 ($`k=10`$); 6,682,043,025 ($`k=13`$); 7,694,992,305 ($`k=14`$). The largest $`k`$ among odd growth points is 15.

**Refuted 4.11 (two-step contraction at growth points).** The statement that every $`n\in G`$ outside a thin set satisfies $`f(f(n))<n`$ (proposed in the session of 9 December 2026) is false. In the 24,000 rebuilt orbits of Computation 4.6, 5,811 of 46,769 growth points at or above $`10^6`$ (12.42%) have $`f(f(n))\ge n`$, against 4.65% of ordinary values. Counterexample: $`n=92{,}347{,}148{,}855{,}408{,}618{,}792{,}448`$, with $`\Omega(n)=12`$ and $`m=4{,}608`$. Then $`f(n)=7Q`$ with $`Q`$ prime, and $`f(f(n))=Q-7=18{,}522{,}374{,}865{,}677{,}462{,}828{,}650{,}751{,}712>n`$. An odd value $`pQ`$ with two prime factors steps to $`Q-p`$, since $`D^{(2)}_1=1`$, and so loses only the factor $`p`$. Growth rarely follows growth directly (Computation 4.10), but it can return after one step.

**Computation 4.12 (the largest climb of the run).** Sampled. In the run of Computation 4.6, the start $`4P=4{,}649{,}201{,}287{,}203{,}330{,}463{,}337{,}548`$ reaches $`15{,}410{,}761{,}735{,}271{,}767{,}716{,}103{,}505{,}241{,}076{,}867\approx1.54\times10^{34}`$, about $`3.3\times10^9`$ times the start, after 5 steps, and reaches 0 after 21. The step ratios are 1.25, 1/63, $`1.40\times10^6`$, 1/7 and $`8.32\times10^5`$. The two large ones are $`D_1/m`$ with $`D_1=29\#-1`$: $`m=4{,}608=2^9\cdot3^2`$ ($`\Omega=12`$) and $`m=7{,}776=2^5\cdot3^5`$ ($`\Omega=11`$). Between them is the step $`7Q\mapsto Q-7`$ of Refuted 4.11.

---

## 5. Binary weights: collapse time

Binary weights satisfy (C), so every orbit reaches 0 (Theorem 60.4.1). Let $`s(n)`$ be the number of steps to 0 and $`h(n)`$ the least $`r`$ with $`2f^r(n)\le n`$.

**Computation 5.1 (steps to 0).** Exact, $`2\le n<2^{24}`$.

- $`s(n)\le\log_2n+1.68`$ for every $`n`$; the largest excess is at $`n=641`$, with $`s=11`$.
- The largest value of $`s`$ is 22, at $`n=13{,}707{,}758`$.
- In every block $`B_b`$, $`\max s\le b+2`$, with equality for $`8\le b\le13`$.
- Block means of $`s`$: 5.11 in $`B_8`$, 7.59 in $`B_{16}`$, 8.72 in $`B_{23}`$.

**Computation 5.2 (halving).** Exact, $`2\le n<2^{24}`$. $`h(n)\le5`$ for every $`n`$ in $`B_b`$, $`15\le b\le23`$. In $`B_{23}`$, 0.65% of starts have $`h(n)\ge3`$.

**Refuted 5.3.** The statement $`2f(f(n))\le n`$ for all $`n\ge2`$ (proposed in a literature report of 8 December 2026) is false. It fails for 123,083 values below $`2^{24}`$; the smallest is 29: $`29\mapsto28\mapsto15`$.

**Computation 5.4 (steps to 0 at large $`n`$).** Sampled. Binary weights; explorer generator, seed 1209. The 51,047 starts in $`[10^{24},2\cdot10^{24})`$ of the run of 9 December 2026, rebuilt row for row, and 2,000 starts in each of $`[10^e,2\cdot10^e)`$ for $`e=6,9,12,16,20`$. All values are below $`3.3\times10^{24}`$, so every primality decision is exact. Every orbit reaches 0, with $`f(x)<x`$ at every step (2.2).

*Table 5.1. Steps to 0 under binary weights.*

| Starts in | Starts | Mean $`s`$ | Largest $`s`$ |
|---|---|---|---|
| $`[10^6,2\cdot10^6)`$ | 2,000 | 8.47 | 17 |
| $`[10^9,2\cdot10^9)`$ | 2,000 | 9.45 | 17 |
| $`[10^{12},2\cdot10^{12})`$ | 2,000 | 10.26 | 18 |
| $`[10^{16},2\cdot10^{16})`$ | 2,000 | 10.94 | 19 |
| $`[10^{20},2\cdot10^{20})`$ | 2,000 | 11.43 | 19 |
| $`[10^{24},2\cdot10^{24})`$ | 51,047 | 11.86 | 23 |

- From $`10^9`$ to $`10^{24}`$ the means fit $`\bar s\approx2.03+2.45\ln\ln n`$, with residuals at most 0.06. The same line gives 8.01 and 8.87 for $`B_{16}`$ and $`B_{23}`$, against the exact 7.59 and 8.72 of Computation 5.1.
- The largest $`s`$ near $`10^{24}`$ is 23, at $`n=1{,}320{,}862{,}233{,}863{,}294{,}998{,}632{,}759`$. The bound $`s(n)\le\log_2n+1.68`$ of Computation 5.1, 81 to 82 steps here, and the rule $`\max s\le b+2`$ hold for every sampled start.
- Each step multiplies $`\log x`$ by $`\theta=\log f(x)/\log x`$. Over the 55,944 exported steps of the run from values of at least $`10^9`$ in the run, the mean of $`\theta`$ is 0.6998 and the mean of $`-\ln\theta`$ is 0.3889; a constant mean $`-\ln\theta`$ would give $`\bar s`$ a slope of $`1/0.3889=2.57`$ in $`\ln\ln n`$. If $`\theta`$ had the Dickman distribution of $`\log P(n)/\log n`$, the slope would be $`1/E[-\ln U]=1.916`$, with $`E[-\ln U]=0.52191`$ for a Dickman-distributed $`U`$ (Open 14.6).

**Computation 5.5 (halving at large $`n`$).** Sampled. For the 51,047 starts near $`10^{24}`$ of Computation 5.4, $`h(n)=1`$ for 49,506, $`h(n)=2`$ for 1,517 and $`h(n)=3`$ for 24; no start needs more than 3 steps. In each of the five smaller samples, $`h(n)\le3`$. The share with $`h(n)\ge3`$ near $`10^{24}`$ is 0.047%, against 0.65% in $`B_{23}`$ (Computation 5.2).

---

## 6. Basin structure under capped primorial weights

Range $`2\le n<2^{22}`$. Computation (exact) unless stated.

*Table 6.1. Survivors by block.*

| $`b`$ | Survivors in $`B_b`$ | Rate |
|---|---|---|
| 6 | 1 | 1.562% |
| 7 | 3 | 2.344% |
| 8 | 9 | 3.516% |
| 9 | 12 | 2.344% |
| 10 | 35 | 3.418% |
| 11 | 65 | 3.174% |
| 12 | 133 | 3.247% |
| 13 | 265 | 3.235% |
| 14 | 507 | 3.094% |
| 15 | 1,052 | 3.210% |
| 16 | 2,078 | 3.171% |
| 17 | 4,219 | 3.219% |
| 18 | 8,443 | 3.221% |
| 19 | 16,800 | 3.204% |
| 20 | 33,519 | 3.197% |
| 21 | 67,270 | 3.208% |

The 30 smallest survivors are 80, 171, 236, 249, 270, 271, 285, 346, 347, 354, 399, 502, 503, 590, 627, 698, 717, 741, 744, 760, 761, 802, 826, 827, 969, 1047, 1083, 1116, 1117, 1127.

**Proposition 6.1 (outer-gap rule; five-factor form).** Under capped primorial weights,
```math
\Omega(n)=3:\ f(n)=5\,(a_3-a_1);\qquad \Omega(n)=5:\ f(n)=209\,(a_5-a_1)+28\,(a_4-a_2).
```
In particular the image of a three-factor number does not depend on its middle prime factor, and a three-factor number survives if and only if $`5(a_3-a_1)`$ survives.

*Proof.* $`D^{(3)}=(5)`$ and $`D^{(5)}=(209,28)`$ in Definition 1.1. □

- **Grade.** Proposition.

**Identity 6.2.** $`80=5\cdot16`$; $`1900=5\cdot380`$; $`270=5\cdot54`$; $`285=5\cdot57`$; $`590=5\cdot118`$; $`760=5\cdot152`$; $`627=209\cdot3+28\cdot0`$; $`3637=209\cdot17+28\cdot3`$.

**Computation 6.3 (cycle entry).** Of the 134,403 survivors below $`2^{22}`$ that are not cycle members, the cycle member first reached is distributed as follows.

*Table 6.2. First cycle member reached.*

| Member | Share of survivors |
|---|---|
| 80 | 50.02% |
| 627 | 23.03% |
| 1900 | 15.89% |
| 3637 | 10.42% |
| 3636 | 0.34% |
| 20719 | 0.14% |
| 33321 | 0.11% |
| 20718 | 0.04% |

Steps to the cycle: median 7, mean 8.27, maximum 43. The last value before the cycle takes 645 distinct values; the ten most frequent account for 88.2% of survivors.

*Table 6.3. The sixteen most frequent last values before the cycle.*

| Value | Factors | Image | Share of survivors |
|---|---|---|---|
| 285 | 3 · 5 · 19 | 80 | 25.08% |
| 270 | 2 · 3 · 3 · 3 · 5 | 627 | 21.06% |
| 399 | 3 · 7 · 19 | 80 | 9.57% |
| 47109 | 3 · 41 · 383 | 1900 | 6.82% |
| 760 | 2 · 2 · 2 · 5 · 19 | 3637 | 6.69% |
| 741 | 3 · 13 · 19 | 80 | 5.54% |
| 5745 | 3 · 5 · 383 | 1900 | 4.64% |
| 1140 | 2 · 2 · 3 · 5 · 19 | 3637 | 3.38% |
| 171 | 3 · 3 · 19 | 80 | 3.10% |
| 6409 | 13 · 17 · 29 | 80 | 2.27% |
| 1250 | 2 · 5 · 5 · 5 · 5 | 627 | 1.97% |
| 357339 | 3 · 311 · 383 | 1900 | 1.63% |
| 10933 | 13 · 29 · 29 | 80 | 1.05% |
| 1127 | 7 · 7 · 23 | 80 | 0.86% |
| 8043 | 3 · 7 · 383 | 1900 | 0.53% |
| 1901 | 1901 (prime) | 1900 | 0.51% |

*Table 6.4. The values of Table 6.3 grouped by the form of Proposition 6.1. Shares are sums over the listed values only.*

| Form | Image | Listed values | Share of survivors |
|---|---|---|---|
| $`\Omega=3`$, $`a_3-a_1=16`$ | 80 | 285, 399, 741, 171, 6409, 10933, 1127 | 47.47% |
| $`\Omega=5`$, $`a_1=2`$, $`a_5=5`$, $`a_4=a_2`$ | 627 | 270, 1250 | 23.03% |
| $`\Omega=3`$, $`a_3-a_1=380`$ | 1900 | 47109, 5745, 357339, 8043 | 13.62% |
| $`\Omega=5`$, $`a_1=2`$, $`a_5=19`$, $`a_4-a_2=3`$ | 3637 | 760, 1140 | 10.07% |
| Prime, $`p-1`$ | 1900 | 1901 | 0.51% |
| Total | | | 94.70% |

The cycle members 627 = 3 · 11 · 19 and 33321 = 3 · 29 · 383 are of the first and third forms.

**Computation 6.4 (images landing in the basins).** For targets $`v`$ in $`B_b`$, let $`d(v)`$ be the number of $`n<2^{22}`$ with $`f(n)=v`$.

*Table 6.5. Basin share of targets and of images.*

| $`b`$ | Survivors among targets | Share of images that are survivors | Mean $`d`$: survivors / others |
|---|---|---|---|
| 8 | 3.516% | 3.621% | 65.556 / 63.583 |
| 10 | 3.418% | 5.145% | 105.514 / 68.837 |
| 12 | 3.247% | 3.329% | 53.346 / 51.989 |
| 14 | 3.094% | 3.083% | 18.943 / 19.016 |
| 16 | 3.171% | 3.196% | 5.375 / 5.332 |
| 18 | 3.221% | 3.301% | 1.467 / 1.430 |
| 20 | 3.197% | 3.132% | 0.383 / 0.391 |

**Computation 6.5 (residue classes).** Range $`2^{20}\le n<2^{22}`$; survival 3.204%.

*Table 6.6. Survival by residue.*

| Class | $`n\equiv0`$ | Other residues |
|---|---|---|
| mod 2 | 3.244% | 3.164% |
| mod 3 | 3.171% | 3.220% |
| mod 4 | 3.196% | 3.207% |
| mod 5 | 3.240% | 3.195% |
| mod 7 | 3.220% | 3.201% |
| mod 29 | 3.178% | 3.205% |
| mod 209 | 3.315% | 3.203% |

---

## 7. Entry values below 4,096

**Method.** For each weight system of Table 7.1, up to 60,000 starts were drawn without replacement from each of $`B_{14}`$ (all 16,384), $`B_{17}`$, $`B_{20}`$, $`B_{23}`$, seed 20261208. For each start the entry value $`e_{4096}(n)`$ was recorded; orbits that enter a cycle lying wholly above 4,096 are recorded separately. Coarse bins: $`\{0\}`$, $`\{1\}`$, and $`[2^i,2^{i+1})`$ for $`1\le i\le11`$. Fine bins: intervals of width 64. The fate of every $`v<4096`$ is computed exactly. Grade: Computation (sampled); exact for capped primorial weights, recorded for the geometric weights.

*Table 7.1. Survival of the sampled starts.*

| System | $`B_{14}`$ | $`B_{17}`$ | $`B_{20}`$ | $`B_{23}`$ |
|---|---|---|---|---|
| Capped primorial | 3.094% | 3.252% | 3.217% | 3.158% |
| Unit-gap $`\pi`$ | 3.949% | 4.097% | 4.052% | 3.832% |
| Unit-gap $`e`$ | 6.177% | 5.868% | 6.038% | 6.025% |
| Geometric $`e`$ | 26.746% | 26.407% | 26.470% | 26.590% |
| Geometric $`\pi`$ | 33.624% | 33.992% | 34.078% | 33.902% |

*Table 7.2. Comparison of entry-value distributions between blocks: TV, permutation null mean, null 95th percentile, $`p`$.*

| System | Coarse, $`B_{17}`$ vs $`B_{20}`$ | Coarse, $`B_{20}`$ vs $`B_{23}`$ | Fine, $`B_{17}`$ vs $`B_{20}`$ | Fine, $`B_{20}`$ vs $`B_{23}`$ |
|---|---|---|---|---|
| Capped primorial | 0.0119; 0.0052; 0.0080; $`p<0.004`$ | 0.0063; 0.0050; 0.0082; $`p=0.22`$ | 0.0218; 0.0179; 0.0208; $`p=0.007`$ | 0.0194; 0.0179; 0.0208; $`p=0.243`$ |
| Unit-gap $`\pi`$ | 0.0114; 0.0051; 0.0081; $`p=0.003`$ | 0.0121; 0.0053; 0.0083; $`p<0.004`$ | 0.0204; 0.0180; 0.0209; $`p=0.083`$ | 0.0194; 0.0179; 0.0210; $`p=0.227`$ |
| Unit-gap $`e`$ | 0.0159; 0.0054; 0.0082; $`p<0.004`$ | 0.0112; 0.0054; 0.0083; $`p=0.003`$ | 0.0247; 0.0179; 0.0208; $`p<0.004`$ | 0.0204; 0.0179; 0.0209; $`p=0.103`$ |
| Geometric $`e`$ | 0.0092; 0.0051; 0.0079; $`p=0.013`$ | 0.0051; 0.0052; 0.0079; $`p=0.49`$ | 0.0176; 0.0181; 0.0211; $`p=0.607`$ | 0.0176; 0.0182; 0.0209; $`p=0.647`$ |
| Geometric $`\pi`$ | 0.0095; 0.0047; 0.0079; $`p=0.01`$ | 0.0037; 0.0051; 0.0082; $`p=0.74`$ | 0.0193; 0.0180; 0.0207; $`p=0.19`$ | 0.0175; 0.0181; 0.0207; $`p=0.633`$ |

For capped primorial weights, the coarse TV between $`B_{14}`$ and $`B_{17}`$ is 0.0542.

*Table 7.3. Survival of the pooled samples of $`B_{20}`$ and $`B_{23}`$, against two reference values: the survivor share of $`2\le v<4096`$, and the bin-weighted value $`\sum_{\text{bins}}\Pr(e_{4096}\in\text{bin})\cdot(\text{survivor share of the bin})`$.*

| System | Survival | Survivor share of $`2\le v<4096`$ | Bin-weighted value | $`z`$ (survival vs bin-weighted) |
|---|---|---|---|---|
| Capped primorial | 3.188% | 3.053% | 3.022% | 3.3 |
| Unit-gap $`\pi`$ | 3.942% | 4.201% | 4.188% | −4.4 |
| Unit-gap $`e`$ | 6.032% | 6.180% | 6.139% | −1.6 |
| Geometric $`e`$ | 26.530% | 26.356% | 26.301% | 1.8 |
| Geometric $`\pi`$ | 33.990% | 33.781% | 33.611% | 2.8 |

For every system, the survival of the pooled sample differs from the survivor share of $`2\le v<4096`$ by at most 0.26 percentage points, and from the bin-weighted value by at most 0.38 points. Under geometric $`\pi`$ weights, 0.007% of the pooled sample enters a cycle lying wholly above 4,096.

---

## 8. Geometric weights with ratio $`\varphi`$, $`e`$ and $`\pi`$

**Proposition 8.1 (criterion applied).** Under geometric and unit-gap geometric weights with ratio $`\varphi`$, every orbit reaches 0.

*Proof.* Geometric: $`W_1-W_0=\varphi-1<1`$ and $`W_{m-1}-W_0=\varphi^{m-1}-1\le2^{m-1}`$. Unit-gap: $`W_1-W_0=1`$ and $`W_{m-1}-W_0=\sum_{t=0}^{m-2}\varphi^t\le\sum_{t=0}^{m-2}2^t=2^{m-1}-1`$. Both satisfy (C); apply 2.2. □

- **Grade.** Proposition.

**Computation 8.2 (criterion failures).** Recorded.

| System | First failure of (C) |
|---|---|
| Geometric $`e`$ | first gap: $`W_1-W_0=1.718>1`$ |
| Geometric $`\pi`$ | first gap: $`W_1-W_0=2.142>1`$ |
| Unit-gap $`e`$ | $`m=4`$: $`W_3-W_0=11.107>8`$ |
| Unit-gap $`\pi`$ | $`m=3`$: $`W_2-W_0=4.142>4`$ |
| Capped primorial | $`m=3`$: $`W_2-W_0=5>4`$ (exact) |

**Computation 8.3 (survey).** Range $`2\le n<2^{22}`$; recorded (exact for capped primorial weights). Orbits were followed to 0 or to a repeated value, with caps of $`10^{24}`$ on values and 3,000 steps; no orbit reached a cap. Under both $`\varphi`$ weight systems, $`f(n)<n`$ for every $`2\le n<2^{18}`$ and every start reaches 0.

*Table 8.1. Survey under the geometric weights.*

| System | Survival | Share in $`G`$ | Cycles | Largest value visited |
|---|---|---|---|---|
| Geometric $`e`$ | 26.605% | 17.05% | 4 | $`2.77\times10^{9}`$ |
| Geometric $`\pi`$ | 34.148% | 25.12% | 24 | $`2.18\times10^{12}`$ |
| Unit-gap $`e`$ | 5.987% | 4.14% | 2 | $`5.66\times10^{8}`$ |
| Unit-gap $`\pi`$ | 3.978% | 8.41% | 5 | $`2.93\times10^{10}`$ |
| Capped primorial | 3.205% | 20.10% | 2 | $`4.61\times10^{20}`$ |

*Table 8.2. Survival by block, $`10\le b\le21`$.*

| $`b`$ | Geometric $`e`$ | Geometric $`\pi`$ | Unit-gap $`e`$ | Unit-gap $`\pi`$ | Capped primorial |
|---|---|---|---|---|---|
| 10 | 27.441% | 35.059% | 6.250% | 4.688% | 3.418% |
| 11 | 25.830% | 34.424% | 6.201% | 4.199% | 3.174% |
| 12 | 27.393% | 34.888% | 5.786% | 4.248% | 3.247% |
| 13 | 25.720% | 34.509% | 6.128% | 3.821% | 3.235% |
| 14 | 26.746% | 33.624% | 6.177% | 3.949% | 3.094% |
| 15 | 26.569% | 34.296% | 6.055% | 3.824% | 3.210% |
| 16 | 26.559% | 34.296% | 5.962% | 4.068% | 3.171% |
| 17 | 26.524% | 34.239% | 5.938% | 4.041% | 3.219% |
| 18 | 26.713% | 34.164% | 5.964% | 3.974% | 3.221% |
| 19 | 26.719% | 34.114% | 5.927% | 3.972% | 3.204% |
| 20 | 26.626% | 34.140% | 5.997% | 4.002% | 3.197% |
| 21 | 26.560% | 34.148% | 6.001% | 3.964% | 3.208% |

*Table 8.3. Cycles, with the share of survivors ending in each.*

| System | Cycle | Share |
|---|---|---|
| Geometric $`e`$ | (5, 7, 10) | 53.42% |
| | (112, 268, 415, 134) | 45.13% |
| | (3) | 1.45% |
| | (2) | below 0.01% |
| Geometric $`\pi`$ | (89, 188, 399, 142, 148, 310, 257, 548, 1197, 507) | 59.99% |
| | (364) | 18.25% |
| | (137, 291, 201) | 16.90% |
| | (90) | 4.30% |
| | (3060, 4858) | 0.53% |
| | 19 further cycles | 0.03% in total |
| Unit-gap $`e`$ | (56) | 91.01% |
| | (480, 787, 786) | 8.99% |
| Unit-gap $`\pi`$ | (236) | 33.07% |
| | (156, 157) | 21.14% |
| | (268, 269) | 21.05% |
| | (244) | 20.45% |
| | (756) | 4.29% |
| Capped primorial | (80, 627) | 73.05% |
| | (1900, 3637, 3636, 20719, 20718, 33321) | 26.95% |

The geometric-$`\pi`$ cycles include (230058, 383450), (228078, 380150) and the fixed point 224430, which lie wholly above 4,096.

**Identity 8.4.** Where $`W_1-W_0=1`$ (unit-gap geometric weights and capped primorial weights), $`f(p)=p-1`$ for every prime $`p`$. The cycle steps $`157\mapsto156`$, $`269\mapsto268`$, $`787\mapsto786`$, $`3637\mapsto3636`$ and $`20719\mapsto20718`$ are of this form. Under geometric $`e`$ weights, $`f(2)=\mathop{\mathrm{rd}}\nolimits (e-1)=2`$ and $`f(3)=\mathop{\mathrm{rd}}\nolimits (2(e-1))=3`$. Under unit-gap $`e`$ weights, $`f(56)=\mathop{\mathrm{rd}}\nolimits \bigl(5(e^2+e+1)\bigr)=\mathop{\mathrm{rd}}\nolimits (55.54)=56`$.

---

## 9. Prime pairs and prime gaps

Capped primorial weights throughout.

**Theorem 9.1 (gap-$`g`$ pair powers).** Let $`p`$ and $`q=p+g`$ be primes, $`r,s\ge1`$, $`k=r+s`$, and $`\mu=\min(r,s)`$. Then
```math
f\bigl(p^r q^s\bigr)=g\sum_{j=1}^{\mu}D^{(k)}_j ,
```
which does not depend on $`p`$. For $`k\ge20`$ the right side equals $`g\sum_{j=1}^{\min(\mu,10)}(W_{10}-W_{j-1})`$, which does not depend on $`k`$.

*Proof.* The sorted factor list is $`r`$ copies of $`p`$ followed by $`s`$ copies of $`q`$. The pair $`j`$ is $`(a_{k+1-j},a_j)`$; $`a_j=p`$ if and only if $`j\le r`$, and $`a_{k+1-j}=q`$ if and only if $`j\le s`$. The pair contributes $`g\,D^{(k)}_j`$ when $`j\le\mu`$ and 0 otherwise. The statement for $`k\ge20`$ is the computation of $`D^{(k)}_j`$ in the proof of Theorem 3.8. □

- **Grade.** Theorem.

A pattern is a pair $`(k,r)`$ with $`2\le k\le36`$, $`1\le r\le k-1`$; there are 630. By Theorem 9.1, the fate of $`p^rq^{k-r}`$ is the same for every prime pair with gap $`g`$, and the patterns with $`k\le36`$ represent every $`k`$. A gap $`g`$ is realized by a prime pair if $`g`$ is even (pairs of odd primes) or if $`g`$ is odd and $`g+2`$ is prime (pair $`(2,g+2)`$).

**Computation 9.2 (pattern census, $`1\le g\le200`$).** Exact. For each $`g`$ and each pattern, the orbit of the image of Theorem 9.1 was followed to 0 or a cycle. The full table is `gap_spectrum_exact.csv`.

*Table 9.1. Selected realized gaps.*

| $`g`$ | Pair type | Three-factor numbers survive | Surviving patterns (of 630) | Fewest factors among survivors |
|---|---|---|---|---|
| 1 | (2, 3) | no | 52 | 11 |
| 2 | twin | no | 52 | 9 |
| 3 | (2, 5) | no | 2 | 5 |
| 4 | cousin | no | 4 | 8 |
| 5 | (2, 7) | no | 48 | 13 |
| 6 | sexy | no | 2 | 14 |
| 8 | | no | 4 | 8 |
| 9 | (2, 11) | no | 2 | 16 |
| 10 | | no | 38 | 18 |
| 11 | (2, 13) | no | 1 | 6 |
| 12 | | no | 7 | 8 |
| 14 | | no | 4 | 8 |
| 16 | | yes | 50 | 3 |
| 18 | | no | 46 | 9 |
| 20 | | no | 4 | 8 |
| 30 | | no | 2 | 9 |
| 54 | | yes | 4 | 3 |
| 57 | (2, 59) | yes | 48 | 3 |
| 118 | | yes | 42 | 3 |

**Corollary 9.3 (twin pairs).** For every twin prime pair $`(p,p+2)`$:

1. $`p^4(p+2)^5`$ and $`p^5(p+2)^4`$ survive; their image is 20,485,002.
2. For every $`k\ge12`$, $`p^2(p+2)^{k-2}`$ and $`p^{k-2}(p+2)^2`$ survive; their image is 25,878,772,914.
3. Every other $`p^r(p+2)^s`$ with $`r,s\ge1`$ reaches 0.

*Proof.* Theorem 9.1 and Computation 9.2 for $`g=2`$: the 52 surviving patterns are exactly those of items 1 and 2 with $`k\le36`$, and Theorem 9.1 extends item 2 and item 3 to every $`k`$. □

- **Grade.** Theorem, computer-assisted. Direct check: $`3^5\cdot5^4=151{,}875`$, $`3^4\cdot5^5=253{,}125`$ and $`3^{10}\cdot5^2=1{,}476{,}225`$ are survivors in the survey of §6; $`3^2\cdot5^{10}=87{,}890{,}625`$ survives.

**Corollary 9.4 (three-factor numbers by outer gap).** A three-factor number with outer gap $`g=a_3-a_1`$ survives if and only if $`5g`$ survives (Proposition 6.1, outer-gap rule). The realized gaps $`g\le200`$ for which this holds are 16, 54, 57, 118 and 152; among even $`g\le200`$, four of 100. Of all $`g\le800{,}000`$, 3.258% satisfy it; of even $`g\le800{,}000`$, 3.202%.

- **Grade.** Corollary; the lists and shares are Computation (exact).

**Corollary 9.5 (gaps with no surviving pattern).** For the even gaps
```math
g\in\{56,\ 62,\ 88,\ 94,\ 96,\ 126,\ 130,\ 132,\ 146,\ 158,\ 162,\ 178,\ 190\}
```
and the odd gaps $`g\in\{65,125,191\}`$ (pairs $`(2,67)`$, $`(2,127)`$, $`(2,193)`$), every gap-$`g`$ pair power reaches 0. These are all realized gaps $`g\le200`$ with this property.

- **Grade.** Theorem, computer-assisted (Theorem 9.1 and Computation 9.2).

**Computation 9.6 (starts containing a prime pair).** Exact. Range $`2^{20}\le n<2^{22}`$; survival 3.204%. A start contains a gap-$`g`$ pair if two of its distinct prime factors differ by $`g`$. Gaps $`1\le g\le63`$ with at least 200 such starts were tested (48 gaps). For none is $`|z|\ge3`$ against the overall rate; the standard deviation of the 48 values of $`z`$ is 1.22. The full table is `gap_spectrum_data.csv`.

*Table 9.2. Selected gaps.*

| $`g`$ | Starts containing a gap-$`g`$ pair | Survival | $`z`$ |
|---|---|---|---|
| 1 | 524,288 | 3.217% | 0.5 |
| 2 | 306,137 | 3.183% | −0.7 |
| 4 | 203,324 | 3.222% | 0.5 |
| 6 | 139,848 | 3.239% | 0.7 |
| 8 | 162,803 | 3.230% | 0.6 |
| 12 | 94,507 | 3.218% | 0.2 |
| 16 | 89,615 | 3.222% | 0.3 |
| 30 | 43,909 | 3.045% | −1.9 |
| 54 | 32,895 | 3.359% | 1.6 |
| 57 | 26,658 | 3.057% | −1.4 |

By twin pair: (3, 5), 209,715 starts, 3.175%; (5, 7), 59,919, 3.283%; (11, 13), 20,112, 3.038%; larger pairs, 16,391, 3.093%.

**Computation 9.7 (twin primes).** Exact.

| Set | Count | Survival |
|---|---|---|
| Twin primes in $`[2^{20},2^{22})`$ | 38,920 | 3.160% |
| Other primes in $`[2^{20},2^{22})`$ | 175,002 | 3.128% |
| Twin primes in $`[4096,2^{22})`$ | 55,776 | 3.166% |
| Other primes in $`[4096,2^{22})`$ | 239,607 | 3.168% |
| Upper twins ($`p-2`$ prime) in $`[4096,2^{22})`$ | | 3.216% |
| Lower twins in $`[4096,2^{22})`$ | | 3.116% |

$`Z(1900)`$ contains the twin prime 20719 (with 20717). $`Z(80)`$ contains no twin prime.

**Computation 9.8 (orbits passing a value of a given kind).** Exact. Range $`2^{20}\le n<2^{22}`$. A start is counted if its orbit passes, at a value of at least 4,096 that is not a cycle member, a value of the stated kind.

*Table 9.3. Survival by kind of value passed.*

| Kind of value passed | Starts | Survival if passed | Survival otherwise |
|---|---|---|---|
| Twin prime | 11.58% | 4.164% | 3.078% |
| Prime that is not a twin | 26.47% | 2.705% | 3.384% |
| Number containing a twin pair | 62.86% | 3.287% | 3.063% |
| Number containing a gap-4 pair | 39.76% | 3.554% | 2.973% |
| Number containing a gap-6 pair | 33.42% | 3.165% | 3.223% |

Over gaps $`1\le g\le63`$, the passing-based comparison gives $`|z|\ge3`$ for 44 of 48 gaps, with both signs; the standard deviation of $`z`$ is 41.4. For twin primes, starts passed through twin primes 261,059 times and through other primes 788,987 times. Of the 10,332 twin-prime passages on orbits that survive, 3,560 (34.5%) are at the single value 29,641,879, and 45.8% are at five values: 29,641,879; 344,249; 12,919; 6,089; 37,547. The per-start and per-prime rates are those of Computations 9.6 and 9.7.

---

## 10. Golay codewords (control)

**Computation 10.1.** Sampled. The 4,095 nonzero codewords of the extended binary Golay code $`[24,12,8]`$, generated by $`G=[I_{12}\mid B]`$ with $`B`$ the bordered quadratic-residue matrix (`golay_standard.py`; coordinate $`k`$ is bit $`k`$ of the integer), were compared with 4,096 integers drawn uniformly from $`[1,2^{24})`$, seed 20261207. The weight enumerator 1, 759, 2,576, 759, 1 was checked.

| Measure | Golay | Control | Test |
|---|---|---|---|
| Binary weights: mean steps to 0 | 8.611 | 8.575 | Welch, $`p=0.45`$ |
| Binary weights: maximum steps to 0 | 17 | 19 | |
| Capped primorial weights: share not reaching 0 | 3.49% | 3.12% | two-proportion, $`p=0.35`$ |

The 143 Golay survivors end in $`Z(80)`$ (103) and $`Z(1900)`$ (40). Reading each codeword with coordinate 0 as the most significant bit gives no difference at $`p<0.01`$ on either measure. The Golay set is not distinguished from the control by either measure.

---

## 11. Literature check

**Logged 11.1.** A literature search on 8 December 2026 (web index; automated OEIS queries were not available) returned no prior statement of this map or of its cycles. This is a search record, not a proof of novelty. A manual OEIS search of the integer-weight sequences is pending.

**Computation 11.2 (OEIS comparisons).** Exact.

- OEIS A243981 (minimum range of a factorization of $`n`$ into positive integers, excluding $`\{n\}`$; offset 2) agrees with $`f`$ for $`2\le n\le11`$ and first differs at $`n=12`$: A243981 gives 1, $`f(12)=5`$. The sequence $`f(2),\dots,f(21)`$ is 1, 2, 0, 4, 1, 6, 0, 0, 3, 10, 5, 12, 5, 2, 0, 16, 5, 18, 15, 4.
- OEIS A046665 (largest minus smallest prime divisor) agrees with $`f`$ on products of two distinct primes and differs on primes, where A046665 gives 0 and $`f(p)=p-1`$.

---

## 12. Corrections

**Correction 12.1 (noise floor of the entry-value comparison).** The earlier record gave a noise floor of 0.006 to 0.007 for the coarse TV between blocks, measured by splitting one block's sample into halves. A half-sample comparison uses samples of half the size and overstates the floor for a comparison of two full samples. The permutation null of Table 7.2 replaces it: for capped primorial weights, null mean 0.0050 and 95th percentile 0.0082 for $`B_{20}`$ vs $`B_{23}`$. The earlier conclusion for capped primorial weights, that the coarse distributions of $`B_{20}`$ and $`B_{23}`$ are not distinguished, stands ($`p=0.22`$).

**Correction 12.2 (logarithmic density).** An earlier note proposed stating the 3.2% as a logarithmic density. No logarithmic density has been measured: the $`1/n`$-weighted survival over $`2\le n<2^{24}`$ is 2.35%. The existence of either density is Open 14.2.

---

## 13. Status

| Result | Grade | Where |
|---|---|---|
| Cofactor identity; slope criterion | Theorem; Corollary | 3.1, 3.2 |
| $`m<C_k`$ on $`G`$; every nonzero cycle meets $`G`$ | Lemma | 3.3, 3.10 |
| No cofactor equals the outer gap, $`3\le k\le36`$ | Proposition | 3.4 |
| Growth set exactly described for 3 to 5 prime factors | Theorem, computer-assisted | 3.5 |
| Exceptions above the outer gap finite for each $`k`$; $`E_6`$, $`E_7`$, $`E_8`$ counted | Theorem; Computation | 3.6, 3.7 |
| $`G`$ has natural density 0; $`n/P(n)<C^\ast`$; $`\Omega\le36`$ on $`G`$ (capped primorial weights) | Theorem; Corollary | 3.8, 3.9 |
| Parity rule; nonzero cycles alternate parity and have even length | Proposition; Corollary | 3.12, 3.13 |
| The least member of a nonzero cycle is in $`G`$ | Lemma | 3.14 |
| $`f(4P)=5(P-2)`$; descent at step 2 when $`\Omega(P-2)\le3`$; the cases $`209q-571`$ | Proposition | 3.15 |
| Odd elements of $`G`$ have $`\Omega\le23`$; odd cofactors below $`D_1`$ counted | Corollary; Computation | 3.16, 3.17 |
| Two nonzero cycles; survival 3.2033% | Computation, $`n<2^{24}`$ | 4.1, 4.2 |
| Every start below $`2^{25}`$ ends in 0, $`Z(80)`$ or $`Z(1900)`$ | Computation, $`n<2^{25}`$ | 4.5 |
| The family $`4P`$ and random starts at 25 digits: descent; survival 3.200% and 2.90% | Computation (sampled) | 4.6, 4.7 |
| $`f(n)=D_1P(n)+R(m)`$; step size follows the largest prime factor | Identity; Computation (sampled) | 4.8, 4.9 |
| Growth rarely follows growth, accounted for by parity | Computation (sampled) | 4.10 |
| Two-step contraction at growth points | Refuted | 4.11 |
| Binary collapse within $`\log_2n+1.68`$ steps; halving within 5 steps for $`b\ge15`$ | Computation, $`n<2^{24}`$ | 5.1, 5.2 |
| Two-step halving | Refuted | 5.3 |
| Binary weights: mean steps to 0 grows like $`\ln\ln n`$ to $`10^{24}`$; halving within 3 steps | Computation (sampled) | 5.4, 5.5 |
| Outer-gap rule (three factors) and five-factor form of $`f`$ | Proposition | 6.1 |
| Cycle entry and last values before the cycle | Computation, $`n<2^{22}`$ | 6.3 |
| Entry-value comparisons for five weight systems | Computation (sampled) | 7 |
| Geometric and unit-gap geometric weights, ratio $`\varphi`$: every orbit reaches 0 | Proposition | 8.1 |
| Geometric and unit-gap geometric weights, ratios $`e`$ and $`\pi`$: survival rates and cycles | Computation (recorded), $`n<2^{22}`$ | 8.3 |
| Gap-$`g`$ pair powers: image independent of $`p`$ | Theorem | 9.1 |
| Twin-pair families | Theorem, computer-assisted | 9.3 |
| Gaps with no surviving pattern | Theorem, computer-assisted | 9.5 |
| Containing a prime pair does not change survival (48 gaps) | Computation, $`2^{20}\le n<2^{22}`$ | 9.6, 9.7 |
| Golay codewords not distinguished from random integers | Computation (sampled) | 10.1 |
| No prior statement found | Logged | 11.1 |

---

## 14. Open problems

**Open 14.1.** Under capped primorial weights, the only cycles other than $`\{0\}`$ are $`Z(80)`$ and $`Z(1900)`$ of Computation 4.1. Verified for every start below $`2^{25}`$ (Computations 4.1 and 4.5). By Lemma 3.14 it follows if every $`v\in G`$ with $`v\ge2^{25}`$ has an iterate below $`v`$.

**Open 14.2.** Under capped primorial weights, the survival rate of $`B_b`$ converges as $`b\to\infty`$; equivalently, the survivors have a natural density. The rates of $`B_{12}`$ to $`B_{21}`$ lie between 3.094% and 3.247%. The existence and value of the logarithmic density are likewise open.

**Open 14.3.** Under binary weights, $`h(n)\le5`$ for every $`n\ge2^{15}`$. Verified below $`2^{24}`$; $`h(n)\le3`$ for all 61,047 sampled starts from $`10^6`$ to $`2\cdot10^{24}`$ (Computation 5.5).

**Open 14.4.** The size of $`E_9`$.

**Open 14.5.** Under unit-gap geometric weights with ratio $`e`$ and with ratio $`\pi`$, the coarse entry-value distributions of $`B_{20}`$ and $`B_{23}`$ differ beyond the permutation null ($`p=0.003`$ and $`p<0.004`$); whether these distributions converge as $`b\to\infty`$ is open.

**Open 14.6.** Under binary weights, the mean of $`s(n)`$ over $`[x,2x)`$ is $`\bigl(1/E[-\ln U]+o(1)\bigr)\ln\ln x`$, where $`U`$ has the Dickman distribution of $`\log P(n)/\log n`$; the constant is $`1/E[-\ln U]=1.916`$. The sampled slope from $`10^9`$ to $`10^{24}`$ is 2.45 (Computation 5.4).

---

## 15. Computation record

| Computation | Range | Method | Program or file |
|---|---|---|---|
| Survey, primorial and binary (§4, §5, Computation 3.7) | $`2\le n<2^{24}`$ | Smallest-prime-factor sieve below $`2^{24}`$; `sympy.factorint` above; run on the linked computer through the Claude Science plugin; repeated with independent factoring code | `kaprekar_dyadic_blocks.csv`, `kaprekar_survey_2e24.json`, `kaprekar_trends.png` |
| Survey, primorial and geometric weights (§6, §8, §9) | $`2\le n<2^{22}`$ | Sieve below $`2^{22}`$; Miller–Rabin (bases up to 41) and Pollard–Brent above; decimal arithmetic at 90 significant digits for geometric weights; caps $`10^{24}`$ and 3,000 steps, not reached | Session record, 8 December 2026 |
| Entry values (§7) | Samples of $`B_{14},B_{17},B_{20},B_{23}`$ | Seed 20261208; permutation seed 1; 300 shuffles | `funnel_by_constant.json` |
| Pair patterns and gap data (§9) | $`1\le g\le200`$; $`2^{20}\le n<2^{22}`$ | As above | `gap_spectrum_exact.csv`, `gap_spectrum_data.csv` |
| Golay control (§10) | 4,095 codewords, 4,096 controls | Standard library; seed 20261207 | `golay_map_experiment.py` |
| Descent below $`2^{25}`$ (4.5) | $`2^{24}\le n<2^{25}`$ | `f` and `factor` of `kaprekar_collapse.py`; caps 3,000 steps and $`10^{40}`$, not reached; 416 s | [`data/descent_2p24_2p25.json`](data/descent_2p24_2p25.json) |
| Parity rule, $`4P`$ checks, step size (3.12, 3.15, 4.9) | $`n\le10^6`$; samples from $`10^6`$ to $`10^{24}`$ | `kaprekar_collapse.py`; seeds 20261209 (parity, Table 4.3), 1209 ($`4P`$ by $`\Omega(P-2)`$) and 1210 (Table 4.4) | Session record, 9 December 2026 |
| Runs at 25 digits, capped primorial and binary (4.6, 4.7, 4.10–4.12, 5.4, 5.5) | $`4P`$ with $`P\in[10^{24},2\cdot10^{24})`$; starts in $`[10^e,2\cdot10^e)`$, $`e=6,\dots,24`$ | Kaprekar Orbit Explorer: BigInt arithmetic, Miller–Rabin with bases 2 to 41 (exact below $`3.3\times10^{24}`$), Pollard–Brent; seed 1209. The engine agrees with `kaprekar_collapse.py` on 2,932 values up to $`10^{24}`$. Exports rebuilt row for row with the same engine under Node.js ([`explorer/rebuild.js`](explorer/rebuild.js)) | Run summaries [`data/explorer_run_4p_summary.json`](data/explorer_run_4p_summary.json) and [`data/explorer_run_binary_summary.json`](data/explorer_run_binary_summary.json); per-start results [`data/binary_collapse_samples.csv`](data/binary_collapse_samples.csv) and [`data/random_1e24_primorial.csv`](data/random_1e24_primorial.csv); the program in [`explorer/`](explorer/) |
| Anchors (2.3) | — | Asserted before each run | `kaprekar_collapse.py` (Master 12) |

The per-start arrays of the $`2^{24}`$ survey are held in the work folder of the session of 7–8 December 2026 and are not reproduced here.

---

## References

- Freehahn, D. *The Freehahn Framework — Master Supplement 12*, Supplement 60 (Definition 60.1, Theorem 60.2, Corollary 60.3.1, Theorem 60.4.1, Computation 60.4.2) and certificate `kaprekar_collapse.py`.
- OEIS Foundation. A243981, Minimum range of sets of natural numbers with a product of n. https://oeis.org/A243981
- OEIS Foundation. A046665, Largest prime divisor of n minus smallest prime divisor of n. https://oeis.org/A046665
