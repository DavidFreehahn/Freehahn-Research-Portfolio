**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 11 of 18** · [← Chapter 10](chapter-10.md) · [Chapter 12 →](chapter-12.md)

---

## 46. Supplement, 15 October 2026: the exponent of a solution is 1, 2, 3 or 6

The literature review of 14 October sketched a primitive-divisor size argument suggesting that a solution's exponent $`j`$ lies in $`\{1,2,3,4,6,8,10,12,18\}`$ for large $`n`$, and asked for it to be checked with explicit constants. This supplement checks it, sharpens it and proves it. In short:
- **Theorem 46.3.** For $`n\ge2\cdot10^6`$, a solution has $`j\in\{1,2,3,6\}`$.
  - The proof is explicit and computer-assisted. It uses certified sums to $`10^6`$, the bound of Bennett–Martin–O'Bryant–Rechnitzer above $`10^6`$, Montgomery–Vaughan's Brun–Titchmarsh inequality, and Rosser–Schoenfeld's bound for $`\varphi`$. Every numerical step is done in interval arithmetic.
  - An external review (46.7) found four gaps in the first version; all four are closed below.
  - The audit of 17 October (Review 48.6) recomputed every constant with a separate program and different methods, and read the proof step by step. It found no error in the argument. Four printed bounds had been rounded the wrong way in their last digit, and one inequality ($`T_1\le G`$) was stated without proof; both are fixed below. An independent human check is still pending.
  - It removes all other exponents for every $`n\ge2\cdot10^6`$ at once, with no computation per $`n`$.
- **Why this set, not the sketch's.** The sketch used $`p\equiv\pm1\pmod j`$. Rank halving (45.2) gives $`p\equiv\pm1\pmod{2j}`$, which removes $`8,10,12,18`$. At $`j=4`$ the leading terms cancel exactly, and the second-order constant, $`1.064`$, removes it.
- **What is left.** A solution beyond the searched range is one of four shapes: $`j=1`$, where the unit itself is $`m+\sqrt{n!}`$, or one of three fixed polynomial equations $`n!=P_j(u)`$, for $`j=2,3,6`$ (46.4).
- **The refined test.** A primitive prime cannot divide $`K_n`$, and its sign is fixed by $`(K_n/p)`$. With these two facts, $`j=2,3,6`$ also fail at every sampled $`n`$, so only $`j=1`$ remains there. Proving that for all $`n`$ is Open 46.6.

Program: `scripts/brocard_j.py` (standard library; `--selftest`, 19 checks, about 10 s; `--survivors N` and `--refined N` for one $`n`$). Independent recomputation of the constants: `research/brocard/audit_46_48.py` (Review 48.6).

### Part A. Lucas preliminaries

Notation as in 45.2. $`\eta=u+v\sqrt{K}`$ is the fundamental unit of norm $`+1`$ of $`\mathbb Z[\sqrt{K_n}]`$, with $`u\ge2`$. $`\alpha=\eta`$ and $`\beta=\eta^{-1}`$. $`U_j`$ is the Lucas sequence with $`P=2u`$, $`Q=1`$ and $`D=4Kv^2`$. $`\Phi_j=\prod_{(k,j)=1}(\alpha-\zeta_j^k\beta)\in\mathbb Z`$ is its $`j`$-th cyclotomic factor, so that $`U_j=\prod_{d\mid j,\,d>1}\Phi_d`$. A solution has $`m+S_n\sqrt{K_n}=\eta^j`$ and $`S_n=vU_j`$.

**Lemma 46.1.** Let $`j\ge3`$. Write $`\Phi_j=\lambda_j\Pi_j`$, where $`\Pi_j`$ collects the primitive primes (those dividing neither $`D`$ nor $`U_1\cdots U_{j-1}`$).
1. For $`j\ge4`$, $`\lambda_j\in\{1,\ P(j)\}`$, where $`P(j)`$ is the largest prime factor of $`j`$. For $`j=3`$, $`\lambda_3`$ is a power of $`3`$, possibly large.
2. Every prime $`p\mid\Pi_j`$ satisfies $`p\equiv(K/p)\pmod{2j}`$, $`p\nmid K`$ and $`p\ge2j-1`$.

