**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 10 of 18** · [← Chapter 9](chapter-09.md) · [Chapter 11 →](chapter-11.md)

---

## 45. Supplement, 14 October 2026: what would shrink the search

The search space for $`n!+1=m^2`$ is infinite, and no amount of searching makes it finite. Only a theorem that bounds $`n`$, conditional or not, can shrink it. This supplement sorts the candidate tools into those that cannot work, those that work conditionally, and those that would need new mathematics. In short:
- **No congruence can do it.** For $`n\ge4`$, $`n!+1`$ is a square in $`\mathbb Z_p`$ for every prime $`p\le n`$ (45.1). Modulo a fixed $`M`$, whether $`5040`$, $`71^2`$ or $`630`$, every large $`n`$ gives $`n!+1\equiv1`$. Only primes above $`n`$ see anything, and those are what the sieve reads.
- **The Pell reduction, sharpened.** A solution has exponent $`j\in\{1,2\}`$ or $`3\le j\le(n+2)/4`$ (45.2), a quarter of the bound $`k\le n+1`$ of 7.13. On $`8\le n\le28`$ no Type C window survives; Computation 7.19 had left $`n=10`$ and $`14`$.
- **Correction to Supplement 44.** The Pell layer does prune. The kernel unit $`\varepsilon_{K_n}`$ is cheap to compute, and an exact test built on it excludes every $`8\le n\le 8000`$ without the sieve (45.4). From $`n=29`$ on, the reason is always the same: $`\varepsilon_{K_n}`$ is already larger than $`2\sqrt{n!}+2`$.
- **Conditionally, the problem is closed.** Baker's explicit abc conjecture forces $`n<e\cdot4^{14}\approx7.3\times10^8`$, inside Computation 44.4, so the only solutions are $`4,5,7`$. Bolvardizadeh (2022) proved this first; 45.5 reproduces it.
- **What more searching buys.** Going from $`10^9`$ to $`10^{15}`$ only raises the abc exponent that would suffice from $`1.81`$ to $`1.89`$ (45.6). Heuristically, the expected number of solutions with $`n\ge30`$ is $`10^{-13}`$ (45.7).
- **The open target.** Prove $`\varepsilon_{K_n}>2\sqrt{n!}+2`$ for every $`n\ge29`$ (Open 45.8). That is a statement about regulators, or equivalently class numbers, of one explicit family of real quadratic fields, and it implies Brocard.

Program: `scripts/brocard_bounds.py` (standard library; `--selftest`, 25 checks, about 11 s; `--kernel-test N` runs 45.4 on $`4\le n\le N`$). Log of the run to $`8000`$: `research/brocard/kernel_unit_8000.out`.

### Part A. Why congruences cannot shrink it

**Proposition 45.1 (local blindness).** Let $`n\ge4`$.
1. For every prime $`p\le n`$, $`n!+1`$ is a square in $`\mathbb Z_p`$.
2. For every modulus $`M`$ and every $`n\ge n_0(M)`$, the least $`n`$ with $`M\mid n!`$, we have $`n!+1\equiv1\pmod M`$, a square.

*Proof.* (1) For odd $`p\le n`$, $`n!+1\equiv1\pmod p`$, a nonzero square, so Hensel's lemma lifts it to $`\mathbb Z_p`$. For $`p=2`$, $`8\mid n!`$ when $`n\ge4`$, and an integer $`\equiv1\pmod8`$ is a square in $`\mathbb Z_2`$. (2) This is immediate. □

- **What it means.** A local obstruction to $`n!+1=m^2`$ can only come from a prime $`p>n`$, and the prime depends on $`n`$. That is exactly the sieve's witness (44.1). For each offset $`p-1-n`$, the verdict is a Dirichlet character in $`p`$ (44.6.2). No residue condition on $`n`$ itself can exclude infinitely many $`n`$.
- **For the framework.**
  - Modulo $`5040`$, $`n!+1\equiv1`$ for every $`n\ge7`$; modulo $`71^2`$, for every $`n\ge142`$.
  - So the $`\mathbb Z/5040\mathbb Z`$ and $`71^2`$ material records the solution $`7!+1=71^2`$ and cannot separate any larger $`n`$ from a solution.
  - Checked: (1) for $`4\le n\le300`$; (2) for $`M=5040,\,71^2,\,630,\,210,\,720720`$, with $`n_0=7,142,7,7,13`$.

