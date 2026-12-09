**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 2 of 18** · [← Chapter 1](chapter-01.md) · [Chapter 3 →](chapter-03.md)

---

## 4. The reduction $`V_k = S_n`$

**Theorem 4.1.** For $`n\ge3`$, Brocard holds at $`n`$ if and only if $`V_k = S_n`$, where $`k`$ is the least integer with $`S_n \mid V_k`$.

*Proof.* By Proposition 3.1 (proved for every $`n\ge3`$ in 43.2), $`V_k = Y S_n`$. Brocard is $`Y=1`$ (Theorem 2.1(3)). □ At $`n=2`$ the statement is false: $`V_1=1=S_2`$, but $`2!+1=3`$ is not a square (Correction 43.3).

Write $`Y = V_k / S_n`$. If a prime $`p > n`$ divides $`Y`$, then $`p`$ divides $`V_k`$ and cannot divide $`S_n`$ ($`S_n`$ is $`n`$-smooth), so $`V_k \ne S_n`$.

**Census 4.2.** After dividing every integer $`2,\ldots,n`$ out of $`Y`$, leftover $`R_n`$:

| n | k | $`V_k = S_n`$? | $`Y`$ | $`R_n`$ | obstruction |
|--:|--:|:--:|---|---|---|
| 4 | 1 | yes | 1 | 1 | Brocard |
| 5 | 1 | yes | 1 | 1 | Brocard |
| 6 | 4 | no | 6 | 1 | $`Y>1`$, $`n`$-smooth |
| 7 | 2 | yes | 1 | 1 | Brocard |
| 8 | 4 | no | 158131255 | $`>1`$ | prime $`>8`$ in $`Y`$ |
| 9 | 12 | no | 30-digit | $`>1`$ | prime $`>9`$ in $`Y`$ |
| 10 | 6 | no | 4301 | $`>1`$ | 11, 17, 23 divide $`Y`$ |
| 11 | 2 | no | 39 | 13 | $`13>11`$ |
| 12 | 24 | no | 48-digit | $`>1`$ | prime $`>12`$ in $`Y`$ |
| 13 | 48 | no | 127-digit | $`>1`$ | prime $`>13`$ in $`Y`$ |
| 14 | 12 | no | 33-digit | $`>1`$ | prime $`>14`$ in $`Y`$ |

**Corollary 4.3.** There is no Brocard solution for $`8 \le n \le 14`$.

This is a finite verification, not a proof for all $`n \ge 8`$.

---

## 5. The case $`k=2`$

Assume $`N(\varepsilon_K)=+1`$. Then $`V_2 = 2uv`$.

**Lemma 5.1** (corrected, 43.4). The following are equivalent:

1. $`k=2`$ and $`V_2 = S_n`$.
2. $`2uv = S_n`$ and $`u^2 - K_n v^2 = 1`$.
3. $`Z^2 + 2Z - n! = 0`$ for $`Z = 2 K_n v^2`$, with $`Z`$ a positive integer.
4. $`n! + 1`$ is a perfect square, and $`k=2`$.

Brocard alone does not imply (1)–(3): at $`n=4`$ and $`n=5`$, $`N(\varepsilon_K)=+1`$ and Brocard holds, but $`k=1`$. (Correction 43.4: item (4) used to read "$`n!+1`$ is a perfect square".)

*Proof.* (1) $`\Rightarrow`$ (2) is the definition of $`V_2`$. (2) $`\Rightarrow`$ (1): $`S_n\mid V_2`$, so $`k\le2`$; if $`k=1`$, then $`S_n\mid v\mid 2uv=S_n`$, so $`v=S_n`$ and $`2u=1`$, which is impossible. From (2): $`u = S_n/(2v)`$ (so $`2v \mid S_n`$). Substitute into the Pell equation:

```math
\frac{S_n^2}{4v^2} - K_n v^2 = 1 \implies S_n^2 - 4 K_n v^4 = 4v^2.
```

Multiply by $`K_n`$: $`n! - 4(K_n v^2)^2 = 4 K_n v^2`$. Set $`Z = 2 K_n v^2`$. Then $`n! - Z^2 = 2Z`$, i.e. $`Z^2 + 2Z - n! = 0`$. Conversely, (3) gives $`S_n^2=4v^2(K_nv^2+1)=4u^2v^2`$, which is (2). Finally (1) $`\Leftrightarrow`$ (4) is Theorem 4.1 at $`k=2`$. □

(The old proof ended "an integer $`Z`$ exists iff $`1+n!`$ is square; the converse retraces the same algebra". An integer exists, $`Z=m-1`$, but (3) asks for $`Z=2K_nv^2`$ with $`v`$ from $`\varepsilon_K`$, and at $`n=4,5`$ that fails.)

**Corollary 5.2.** Lemma 5.1 does not eliminate the case $`k=2`$ for $`n \ge 8`$. It restates Theorem 4.1 when $`k=2`$; it does not identify the case $`k=2`$ with Brocard (43.4). Independently of Brocard one may still have $`k=2`$ and $`V_2 \ne S_n`$ ($`n=11`$).