*Proof.* (1) Two classical facts about Lucas sequences with $`\gcd(P,Q)=1`$ are used: the laws of apparition and repetition (Lucas 1878; Carmichael 1913).
- **(R1) Apparition.** For a prime $`p\nmid Q`$, $`p\mid U_m`$ iff $`r(p)\mid m`$, where $`r(p)`$ is the rank of $`p`$. If $`p\mid D`$ is odd, then $`r(p)=p`$. Here $`P`$ is even and $`Q=1`$, so $`2\mid U_m`$ iff $`m`$ is even.
- **(R2) Repetition.** If $`p`$ is an odd prime and $`p\mid U_m`$, then $`\nu_p(U_{mt})=\nu_p(U_m)+\nu_p(t)`$ for every $`t\ge1`$.
  - For $`p=3`$ this is the identity $`U_{3m}/U_m=DU_m^2+3Q^m`$.
  - For $`p\ge5`$ it is the binomial expansion of $`U_{mp}/U_m`$ modulo $`p^2`$.
  - For $`p=2`$ (with $`P`$ even and $`Q=1`$): $`\nu_2(U_{2t})=\nu_2(U_2)+\nu_2(t)`$. This follows from $`U_{2t}=U_tV_t`$ and $`V_t=2T_t(u)`$. $`T_t(u)`$ is odd for even $`t`$, and $`\nu_2(T_t(u))=\nu_2(u)`$ for odd $`t`$, since $`T_t(u)\equiv u\pmod 2`$ as polynomials.

Write $`\nu_p(\Phi_j)=\sum_{d\mid j}\mu(j/d)\,\nu_p(U_d)`$.
- **$`p\nmid D`$.** Let $`r=r(p)`$ and $`a=\nu_p(U_r)`$. Then $`\nu_p(U_d)=[r\mid d]\,(a+\nu_p(d/r))`$. With $`j=rs`$, this gives $`\nu_p(\Phi_j)=a\,[s=1]+[s=p^k,\ k\ge1]`$. So a non-primitive $`p`$ ($`s>1`$) has $`j=rp^k`$ and $`\nu_p(\Phi_j)=1`$. As $`r\mid(p-(D/p))/2<p`$, every prime of $`r`$ is below $`p`$, so $`p=P(j)`$.
- **$`p\mid D`$, $`p`$ odd.** Let $`b=\nu_p(U_p)`$. Then $`\nu_p(U_d)=[p\mid d]\,(b+\nu_p(d)-1)`$. So $`\nu_p(\Phi_j)=0`$ unless $`j=p^k`$, and $`\nu_p(\Phi_{p^k})`$ is $`b`$ for $`k=1`$ and $`1`$ for $`k\ge2`$.
  - For $`p\ge5`$, $`b=1`$: $`U_p\equiv p\,(P/2)^{p-1}\pmod{p^2}`$, because the terms with $`D^i`$, $`i\ge1`$, are divisible by $`p^2`$.
  - For $`p=3`$, $`b=\nu_3(D+3)`$ is unbounded.
- **$`p=2`$.** In the same way $`\nu_2(\Phi_j)=0`$ unless $`j=2^k`$, and $`\nu_2(\Phi_{2^k})=1`$ for $`k\ge2`$.

So for $`j\ge4`$ the only possible non-primitive prime is $`P(j)`$, to the first power. For $`j=3`$ it is $`3`$, to the power $`b`$.

(2) This is rank halving (45.2) with its sign: the rank of $`p`$ divides $`(p-(D/p))/2`$, and $`(D/p)=(K/p)`$. A primitive prime does not divide $`D\supseteq K`$. □

- **Checked.** (1) and the congruence $`\Pi_j\equiv\pm1\pmod{2j}`$ for $`2\le u\le400`$ and $`3\le j\le48`$. The $`j=3`$ exception reaches $`3^7`$ for $`u\le1200`$. The signed rank halving holds for $`u<60`$ and every odd $`p<2000`$ (17387 pairs).
- **For Brocard.** A primitive prime of $`\Phi_j`$ divides $`S_n`$, so $`p\le n/2`$ and $`\nu_p(\Pi_j)\le\nu_p(S_n)=\lfloor\nu_p(n!)/2\rfloor`$. Since $`p\nmid K_n`$, $`\nu_p(n!)`$ is even.