### Part B. The Pell reduction, sharpened, and what it can compute

Notation as in §§3–7. $`n!=S_n^2K_n`$; $`\varepsilon=\varepsilon_{K_n}=u+v\sqrt{K_n}`$ is the fundamental unit of $`\mathbb Z[\sqrt{K_n}]`$; $`\eta=\varepsilon`$ if $`N(\varepsilon)=+1`$, and $`\eta=\varepsilon^2`$ otherwise. If $`n!+1=m^2`$, then $`m+S_n\sqrt{K_n}=\eta^j`$ for some $`j\ge1`$. For norm $`+1`$, $`j`$ is the conductor index $`k`$ (Theorem 4.1).

**Proposition 45.2 (the conductor bound).** Let $`n\ge4`$ and $`n!+1=m^2`$. Then $`j\in\{1,2\}`$ or $`3\le j\le(n+2)/4`$.

*Proof.* Write $`\eta=u'+v'\sqrt{K}`$, with $`u'\ge2`$ since $`K\ge3`$. Then $`\eta^j=U'_j+v'U_j\sqrt K`$, where $`U_j`$ is the Lucas sequence with $`P=2u'`$, $`Q=1`$ and discriminant $`D=4Kv'^2`$. The solution gives $`v'U_j=S_n`$, so $`U_j\mid S_n`$. Every prime factor of $`S_n`$ is at most $`n/2`$, since $`\nu_p(n!)=1`$ for $`n/2<p\le n`$.

Suppose $`j\ge3`$. Then $`U_j`$ has a primitive prime divisor $`p`$: $`p\mid U_j`$, and $`p`$ divides neither $`D`$ nor $`U_1\cdots U_{j-1}`$.
- For $`j\ge7`$ this is Carmichael's theorem for real Lucas sequences (1913, as stated by Bilu–Hanrot–Voutier 2001; the only real exception with $`j\ne1,2,6`$ has $`Q=-1`$).
- For $`j=3,4,5,6`$ it is checked by hand, through the new factors $`4u'^2-1`$, $`2u'^2-1`$, $`16u'^4-12u'^2+1`$ and $`4u'^2-3`$. Every prime factor of the new factor is primitive, except a prime dividing $`j`$. That prime is $`3`$ for $`j=3,6`$ and $`5`$ for $`j=5`$; $`2u'^2-1`$ is odd.
  - None of the factors is a power of that prime. $`(2u'-1)(2u'+1)=3^a`$ forces $`u'=1`$; $`9\nmid4u'^2-3`$; and $`5`$ divides $`16u'^4-12u'^2+1`$ at most once, while the factor exceeds $`5`$.
  - The primitivity claims follow from $`\gcd(U_j,U_i)=U_{\gcd(i,j)}`$ and from the gcd with $`D`$ dividing $`j`$.

Since $`p\nmid D`$, $`p`$ is odd and unramified, and $`\eta`$ has norm $`1`$ in $`(\mathbb Z[\sqrt K]/p)^\times`$. That norm-one group has order $`p-(K/p)`$, so $`\eta^{p-(K/p)}=1`$ there. Since $`p\mid U_r\iff\eta^{2r}=1`$, the rank of $`p`$ divides $`(p-(K/p))/2`$. This is the rank halving that $`Q=1`$ allows. Primitivity makes the rank exactly $`j`$. So $`2j\mid p\mp1`$, and $`p\ge2j-1`$. With $`p\le n/2`$, this gives $`j\le(n+2)/4`$. □

- **Relation to the record.** This is Lehmer's index bound (Proposition 7.32) applied with the primes up to $`n/2`$, the primes of $`S_n`$. For $`n\ge2\cdot10^6`$, Theorem 46.3 sharpens the bound to $`j\in\{1,2,3,6\}`$. The record cited Lehmer but bounded $`k`$ only by $`n+1`$, through Bilu–Hanrot–Voutier with $`p\ge k-1\le n`$ (7.6, 7.13). Rank halving and the $`(n/2)`$-smoothness of $`S_n`$ each give a factor of 2.
- **Checked.**
  - Rank halving for $`n=7,\dots,20`$ and every odd prime $`p<3000`$ prime to $`2Kv`$ (5952 pairs).
  - Primitive parts of $`U_k(2u,1)`$ are $`>1`$ and $`\equiv\pm1\pmod{2k}`$, for $`2\le u\le300`$ and $`3\le k\le40`$.
  - The cases $`k=3,\dots,6`$ for $`2\le u\le10^4`$.
  - At $`n=13`$: the rank of $`71`$ is $`12`$ (43.6), and $`71\equiv-1\pmod{24}`$.