**Census 5.3.** $`k=2`$ occurs at $`n=7`$ ($`V_2=S_7=12`$) and at $`n=11`$ ($`V_2=28080 \ne 720 = S_{11}`$). No other $`k=2`$ in $`4\le n \le 14`$.

**Identity 5.4.** For $`n=7`$: $`v=1`$, $`u=6`$, $`2uv=12=S_7`$.

---

## 6. 2-adic lifting

**Proposition 6.1.** Let $`\tau = \tau(2)`$; then $`\tau\in\{1,2\}`$. For every $`n`$ (indeed every order; proof in 43.3), $`V_k`$ is odd unless $`\tau\mid k`$, and whenever $`\tau \mid k`$,

```math
\nu_2(V_k) = \nu_2(V_\tau) + \nu_2(k) - \nu_2(\tau).
```

The formula $`\nu_2(V_k) = \nu_2(k) + \nu_2(V_\tau)`$ fails whenever $`\nu_2(\tau) \ge 1`$. Counterexample: $`n=7`$, $`\tau=2`$, $`\nu_2(V_2)=2`$, not $`3`$.

**Census 6.2.** Least $`k`$ with $`\nu_2(V_k) \ge \nu_2(S_n)`$. This $`k`$ is the **adic** index. It is not the conductor index of Census 4.2.

| n | $`\nu_2(S_n)`$ | $`\tau`$ | $`\nu_2(V_\tau)`$ | adic $`k`$ | $`\lvert V_k\rvert`$ vs $`S_n`$ | cond $`k`$ |
|--:|--:|--:|--:|--:|---|--:|
| 4 | 1 | 1 | 1 | 1 | $`= 2`$ | 1 |
| 5 | 1 | 1 | 1 | 1 | $`= 2`$ | 1 |
| 6 | 2 | 2 | 2 | 2 | $`4 < 12`$ | 4 |
| 7 | 2 | 2 | 2 | 2 | $`= 12`$ | 2 |
| 8 | 3 | 1 | 1 | 4 | $`3.795\times 10^9 > 24`$ | 4 |
| 9 | 3 | 1 | 1 | 4 | $`> 72`$ | 12 |
| 10 | 4 | 2 | 4 | 2 | $`48 < 720`$ | 6 |
| 11 | 4 | 1 | 3 | 2 | $`28080 > 720`$ | 2 |
| 12 | 5 | 2 | 3 | 8 | $`\gg 1440`$ | 24 |
| 13 | 5 | 2 | 2 | 16 | $`\gg 1440`$ | 48 |
| 14 | 5 | 1 | 3 | 4 | $`> 10080`$ | 12 |

**Identity 6.4.** Conductor $`k`$ (Census 4.2) is the least exponent with $`S_n\mid V_k`$. Adic $`k`$ (Census 6.2) is the least exponent with $`\nu_2(V_k)\ge\nu_2(S_n)`$. They coincide at the three Brocard rows and at $`n=8`$. They differ elsewhere: at $`n=13`$ one has adic $`k=16`$ and cond $`k=48`$. From $`n=12`$ to $`n=13`$, $`S`$ is frozen ($`13`$ odd), both indices double, and the field changes $`\mathbb{Q}(\sqrt{231})\to\mathbb{Q}(\sqrt{3003})`$. Doubling is a computation in two sequences, not the cell offset $`12`$.

**Proposition 6.3.** 2-adic alignment $`\nu_2(V_k) \ge \nu_2(S_n)`$ is necessary for $`S_n \mid V_k`$. It does not imply $`\lvert V_k\rvert > S_n`$. Counterexample: $`n=10`$, first alignment at $`k=2`$, $`V_2=48 < 720 = S_{10}`$. The conductor index is $`k=6`$, where extra odd primes appear.

**Proposition 6.5 (adic lower bound).** Write $`\mu=\nu_2(S_n)`$ and $`\tau=\tau(2)`$. Under Proposition 6.1, the adic index $`k_2`$ satisfies
```math
k_2 \ge \tau\cdot 2^{\max(0,\,\mu-\nu_2(V_\tau))}
```
with equality for every $`n`$ (43.3; this said "with equality on $`4\le n\le 20`$"). Hence Type C ($`k\le n+1`$) forces
```math
\nu_2(V_\tau)\ge \mu-\log_2\bigl((n+1)/\tau\bigr).
```
If $`\nu_2(V_\tau)`$ is small relative to $`\mu\sim n/2`$, then $`k_2>n+1`$ and Type C is empty. This fires at $`n=13,17,18`$ ($`k_2=16,32,64`$). It does *not* fire when the kernel unit is already 2-adically aligned ($`\nu_2(V_\tau)\approx\mu`$): $`n=10,11,15,19`$. A 2-adic filter, not a lock.

---

## 7. Zsigmondy

A primitive prime divisor of $`V_k`$ is a prime $`p \mid V_k`$ that does not divide $`V_d`$ for any $`0 < d < k`$. For Lucas sequences, such a $`p`$ (when it exists) has rank of appearance $`k`$, hence $`k \mid (p \pm 1)`$ in the usual splitting, and therefore $`p \ge k-1`$. Bilu–Hanrot–Voutier: primitive prime divisors fail to exist only for a finite, classified list of indices, all $`\le 30`$, with $`k=1,2`$ in the exceptional range.