### Part B. The top-factor inequality

**Proposition 46.2.** Let $`j\ge4`$ be the exponent of a solution at $`n`$, and set $`T_n=\ln(m+\sqrt{n!})\ge\ln(2\sqrt{n!})`$. Then
```math
\varphi(j)\Bigl(\frac{T_n}{j}+\ln(1-\eta^{-2})\Bigr)-\ln P(j)\ \le\ A^{*}_j(n)\ \le\ A_j(n),
```
where
```math
A^{*}_j(n)=\sum_{\substack{p\le n/2,\ p\nmid 2K_n\\ p\equiv(K_n/p)\ (2j)}}\Bigl\lfloor\frac{\nu_p(n!)}2\Bigr\rfloor\ln p,
\qquad
A_j(n)=\sum_{\substack{p\le n/2\\ p\equiv\pm1\ (2j)}}\Bigl\lfloor\frac{\nu_p(n!)}2\Bigr\rfloor\ln p .
```

*Proof.* $`\Pi_j\mid U_j\mid S_n`$, and Lemma 46.1 places its primes in the sum. For the lower bound, $`|\alpha-\zeta\beta|\ge\alpha-\beta=\eta(1-\eta^{-2})`$, so $`\ln\Phi_j\ge\varphi(j)(\ln\eta+\ln(1-\eta^{-2}))`$, with $`\ln\eta=T_n/j`$. □

- **Cost.** The left side grows like $`\tfrac{\varphi(j)}{2j}\,n\ln n`$. By Mertens in progressions, $`A_j(n)\sim\tfrac{n}{\varphi(2j)}\ln n`$. The ratio tends to
```math
\frac{2j}{\varphi(j)\varphi(2j)},
```
which is at least $`1`$ exactly for $`j\in\{1,2,3,4,6\}`$, with equality at $`j=4`$ (checked for $`j\le10^4`$).
- **Without rank halving.** With $`p\equiv\pm1\pmod j`$, as in the sketch, the limit is $`2j/\varphi(j)^2`$. That is at least $`1`$ for $`j\in\{1,2,3,4,6,8,10,12,18\}`$, which is the sketch's set.

| $`j`$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 18 | 30 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| $`2j/(\varphi(j)\varphi(2j))`$ | 1.5 | 1 | 0.625 | 1.5 | 0.389 | 0.5 | 0.5 | 0.625 | 0.75 | 0.5 | 0.469 |

### Part C. The theorem

**Cited inputs, with their exact hypotheses.**
- **(I1)** Bennett–Martin–O'Bryant–Rechnitzer, *Explicit bounds for primes in arithmetic progressions*, Illinois J. Math. 62 (2018), Corollary 1.7. For integers $`1\le q\le10^5`$ and $`a`$ with $`\gcd(a,q)=1`$, and every real $`x\ge10^6`$: $`|\theta(x;q,a)-x/\varphi(q)|<0.024\,x/\ln x`$.
- **(I2)** Montgomery–Vaughan, *The large sieve*, Mathematika 20 (1973). For $`\gcd(a,q)=1`$ and $`x>q`$: $`\pi(x;q,a)<2x/(\varphi(q)\ln(x/q))`$.
- **(I3)** Rosser–Schoenfeld, Illinois J. Math. 6 (1962), Theorem 15. For $`n\ge3`$: $`n/\varphi(n)<e^\gamma\ln\ln n+2.50637/\ln\ln n`$.
- **(I4)** Carmichael's primitive-divisor theorem for real Lucas sequences, used only through 45.2, which gives $`j\le(n+2)/4`$.

**Theorem 46.3.** Let $`n\ge2\cdot10^6`$ with $`n!+1=m^2`$, and let $`m+S_n\sqrt{K_n}=\eta^j`$. Then $`j\in\{1,2,3,6\}`$.