**Computation 45.2.1 (conductors to $`n=28`$, and the Type C windows).**
- **The conductors.** $`k`$ is computed as the lcm of the indices of the prime powers of $`S_n`$. It agrees with Table 3.1 and Computations 7.12 and 2.8 for $`n\le21`$, and with direct iteration modulo $`S_n`$ for $`n\le20`$. Minimality is checked by fast powers modulo $`S_n`$ for every $`n\le28`$.
- **New values.** $`k=362880,\ 241920,\ 290304,\ 1451520,\ 14515200,\ 43545600,\ 87091200`$ for $`n=22,\dots,28`$; $`v\mid S_n`$ at $`n=22,26,27`$.
- **Type C windows.** With $`v\mid S_n`$ and $`3\le k\le n+1`$ (7.19), the windows on $`8\le n\le28`$ are $`n=10,14`$. Under 45.2 ($`3\le k\le(n+2)/4`$) there are none.
- **$`k\in\{1,2\}`$.** This occurs only at $`n=11`$, where $`k=2`$ and $`2uv\ne S_{11}`$ (Census 5.3).
- **Norm $`-1`$.** It occurs only at $`n=6`$ (Remark 7.10).

**Correction 45.3 (Supplement 44, "Why the Pell layer does not prune").** That paragraph said the unit is out of reach past $`n\approx20`$, citing the period of $`\sqrt{21!}`$, $`13469268`$. That period belongs to $`\sqrt{n!}`$, not to $`\sqrt{K_n}`$.
- **The kernel is small.** $`K_n`$ is the square-free part of $`n!`$. For $`60\le n\le10^4`$, $`\ln K_n`$ lies between about $`0.6n`$ and $`0.69n`$; the alternating sum $`\theta(n)-\theta(n/2)+\theta(n/3)-\cdots`$ tends to $`n\ln2`$. The period of $`\sqrt{K_{21}}`$ is $`36`$; that of $`\sqrt{K_{90}}`$ is about $`1.1\times10^7`$.
- **What the Pell layer can do.** It can test $`n`$ up to the thousands exactly (45.4). It cannot reach the frontier: at $`n=10^{15}`$, $`\sqrt{K_n}`$ has about $`10^{14}`$ digits.
- **What is corrected.** The paragraph and the summary line "explains; it does not prune" are corrected in place. Lemma 44.3 is unchanged.

**Proposition 45.4 (the kernel-unit test).** Let $`n\ge4`$.
1. If $`\varepsilon_{K_n}>2\lfloor\sqrt{n!}\rfloor+2`$, then $`n!+1`$ is not a square.
2. In particular, $`n!+1`$ is not a square if some convergent $`p_i/q_i`$ of $`\sqrt{K_n}`$, before the end of the first period, has $`p_i>2\lfloor\sqrt{n!}\rfloor+2`$.
3. Otherwise $`\varepsilon`$ is known exactly, and $`n!+1`$ is a square iff some power $`\varepsilon^j`$ has $`\sqrt K`$-coefficient $`S_n`$ and rational part $`m`$ with $`m^2=n!+1`$. Only the $`j`$ with $`\varepsilon^{j}\le 2\sqrt{n!}+2`$ need checking.

*Proof.* A solution makes $`m+S_n\sqrt{K_n}>1`$ a unit of norm $`1`$ in $`\mathbb Z[\sqrt{K_n}]`$, so it equals $`\varepsilon^j`$ with $`j\ge1`$. Hence $`\varepsilon\le m+\sqrt{n!}<2\lfloor\sqrt{n!}\rfloor+2`$, which proves (1). For (2), $`\varepsilon=p_{\ell-1}+q_{\ell-1}\sqrt K>p_{\ell-1}\ge p_i`$ for $`i\le\ell-1`$, where $`\ell`$ is the period. (3) is Theorem 4.1. □