**Proposition 7.1.** If $`V_k`$ has a primitive prime divisor $`p`$ and $`k > n+1`$, then $`p \ge k-1 > n`$. Such a $`p`$ cannot divide $`S_n`$. Hence $`V_k \ne S_n`$.

**Census 7.2.** Automatic Zsigmondy ($`k > n+1`$) in the range:

| n | k | $`k > n+1`$ | $`k-1 > n`$ |
|--:|--:|:--:|:--:|
| 8 | 4 | no | no |
| 9 | 12 | yes | yes |
| 10 | 6 | no | no |
| 11 | 2 | no | no |
| 12 | 24 | yes | yes |
| 13 | 48 | yes | yes |
| 14 | 12 | no | no |

For $`n=8,10,11,14`$, Zsigmondy does not force $`p>n`$. Those rows are closed in the census by an explicit prime $`> n`$ in $`Y`$ (Census 4.2), not by Proposition 7.1.

**Remark 7.4 (Zsigmondy 1892 is not the statement used).** Zsigmondy’s theorem is for $`a^n-b^n`$ with $`a>b>0`$ coprime *integers*, exceptions $`n=1`$; $`n=2`$ and $`a+b`$ a 2-power; $`(a,b,n)=(2,1,6)`$. Bang is the case $`b=1`$. Our $`\alpha=u+v\sqrt{K_n}`$ is not an integer. The correct theorem is Bilu–Hanrot–Voutier (2001), completed by Abouzaid (2006): for a Lucas sequence $`U_m=(\alpha^m-\beta^m)/(\alpha-\beta)`$, $`U_m`$ has a primitive prime divisor for all $`m>30`$, and the finitely many defective pairs $`(m,\alpha,\beta)`$ with $`m\le 30`$ are listed. The defective *indices* (some sequence fails) are
```math
\{1,2,3,4,5,6,7,8,10,12,13,18,30\}
```
(OEIS A285314). In particular $`m=24`$ is not defective for any Lucas sequence, and $`m=48>30`$ is never defective.

Our $`L_k=V_k/v`$ is the Lucas sequence of $`\alpha=u+v\sqrt{K_n}`$, $`\beta=u-v\sqrt{K_n}`$, so $`P=2u`$, $`Q=N(\varepsilon_K)=\pm 1`$. A primitive prime divisor $`p`$ of $`L_k`$ satisfies $`p\nmid L_d`$ for $`d<k`$, hence $`k\mid(p\pm 1)`$ in the usual splitting and $`p\ge k-1`$. That is the content of Proposition 7.1, once $`k>n+1`$.

**Computation 7.5.** Against Census 4.2 / 7.2, using the field unit of $`\mathbb{Z}[\sqrt{K_n}]`$ (norm $`-1`$ allowed; at $`n=6`$ this is $`2+\sqrt5`$, not its square).

| n | $`k`$ | $`k>n+1`$ | $`k`$ defective index? | BHV forces a PPD? | PPD found in $`Y`$ (rank $`=k`$) |
|--:|--:|:--:|:--:|:--:|---|
| 8 | 4 | no | yes | no | $`126001`$ |
| 9 | 12 | yes | yes | not a priori (index listed) | $`47,\ 1351170383`$ |
| 10 | 6 | no | yes | no | $`11,\ 23`$ ($`17`$ has rank 3) |
| 11 | 2 | no | yes | no | $`3,\ 13`$ |
| 12 | 24 | yes | **no** | **yes** | $`47,\ 239,\ 25357273560097`$ |
| 13 | 48 | yes | no ($`>30`$) | **yes** | not identified ($`71\mid y`$, but the rank of 71 is 12, so 71 is not primitive; Correction 43.6) |
| 14 | 12 | no | yes | no | Census 4.2 (prime $`>14`$ in $`Y`$) |

At $`n=9`$ the parameters $`(P,Q)=(502,1)`$ are not among the six BHV $`12`$-defective pairs, so a PPD exists for that *sequence*; $`p\ge 11>9`$. That is a fact about this row, not a template for every $`n`$ with $`k=12`$.

**Corollary 7.6.** If the conductor index satisfies both $`k>30`$ and $`k>n+1`$, then BHV supplies a primitive prime divisor $`p\ge k-1>n`$, hence $`V_k\neq S_n`$. If $`k>30`$ but $`k\le n+1`$, a PPD exists with $`p\ge k-1\le n`$, so it may divide $`S_n`$; that does not kill Brocard. Proving $`k>n+1`$ for all large $`n`$ is still Open 7.3.

Classical applications of Zsigmondy/BHV that are *not* Brocard: primitive prime factors of $`2^n-1`$ (Bang; Mersenne numbers are a special case, not a classification); Carmichael’s theorem on Fibonacci ($`F_n`$ has a PPD for $`n\notin\{1,2,6,12\}`$); distinct orders of finite groups of Lie type; primitive prime divisors of repunits. None of these maps $`V_k`$ onto the 5040 Cayley table.