*Proof.* Suppose $`j\ge4`$ and $`j\ne6`$; by 45.2, $`j\le(n+2)/4`$. Write $`q=2j`$ and $`L=\ln n`$, and divide both sides of 46.2 by $`(n-1)/2`$.
- **The left side.** $`\ln(m+\sqrt{n!})\ge\tfrac12\ln n!+\ln2`$ and $`\ln n!\ge n\ln n-n+1`$, so $`2T_n/(n-1)\ge L-1`$. Also $`\eta^{-2}\le(n!)^{-4/(n+2)}`$, so $`2\varphi(j)\,|\ln(1-\eta^{-2})|\le1`$. The left side is therefore at least
```math
\frac{\varphi(j)}{j}(L-1)-\frac{2(\ln P(j)+1)}{n-1}.
```
- **The right side.** $`\lfloor\nu_p/2\rfloor\le\nu_p(n!)/2\le(n-1)/(2(p-1))`$, so it is at most $`M_q(n/2)`$, where $`M_q(x)=\sum_{p\le x,\ p\equiv\pm1(q)}\ln p/(p-1)`$.

Write $`h_j(n)`$ for the left bound minus the right bound. It suffices to show $`h_j(n)>0`$.

(a) **$`5\le j\le5\cdot10^4`$, $`j\ne6`$** (so $`q\le10^5`$).
- **Partial summation.** For one class $`a`$ and $`x\ge10^6`$,
```math
\sum_{10^6<p\le x,\ p\equiv a}\frac{\ln p}{p}=\frac{\theta(x)}{x}-\frac{\theta(10^6)}{10^6}+\int_{10^6}^{x}\frac{\theta(t)}{t^2}\,dt .
```
By (I1) this is less than $`\frac1{\varphi(q)}\ln\frac{x}{10^6}+0.024\bigl(\ln\ln x-\ln\ln10^6+\frac1{\ln x}+\frac1{\ln10^6}\bigr)`$.
- **From $`\ln p/p`$ to $`\ln p/(p-1)`$.** The difference is at most $`\sum_{m>10^6}\ln m/(m(m-1))\le(\ln(10^6-1)+1)/(10^6-1)\cdot1.000002<1.5\cdot10^{-5}`$.
- **The bound.** Summing the two classes,
```math
M_q(x)\le C_q+\frac{2}{\varphi(q)}\ln\frac{x}{10^6}+0.048\Bigl(\ln\ln x-\ln\ln10^6+\frac1{\ln x}+\frac1{\ln10^6}\Bigr)+1.5\cdot10^{-5},
```
where $`C_q`$ is a certified upper bound for $`M_q(10^6)`$.
- **At $`n_0=2\cdot10^6`$.** Here $`x=10^6`$, so the increments vanish. The certified lower bound for $`h_j(n_0)`$ is positive for every such $`j`$. The least is at $`j=12`$, where the bound is $`\ge1.954821`$.
- **(M1) Monotonicity.** As a function of $`L`$, the bound has derivative at least $`\varphi(j)/j-2/\varphi(2j)-0.048/(L-\ln2)`$. The last term decreases in $`L`$. At $`L=\ln n_0`$ this is certified positive for every such $`j`$; the least case is $`j=12`$, near $`1/3-1/4`$. So $`h_j(n)>0`$ for all $`n\ge n_0`$.