The test uses integers only: no floating point and no sieve.

**Computation 45.4.1 (the Pell route alone, $`4\le n\le 8000`$).**
- **Solutions.** Exactly $`n=4,5,7`$, with $`m+\sqrt{n!}=\varepsilon,\ \varepsilon,\ \varepsilon^2`$.
- **Exact powers.** The period ends before any convergent passes $`2\sqrt{n!}+2`$, so exact powers are needed, at exactly $`n=4,\dots,19`$ and $`22,23,26,27,28`$. Each is decided by part (3).
- **Every other $`n`$.** $`n=20,21,24,25`$ and every $`29\le n\le8000`$ are excluded by part (2): a convergent of $`\sqrt{K_n}`$ passes $`2\sqrt{n!}+2`$ before the period ends.
- **Time.** $`1.2`$ s to $`n=1000`$, $`50`$ s to $`3000`$, $`2000`$ s (33 minutes) to $`8000`$. The cost grows roughly like $`n^3`$.

This is a second proof that there is no solution for $`8\le n\le 8000`$. It shares nothing with the sieve: no prime above $`n`$, no Legendre symbol and no Wilson's theorem. It extends Corollary 4.3 ($`8\le n\le14`$) by the framework's own route.

**Remark 45.4.2 (how large the margin is).** Let $`R_n=\ln\varepsilon_{K_n}`$ and $`T_n=\ln(2\sqrt{n!})`$. The full regulators give these ratios $`R_n/T_n`$:

| $`n`$ | 20 | 28 | 29 | 40 | 50 | 60 | 70 | 80 | 90 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| $`R_n/T_n`$ | 3.64 | 0.915 | 2.91 | 2.39 | 44.3 | $`1.9\times10^3`$ | $`4.0\times10^3`$ | $`4.5\times10^4`$ | $`8.4\times10^4`$ |

- **The trivial bound is not enough.** The bound $`R\ge\tfrac12\ln K`$ covers only $`0.15`$–$`0.25`$ of $`T_n`$ on this range, so it cannot replace the computation.
- **The two regimes.** Near $`n=30`$ the margin is a factor of 2–3; from $`n\approx50`$ it is enormous. For small $`n`$, Brocard is decided by the exact powers; for large $`n`$, the kernel unit is simply too big.

### Part C. Conditional and quantitative bounds

**Theorem 45.5 (Bolvardizadeh 2022; reproduced).** Assume Baker's explicit abc conjecture (2004): for coprime $`a+b=c`$ with $`N=\mathop{\mathrm{rad}}\nolimits (abc)`$ and $`\omega=\omega(N)`$, $`c<\tfrac65N(\log N)^\omega/\omega!`$. Then the only solutions of $`n!+1=m^2`$ are $`n=4,5,7`$.

*Proof.* Laishram and Shorey (2012, Theorem 1) show that the conjecture implies $`c<N^{7/4}`$. Take $`(a,b,c)=(1,n!,m^2)`$. These are pairwise coprime, since $`m^2\equiv1\pmod p`$ for every $`p\le n`$. Then
```math
N=\mathop{\mathrm{rad}}\nolimits (n!)\mathop{\mathrm{rad}}\nolimits (m)\le e^{\theta(n)}m .
```
So $`m^2<(e^{\theta(n)}m)^{7/4}`$, which gives $`\ln m<7\theta(n)`$ and hence $`\ln n!<14\,\theta(n)`$. Two classical bounds finish it:
- $`\prod_{p\le n}p<4^n`$, so $`\theta(n)<n\ln4`$;
- $`\ln n!\ge n\ln n-n+1`$.

Together they force $`\ln n-1<14\ln4`$, that is, $`n<e\cdot4^{14}=7.297\times10^8`$. Computation 44.4 leaves only $`4,5,7`$ below $`10^9`$. □