**Open 7.3.** Prove: for every $`n \ge 8`$, either $`k > n+1`$ and a primitive prime divisor of $`V_k`$ exists, or $`3 \le k \le n+1`$ and $`V_k`$ has a prime factor $`> n`$, or $`k=2`$ and $`2uv \ne S_n`$, or $`k=1`$ and $`v \ne S_n`$. (By Proposition 45.2 the second case may assume $`3\le k\le(n+2)/4`$, and by Theorem 46.3, for $`n\ge2\cdot10^6`$, $`k\in\{1,2,3,6\}`$. For $`n\ge29`$, Open 7.3 would follow from Open 45.8.)

This would prove Brocard–Ramanujan for $`n \ge 8`$. It is not proved here. Below $`10^{15}`$ the search already settles it; the open part is restated in 43.5.

**Proposition 7.7 (shape of a fourth solution).** Suppose $`n\ge 8`$ and $`n!+1=m^2`$. Write $`a_0=m-1`$. Then all of the following hold.

1. $`n>10^{15}`$ (Epstein–Glickman 2020). In particular $`8\le n\le 14`$ is already excluded by Corollary 4.3.
2. $`m`$ is odd and $`m\equiv\pm1\pmod{2^{\nu_2(n!)-1}}`$, in particular $`m\equiv\pm1\pmod{64}`$; $`a_0=\lfloor\sqrt{n!}\rfloor`$, and $`\delta=n!-a_0^2=2a_0`$. (Correction 43.8(6): this said $`m\equiv\pm1,\pm7\pmod{16}`$, and $`\pm7`$ cannot occur.) Equivalently $`n!=(m-1)(m+1)`$ with $`\gcd(m-1,m+1)=2`$, and
   ```math
   \frac{n!}{4}=d(d+1),\qquad m=2d+1.
   ```
3. $`\sqrt{n!}=[a_0;\overline{1,2a_0}]`$ (Theorem 2.1). Not merely period 2 (Proposition 2.0).
4. The Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ has $`y=1`$, $`x=m`$.
5. $`Y=1`$ and $`V_k=S_n`$ (Theorem 4.1). No prime $`>n`$ divides $`V_k`$.
6. The conductor satisfies $`k\le n+1`$ (Proposition 7.1 together with Bilu–Hanrot–Voutier, since $`n>30`$; Correction 43.8(6)). Sharpened by Proposition 45.2: $`k\in\{1,2\}`$ or $`3\le k\le(n+2)/4`$; and for $`n\ge2\cdot10^6`$, by Theorem 46.3, $`k\in\{1,2,3,6\}`$.

The known solutions realise two types: $`k=1`$ ($`n=4,5`$) and $`k=2`$ ($`n=7`$; Lemma 5.1). A fourth solution is one of:

- **Type A.** $`k=1`$, $`N(\varepsilon_K)=+1`$, $`v=S_n`$. Same shape as $`n=4,5`$.
- **Type B.** $`k=2`$, $`2uv=S_n`$. Same shape as $`n=7`$. A Brocard solution by Theorem 4.1 (Lemma 5.1), not an obstruction; it needs $`d`$ or $`d+1`$ to be a square (43.9).
- **Type C.** $`3\le k\le n+1`$ and $`V_k=S_n`$ exactly. Not observed for any $`n\le 14`$. (Proposition 45.2 narrows it to $`3\le k\le(n+2)/4`$; there is no window on $`8\le n\le28`$, Computation 45.2.1. For $`n\ge2\cdot10^6`$, Theorem 46.3 leaves only $`k\in\{3,6\}`$.)

All three types are Brocard solutions (Theorem 4.1). The $`10^{15}`$ search excludes each of them below $`10^{15}`$, and none above (Correction 43.5).

**Proposition 7.8 (what a fourth solution is not).** Under the same hypothesis, none of the following can occur.

1. Period 2 with $`a_1\neq 1`$ (the $`n=3`$ form $`\overline{2,4}`$).
2. $`Y>1`$, or any prime $`p>n`$ in $`V_k`$.
3. $`k>n+1`$.
4. $`k=1`$ and $`N(\varepsilon_K)=-1`$ (that is $`n!-1=u^2`$, not Brocard).
5. (Withdrawn, 43.8(7). It read: "Adic index exceeding conductor index ... forcing extra odd primes". The adic index never exceeds the conductor index, so the item was vacuous; $`Y=1`$ is item 2.)
6. Identifications already refuted: digit length of $`y`$, $`\lambda(5040)=12`$ as cell offset, $`1440=10\cdot F_{12}`$, $`89!`$ as a Fibonacci copy of $`13!`$, radian substitution.