(b) **$`j=4`$.** The leading terms cancel, and
```math
h_4(n)\ge\underbrace{\tfrac12(\ln2+\ln10^6-1)-C_8-1.5\cdot10^{-5}}_{\ge\,1.063903}\;-\;B(L)\;-\;\frac{2(\ln2+1)}{n-1},
\qquad
B(L)=0.048\Bigl(\ln(L-\ln2)-\ln\ln10^6+\frac1{L-\ln2}+\frac1{\ln10^6}\Bigr).
```
- **(M2)** $`B`$ increases for $`L>1+\ln2`$.
- **For $`L\le10^{10}`$.** $`B(L)\le B(10^{10})\le0.982678`$, and the certified lower bound is $`\ge0.081224>0`$.
- **For $`L>10^{10}`$: which primes can be removed.** Take $`k_1=\lfloor\sqrt L\rfloor\ge10^5`$. For $`1\le k\le k_1`$, the primes of $`(Y_k,X_k]=(n/(2k+2),\,n/(2k+1)]`$ exceed $`\sqrt n`$, so $`\nu_p(n!)=2k+1`$ is odd. Such a prime divides $`K_n`$ and cannot be primitive (46.1). The right side counted it with weight at least $`k\ln p`$, so that weight can be removed. The conditions $`Y_k\ge10^6`$ and $`Y_k>\sqrt n`$ hold since $`L>10^{10}`$.
- **How much is removed.** By (I1) applied to both ends, the classes $`\pm1\pmod8`$ carry $`\theta(X_k)-\theta(Y_k)\ge\tfrac12(X_k-Y_k)-0.048\,(X_k/\ln X_k+Y_k/\ln Y_k)`$ on that interval. After dividing by $`(n-1)/2`$, the removal is at least
```math
S(k_1)-\frac{0.0960001\,k_1}{k_1^2-\ln(2k_1+2)},
\qquad
S(k_1)=\sum_{k\le k_1}\frac{k}{(2k+1)(2k+2)}\ \ge\ \tfrac14\ln k_1-\tfrac12\ln2+\tfrac\gamma4-\frac1{8k_1+4}.
```
The lower bound for $`S`$ follows from $`S=\tfrac12(H_{k_1+1}+\tfrac12H_{k_1}-H_{2k_1+1})`$ and $`\ln m+\gamma<H_m<\ln m+\gamma+1/(2m)`$.
- **The resulting bound.** Since $`L<(k_1+1)^2`$, $`h_4(n)\ge E(k_1)`$, where
```math
E(k_1)=1.063903-0.048\Bigl(2\ln(k_1+1)-\ln\ln10^6+\frac1{k_1^2-\ln2}+\frac1{\ln10^6}\Bigr)+\tfrac14\ln k_1-\tfrac12\ln2+\tfrac\gamma4-\frac1{8k_1+4}-\frac{0.0960001\,k_1}{k_1^2-\ln(2k_1+2)}-10^{-30}.
```
- **(M3) Monotonicity.** $`\tfrac14\ln k_1-0.096\ln(k_1+1)`$ increases for $`k_1\ge1`$, and every other non-constant term is negative and shrinks in size. So $`E`$ increases, and $`E(10^5)\ge2.757185>0`$.

(c) **$`j>5\cdot10^4`$** (so $`q>10^5`$). Bound $`M_q(x)`$ in two pieces.
- **Up to $`q^2`$.** Count all integers $`\equiv\pm1\pmod q`$. Since $`f(t)=\ln t/(t-1)`$ decreases, this gives at most
```math
T_1(q)=f(q-1)+f(q+1)+\frac{q-1}{q(q-2)}\bigl(\ln^2q^2-\ln^2(q-1)\bigr)\le G(q)=\frac{3\ln^2q+2\ln q+0.002}{q-2}.
```
- **Why $`T_1\le G`$ for every $`q\ge10^5`$** (proof added by Review 48.6). Since $`\ln(q-1)\ge\ln q-1/(q-1)`$,
```math
(q-2)\,T_1(q)<\ln(q-1)+\ln(q+1)+4\ln^2q-\ln^2(q-1)<2\ln q+3\ln^2q+\frac{2\ln q}{q-1},
```
and $`2\ln q/(q-1)\le0.00024<0.002`$ for $`q\ge10^5`$.
- **Above $`q^2`$.** Partial summation with (I2), using $`\ln(t/q)\ge\tfrac12\ln t`$ for $`t\ge q^2`$, gives at most $`\frac{8}{\varphi(q)}\bigl(\ln(x/q^2)+1.0001\bigr)`$.
- **The bound.** With (I3), $`\varphi(j)/j>r(j)=1/F(\ln\ln j)`$, where $`F(y)=e^\gamma y+2.50637/y`$, and $`\varphi(2j)\ge\varphi(j)`$. This gives
```math
h_j(n)\ \ge\ r(j)(L-1)-G(q)-\frac{8(L+1.0001)}{j\,r(j)}-\frac{2(\ln j+1)}{n-1}.
```
- **(M4) Monotonicity facts.**
  - $`F`$ increases for $`y>1.19`$, so $`r`$ decreases in $`j`$.
  - $`j\,r(j)^2`$ increases in $`j`$, and is $`\ge1784.1`$ at $`5\cdot10^4`$. So the bound increases in $`L`$, its slope $`r-8/(jr)`$ being positive.
  - $`\psi(\ell)=(\ell-1)/F(\ln\ell)`$ increases for $`\ell\ge e`$, because $`F(\ln\ell)\ge e^\gamma\ln\ell>e^\gamma(\ell-1)/\ell`$.
  - $`G`$ decreases for $`\ln q\ge2`$, and $`8(\ell+1.0001)F(\ln\ell)/e^\ell`$ decreases for $`\ell\ge3`$.