- **Sharper constant.** With Rosser–Schoenfeld's $`\theta(x)<1.01624x`$, the bound becomes $`n<4.104\times10^6`$. The true crossing of $`\ln n!=14\theta(n)`$ is at $`n\approx3.25\times10^6`$, computed in floating point.
- **Grade.** Theorem, conditional, Cited (Bolvardizadeh, M.Sc. thesis, Lethbridge, 2022–23; Laishram–Shorey 2012). The computational half is our own Computation 44.4, independent of Berndt–Galway.

**Proposition 45.6 (what a search bound buys).** Let $`B\ge10^9`$, and set $`r=(\ln B-1)/1.01624`$ and $`\varepsilon_B=(r-2)/(r+2)`$.
1. If $`c<\mathop{\mathrm{rad}}\nolimits (abc)^{1+\varepsilon_B}`$ for every triple $`(1,n!,n!+1)`$ with $`n\ge B`$, then there is no solution with $`n\ge B`$.
2. Equivalently, a solution with $`n\ge B`$ would be an abc triple of quality at least $`1+\varepsilon_B`$.

*Proof.* As in 45.5, a solution has quality at least $`2L/(\theta+L)`$, with $`L=\ln m`$. Rosser–Schoenfeld and $`\ln n!\ge n\ln n-n+1`$ give $`L/\theta\ge r/2`$, and $`2L/(\theta+L)`$ increases with $`L/\theta`$. □

| Search bound $`B`$ | $`10^9`$ | $`10^{15}`$ | $`10^{16}`$ | $`10^{18}`$ |
|---|--:|--:|--:|--:|
| Quality a new solution needs, $`1+\varepsilon_B`$ | 1.813 | 1.886 | 1.893 | 1.904 |

- **The record.** The largest known quality is $`1.6299`$, from $`2+3^{10}\cdot109=23^5`$ (Reyssat). The known solutions are not abc hits at all: their qualities are $`0.946`$, $`0.827`$ and $`0.887`$.
- **The return on searching.** A tenfold extension of the published search moves the needed quality from $`1.886`$ to $`1.893`$. At Epstein–Glickman's rate (32 cores for five months per $`10^{15}`$), it costs about 120 core-years.

**Remark 45.7 (heuristic count).** Model $`n!+1`$ as a random integer that is a square locally at every $`p\le n`$, as 45.1 forces. The chance that it is a square is about $`2^{\pi(n)}/\sqrt{n!}`$.
- **The sums.** Summed from $`N`$, this gives $`10^{-0.9}`$ for $`N=8`$, $`10^{-4.1}`$ for $`N=15`$, $`10^{-7.3}`$ for $`N=21`$ and $`10^{-13.0}`$ for $`N=30`$. At $`N=10^9`$ the first term alone is $`10^{-4.27\times10^9}`$.
- **What it means.** Under any reasonable heuristic, the search beyond $`n\approx20`$ carries no evidence that the record lacks. It is a heuristic, not a theorem.

### Part D. What a proof would have to do

**Open 45.8 (the kernel unit is too large).** Prove that, for every $`n\ge29`$,
```math
\ln\varepsilon_{K_n}>\ln\bigl(2\lfloor\sqrt{n!}\rfloor+2\bigr).
```
Equivalently: $`x^2-K_ny^2=1`$ has no solution with $`1<x\le2\sqrt{n!}+2`$.
- **Status.** True for $`29\le n\le 8000`$ (45.4.1). With 45.4.1 for $`n\le28`$, it implies Brocard–Ramanujan. It is strictly stronger than Brocard, and false at 20 of the 21 exact-power values $`n\le28`$: all but $`n=8`$ (Correction 47.5; this line said all 21).
- **The class-number reading.** By Dirichlet's class number formula for the order $`\mathbb Z[\sqrt{K_n}]`$, $`h\,R=\sqrt{K_n}\,L(1,\chi_{4K_n})`$. So Open 45.8 says the class number is less than about $`\sqrt{K_n}\,L(1,\chi)/T_n`$. Here $`\sqrt{K_n}`$ lies between $`e^{0.3n}`$ and $`e^{0.35n}`$ for $`60\le n\le10^4`$, and $`T_n\approx\tfrac12n\ln n`$. Genus theory forces only a factor $`2^{\omega(K_n)-1}`$, and $`\omega(K_n)\approx0.77\,n/\ln n`$ on $`200\le n\le10^4`$. (Supplement 47 computes these class groups: $`h^+=2^{\mu_n-1}g_n`$ with $`g_n`$ small, and for $`n\ge7`$ Open 45.8 is the bound $`g_n<G_n`$ of Proposition 47.2.)
- **Why it is hard.** Proving it needs either a lower bound for regulators of an explicit family that beats $`\tfrac12\ln K`$ by a factor of about $`\ln n`$, or upper bounds for its class numbers together with an effective lower bound for $`L(1,\chi)`$. Siegel's lower bound is ineffective. No known method gives either.
- **Why it is the right target.** It turns Brocard, a question about one integer $`m`$ per $`n`$, into a question about the size of a single invariant per $`n`$. That invariant has a theory, the class number formula and Cohen–Lenstra heuristics, and a polynomial-time test.