**Remainder 7.9.** After (7.7)–(7.8) the open set is: $`n>10^{15}`$, $`Y=1`$, $`k\le n+1`$, Type A, B, or C. Overholt (1993) under a weak abc conjecture says this set is finite; that does not describe an element. Naciri (2025) kills the case where $`m\pm 1`$ is 7-free (as reported on the Erdős problems page, #398). If that means both $`m-1`$ and $`m+1`$, the case is already empty for $`n\ge 10`$: one of $`m\pm1`$ carries $`2^{\nu_2(n!)-1}`$, and $`\nu_2(n!)\ge 8`$ exactly from $`n=10`$. (Correction 43.8(10): this said $`n\ge16`$, from $`\nu_2(n!)\ge7`$.) It does not constrain Type A–C at search scale.

What would close the remainder: show that no $`n>10^{15}`$ has $`V_k=S_n`$ for any $`1\le k\le n+1`$, Types A and B included. They are Brocard solutions exactly as Type C is, so they cannot be set aside (Correction 43.5; this paragraph said they could). No candidate $`n`$ is produced here.

**Remark 7.10 (Type C polynomials, not a proof).** For $`N(\varepsilon_K)=+1`$, $`V_k=v\,Q_k(u)`$ with $`Q_k\in\mathbb{Z}[u]`$. The identities
```math
Q_3=4u^2-1,\qquad Q_4=4u(2u^2-1)
```
are correct, and $`V_k=S_n`$ implies
```math
n!=(u^2-1)Q_k(u)^2
```
($`k=3`$: degree 6; $`k=4`$: degree 8). Two errors if this is offered as a lock:

1. $`S_n=vQ_k(u)`$, not $`S_n=Q_k(u)`$. Both $`v`$ and $`Q_k(u)`$ are $`(n/2)`$-smooth (Identity 1.1). The forced primes in $`(n/2,n]`$ divide $`u^2-1=K_nv^2`$, and cannot divide $`Q_k(u)`$ (else their exponent in $`n!`$ would be even, contradicting $`\nu_p(n!)=1`$). That constraint is real; it is not a contradiction.
2. The equation is $`n!=P_k(u)`$ with $`P_k`$ depending on $`k`$, and $`k=k(n)\in[3,n+1]`$. Luca’s finiteness for $`n!=P(x)`$ is for a *fixed* $`P`$ of degree $`\ge 2`$, and it assumes abc (the same hypothesis Overholt already used for Brocard). Finite per fixed $`k`$ is not empty Type C.

Norm $`-1`$ forces $`k`$ even (an odd power has norm $`-1`$, impossible in $`\mathbb Z[\sqrt{n!}]`$). Its forms are $`k=2`$: $`n!=4u^2(u^2+1)`$, and $`k=4`$: $`n!=16u^2(u^2+1)(2u^2+1)^2`$. (Correction 43.8(8): the example given here was $`k=3`$, which cannot occur.)

**Remark 7.11 (Berend–Harmse 2006, against $`P_k`$).** Berend–Harmse, *Trans. Amer. Math. Soc.* 358 (2006) 1741–1779, treat $`P(x)=H_n`$ for $`H_n\in\{n!,\ \mathrm{lcm}[1..n],\ p_1\cdots p_n,\ \binom{an}{n,\ldots,n}\}`$. Unconditional, for a **fixed** $`P\in\mathbb{Z}[x]`$:

1. **Irreducible, $`\deg\ge 2`$:** finitely many $`n`$ with $`P(x)=n!`$ (Thm 3.1). Brocard is $`n!=(x-1)(x+1)`$, reducible. $`P_3=(u-1)(u+1)(2u-1)^2(2u+1)^2`$, reducible. Does not apply.
2. **All exponents $`\ge 2`$:** finitely many (Thm 5.1). $`P_k`$ always has the simple factors $`u\pm 1`$ (norm $`+1`$). Does not apply.
3. **Power mass (Thm 5.2a):** if for some $`r\ge 2`$
   ```math
   \frac{1}{\deg P}\sum_{i:\,r\mid e_i} e_i\deg P_i > \lambda_r,
   ```
   with $`\lambda_2\approx 0.8431`$, $`\lambda_3\approx 0.7907`$, $`\lambda_4\approx 0.7642`$, $`\lambda_5\approx 0.7405`$, then finitely many $`n`$ with $`P(x)=n!`$. For $`N=+1`$, $`P_k=(u^2-1)Q_k^2`$ has degree $`2k`$ and even-exponent mass $`1-1/k`$. Then $`1-1/k>\lambda_2`$ iff $`k\ge 7`$. Explicitly:

   | $`k`$ | $`\deg P_k`$ | even mass $`1-1/k`$ | $`>\lambda_2`$? |
   |--:|--:|--:|:--:|
   | 2 | 4 | 0.500 | no |
   | 3 | 6 | 0.667 | no |
   | 4 | 8 | 0.750 | no |
   | 5 | 10 | 0.800 | no |
   | 6 | 12 | 0.833 | no |
   | 7 | 14 | 0.857 | **yes** |

   Their model example: $`x^r(x+1)=n!`$ is finite for $`r\ge 4`$, **open for $`r\le 3`$**. Brocard is the $`r=1`$ neighbour (two factors differing by 2). Type C at $`k=3,4,5,6`$ sits in that same open band.
4. **Large irreducible factor** (Thm 4.1 / Galois-density): needs an irr factor whose degree is a large fraction of $`\deg P`$. $`P_3`$ is a product of linears. $`P_4`$ has irr factor $`2u^2-1`$ of degree $`2/8`$. Not large.

For each **fixed** $`k\ge 7`$, Thm 5.2a gives finitely many Type C $`n`$ at that $`k`$. It does not bound those $`n`$ by $`10^{15}`$, it does not run over $`k=k(n)`$, and it leaves $`k=3,4,5,6`$ open — the whole undershoot that can fit in $`k\le n+1`$ for moderate $`n`$. Luca (abc) already gave finiteness for every fixed $`P`$ of degree $`\ge 2`$; BH is the unconditional substitute where the criteria fire.

**Computation 7.12 (Type C window, $`8\le n\le 28`$).** Type C requires conductor $`k\in[3,n+1]`$ and $`Y=1`$. Adic index $`\le n+1`$ is necessary (Prop 6.3) but not sufficient.

| n | $`\nu_2(S)`$ | $`\nu_2(v)`$ | adic $`k`$ | cond $`k`$ | $`k\le n+1`$? | $`Y=1`$? |
|--:|--:|--:|--:|--:|:--:|:--:|
| 8 | 3 | 1 | 4 | 4 | yes | no ($`126001`$) |
| 9 | 3 | 1 | 4 | 12 | no | no |
| 10 | 4 | 0 | 2 | 6 | yes | no ($`4301=11\cdot17\cdot23`$) |
| 11 | 4 | 3 | 2 | 2 | $`k=2`$ (Type B shape) | no |
| 12 | 5 | 0 | 8 | 24 | no | no |
| 13 | 5 | 0 | 16 | 48 | no | no |
| 14 | 5 | 3 | 4 | 12 | yes | no (prime $`>14`$) |
| 15 | 5 | 5 | 1 | 30 | no | no |
| 16–18 | | | | $`60,1440,2880`$ | no | no |
| 17 | 7 | 2 | 32 | 1440 | no | no |
| 19 | 8 | 5 | 8 | 1080 | no | no |
| 20 | 9 | 5 | 16 | 144 | no | no |
| 21–24 | | | $`\ge 128`$ | $`\ge 144`$ | no | no |
| 25–28 | | | $`\ge 512`$ | $`\ge`$ adic | no | — |

The only Type C *windows* in this range, using only $`k\in[3,n+1]`$, are $`n=8,10,14`$. All three have $`Y>1`$ (Census 4.2). After $`n=14`$, every computed conductor exceeds $`n+1`$ through $`n=20`$. That is a census, not a proof for $`n>20`$.

**Proposition 7.18 ($`v\mid S_n`$ is necessary).** Write $`\varepsilon_K=u+v\sqrt{K_n}`$ with $`v>0`$. Then $`V_k`$ is the coefficient of $`\sqrt{K_n}`$ in $`\varepsilon_K^k`$, so every binomial term contributing to $`V_k`$ has odd powers of $`v`$. In particular $`v\mid V_k`$ for all $`k\ge 1`$. Therefore $`V_k=S_n`$ (Type A, B, or C) implies $`v\mid S_n`$.

*Consequences.*

1. $`v`$ is $`n`$-smooth. Primes dividing $`S_n`$ have $`\nu_p(n!)\ge 2`$, hence $`p\le n/2`$. So $`v`$ is $`(n/2)`$-smooth.
2. If any prime factor of $`v`$ exceeds $`n`$, then $`n`$ is not Brocard and not Type C.
3. On $`8\le n\le 20`$, $`v\nmid S_n`$ at $`n=8,9,15,16,19,20`$. Those rows cannot be Type C, independently of the size of $`Y`$. In particular $`n=8`$ was a $`k\le n+1`$ window in Computation 7.12; it is **not** a Type C candidate ($`v=30\nmid 24=S_8`$).

**Computation 7.19 (tight Type C window).** Necessary: $`v\mid S_n`$ and $`3\le k\le n+1`$. On $`8\le n\le 20`$ the only survivors are $`n=10`$ ($`v=3\mid 720`$, $`k=6\le 11`$) and $`n=14`$ ($`v=24\mid 10080`$, $`k=12\le 15`$). Both have a prime $`>n`$ in $`Y`$ (Census 4.2). No other Type C candidate in this range.

**Proposition 7.13 (what Open 7.3 actually is; corrected in 43.5).** Type A ($`k=1`$, $`v=S_n`$, $`N=+1`$) is $`u^2-n!=1`$. Types B ($`k=2`$, $`V_2=S_n`$) and C ($`3\le k\le n+1`$, $`V_k=S_n`$) are Brocard solutions by Theorem 4.1, exactly as Type A is. Therefore:

1. On $`8\le n\le 10^{15}`$, no type occurs (Epstein–Glickman with Theorem 4.1).
2. A fourth solution has $`n>10^{15}`$ and is of Type A, B or C. None of the three is excluded there.
3. Every type satisfies $`k\le n+1`$ and $`v\mid S_n`$ with $`v`$ $`(n/2)`$-smooth (7.18), together with the congruences and the parity criterion of 43.5.

Open 7.3 is Brocard–Ramanujan for $`n>10^{15}`$. It is **not** reduced to Type C. (Correction 43.5: this proposition said Types A and B "are not a separate family to kill", and that Open 7.3 "is reduced to Type C with a smooth-$`v`$ constraint".) BH 5.2a leaves $`k=3,4,5,6`$ of Type C open, and nothing here addresses $`k=1,2`$. No $`n`$ is produced.

Norm $`+1`$ polynomials remain the algebraic form of Type C, not a lock:

```math
\begin{align*}
k=3&\colon& n!&=(u^2-1)(4u^2-1)^2,\\
k=4&\colon& n!&=16u^2(u^2-1)(2u^2-1)^2,\\
k=5&\colon& n!&=(u^2-1)(16u^4-12u^2+1)^2,\\
k=6&\colon& n!&=4u^2(u^2-1)(16u^4-16u^2+3)^2.
\end{align*}
```

**Proposition 7.23 ($`k=3`$, 3-adic and size).** Assume $`N=+1`$ and Type C at $`k=3`$, so $`n!=(u^2-1)(4u^2-1)^2`$. Then $`u`$ is odd ($`u`$ even makes $`n!`$ odd). Write $`\alpha=\nu_3(u^2-1)`$, $`\beta=\nu_3(4u^2-1)`$, $`\mu_3=\nu_3(n!)`$. For $`n\ge 3`$, $`3\nmid u`$ (else neither factor is divisible by $`3`$), hence $`\alpha\ge 1`$, and $`\mu_3=\alpha+2\beta`$. Also $`4u^2-1=4(u^2-1)+3`$, so $`\beta=1`$ whenever $`\alpha>1`$. Therefore:

- if $`\alpha=1`$ then $`\mu_3`$ is odd;
- if $`\alpha>1`$ then $`\mu_3=\alpha+2\ge 4`$.

In particular $`\mu_3=2`$ (even and $`<4`$) is impossible. That is $`n\in\{6,7,8\}`$. Independently, $`2u+1\le n`$ implies $`u\le\lfloor(n-1)/2\rfloor`$ and $`n!<16u^6\le 16\lfloor(n-1)/2\rfloor^6`$, which is false for every $`n\ge 8`$. Hence $`2u+1>n`$. Since $`2u+1\mid n!`$, every prime factor of $`2u+1`$ is $`\le n`$, so $`2u+1`$ is composite and $`n`$-smooth.

**Proposition 7.24 ($`k=4`$, size).** Assume $`N=+1`$ and Type C at $`k=4`$, so $`n!=16u^2(u^2-1)(2u^2-1)^2`$. If $`2u^2-1\le n`$ then $`n!<4n^2(n+1)^2`$, false for $`n\ge 8`$. Hence $`2u^2-1>n`$, and $`2u^2-1`$ is composite $`n`$-smooth.

**Proposition 7.25 ($`k=3`$, smoothness).** From $`S_n=v(4u^2-1)`$, the integer $`4u^2-1`$ divides $`S_n`$ (Correction 43.8(9): this said $`S_n\cdot 3^{O(1)}`$). Primes dividing $`S_n`$ satisfy $`\nu_p(n!)\ge 2`$, hence $`p\le n/2`$. Thus $`2u-1`$ and $`2u+1`$ are $`(n/2)`$-smooth. Combined with 7.23, they are a pair of $`(n/2)`$-smooth odd integers differing by $`2`$, both $`> n-2`$.

**Proposition 7.26 ($`k=5,6`$, size).** The same envelope as 7.23–7.24:

- $`k=5`$: $`n!=(u^2-1)(16u^4-12u^2+1)^2`$. If $`16u^4-12u^2+1\le n`$ then $`n!< n^{5/2}/4`$, false for $`n\ge 8`$.
- $`k=6`$: $`n!=4u^2(u^2-1)(16u^4-16u^2+3)^2`$. If $`16u^4-16u^2+3\le n`$ then $`n!< n^3/4`$, false for $`n\ge 8`$.

**Computation 7.28 ($`k=3`$, Størmer list, $`8\le n\le 32`$).** The $`(n/2)`$-smooth odd pairs differing by $`2`$ were enumerated up to $`2(n!)^{1/6}`$ (Størmer 1897; Lehmer, *Illinois J. Math.* 8 (1964)). None satisfy $`(u^2-1)(4u^2-1)^2=n!`$. For $`n\ge 16`$ the largest such pair in the list is already smaller than $`2(n!)^{1/6}`$ (245 through $`n=25`$; 1575 through $`n=32`$), so the polynomial cannot hold. At $`n=10,14`$ a pair exists in range ($`(25,27)`$, $`(243,245)`$) and fails equality.

**Proposition 7.29 ($`k=4`$, coprimeness).** Under Type C at $`k=4`$, $`S_n=4uv(2u^2-1)`$. Then $`\gcd(2u^2-1,u)=1`$ and, from $`u^2-Kv^2=1`$, $`\gcd(2u^2-1,v)=\gcd(2Kv^2+1,v)=1`$. Hence $`2u^2-1\mid S_n`$, so $`2u^2-1`$ is $`(n/2)`$-smooth, and $`>n`$ by 7.24.

**Computation 7.30 ($`k=4`$, $`8\le n\le 20`$).** Direct scan: no integer $`u`$ with $`2u^2-1`$ $`(n/2)`$-smooth and $`16u^2(u^2-1)(2u^2-1)^2=n!`$.

**Remark 7.27 (what Størmer does not close).** Størmer 1897: for each fixed smoothness bound the list of consecutive smooth pairs is finite and given by Pell equations. Shorey–Tijdeman 1976: $`P(f(m))\gg\log\log m`$ for a polynomial $`f`$ with at least two distinct roots. Applied to $`4x^2-1`$ that is only $`P(4u^2-1)\gg\log\log u`$, weaker than $`2u+1>n`$. Neither is a uniform proof that $`k=3`$ never occurs for all $`n\ge 8`$. Computations 7.28 and 7.30 are finite censuses.

**Proposition 7.32 (Lehmer 1964).** Let $`P=\{q_1<\cdots<q_t\}`$ be primes with $`q_1=2`$, and $`Q`$ the $`P`$-smooth positive integers. Write $`M=\max\bigl(3,(q_t+1)/2\bigr)`$.

1. (Algorithm.) Every consecutive pair in $`Q`$ is of the form $`\bigl((x_n-1)/2,(x_n+1)/2\bigr)`$ where $`(x_n,y_n)`$ is the $`n`$-th positive solution of $`x^2-2A y^2=1`$ for some square-free $`A\in Q\setminus\{2\}`$ and $`1\le n\le M`$, and $`y_n\in Q`$. There are $`2^t-1`$ such Pell equations. Størmer used $`3^t-2^t`$.
2. (Count.) The number of pairs is at most $`(2^t-1)M`$. This is OEIS [A002071](https://oeis.org/A002071) for $`q_t=p_t`$: $`1,4,10,23,40,68,108,167,241,345,482,653,869`$ through $`t=13`$ ($`q_t=41`$).
3. (Table.) Lehmer computed the complete list for $`q_t=41`$ ($`t=13`$, $`869`$ pairs). The explorer regenerates the list for $`q_t\le 11`$ and matches A002071; it does not recompute the $`869`$-row table.
4. (Gap $`2`$.) Consecutive *odd* $`P`$-smooth integers are the pairs $`(x-1,x+1)`$ from $`x^2-D y^2=1`$ with $`D`$ square-free in $`Q\setminus\{1\}`$, the same $`M`$. Type C at $`k=3`$ requires such a pair with $`P=`$ primes $`\le n/2`$.

Lehmer’s $`q_t=41`$ table would make the $`k=3`$ search finite for all $`n\le 82`$ ($`n/2\le 41`$). That table is not ingested here. The count bound is not a size bound: Hua’s estimate on the least Pell solution gives only a very large envelope on $`\log x`$.

Open 7.3 is not closed. The new constraints: $`v\mid S_n`$ with $`v`$ $`(n/2)`$-smooth (7.18); $`k=3`$ impossible at $`n=6,7,8`$ and, for $`n\ge 8`$, forces a composite $`n`$-smooth integer $`2u+1>n`$ (7.23); $`k=4`$ likewise (7.24). BH still leaves $`k=3,4,5,6`$ at large $`n`$.

**Proposition 7.14 ($`\lambda=12`$ does not give $`\lvert W(F_4)\rvert=\varphi(7!)`$).** $`\lambda(6!)=\lambda(7!)=12`$, but $`\varphi(6!)=192`$ and $`\varphi(7!)=1152`$. The F4 degrees $`2,6,8,12`$ multiply to $`1152`$, and $`\varphi(16)\varphi(9)\varphi(5)\varphi(7)=8\cdot6\cdot4\cdot6=1152`$, and the F4 exponents $`\{1,5,7,11\}=(\mathbb{Z}/12\mathbb{Z})^\times`$. Three writings of $`1152`$. The common Coxeter/Carmichael integer $`12`$ does not force the totient: it is the same at $`n=6`$. Registry 158 stayed Logged here; Correction 20.2 later closes it (the groups are not isomorphic).

**Theorem 7.15 (Registry 70, promoted).** For every odd prime $`p`$, the period spectrum of $`p`$ contains $`\{1,2\}`$, and the unique element of order $`2`$ in $`(\mathbb{Z}/p\mathbb{Z})^\times`$ is $`-1`$.

*Proof.* $`(\mathbb{Z}/p\mathbb{Z})^\times`$ is cyclic of even order $`p-1`$. A cyclic group of even order has a unique element of order $`2`$, and in this group it is $`-1`$. The orders that occur are exactly the divisors of $`p-1`$ (Theorem, Registry 67). □

This is not special to the seven anchors. The through-line with the fibre involution of $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ is the same $`-1`$; that identification is still Logged (two constructions).

**Refuted 7.16.** The claim that $`71\mid y`$ occurs only at $`n=13`$ (in $`4\le n\le 23`$). Computation 2.9: it holds at $`n=13`$ and at every $`n`$ with $`17\le n\le 23`$, and fails at $`14,15,16`$. The equivalence $`71\mid y\Leftrightarrow x\equiv \pm1\pmod{71}`$ (Proposition 2.5) stands; uniqueness does not. Proposition 43.7 explains the whole pattern: $`71\mid y`$ exactly when the rank of 71 divides the conductor index (Correction 43.8(3): the sign was given as $`+`$ only).

**Remark 7.17 (Open (2) of the master, restated).** The NMC flags on $`\{11,23,43,167\}`$ are $`(c)`$-only by evaluation of (a)(b)(c). The flags on $`41`$ are none of (a)(b)(c), by evaluation. Those are Computational Results (Registry 120), not open. What remains open is a *map* from $`\mathbb{Z}/5040\mathbb{Z}`$ to those flags. Direct evaluation is not that map.

---

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 2 of 18** · [← Chapter 1](chapter-01.md) · [Chapter 3 →](chapter-03.md)