- **For $`5\cdot10^4<j\le5\cdot10^5`$.** Here the smallest admissible $`n`$ is $`n_0`$. Using $`r(j)\ge r(5\cdot10^5)`$, $`j\,r(j)\ge(5\cdot10^4+1)\,r(5\cdot10^5)`$ and $`G(q)\le G(10^5)\le0.004207`$, the certified bound is $`\ge2.4121`$.
- **For $`j>5\cdot10^5`$.** Here $`n\ge4j-2`$, so $`L\ge\ell=\ln j`$. By (M4) the bound at $`L=\ell`$ is at least its value at $`\ell=\ln(5\cdot10^5)`$, which is certified $`\ge2.1753`$. □

**How the numbers are certified.**
- **The sums.** Each term $`\ln p/(p-1)`$, $`p\le10^6`$, is bounded above in 40-digit decimal arithmetic. Python's `Decimal.ln` is correctly rounded by specification, so the logarithm is taken one unit up, and the division is rounded up. Each bound is then rounded up to a multiple of $`10^{-25}`$. $`C_q`$ is the exact integer sum of these bounds over the class.
- **The inequalities.** Every inequality above is evaluated in interval arithmetic with directed rounding. $`\gamma`$ is enclosed to 28 digits.
- **The cited results.** The program also checks (I1)–(I3) on finite ranges: (I1) at $`x=10^6,\dots,10^7`$ for eight moduli up to $`99990`$; (I2) for $`q\le30`$; (I3) for $`n\le10^6`$ and at $`n=223092870`$. These checks guard against a misquoted constant; they do not prove the cited results.

- **Grade.** Theorem, computer-assisted. The proof is complete as written, given (I1)–(I4) and the certified arithmetic. The external review (46.7) is answered point by point. Review 48.6 recomputed the class sums by a different method, which agrees to $`4\times10^{-21}`$. It re-evaluated every inequality at 60 digits; all hold, and the four printed bounds rounded the wrong way are corrected above. An independent check by a number theorist is still pending, and until it is done the record does not cite 46.3 outside itself as established.
- **The threshold.** $`2\cdot10^6`$ is where (I1) starts ($`n/2\ge10^6`$), not a limit of the method. Below $`10^9`$ there is no solution anyway (44.4).
- **Relation to 45.2.** For $`n\ge2\cdot10^6`$ the theorem replaces $`j\le(n+2)/4`$ by a set of four values. Type C ($`k\ge3`$) is now $`k\in\{3,6\}`$.

**Corollary 46.4 (the four shapes).** A solution with $`n\ge2\cdot10^6`$ is one of the following, where $`\eta=u+v\sqrt{K_n}`$:

| $`j`$ | $`m`$ | equation |
|---|---|---|
| 1 | $`u`$ | $`\eta=m+\sqrt{n!}`$: the fundamental unit itself |
| 2 | $`2u^2-1`$ | $`n!=4u^2(u^2-1)`$ |
| 3 | $`u(4u^2-3)`$ | $`n!=(u^2-1)(4u^2-1)^2`$ |
| 6 | $`2(4u^3-3u)^2-1`$ | $`n!=4u^2(u^2-1)(4u^2-1)^2(4u^2-3)^2`$ |

- **Where the equations come from.** Each line is $`n!=(u^2-1)\,U_j(2u,1)^2`$, and $`m`$ is the Chebyshev value $`T_j(u)`$. The case $`n=7`$ is the $`j=2`$ line with $`u=6`$.
- **Fixed equations.** Rows $`2,3,6`$ are fixed equations $`n!=P(u)`$. abc gives finitely many solutions (Luca 2002), but the record has no unconditional finiteness result for these reducible $`P`$ (Remarks 7.10–7.11).
- **Row 1.** No Lucas argument touches it.