**Remark 45.9 (why transcendence methods do not apply directly).**
- **The linear form.** By 7.7(2), a solution splits the odd part of $`n!`$ into coprime $`a,b`$ with $`|2^{e-2}b-a|=1`$, where $`e=\nu_2(n!)`$. So the linear form
```math
\Lambda=(e-2)\ln2+\sum_{p\in B}\nu_p(n!)\ln p-\sum_{p\in A}\nu_p(n!)\ln p
```
satisfies $`0<|\Lambda|\approx2/\sqrt{n!}`$.
- **Baker–Matveev.** Their lower bound for a nonzero form in $`t`$ logarithms (Matveev 2000) has the shape $`\exp(-c\,30^t t^{4.5}\log n\prod\log p_i)`$. With $`t=\pi(n)`$, it is vastly smaller than $`1/\sqrt{n!}`$, so it gives nothing. The number of primes grows with $`n`$. That growth is what separates Brocard from the $`S`$-unit equations those methods solve.

**The cited frontier.**
- **Counting.** The number of solutions with $`n\le N`$ is $`o(N)`$ (Berend–Osgood 1992) and $`\ll N^{33/34}`$ (Bui–Pratt–Zaharescu 2022). These are density statements; they cannot be used to skip any given $`n`$.
- **Finiteness.** Finiteness follows from weak Szpiro (Overholt 1993) or from abc, with no explicit bound. Explicit forms give 45.5.
- **Partial results.** Naciri (2025) gives finiteness under hypotheses on $`m\pm1`$ (Open 43.10(1)).

### Grade and scope

- **Grade.**
  - 45.1, 45.2, 45.4 and 45.6 are Propositions, proved; 45.2 uses Carmichael's theorem (Cited).
  - 45.2.1 and 45.4.1 are Computations, exact.
  - 45.3 is a Correction to Supplement 44.
  - 45.5 is a Theorem, conditional, Cited and reproduced.
  - 45.7 is a heuristic Remark. 45.9 is a Remark.
  - 45.8 is Open.
- **New here, as far as we know:**
  - the bound $`j\le(n+2)/4`$;
  - the kernel-unit test, and the independent proof that there is no solution for $`8\le n\le 8000`$;
  - Open 45.8, the reformulation of Brocard as a regulator lower bound;
  - the table of what each search bound buys in abc terms.
- **Not new.** The local argument, Lehmer's method, the conditional theorem, and the counting results.
- **For CI.** Add `python3 scripts/brocard_bounds.py --selftest` to the certificate workflow (42.7).
- **For the framework.**
  - Stop reading Brocard through fixed moduli (45.1).
  - Stop extending the sieve as mathematics (45.6, 45.7).
  - Keep the Pell machinery, in the form of 45.2 and 45.4. It is now an exact test, and it points to a definite open problem (45.8).

**Floor, 14 October 2026.**
- **Unconditionally.** No solution for $`8\le n\le8000`$ by the Pell route alone (45.4.1); for $`8\le n\le10^9`$ by the sieve (44.4); for $`10^{15}-10^6\le n<10^{15}+10^8`$ (44.5); and, with Epstein–Glickman, for $`8\le n<10^{15}+10^8`$.
- **Conditionally.** None other than $`4,5,7`$ under Baker's explicit abc (45.5).
- **Still open.** Open 7.3. Open 45.8 implies it.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 10 of 18** · [← Chapter 9](chapter-09.md) · [Chapter 11 →](chapter-11.md)