### Part D. Computations

**Computation 46.5 (survivors of the plain test).** Count the $`j\ge4`$ with $`j\le\min((n+2)/4,3000)`$ that satisfy 46.2 with $`A_j(n)`$ exact:
- none at $`n=10^3`$ and $`3\cdot10^3`$;
- only $`j=6`$ at $`n=10^4`$, $`10^5`$ and $`10^6`$, and at $`n=10^7`$ with $`j\le5000`$ (`--survivors 10000000`).

The margins converge slowly to the limits of Part B. In an exploratory NumPy run (outside CI) to $`n=2\cdot10^8`$, $`A_4/\text{required}`$ rose from $`0.59`$ to $`0.86`$, approaching $`1`$ from below as 46.3(b) says; $`A_{12}/\text{required}`$ reached $`0.59`$, against its limit $`0.75`$.

**Computation 46.6 (the refined test).** Use $`A^*_j`$, which keeps only the primes with $`\nu_p(n!)`$ even and $`p\equiv(K_n/p)\pmod{2j}`$. Here $`(K_n/p)=\bigl((n!/p^{\nu_p})/p\bigr)`$, computed from the base-$`p`$ digits of $`n`$, and checked against $`K_n\bmod p`$ directly at $`n=20,37,50`$. The ratio of available to required is:

| $`n`$ | $`j=2`$ | $`j=3`$ | $`j=4`$ | $`j=6`$ |
|---|--:|--:|--:|--:|
| $`10^3`$ | 0.519 | 0.284 | 0.178 | 0.271 |
| $`3\cdot10^3`$ | 0.637 | 0.182 | 0.256 | 0.149 |
| $`10^4`$ | 0.735 | 0.259 | 0.267 | 0.307 |
| $`3\cdot10^4`$ | 0.634 | 0.287 | 0.171 | 0.249 |
| $`10^5`$ | 0.545 | 0.311 | 0.245 | 0.294 |

For $`j=2`$, the required side is $`T/2-\lfloor\nu_2(n!)/2\rfloor\ln2`$, from $`\Phi_2=2u`$. For $`j=3`$, the factor $`\lambda_3\le3^{\lfloor\nu_3(n!)/2\rfloor}`$ is allowed for.
- **Result.** Every ratio is below $`1`$, so at each sampled $`n`$ the only possible exponent is $`j=1`$. (Correction 48.3: at 17 other values of $`n`$, between $`1041`$ and $`10540`$, the $`j=2`$ ratio is above $`1`$.)
- **Without the sign.** The even-exponent condition alone already excludes $`j=3,4,6`$ at every sampled $`n`$, with ratios $`0.32`$–$`0.78`$. It does not exclude $`j=2`$, whose ratios are $`0.91`$–$`1.34`$. These ranges come from the NumPy exploration over $`10^3\le n\le3\cdot10^5`$.
- **Agreement.** The $`10^5`$ row agrees with the NumPy computation exactly.

**Open 46.6 (from four shapes to one).** Prove the refined test for all large $`n`$. Then Brocard reduces to the single statement that $`\eta_{K_n}\ne m+\sqrt{n!}`$. (Supplement 48 splits this into Open 48.5(a)–(c). For $`j=2`$ the refined test fails at 17 values of $`n`$ between $`1041`$ and $`10540`$, Correction 48.3; for $`j=3,6`$ parity alone suffices at every $`n`$ in $`[10^3,10^7]`$.)
- **For $`j=3`$ and $`6`$.** It would suffice to show that the primes $`p\le n/2`$ in the relevant classes with $`\nu_p(n!)`$ odd carry more than a third of the $`\lfloor\nu_p/2\rfloor\ln p`$-weighted mass. The data show about half.
- **For $`j=2`$.** The sign $`(K_n/p)`$ is needed too.
- **Why it is hard.** For $`p>\sqrt n`$, $`\nu_p(n!)=\lfloor n/p\rfloor`$. Its parity is set by which interval $`(n/(k+1),n/k]`$ contains $`p`$, and those intervals carry about a quarter of the mass. That is not a third. And for most $`k`$ the intervals are too short for any explicit prime-number theorem. The rest of the mass sits at $`p<\sqrt n`$, where $`\nu_p(n!)`$ involves several digits of $`n`$ in base $`p`$. This is an equidistribution problem for factorial valuations over primes. It is a better-posed target than Open 45.8, but it is not solved here.

**Review 46.7 (external review, 15 October 2026).** An adversarial review by another AI system read the first version of 46.3 and `brocard_j.py`. It made four points. All four were correct.
1. **The large-$`j`$ range rested on a grid.** It was checked on 1400 values of $`\ln j`$ up to about 714, and the unbounded tail rested on a one-line remark. *Now:* (c) reduces to two certified anchor values and the monotonicity facts (M4), written out. No grid is used.
2. **The $`j=4`$ tail was checked at six values of $`k_1`$.** *Now:* $`E(k_1)`$ is written in closed form, shown to increase (M3), and certified at $`k_1=10^5`$. The lower bound for $`S(k_1)`$ is proved from bounds for harmonic numbers, and checked against exact rational sums for $`k_1\le2000`$.
3. **The "exact" sums were floating point with a fixed safety margin.** *Now:* the sums are certified upper bounds in decimal arithmetic, and every inequality is evaluated in 40-digit interval arithmetic with directed rounding.
4. **The cited bounds were neither stated nor checked.** *Now:* (I1)–(I4) are stated with their exact hypotheses and constants. The partial summations are written out. The program checks (I1)–(I3) on finite ranges, as a guard against misquotation and not as a proof.

The review advised holding the word "proved" until these were done. With them done, the proof is complete as written. The remaining caveat is the one the review named: no independent human has checked it. The grade above says so.

### Grade and scope

- **Grade.**
  - 46.1 and 46.2 are proved; 46.1 is classical in substance (laws of apparition and repetition).
  - 46.3 is a Theorem, computer-assisted. Its constants were recomputed independently (48.6); a human check is pending (see the grade under it, and 46.7).
  - 46.4 is a Corollary.
  - 46.5 and 46.6 are Computations, exact.
  - Open 46.6 is open.
- **New here, as far as we know:**
  - the bound $`j\in\{1,2,3,6\}`$ for Brocard solutions with $`n\ge2\cdot10^6`$;
  - the explanation of the set, through $`2j/(\varphi(j)\varphi(2j))`$ and the second-order constant at $`j=4`$;
  - the refined test.
- **Not new.** Primitive divisors (Carmichael; Bilu–Hanrot–Voutier), lifting the exponent, Lehmer's index bound, and the analytic inputs.
- **Correction to the literature report's sketch.**
  - With rank halving its set $`\{1,2,3,4,6,8,10,12,18\}`$ becomes $`\{1,2,3,4,6\}`$, and the second-order term removes $`4`$.
  - Its uniform bound $`j\ll(\log\log n)^{2+o(1)}`$ is replaced by an absolute one: $`j\le6`$.
- **For the framework.** This is a non-search result. For every $`n\ge2\cdot10^6`$ at once, it leaves four equations where 45.2 left about $`n/4`$ exponents. The remaining difficulty is $`j=1`$ together with three fixed equations, and Open 46.6 would remove the three.
- **For CI.** Add `python3 scripts/brocard_j.py --selftest` to the certificate workflow.

**Floor, 15 October 2026.**
- **Unconditionally.** No solution for $`8\le n\le10^9`$, and none on the window past $`10^{15}`$ (44.4, 44.5). A solution with $`n\ge2\cdot10^6`$ has exponent $`j\in\{1,2,3,6\}`$ (46.3, computer-assisted; independent check pending), so it is one of the four shapes of 46.4.
- **Conditionally.** Only $`4,5,7`$ under Baker's explicit abc (45.5).
- **Still open.** Open 7.3. Open 45.8 implies it; Open 46.6 reduces it to $`j=1`$.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 11 of 18** · [← Chapter 10](chapter-10.md) · [Chapter 12 →](chapter-12.md)
