# Lemmas and identities

**Perception Research Group.** Strict record of what the Freehahn Prime Explorer computes and proves. No metaphor. Status of each statement is marked Theorem, Proposition, Lemma, Identity, Census, or Open.

Range of all factorial censuses unless stated otherwise: $`4 \le n \le 14`$. Arithmetic is exact (integers and BigInt). Class numbers of real quadratic fields are taken from OEIS A003649, not computed in-app.

**Literature (Brocard–Ramanujan).** Known solutions $`(n,m)=(4,5),(5,11),(7,71)`$. No further $`n\le 10^{15}`$ (Berndt–Galway 2000 to $`10^9`$; Matson 2017 to $`10^{12}`$; Epstein–Glickman 2020 to $`10^{15}`$). Overholt 1993: abc $`\Rightarrow`$ finitely many. This document’s census is $`n\le 14`$ only. Citations: [Program, §6](#doc:briefing).

**Audit (October 2026).** References of the form 43.x are to Master 12, Supplement 43, the line-by-line audit of §§1–7. Its corrections are marked in place below.

---

## 0. Notation

- $`n! = S_n^2 K_n`$ with $`K_n`$ square-free and $`S_n \ge 1`$. Call $`S_n`$ the conductor and $`K_n`$ the kernel.
- $`\mathbb{Z}[\sqrt{K_n}]`$ is an order in $`\mathbb{Q}(\sqrt{K_n})`$. $`\mathbb{Z}[\sqrt{n!}] = \mathbb{Z}[S_n\sqrt{K_n}]`$ is the suborder of conductor $`S_n`$.
- $`\varepsilon_K = u + v\sqrt{K_n}`$ denotes a fundamental unit of $`\mathbb{Z}[\sqrt{K_n}]`$, i.e. a generator of the norm-$`\pm 1`$ solutions of $`x^2 - K_n y^2 = \pm 1`$ of least $`x>1`$. (If $`K_n \equiv 1 \pmod{4}`$, the maximal order may be strictly larger; the explorer uses $`\mathbb{Z}[\sqrt{K_n}]`$.)
- $`\varepsilon_K^k = U_k + V_k \sqrt{K_n}`$. Then $`V_k=v\,L_k`$, where $`(L_k)`$ is the Lucas sequence with $`P=2u`$, $`Q=N(\varepsilon_K)`$. (Correction 43.8(5): Remark 7.4 used to call it $`U_k`$, the letter already used here for the rational part.)
- Pell unit of a positive non-square $`D`$: the least convergent $`x/y`$ of $`\sqrt{D}`$ with $`x^2 - D y^2 = \pm 1`$.
- $`\tau(2)`$: least positive $`k`$ with $`V_k`$ even.
- $`\nu_2`$: 2-adic valuation. $`s_2(n)`$: sum of binary digits of $`n`$.
- Brocard–Ramanujan: integer solutions of $`n! + 1 = m^2`$. Known solutions $`(n,m) = (4,5),\ (5,11),\ (7,71)`$.

---

## 1. Kernel decomposition

**Identity 1.1.** For $`n \ge 1`$, writing $`n! = \prod_p p^{e_p}`$,

```math
S_n = \prod_p p^{\lfloor e_p/2 \rfloor},\qquad
K_n = \prod_{e_p\ \mathrm{odd}} p.
```

Census:

| n | $`S_n`$ | $`K_n`$ | $`n!`$ |
|--:|--:|--:|--:|
| 4 | 2 | 6 | 24 |
| 5 | 2 | 30 | 120 |
| 6 | 12 | 5 | 720 |
| 7 | 12 | 35 | 5040 |
| 8 | 24 | 70 | 40320 |
| 9 | 72 | 70 | 362880 |
| 10 | 720 | 7 | 3628800 |
| 11 | 720 | 77 | 39916800 |
| 12 | 1440 | 231 | 479001600 |
| 13 | 1440 | 3003 | 6227020800 |
| 14 | 10080 | 858 | 87178291200 |

**Identity 1.2 (Legendre / de Polignac).** For a prime $`p`$,

```math
\nu_p(n!)=\sum_{k\ge 1}\Bigl\lfloor\frac{n}{p^k}\Bigr\rfloor=\frac{n-s_p(n)}{p-1},
```

where $`s_p(n)`$ is the sum of the base-$`p`$ digits of $`n`$. In particular $`\nu_2(n!)=n-s_2(n)`$, and $`\nu_2(S_n)=\lfloor\nu_2(n!)/2\rfloor`$. Verified for $`4\le n\le 19`$ at $`p=2`$, and for all $`p\le n`$ at $`n=7,10,12,13,16`$.

A prime $`p\le n`$ divides $`K_n`$ if and only if $`\nu_p(n!)`$ is odd (Proposition 1.8). Hence the kernel step is Legendre parity, not a separate mechanism.

Instances: $`\nu_*(7!)=(4,2,1,1)`$ for $`p=2,3,5,7`$, so $`7!=2^4\cdot3^2\cdot5\cdot7=5040`$. $`\nu_3(13!)=5`$ (odd), $`\nu_2(13!)=10`$ (even), so $`3\mid K_{13}`$ and $`2\nmid K_{13}`$. Trailing zeros of $`n!`$ in base $`10`$ equal $`\nu_5(n!)=\min(\nu_2,\nu_5)`$. The exponent $`\lambda(n!)`$ jumps at $`n=8`$ because $`\nu_2(8!)=7\ge 5`$, so $`\lambda(2^7)=32`$ enters the lcm (Computation 9.1.2).

**Proposition 1.7 (kernel step).** Write $`n! = S_n^2 K_n`$ with $`K_n`$ square-free. For the next integer, write $`n+1 = u^2 v`$ with $`v`$ square-free, and set $`g=\gcd(K_n,v)`$. Then

```math
S_{n+1} = S_n\cdot u\cdot g,\qquad
K_{n+1} = \frac{K_n}{g}\cdot\frac{v}{g}.
```

Primes in $`v`$ that already sit in $`K_n`$ complete to squares and move into $`S`$. Primes in $`v`$ that do not sit in $`K_n`$ adjoin to the square-free pool. Verified for $`4\le n\le 14`$.

*Proof* (43.1). $`(n+1)!=(S_nu)^2K_nv=(S_nug)^2\,(K_n/g)(v/g)`$. The factors $`K_n/g`$ and $`v/g`$ are square-free and coprime: a prime dividing both divides $`g`$, so its square would divide $`K_n`$. □

**Identity 1.3.** Instances of 1.7:

- $`9\to10`$: $`10=2\cdot5`$, $`K_9=70=2\cdot5\cdot7`$, $`g=10`$, so $`S_{10}=72\cdot10=720`$ and $`K_{10}=7`$. Also $`10!=7\cdot(6!)^2`$.
- $`11\to12`$: $`12=2^2\cdot3`$, $`u=2`$, $`v=3`$, $`g=1`$, so $`S_{12}=720\cdot2=1440`$ and $`K_{12}=7\cdot11\cdot3=231`$.
- $`12\to13`$: $`13`$ prime, $`g=1`$, so $`S_{13}=1440`$ and $`K_{13}=231\cdot13=3003=3\cdot7\cdot11\cdot13=3\cdot1001`$.

Thus $`1001=7\cdot11\cdot13`$ is the product of the three primes remaining to the first power in $`13!`$, not a base-$`10`$ pattern. The leftover $`3`$ is the square-free part of $`12`$. Also $`6!\cdot1001=7!\cdot11\cdot13=720720`$.

**Proposition 1.8 (square-free part of $`n!`$).** $`K_n`$ is the square-free part of $`n!`$, OEIS [A055204](https://oeis.org/A055204): $`K_n = \mathrm{core}(n!) = n!/S_n^2`$. It is not the radical $`\mathrm{rad}(n!)`$, which is the primorial of primes $`\le n`$ ([A007947](https://oeis.org/A007947)$`(n!)`$, [A034386](https://oeis.org/A034386)). A prime $`p\le n`$ divides $`K_n`$ if and only if $`\nu_p(n!)`$ is odd.

Primes in $`(n/2,n]`$ have $`\nu_p=1`$, so they always divide $`K_n`$. Their product is [A055773](https://oeis.org/A055773). Write $`K_n = F_n\cdot L_n`$ with $`F_n=`$ A055773$`(n)`$ and leftover $`L_n=K_n/F_n`$ (the small primes with odd valuation). At $`n=13`$: $`F_{13}=7\cdot11\cdot13=1001`$, $`L_{13}=3`$.

By 1.7, $`K_{m^2}=K_{m^2-1}`$ (the step $`m^2=u^2\cdot 1`$ does not change $`K`$). Direct: $`K_8=K_9=70`$, $`K_{15}=K_{16}=1430`$, $`K_{24}=K_{25}`$.

Asymptotic: $`\log K_n \sim n\log 2`$ (Greathouse on A055204; Broughan, *Integers* 2 (2002), A.10). The Chebyshev expansion $`\log K_n \approx \sum_{k\ge 1}(-1)^{k+1}\theta(n/k)`$ (Jagy) is exact on the primes $`p>\sqrt n`$ (smaller primes have $`\nu_p(n!)\ne\lfloor n/p\rfloor`$). Its leading term is $`\theta(n)-\theta(n/2)\sim n/2`$, and the alternating series sums toward $`n\log 2`$. (Correction 43.8(4): the leading term was given as $`(n/2)\log 2`$.)

**Identity 1.4.** Twin-admissible residues modulo $`5040`$ number $`360=8\cdot 3\cdot 3\cdot 5`$ (master, product formula). Integer multiples, not a rotation group:

```math
720 = 2\cdot 360 = 6! = S_{10},\qquad
1440 = 4\cdot 360 = S_{12},\qquad
180 = 360/2.
```

$`180`$ is also $`\mathrm{period}(\sqrt{13!})`$ and $`180\mid 5040`$ ($`5040=180\cdot 28`$). $`1440\nmid 5040`$. Writing $`720^\circ`$ or $`1440^\circ`$ as skateboard turns uses a circle of $`360`$ degrees; the $`360`$ in the master is a residue count. There is no substitution $`S_n \mapsto e^{2\pi i S_n/360}`$ that enters the Pell equation.

**Identity 1.5.** $`72=S_9=8\cdot 9`$. The covering $`72\times 70=5040`$. Hex torus $`1008=5040/5=T(24,12)=14\cdot 72`$. Then $`1008+72=15\cdot 72=1080`$. Factorizations: $`1008=2^4\cdot 3^2\cdot 7`$, $`1080=2^3\cdot 3^3\cdot 5`$. $`\gcd(1080,5040)=360`$, and $`1080\nmid 5040`$. Replacing $`1008`$ by $`1080`$ leaves $`\mathbb{Z}/5040\mathbb{Z}`$. Digit permutation $`1008\leftrightarrow 1080`$ is base $`10`$.

**Identity 1.9 (radians).** Interpreting an integer $`k`$ as degrees gives $`\theta=k\pi/180`$. Then $`e^{i\theta}=1`$ for $`k\in\{360,720,1440,1080\}`$ and $`e^{i\pi}=-1`$ for $`k=180`$. The only cyclotomic hit in this list is $`72^\circ=2\pi/5`$, landing in $`\mathbb{Q}(\zeta_5)=\mathbb{Q}(\sqrt{5})`$, which is already $`K_6=5`$. $`1008^\circ`$ reduces to the same field because $`1008=14\cdot 72`$. Multiplying a conductor by $`\pi/180`$ adjoins a transcendental and does not enter $`x^2-n!\,y^2=1`$. The map $`k\mapsto e^{ik\pi/180}`$ factors through $`\mathbb{Z}/360\mathbb{Z}`$ and sends every multiple of $`360`$ to $`1`$, so it cannot distinguish $`S_{10}=720`$ from $`0`$.

**Remark 1.6.** See Proposition 1.8. $`K_n`$ is $`n`$-smooth and unbounded: $`\log K_n\sim n\log 2`$.

---

## 2. Continued fractions and Pell units

Let $`D > 0`$ be non-square, $`a_0=\lfloor\sqrt{D}\rfloor`$, $`\delta=D-a_0^2`$. Then $`1\le\delta\le 2a_0`$. Write $`\sqrt{D}=[a_0;\overline{a_1,\ldots,a_\ell}]`$. The last partial quotient is always $`a_\ell=2a_0`$. The convergent $`p_{\ell-1}/q_{\ell-1}`$ (indexing $`p_{-2}=0,p_{-1}=1`$) satisfies $`p^2-D q^2=(-1)^\ell`$; if $`\ell`$ is even this is $`+1`$, if odd the $`+1`$ solution is at $`2\ell-1`$.

**Proposition 2.0 (period 2).** $`\mathrm{period}(\sqrt{D})=2`$ if and only if $`\delta\ge 2`$ and $`\delta\mid 2a_0`$. (If $`\delta=1`$, that is $`D=a_0^2+1`$, then $`\sqrt{D}=[a_0;\overline{2a_0}]`$ has period $`1`$; Correction 22.2.) In that case
```math
\sqrt{D}=\bigl[a_0;\overline{2a_0/\delta,\ 2a_0}\bigr].
```
In particular $`\delta=2a_0`$ if and only if $`D=a_0(a_0+2)`$ if and only if $`D+1=(a_0+1)^2`$ if and only if the repeating block is $`\overline{1,\ 2a_0}`$.

*Proof.* The first complete quotient has $`d_1=\delta`$ and $`a_1=\lfloor 2a_0/\delta\rfloor`$. If $`\delta\mid 2a_0`$ and $`\delta\ge 2`$, set $`t=2a_0/\delta\le a_0<2a_0`$. Then $`a_1=t`$, the next state is $`m=a_0`$, $`d=1`$, $`a=2a_0`$, and the following state returns to $`(a_0,\delta,t)`$. Conversely, period 2 forces the palindromic last term $`2a_0`$ at $`d=1`$, which is exactly $`\delta\mid 2a_0`$; and $`a_1\neq 2a_0`$ forces $`\delta\ge 2`$. □

Counterexamples to “period 2 $`\Rightarrow`$ $`D=a_0(a_0+2)`$”: $`\sqrt{39}=[6;\overline{4,12}]`$ ($`\delta=3\mid 12`$); $`\sqrt{6}=[2;\overline{2,4}]`$ ($`3!=6`$, $`\delta=2\mid 4`$).

**Proposition 2.0.1 (classical, $`\sqrt{D}`$).** Let $`D>0`$ not a square, $`a_0=\lfloor\sqrt{D}\rfloor`$, $`\ell=\mathrm{period}(\sqrt{D})`$. Then:

1. (Lagrange.) The CF is eventually periodic; quadratic irrationals are exactly the eventually periodic CFs.
2. (Galois.) $`a_0+\sqrt{D}`$ is reduced ($`-1<\overline{a_0+\sqrt{D}}<0`$) and purely periodic. Hence $`\sqrt{D}=[a_0;\overline{a_1,\ldots,a_{\ell-1},2a_0}]`$ with a preperiod of length 1.
3. (Palindrome.) $`(a_1,\ldots,a_{\ell-1})`$ is a palindrome, and $`a_\ell=2a_0`$. Intermediate partial quotients satisfy $`a_i\le a_0`$.
4. (Pell via the period.) The convergent $`p_{\ell-1}/q_{\ell-1}`$ solves $`x^2-Dy^2=(-1)^\ell`$. If $`\ell`$ is odd this is the negative Pell unit; the $`+1`$ unit is then $`p_{2\ell-1}/q_{2\ell-1}`$ (Correction 43.8(2): this said "at $`2\ell`$"). If $`\ell`$ is even, $`x^2-Dy^2=-1`$ has no solution, and $`p_{\ell-1}/q_{\ell-1}`$ is the $`+1`$ unit.
5. Complete quotients are $`(\sqrt{D}+P_i)/Q_i`$ with $`Q_i\mid(D-P_i^2)`$ and $`0<Q_i\le 2a_0`$. The term $`2a_0`$ occurs exactly when $`Q_i=1`$ and $`P_i=a_0`$.

These are standard (e.g. Waldschmidt, *Diophantine approximation on linear algebraic groups*, course notes; Rockett–Szűsz). They are the engine of Theorem 2.1 and Census 2.2, not a new test.

**Proposition 2.0.2.** For every $`n\ge 4`$, $`\mathrm{period}(\sqrt{n!})`$ is even, and $`x^2-n!\,y^2=-1`$ has no integer solution.

*Proof.* If $`y`$ is even then $`x^2\equiv-1\pmod 4`$, impossible. If $`y`$ is odd and $`n\ge 4`$ then $`n!\equiv 0\pmod 4`$, so $`x^2\equiv-1\pmod 4`$, again impossible. Thus there is no negative Pell unit. Proposition 2.0.1(4) forces $`\ell`$ even. □

(The same obstruction is $`n!\equiv 0\pmod 8`$ for $`n\ge 6`$, still only $`-1\pmod 4`$ is needed.) At $`n=2`$, period 1 is odd and $`1^2-2\cdot 1^2=-1`$. At $`n=3`$, period 2 is even; $`x^2-6y^2=-1`$ fails separately mod 8.

**Identity 2.0.3.** $`\sqrt{D}=[a_0;\overline{1,2a_0}]`$ if and only if $`D=(a_0+1)^2-1`$. Equivalently, the Brocard-form CF is exactly the CF of $`\sqrt{m^2-1}`$. In particular $`\sqrt{35}=[5;\overline{1,10}]`$ and $`\sqrt{5040}=[70;\overline{1,140}]`$ are the same *shape* because $`35=6^2-1`$ and $`5040=71^2-1`$, which is Correction 2.1.2.

**Theorem 2.1.** The following are equivalent for $`n \ge 2`$ (Correction 43.8(1): at $`n=1`$, $`1!=1`$ is a square, so (2) and (3) are undefined):

1. $`n! + 1 = m^2`$ for some integer $`m > 1`$.
2. $`\sqrt{n!} = [a_0;\overline{1,\ 2a_0}]`$ with $`m = a_0+1`$.
3. The $`+1`$ Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ has $`y=1`$.

Bare period length 2 is **not** in the list.

*Proof.* (1)$`\Rightarrow`$(3): $`m^2-n!\cdot 1^2=1`$. Any smaller positive $`y`$ is impossible, so $`(m,1)`$ is the $`+1`$ unit. (3)$`\Rightarrow`$(1): immediate. (1)$`\Rightarrow`$(2): $`m-1<\sqrt{n!}<m`$, so $`a_0=m-1`$ and $`\delta=n!-a_0^2=2a_0`$. Proposition 2.0 gives the block $`\overline{1,2a_0}`$. (2)$`\Rightarrow`$(1): $`p_1/q_1=(a_0+1)/1`$ and $`p_1^2-n!=1`$. □

**Correction 2.1.1.** An earlier wording of Theorem 2.1 listed $`\mathrm{period}(\sqrt{n!})=2`$ as a fourth equivalent. That is the case $`\delta\mid 2a_0`$ of Proposition 2.0, strictly weaker than $`\delta=2a_0`$. Factorial instance: $`n=3`$, period 2, $`3!+1=7`$ not square. The code path `isPeriodTwoBrocardForm` already required the block $`\overline{1,2a_0}`$; the theorem statement did not.

On $`4\le n\le 20`$, period 2 occurs only at the three Brocard rows (those have $`\delta=2a_0`$). That is a census, not a proof that $`n!`$ never again hits $`\delta\mid 2a_0`$ with $`\delta\neq 2a_0`$.

**Census 2.2.** Period of $`\sqrt{n!}`$:

| n | $`a_0`$ | period | Pell $`(x,y)`$ | Brocard |
|--:|--:|--:|---|:--:|
| 4 | 4 | 2 | (5, 1) | yes |
| 5 | 10 | 2 | (11, 1) | yes |
| 6 | 26 | 4 | (161, 6) | no |
| 7 | 70 | 2 | (71, 1) | yes |
| 8 | 200 | 16 | (31752504001, 158131255) | no |
| 9 | 602 | 48 | 30-digit $`y`$ | no |
| 10 | 1904 | 8 | (8193151, 4301) | no |
| 11 | 6317 | 4 | (246401, 39) | no |
| 12 | 21886 | 56 | 48-digit $`y`$ | no |
| 13 | 78911 | 180 | 127-digit $`y`$ | no |
| 14 | 295259 | 44 | $`y = 1.0106\times 10^{32}`$ | no |

Period is not monotone.

**Computation 2.7 (three continued fractions attached to $`n!`$).** They are not the same object.

1. $`\mathrm{period}(\sqrt{n!})`$ is OEIS A064025 (Labos 2001): $`n=2,3,\ldots`$ gives $`1,2,2,2,4,2,16,48,8,4,56,180,44,156,300,7936,\ldots`$. Census 2.2 is the slice $`n=4..14`$. The last partial quotient is always $`2a_0`$ (palindrome theorem for $`\sqrt{D}`$); OEIS A218088 is therefore $`2\lfloor\sqrt{n!}\rfloor`$, not an independent sequence. The first partial quotient is $`a_1=\lfloor 2a_0/\delta\rfloor`$ with $`\delta=n!-a_0^2`$. Brocard is $`\delta=2a_0`$, equivalently $`a_1=1`$ and period 2 (Proposition 2.0). At $`n=3`$, $`\delta=2`$, $`a_1=2`$, period 2, not Brocard.

2. $`\mathrm{period}(\sqrt{n!+1})`$ is A078145, and $`\mathrm{period}(\sqrt{n!-1})`$ is A078146. At a Brocard $`n`$, $`n!+1`$ is square, so A078145 vanishes (period 0). Dual of Theorem 2.1(1): Brocard iff A078145$`(n)=0`$. At $`n=3`$, A078145$`(3)=4`$ ($`\sqrt7=[2;\overline{1,1,1,4}]`$).

3. Stieltjes’ continued fraction for $`\log\Gamma(z)`$ (and Luschny’s variants) approximates $`n!`$. It is a Padé/QD expansion of the Stirling series, not a CF of the quadratic irrational $`\sqrt{n!}`$, and it does not enter the Pell equation.

The field of $`\sqrt{n!}`$ is $`\mathbb{Q}(\sqrt{K_n})`$, but the CF of $`\sqrt{n!}=S_n\sqrt{K_n}`$ is not in general the CF of $`\sqrt{K_n}`$. The pair that shows it is $`\mathrm{period}(\sqrt{231})=2`$, $`\mathrm{period}(\sqrt{12!})=56`$. Also $`\mathrm{period}(\sqrt7)=4`$, $`\mathrm{period}(\sqrt{10!})=8`$; $`\mathrm{period}(\sqrt5)=1`$, $`\mathrm{period}(\sqrt{6!})=4`$.

**Correction 2.1.2.** $`\mathrm{period}(\sqrt{35})=2`$, not 4. $`\sqrt{35}=[5;\overline{1,10}]`$, the same period-2 Brocard form as $`\sqrt{5040}=[70;\overline{1,140}]`$, because $`6^2-35\cdot 1^2=1`$. At $`n=7`$ the field and order CFs *coincide*. The field/order distinction there is the unit identity $`71+\sqrt{5040}=(6+\sqrt{35})^2`$, not the period. The $`\sqrt{35}`$ vs $`\sqrt{5040}`$ period pair is withdrawn.

Euler’s expansion $`e=[2;\overline{1,2k,1}]`$ uses even integers $`2k`$, not $`n!`$.

The ratio $`\delta/(2a_0)`$ on $`2\le n\le 20`$ is 1 exactly at the three Brocard rows and at no other. The upward gap $`(a_0+1)^2-n!`$ is 1 at those rows, 9 at $`n=6`$, 81 at $`n=8`$, and then grows. That gap is $`2a_0+1-\delta`$.

**Computation 2.8 ($`n=21=F_8`$).** Not Brocard ($`\mathrm{issquare}(21!+1)=\mathrm{false}`$; already inside the $`10^{15}`$ search). Independent of the 13-million period:

```math
21!=51090942171709440000,\quad a_0=7147792818,\quad \delta=2657058876,\quad \delta\nmid 2a_0,\quad a_1=5.
```

Kernel (Legendre): $`K_{21}=969969=3\cdot7\cdot11\cdot13\cdot17\cdot19`$, leftover $`21=3\cdot7`$, forced $`11\cdot13\cdot17\cdot19=46189`$, $`S_{21}=7257600=2^9\cdot3^4\cdot5^2\cdot7=7!\,S_{13}`$. Period of $`\sqrt{K_{21}}`$ is 36. Field unit $`N=+1`$, $`v`$ 17 digits. Conductor $`k=\mathrm{lcm}(128,81,10,7)=362880=9!`$ (verified $`V_k\equiv 0\pmod{S_{21}}`$; no proper listed divisor works). Adic 2-index $`128`$. Then $`k>n+1=22`$ and $`k>30`$, so Proposition 7.1 applies: this row is automatic Zsigmondy, not Type C undershoot. Period of $`\sqrt{21!}`$ is A064025$`(21)=13469268`$ (not recomputed). Pell $`y`$ of $`21!`$ was not computed. $`n=21`$ is not a Fibonacci copy of $`n=13`$.

**Computation 2.4.** At $`n=13`$, $`a_0=\lfloor\sqrt{13!}\rfloor=78911=7\cdot 11273`$, period $`180`$, and $`|y|`$ has $`127`$ decimal digits ($`\log_{10} y \approx 126.263`$). $`127 \nmid y`$ and $`127 \nmid x`$. Digit length is a base-$`10`$ function of $`y`$. Separately, $`71 \mid y`$ with valuation $`1`$, and $`x\equiv 1\pmod{71}`$. Also $`x\equiv 1\pmod{1440}`$ with $`1440=S_{13}`$, and the leftover of $`Y`$ after primes $`\le 13`$ equals $`y`$ (no prime $`\le 13`$ divides $`y`$). The congruence $`71\mid y`$ occurs at no other $`n`$ in $`4\le n\le 14`$.

**Computation 2.9 ($`71\mid y`$ past $`n=14`$; $`n=21`$).** Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ at the convergent $`p_{\ell-1}`$ (even period). $`71>n`$ on this range, so $`71\mid y\Leftrightarrow x\equiv\pm 1\pmod{71}`$ (Prop 2.5).

| n | period | $`71\mid y`$ | $`x\bmod 71`$ | $`127\mid y`$ | $`x\bmod 127`$ |
|--:|--:|:--:|--:|:--:|--:|
| 13 | 180 | yes | $`1`$ | no | 63 |
| 14 | 44 | no | 26 | no | 119 |
| 15 | 156 | no | 26 | no | 8 |
| 16 | 300 | no | 2 | no | 0 |
| 17 | 7936 | yes | $`1`$ | yes | $`-1`$ |
| 18 | 10388 | yes | $`1`$ | yes | $`1`$ |
| 19 | 11516 | yes | $`1`$ | no | 21 |
| 20 | 9104 | yes | $`1`$ | no | 33 |
| 21 | 13469268 | yes | $`1`$ | yes | $`1`$ |
| 22 | 2684084 | yes | $`1`$ | yes | $`1`$ |
| 23 | 2418800 | yes | $`1`$ | yes | $`1`$ |

On every yes-row for 71, also $`x\equiv 1\pmod{71^2}`$ (checked mod 5041). At $`n=21`$, $`v_{71}(y)=1`$. So $`71\mid y`$ is not a Fibonacci marker and not unique to $`n=13`$; it is the first occurrence, then a gap $`n=14,15,16`$, then all of $`17\le n\le 23`$. $`127\mid y`$ is irregular (off at 19, 20). Neither is computed for $`n\ge 24`$ here (A064025 periods jump).

Kernel at $`n=21`$: rank of 71 in $`V_k(\varepsilon_K)`$ is 35, of 127 is 63; both divide $`k=362880`$, so $`71\mid Y`$ and $`127\mid Y`$. Rank 35 is not the Pell period 180 of $`n=13`$.

The $`k>n+1`$ column at $`n=21`$ is 2-adic: $`\tau(2)=1`$, $`\nu_2(S_{21})=9`$, adic index 128 already exceeds $`22`$; conductor $`\mathrm{lcm}(128,81,10,7)=362880`$. Same clause as $`n=13`$ (adic $`16>14`$, cond $`48`$), larger because $`\nu_2(S)`$ grew.

**Computation 2.10 ($`n=17`$, emirp of 71 tagged base 10).** Digit reversal $`17\leftrightarrow 71`$ is a base-$`10`$ relation. It is not used below. The row is computed because Computation 2.9 first hits $`71\mid y`$ at $`n=13`$, gaps $`14`$–$`16`$, then $`n=17`$.

```math
17!=355687428096000,\quad a_0=18859677,\quad \delta=11551671,\quad \delta\nmid 2a_0,\quad a_1=3.
```
Period of $`\sqrt{17!}`$ is $`7936`$ (A064025; last term $`2a_0=37719354`$). Not Brocard.

Kernel: $`\nu_2(17!)=15`$ odd, so $`2\mid K_{17}`$.
```math
K_{17}=24310=2\cdot5\cdot11\cdot13\cdot17,\quad
\text{leftover }=10,\quad
\text{forced }=11\cdot13\cdot17=2431,
```
```math
S_{17}=120960=2^7\cdot 3^3\cdot 5\cdot 7=84\cdot 1440.
```
Field: $`\sqrt{K_{17}}=[155;\overline{1,10,1,310}]`$, period 4, unit $`1871+12\sqrt{24310}`$ ($`N=+1`$, $`v=12=S_7`$).

Conductor: valuation ranks $`2^{7}\mapsto 32`$, $`3^{3}\mapsto 9`$, $`5\mapsto 5`$, $`7\mapsto 4`$,
```math
k=\mathrm{lcm}(32,9,5,4)=1440=S_{13}.
```
Verified $`V_{1440}\equiv 0\pmod{S_{17}}`$, and $`k=720`$ fails. Then $`k=1440>18=n+1`$, so Proposition 7.1 applies (same clause as $`n=13`$ and $`n=21`$, not Type C). Adic 2-index $`32>18`$ already.

Pell of $`\mathbb{Z}[\sqrt{17!}]`$: $`71\mid y`$ with $`x\equiv 1\pmod{71}`$ and $`x\equiv 1\pmod{71^2}`$; $`127\mid y`$ with $`x\equiv -1\pmod{127}`$ (Computation 2.9). Kernel ranks: $`71\mapsto 36\mid 1440`$, $`127\mapsto 32\mid 1440`$, so both divide $`Y`$. Rank of 17 is 17, which does not divide $`1440`$, so $`17\nmid Y`$ (17 already sits in $`K`$).

Primes $`p\le 5000`$ dividing $`Y`$ and not dividing $`S_{17}`$ include $`19,23,29,31,37,43,47,59,71,73,79,89,101,107,127,\ldots,1871,\ldots`$. Automatic extra primes, as required by $`k>n+1`$.

$`\mathrm{ord}_{71}(17)=10`$, $`71\equiv 3\pmod{17}`$. Neither is an emirp identity in $`\mathbb{Z}`$. The content of the row is $`k=1440=S_{13}`$ and $`v=12=S_7`$, both kernel constants from smaller $`n`$, not a digit reversal.

**Proposition 2.5.** Let $`x^2 - n!\, y^2 = 1`$ with $`y>0`$, and let $`p`$ be an odd prime. Then $`\gcd(x-1,x+1)\mid 2`$. Hence:

1. If $`p > n`$, then $`p\nmid n!`$, so $`p\mid y`$ if and only if $`x\equiv \pm 1\pmod p`$.
2. If $`x\equiv 1\pmod p`$ and $`p>n`$, then $`v_p(x+1)=0`$ and $`v_p(x-1)=2v_p(y)\ge 2`$, so $`x\equiv 1\pmod{p^2}`$.
3. If $`x\equiv -1\pmod p`$ and $`p>n`$, then $`x\equiv -1\pmod{p^2}`$.

*Proof.* $`(x-1)(x+1)=n!\, y^2`$. For odd $`p`$, $`p`$ cannot divide both $`x-1`$ and $`x+1`$. If $`p>n`$ then $`p\nmid n!`$, so the full even valuation of $`p`$ on the right sits on $`y^2`$ and therefore on exactly one of $`x\pm 1`$. □

At $`n=13`$, $`71>13`$, so $`71\mid y`$ is equivalent to $`x\equiv \pm1\pmod{71}`$, and then to $`x\equiv \pm1\pmod{71^2}`$. Here the sign is $`+`$: $`x\equiv 1\pmod{71^2}`$ (valuation $`v_{71}(y)=1`$, $`v_{71}(x-1)=2`$). The reason is Proposition 43.7: the rank of 71 is 12, it divides the conductor index $`k=48`$, and $`48/12=4`$ is even. (Correction 43.8(3): this paragraph gave the equivalence with $`x\equiv1`$ alone; the sign $`-`$ occurs at $`n=17`$, $`p=127`$.)

Census of Brocard $`m\in\{5,11,71\}`$ dividing later $`y`$, $`n\le 14`$: $`5\mid y`$ at $`n=8,9`$ (here $`5<n`$, so (1) does not apply); $`11\mid y`$ at $`n=10`$ with $`x\equiv -1\pmod{11}`$; $`71\mid y`$ at $`n=13`$ with $`x\equiv 1\pmod{71}`$. Three points, no closed pattern.

**Identity 2.6.** $`71\equiv 3\pmod 4`$, so the circle $`u^2+v^2=1`$ over $`\mathbb{F}_{71}`$ has $`72`$ points. Reducing $`x^2-13!\,y^2=1`$ modulo $`71`$ uses $`7!\equiv -1\pmod{71}`$, hence $`x^2+(7y)^2\equiv 1\pmod{71}`$. The condition $`71\mid y`$ is the pair of points $`(\pm 1,0)`$ on that circle. Count $`72`$ is $`p+1`$, also equal to $`S_9`$ and to the width of the $`72\times 70`$ covering of $`5040`$. Equality of counts is not a map of units.

**Identity 2.3.** The three Brocard units and their minimal polynomials:

| n | m | $`\sqrt{n!}`$ | polynomial |
|--:|--:|---|---|
| 4 | 5 | $`[4;\overline{1,8}]`$ | $`x^2-10x+1`$ |
| 5 | 11 | $`[10;\overline{1,20}]`$ | $`x^2-22x+1`$ |
| 7 | 71 | $`[70;\overline{1,140}]`$ | $`x^2-142x+1`$ |

---

## 3. Field unit versus order unit

**Proposition 3.1.** For every $`n\ge3`$, the $`+1`$ Pell unit $`X + Y\sqrt{n!}`$ of $`\mathbb{Z}[\sqrt{n!}]`$ equals $`\varepsilon_K^k`$, where $`k`$ is the least positive integer with $`S_n \mid V_k`$. Equivalently $`X = U_k`$ and $`Y S_n = V_k`$.

*Proof:* Proposition 43.2 (units of an order). It fails at $`n=2`$, where $`1+\sqrt2`$ has norm $`-1`$. (Correction 43.3: this was recorded as a census only, "for each $`n`$ in the census", although Theorem 4.1 used it for every $`n`$.) Also verified on the census by matching $`(U_k, V_k)`$ against the independently computed Pell unit of $`n!`$.

Census of $`k`$, $`\varepsilon_K`$, class number $`h(\mathbb{Q}(\sqrt{K_n}))`$ (OEIS A003649):

| n | $`\varepsilon_K`$ | $`N(\varepsilon_K)`$ | k | $`h`$ |
|--:|---|--:|--:|--:|
| 4 | $`5+2\sqrt{6}`$ | +1 | 1 | 1 |
| 5 | $`11+2\sqrt{30}`$ | +1 | 1 | 2 |
| 6 | $`2+\sqrt{5}`$ | −1 | 4 | 1 |
| 7 | $`6+\sqrt{35}`$ | +1 | 2 | 2 |
| 8 | $`251+30\sqrt{70}`$ | +1 | 4 | 2 |
| 9 | $`251+30\sqrt{70}`$ | +1 | 12 | 2 |
| 10 | $`8+3\sqrt{7}`$ | +1 | 6 | 1 |
| 11 | $`351+40\sqrt{77}`$ | +1 | 2 | 1 |
| 12 | $`76+5\sqrt{231}`$ | +1 | 24 | — |
| 13 | $`274+5\sqrt{3003}`$ | +1 | 48 | — |
| 14 | $`703+24\sqrt{858}`$ | +1 | 12 | — |

**Identity 3.2.** $`71 + \sqrt{5040} = (6+\sqrt{35})^2`$. Direct: $`(6+\sqrt{35})^2 = 36+12\sqrt{35}+35 = 71+12\sqrt{35}`$ and $`12\sqrt{35}=\sqrt{5040}`$.

**Remark 3.3.** For $`n=6`$, the maximal-order unit of $`\mathbb{Q}(\sqrt{5})`$ is $`\varphi=(1+\sqrt{5})/2`$. The explorer uses the unit of $`\mathbb{Z}[\sqrt{5}]`$, namely $`2+\sqrt{5}=\varphi^3`$, norm $`-1`$. The exponent $`k=4`$ is measured against $`\mathbb{Z}[\sqrt{5}]`$, consistent with the order $`\mathbb{Z}[\sqrt{720}]`$.

**Remark 3.4.** Class number does not detect Brocard: $`h(\mathbb{Q}(\sqrt{5}))=1`$ and $`6!`$ fails; $`h(\mathbb{Q}(\sqrt{35}))=2`$ and $`7!`$ hits; $`h(\mathbb{Q}(\sqrt{70}))=2`$ and both $`8!`$ and $`9!`$ fail. Dirichlet’s formula $`h\log\varepsilon = \sqrt{\Delta}\, L(1,\chi)/2`$ governs the *field* unit. $`8!`$ and $`9!`$ share $`\mathbb{Q}(\sqrt{70})`$; the field unit is constant while $`k`$ goes from 4 to 12.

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

**Open 7.3.** Prove: for every $`n \ge 8`$, either $`k > n+1`$ and a primitive prime divisor of $`V_k`$ exists, or $`3 \le k \le n+1`$ and $`V_k`$ has a prime factor $`> n`$, or $`k=2`$ and $`2uv \ne S_n`$, or $`k=1`$ and $`v \ne S_n`$.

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
6. The conductor satisfies $`k\le n+1`$ (Proposition 7.1 together with Bilu–Hanrot–Voutier, since $`n>30`$; Correction 43.8(6)).

The known solutions realise two types: $`k=1`$ ($`n=4,5`$) and $`k=2`$ ($`n=7`$; Lemma 5.1). A fourth solution is one of:

- **Type A.** $`k=1`$, $`N(\varepsilon_K)=+1`$, $`v=S_n`$. Same shape as $`n=4,5`$.
- **Type B.** $`k=2`$, $`2uv=S_n`$. Same shape as $`n=7`$. A Brocard solution by Theorem 4.1 (Lemma 5.1), not an obstruction; it needs $`d`$ or $`d+1`$ to be a square (43.9).
- **Type C.** $`3\le k\le n+1`$ and $`V_k=S_n`$ exactly. Not observed for any $`n\le 14`$.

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

**Proposition 7.14 ($`\lambda=12`$ does not give $`\lvert W(F_4)\rvert=\varphi(7!)`$).** $`\lambda(6!)=\lambda(7!)=12`$, but $`\varphi(6!)=192`$ and $`\varphi(7!)=1152`$. The F4 degrees $`2,6,8,12`$ multiply to $`1152`$, and $`\varphi(16)\varphi(9)\varphi(5)\varphi(7)=8\cdot6\cdot4\cdot6=1152`$, and the F4 exponents $`\{1,5,7,11\}=(\mathbb{Z}/12\mathbb{Z})^\times`$. Three writings of $`1152`$. The common Coxeter/Carmichael integer $`12`$ does not force the totient: it is the same at $`n=6`$. Registry 158 stayed Logged here; Correction 20.2 of the master later closes it (the groups are not isomorphic).

**Theorem 7.15 (Registry 70, promoted).** For every odd prime $`p`$, the period spectrum of $`p`$ contains $`\{1,2\}`$, and the unique element of order $`2`$ in $`(\mathbb{Z}/p\mathbb{Z})^\times`$ is $`-1`$.

*Proof.* $`(\mathbb{Z}/p\mathbb{Z})^\times`$ is cyclic of even order $`p-1`$. A cyclic group of even order has a unique element of order $`2`$, and in this group it is $`-1`$. The orders that occur are exactly the divisors of $`p-1`$ (Theorem, Registry 67). □

This is not special to the seven anchors. The through-line with the fibre involution of $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ is the same $`-1`$; that identification is still Logged (two constructions).

**Refuted 7.16.** The claim that $`71\mid y`$ occurs only at $`n=13`$ (in $`4\le n\le 23`$). Computation 2.9: it holds at $`n=13`$ and at every $`n`$ with $`17\le n\le 23`$, and fails at $`14,15,16`$. The equivalence $`71\mid y\Leftrightarrow x\equiv \pm1\pmod{71}`$ (Proposition 2.5) stands; uniqueness does not. Proposition 43.7 explains the whole pattern: $`71\mid y`$ exactly when the rank of 71 divides the conductor index (Correction 43.8(3): the sign was given as $`+`$ only).

**Remark 7.17 (Open (2) of the master, restated).** The NMC flags on $`\{11,23,43,167\}`$ are $`(c)`$-only by evaluation of (a)(b)(c). The flags on $`41`$ are none of (a)(b)(c), by evaluation. Those are Computational Results (Registry 120), not open. What remains open is a *map* from $`\mathbb{Z}/5040\mathbb{Z}`$ to those flags. Direct evaluation is not that map.

---

---

## 8. Status

**Proved (infinite, elementary).** Proposition 2.0, 2.0.2, Theorem 2.1 ($`n\ge2`$), Proposition 3.1 and Theorem 4.1 ($`n\ge3`$; 43.2, 43.3), Lemma 5.1 as corrected (43.4), Propositions 1.7, 1.8, 2.5, 6.1 and 6.5 (every $`n`$; 43.3), 6.3, 7.1, 7.7, 7.8, 7.13 as corrected (43.5), 7.14, 7.15, 7.18, 7.23, 7.24, 7.25, 7.26, 7.29, 7.32, 9.1.1, 43.7, 43.9.

**Proved (finite).** Corollary 4.3: no Brocard solution for $`8 \le n \le 14`$. Types A, B and C empty on $`8\le n\le 10^{15}`$ (7.13 with Epstein–Glickman; Correction 43.5: this listed A and B only). $`k=3`$ empty on $`8\le n\le 32`$ (7.28). $`k=4`$ empty on $`8\le n\le 20`$ (7.30). All rows of Censuses 2.2, 4.2, 5.3, 6.2, 7.2. Computation 9.1.5. $`\lambda(n!)=12`$ only at $`n=6,7`$ among $`n\le 12`$.

**Not proved.** Brocard–Ramanujan for $`n > 10^{15}`$: Open 7.3, restated in 43.5, with necessary conditions $`k\le n+1`$ and $`v\mid S_n`$ (7.13, 7.18); not reduced to Type C. A map from $`\lambda(5040)=12`$ to cell offset $`12`$. A map from Leech rank $`24`$ to conductor $`k`$. (The reason that $`x\equiv 1\pmod{71}`$ at $`n=13`$ is now Proposition 43.7.) A map from $`7!`$ to NMC flags (7.17). (Registry 158 is closed by the master's Correction 20.2.)

**Refuted this pass.** $`71\mid y`$ unique to $`n=13`$ (7.16). $`\lambda=12`$ as the cause of $`\varphi(7!)=\lvert W(F_4)\rvert`$ (7.14).

**Not a proof ingredient.** Class numbers of $`\mathbb{Q}(\sqrt{K_n})`$. Dirichlet’s formula applied to $`D=n!`$. The incorrect lifting $`\nu_2(V_k)=\nu_2(k)+\nu_2(V_\tau)`$. The claim that Lemma 5.1 removes $`k=2`$ for $`n \ge 8`$. Degree/radian substitutions. Digit length of Pell $`y`$. Replacing $`1008`$ by $`1080`$. Identifying cond $`k`$ with adic $`k`$. Mapping Type C to Luca–Dabrowski or to Berend–Harmse for a $`k`$-dependent polynomial (Remarks 7.10–7.11).

---

## 9. Identities on 5040 used by the instrument

These are definitions or direct computations, not Brocard lemmas.

**Identity 9.1.** $`7! = 5040 = 2^4\cdot 3^2\cdot 5\cdot 7`$. $`\varphi(5040)=1152`$. $`\lambda(5040)=12`$. $`5040 = 16\cdot 9\cdot 5\cdot 7`$ (pairwise coprime). By CRT,

```math
\mathbb{Z}/5040\mathbb{Z} \cong \mathbb{Z}/16\mathbb{Z} \times \mathbb{Z}/9\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z} \times \mathbb{Z}/7\mathbb{Z}.
```

Carmichael $`\lambda`$ is the exponent of $`(\mathbb{Z}/n\mathbb{Z})^\times`$: $`\lambda(p^k)=\varphi(p^k)`$ except $`\lambda(2^k)=2^{k-2}`$ for $`k\ge 3`$, and $`\lambda`$ of a product is the lcm of the pieces. Thus

```math
\lambda(5040)=\mathrm{lcm}\bigl(\lambda(16),\lambda(9),\lambda(5),\lambda(7)\bigr)=\mathrm{lcm}(4,6,4,6)=12.
```

Every $`a`$ coprime to $`5040`$ satisfies $`a^{12}\equiv 1\pmod{5040}`$. Distinct from Carmichael *numbers* (composite $`n`$ with $`\lambda(n)\mid n-1`$).

**Proposition 9.1.1.** If $`n\mid 5040`$ then $`\lambda(n)\mid 12`$. If $`2^5\mid n`$ then $`8\mid\lambda(n)`$. If $`3^3\mid n`$ then $`18\mid\lambda(n)`$.

*Proof.* $`\lambda`$ of a divisor divides $`\lambda`$ of the integer for this prime-power shape, or directly: the prime-power parts of $`n`$ are among $`2^{\le 4},3^{\le 2},5,7`$, whose $`\lambda`$-values divide $`4`$ or $`6`$. For $`2^5`$, $`\lambda(32)=8`$. For $`3^3`$, $`\lambda(27)=18`$. □

Hence $`\lambda(720)=\lambda(1008)=\lambda(2520)=\lambda(5040)=12`$, while $`\lambda(1440)=24`$ ($`2^5\mid 1440=S_{12}`$) and $`\lambda(1080)=36`$ ($`3^3\mid 1080`$, and $`1080\nmid 5040`$).

**Computation 9.1.2.** $`\lambda(n!)=12`$ if and only if $`n=6`$ or $`n=7`$, among $`1\le n\le 12`$. At $`n=8`$, $`\nu_2(8!)=7`$, so $`\lambda(2^7)=32`$ and $`\lambda(8!)=96`$. The exponent $`12`$ on the torus is therefore last at $`7!`$.

**Correction 9.1.3.** Registry 157 of the master file states $`\lambda(720720)=5!=120`$. Directly: $`720720=2^4\cdot 3^2\cdot 5\cdot 7\cdot 11\cdot 13=7!\cdot 11\cdot 13`$, so $`\lambda(720720)=\mathrm{lcm}(12,10,12)=60`$. Also $`\lambda(9017)=\lambda(71\cdot 127)=\mathrm{lcm}(70,126)=630=7!/8`$, which is correct.

**Identity 9.1.4.** $`71^2\equiv 1\pmod{5040}`$, so the order of $`71`$ in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ is $`2`$, which divides $`\lambda(5040)=12`$. The order of $`127`$ is $`4`$. The units $`11,13,17,19,23,29,37,43`$ have order $`12`$ (maximal).

**Identity 9.2.** $`71^2 = 5041 = 5040+1`$.

**Identity 9.3 (71-walk).** On any identification of $`\mathbb{Z}/5040\mathbb{Z}`$ with a $`w\times h`$ rectangle, $`wh=5040`$, the walk of 71 steps of residue-stride 71 has total displacement $`71^2 \equiv 1 \pmod{5040}`$.

**Identity 9.4 (sandwich).** $`p`$ is a sandwich prime of $`N`$ when $`p-1 \mid N`$ and $`p+1 \mid N`$. For $`N=5040`$:

```math
S(5040) = \{2,3,5,7,11,13,17,19,29,41,71\}.
```

Equivalently, odd $`p`$ is sandwich of $`N`$ iff $`(p^2-1)/2 \mid N`$ (since $`\gcd(p-1,p+1)=2`$). If $`d\mid N`$ then $`S(d)\subseteq S(N)`$.

**Computation 9.4.1 (sandwich × NMC × richness).** On $`S(5040)`$, with richness excluding partitions and base-10 kinds:

| $`p`$ | $`R`$ | NMC | job |
|--:|--:|---|---|
| 5 | 36 | abc | triple |
| 7 | 36 | abc | triple |
| 3 | 33 | abc | triple |
| 17 | 31 | abc | triple, only cell among the nine triples |
| 13 | 29 | abc | triple |
| 11 | 28 | c | W-only |
| 2 | 25 | ab | form+M |
| 19 | 24 | abc | triple |
| 29 | 20 | — | silent |
| 41 | 19 | — | silent, hub |
| 71 | 16 | — | silent, Brocard |

$`S(5040)\subseteq\{\text{supersingular primes}\}`$. The four supersingular primes missing from $`S(5040)`$ are $`23,31,47,59`$. Silent sandwich primes: $`\{29,41,71\}`$. NMC triples in $`S(5040)`$: $`\{3,5,7,13,17,19\}`$; the other triples $`31,61,127`$ fail $`(p^2-1)/2\mid 5040`$ (for $`31`$, $`(31^2-1)/2=480=2^5\cdot 3\cdot 5`$, and $`\nu_2(5040)=4`$). $`17\in S(5040)`$ and $`S(720)`$ but $`17\notin S(2520)`$, because $`144\mid 5040`$, $`144\mid 720`$, $`144\nmid 2520`$. New sandwich primes at $`11\cdot 7!=55440`$: $`23,43,89`$. At $`11\cdot 13\cdot 7!=720720`$: those plus $`79,131,181`$.

**Computation 9.4.2 ($`x^2-y^2=5040`$).** Write $`N=x^2-y^2=(x-y)(x+y)`$. For $`N=5040`$, both factors even (odd divisors pair with an odd cofactor of odd $`N`$ only). Eighteen solutions $`x>y\ge 0`$:

| $`x`$ | $`y`$ | $`d=x-y`$ | $`e=x+y`$ | class |
|--:|--:|--:|--:|---|
| 71 | 1 | 70 | 72 | unit-prime |
| 72 | 12 | 60 | 84 | composite |
| 73 | 17 | 56 | 90 | prime-prime |
| 81 | 39 | 42 | 120 | composite |
| 83 | 43 | 40 | 126 | prime-prime |
| 88 | 52 | 36 | 140 | composite |
| 99 | 69 | 30 | 168 | composite |
| 104 | 76 | 28 | 180 | composite |
| 117 | 93 | 24 | 210 | composite |
| 136 | 116 | 20 | 252 | composite |
| 149 | 131 | 18 | 280 | prime-prime |
| 187 | 173 | 14 | 360 | composite-prime |
| 216 | 204 | 12 | 420 | composite |
| 257 | 247 | 10 | 504 | prime-composite ($`257=F_3`$) |
| 319 | 311 | 8 | 630 | composite-prime |
| 423 | 417 | 6 | 840 | composite |
| 632 | 628 | 4 | 1260 | composite |
| 1261 | 1259 | 2 | 2520 | composite-prime |

Unique unit-prime: Brocard $`71^2-1=5040`$, so $`\times 71`$ is an involution on $`\mathbb{Z}/5040\mathbb{Z}`$. Prime-prime rows, three: $`(73,17)`$, $`(83,43)`$, $`(149,131)`$. The 73-cutoff note recorded only the first; $`73^2\equiv 17^2\pmod{5040}`$ (not an involution). $`83`$ is the Sophie Germain image of $`41`$; $`43`$ is the Heegner disc attached to $`11`$. $`x`$ prime also at $`257=2^8+1`$, with $`y=247=13\cdot 19`$. The even-even divisor count is $`36`$, hence $`18`$ pairs.

**Computation 9.24 (sum of first $`\varphi(5040)`$ primes).** $`\varphi(5040)=1152`$. The 1152nd prime is $`9311`$. The sum of the first 1152 primes is
```math
4994061 = 3\cdot 29\cdot 137\cdot 419.
```
Recorded in Plato_5040 (Drive `09`). Regenerated here.

**Computation 9.25 (factorial offset channels, $`7\le n\le 16`$).** For $`n\ge 7`$, $`n!\equiv 0\pmod{210}`$, so $`n!+k`$ is composite whenever $`\gcd(k,210)>1`$ and $`|n!+k|`$ exceeds that factor (Dec 28 Theorems 1 and 3: Wilson on the primorial). Coprime offsets with at least one prime in $`7\le n\le 16`$:

| $`k`$ | $`n`$ with $`n!+k`$ prime |
|--:|---|
| 181 | 9, 13 |
| 187 | 7, 8, 9, 10 |
| 191 | 7, 10, 11, 12 |
| 193 | 7, 12, 14 |
| 197 | 7, 12, 16 |
| 199 | 8, 13, 16 |
| 209 | 8 |
| 211 | 8, 11 |
| −199 | 11, 14 |

Digital root of $`n!+k`$ equals digital root of $`k`$ for $`n\ge 7`$ because $`7!\equiv 0\pmod 9`$. That is residue arithmetic, not a new lock. Drive listed further $`n`$ (e.g. $`96`$ for $`+199`$, $`74`$ for $`-199`$); those lie past this census.

**Correction 9.26 (53 in a 14-residue set).** Drive `09` (“Framework Findings”) isolates $`\{13,19,37,53,67,79,97,109,127,139,157,169,187,199\}`$ and notes that only $`53`$ satisfies $`\gcd(2r+1,210)=1`$. Thirteen of those fourteen residues are $`\equiv 1\pmod 6`$; for such $`r>3`$, $`2r+1\equiv 3\pmod 6`$ is divisible by $`3`$. The uniqueness is the selection of the set. Among all $`\varphi(210)=48`$ coprime residues, fifteen are Sophie-coprime: $`11,23,29,41,53,71,83,89,113,131,149,173,179,191,209`$. That list includes the cell $`\{41,53,71,83\}`$.

**Remark 9.27 (digital roots of primes).** Every prime $`p>3`$ has digital root in $`\{1,2,4,5,7,8\}`$. Equivalently $`p\not\equiv 0\pmod 3`$. Binary-insertion experiments in Drive `09` that report DR $`6`$ and $`9`$ “extinct” on 140598 primes are this fact; the uniform-12.5% null is the wrong baseline.

**Identity 9.5 (cells).** Offsets $`\{0,12,30,42\}`$ from the four Euler-polynomial corners give the quadruples

```math
\begin{align*}
(11,23,41,53),&\quad
(17,29,47,59),\\
(29,41,59,71),&\quad
(41,53,71,83).
\end{align*}
```

Hub $`41`$. These are prime by direct check. Heegner discs of class number 1 among them: $`11 \mapsto -43`$, $`17 \mapsto -67`$, $`41 \mapsto -163`$.

**Identity 9.6.** Operators used as CRT labels (not theorems): $`w=1361 \equiv (1,2,1,3) \pmod{(16,9,5,7)}`$, order 6 in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$.

```math
t_0=4159 \equiv (15,1,4,1)\pmod{(16,9,5,7)}.
```

Identities (direct):

```math
4159 = 2^{12}+2^6-1 = \frac{M_7+M_{13}}{2} = \frac{127+8191}{2} = 28\cdot144+127 = N(57,13).
```

$`4159 \equiv 127 \pmod{1008}`$. $`4159`$ is prime, twin with $`4157`$, triplet $`(4153,4157,4159)`$. $`4159 \equiv 3 \pmod 4`$ (inert in $`\mathbb{Z}[i]`$), $`4159 \equiv 1 \pmod 3`$ (not an Eisenstein prime). Not Mersenne: $`4159+1=2^6\cdot 65`$. Binary $`1\,0^6\,1^6`$. Cunningham type 2: $`2\cdot4159-1=8317`$ prime.

**Identity 9.7 (Cayley).** For any integers $`a,b,n`$ with $`n>0`$,

```math
(n-a)(n-b) \equiv ab \pmod n.
```

The multiplication table of $`\mathbb{Z}/n\mathbb{Z}`$ is invariant under $`180^\circ`$ rotation about the centre. This is the identity drawn as the “vortex” in the Matrices view. It holds for every $`n`$, independent of primality.

**Identity 9.8.** Euler polynomial $`n^2+n+41`$ is prime for $`0 \le n \le 39`$. Direct check; classical.

**Computation 9.1.5 (unit-order census).** On $`(\mathbb{Z}/5040\mathbb{Z})^\times`$, $`\varphi=1152`$ units, orders dividing $`12`$:

| order | 1 | 2 | 3 | 4 | 6 | 12 |
|--:|--:|--:|--:|--:|--:|--:|
| count | 1 | 31 | 8 | 96 | 248 | 768 |

The $`768`$ units of order $`12`$ include $`11,13,17,19,23,29,37,43`$ (Registry 157, verified). Order of $`71`$ is $`2`$; of $`127`$ is $`4`$.

**Identity 9.9 (CRT midpoint).** Let $`m`$ be even, $`M`$ odd, $`\gcd(m,M)=1`$, $`N=mM`$. The unique class with $`x\equiv m/2\pmod m`$ and $`x\equiv 0\pmod M`$ is $`x\equiv N/2\pmod N`$. Instance: $`m=16`$, $`M=315=9\cdot5\cdot7`$, $`N=5040`$, $`x=2520=7!/2`$.

**Identity 9.10 (Leech kissing, cited).** Conway: the Leech lattice has $`196560`$ minima, and $`196560=39\cdot 7!=3\cdot 13\cdot 5040`$ (master Registry 26 / 30). Rank $`24`$. This identity puts $`13`$ next to $`24`$ and $`7!`$. It does not identify adic $`k=16`$ or cond $`k=48`$ with Leech rank.

**Identity 9.11 ($`1001`$, two jobs).** $`F_{13}=7\cdot 11\cdot 13=1001`$ is A055773, algebraic (Proposition 1.8). Independently, $`1001\mid b^6-1`$ holds at $`b=10`$ and fails for $`b=2,\ldots,6`$ (master T7). Same integer, two rings. The second job is base $`10`$; the first is not.

**Identity 9.12.** In $`(\mathbb{Z}/71\mathbb{Z})^\times`$: $`\mathrm{ord}(16)=35=\varphi(71)/2`$, $`16^{-1}=40`$; $`\mathrm{ord}(70)=2`$ because $`70\equiv -1`$. These are order computations, not maps onto $`\lambda(5040)=12`$.

**Identity 9.13 (Goldberg).** $`T(m,n)=m^2+mn+n^2`$. $`T(12,6)=252`$, $`V=20T=5040`$. Direct.

**Identity 9.14 ($`12^2`$ and base 12).** $`\nu_{12}(7!)=2`$, so $`12^2\mid 5040`$ and $`12^3\nmid 5040`$. Hence $`5040=35\cdot 144`$ with $`35=6^2-1`$. For any $`N`$ divisible by 4,
```math
\bigl(\tfrac{N}{2}-1\bigr)^2\equiv 1\pmod N.
```
At $`N=144=12^2`$, this is $`71^2\equiv 1\pmod{144}`$, and $`71=12^2/2-1`$. Then $`71^2-1=35\cdot 144=5040`$, which is Brocard at $`n=7`$. Place notation in base 12 is the same statement:
```math
35=2\mathrm{B}_{12},\quad 71=5\mathrm{B}_{12},\quad 5040=2\mathrm{B}00_{12},\quad 5041=2\mathrm{B}01_{12},
```
because $`35\equiv 71\equiv -1\pmod{12}`$ (digit $`\mathrm{B}=11`$) and two trailing zeros are $`\nu_{12}=2`$. Binary-coded duodecimal is a 4-bit encoding of those digits (packed values $`91`$, $`11008`$, $`11009`$); it is not an element of $`\mathbb{Z}/5040\mathbb{Z}`$.

The same trailing zeros occur at $`n=6`$: $`\nu_{12}(6!)=2`$, $`720=500_{12}`$, but $`720+1=721`$ is not square. Trailing zeros in base 12 do not close Brocard. Digit $`\mathrm{B}=11=(2^5+1)/3`$ is Wagstaff because eleven is Wagstaff, and base 12 writes eleven as one digit. Euclid–Euler even perfect $`6`$ and $`28`$ divide $`7!`$ because $`p=2,3`$ Mersenne factors sit in $`7!`$; $`496=16\cdot 31`$ does not. None of these is a map from Mersenne/Wagstaff onto the unit $`71+\sqrt{5040}`$.

**Identity 9.15 (Wagstaff/Mersenne pair).** For odd $`p`$, $`W_p=(2^p+1)/3=J_p`$ (Jacobsthal) and $`M_p=2^p-1=j_p`$ (Jacobsthal–Lucas). Then $`3W_p-2=M_p`$ and $`\gcd(M_p,W_p)=1`$ except the improper $`3=M_2=W_3`$. Fermat $`F_n=2^{2^n}+1`$ has even exponent for $`n\ge 1`$ and is not this $`+1`$ track. Euclid–Euler: $`\frac{(3W_p-1)(3W_p-2)}{2}=2^{p-1}(2^p-1)`$, even perfect iff $`M_p`$ is prime.

**Identity 9.16 (four residues).** For every odd $`p`$, $`M_p\bmod 5040`$ depends only on $`p\bmod 12`$:
```math
\begin{align*}
p\equiv 1\pmod{12}&\colon& 3151,\\
p\equiv 5\pmod{12}&\colon& 31,\\
p\equiv 7\pmod{12}&\colon& 127,\\
p\equiv 11\pmod{12}&\colon& 2047.
\end{align*}
```
These are $`M_{13},M_5,M_7,M_{11}`$ as residues, prime or composite. Not a primality test. Only $`M_2=3`$ and $`M_3=7`$ divide $`5040`$.

**Census 9.17 (NMC, cited).** If-two-then-three (A107360): known triples $`3,5,7,13,17,19,31,61,127`$. $`17`$ is the only cell among them. $`11`$-ray is W-only; $`41,71`$ silent. $`89`$ is M-only. $`167=\mathrm{SG}^2(41)`$ is a Wagstaff exponent, not merged. $`31`$ is the only new sandwich prime at $`2\cdot 7!`$. Not a $`7!`$ theorem.

**Identity 9.18 (Pisano).** $`\pi(5040)=240`$. Fixed points $`\{24,120,600,3000\}=24\cdot 5^k`$ (Registry 41–42).

**Identity 9.19 (period spectrum).** For prime $`p`$, $`\{\mathrm{ord}_p(b):\gcd(b,p)=1\}=\{d:d\mid p-1\}`$ (Registry 67). Anchors $`\{11,17,29,41,53,71,83\}`$ all have $`p\equiv 2\pmod 3`$, so $`3\nmid(p-1)`$ (Registry 69).

**Identity 9.20 (admissible box / Carmichael 561).** Twin-admissible count at $`5040`$ is $`360=8\cdot 3\cdot 3\cdot 5`$ (Registry 14). $`5040/9+1=561=3\cdot 11\cdot 17`$ is the unique Carmichael number of the form $`d+1`$ among the $`60`$ divisors of $`5040`$ (Registry 98, Logged).

**Identity 9.21 (Goldberg $`\mathrm{GP}(12,6)`$).** Icosahedral Goldberg: $`T=m^2+mn+n^2`$, $`V=20T`$, $`E=30T`$, $`F=10T+2`$ ($`12`$ pentagons, $`10(T-1)`$ hexagons). Dual geodesic: $`V^*=F`$, $`F^*=V`$ triangles. At $`(m,n)=(12,6)`$:
```math
T=252,\quad V=5040,\quad E=7560,\quad F=2522=12+2510.
```
Euler $`V-E+F=2`$. The pair $`(12,6)`$ is the unique representation of $`252`$ as $`a^2+ab+b^2`$ with $`a\ge b\ge 0`$; $`\mathrm{GP}(6,12)`$ is the enantiomorph. It is the $`6`$-scale of $`\mathrm{GP}(2,1)`$, because $`T(2,1)=7`$ and $`T(km,kn)=k^2T(m,n)`$. Equivalently $`7!=6!\cdot 7=20\cdot 6^2\cdot T(2,1)`$. $`5!`$ is not an icosahedral Goldberg vertex count ($`T=6`$ is not an Eisenstein norm). Octahedral $`V=8T=5040`$ would need $`T=630`$, which has a prime $`5\equiv 2\pmod 3`$ to odd valuation, so no representation. Correction 129: $`F=2522`$, not $`5042`$. Companion norms (Registry 133–134), not maps: $`127=T(6,7)`$, $`1008=T(24,12)=4T(12,6)`$. The torus walk of Theorem 107 is $`\mathbb{Z}/W\times\mathbb{Z}/H`$ with $`WH=5040`$, independent of the pentagon/hexagon mesh.

**Identity 9.22 (geodesic dual).** The geodesic icosahedron $`\{3,5+\}_{m,n}`$ is the dual of $`\mathrm{GP}(m,n)=\{5+,3\}_{m,n}`$ (Goldberg 1937; Caspar–Klug $`T`$-number; Conway). Faces $`\leftrightarrow`$ vertices; edges shared, $`E=30T`$. All geodesic faces are triangles. Exactly $`12`$ geodesic vertices have valence $`5`$, the rest valence $`6`$. Class I ($`n=0`$) is Fuller’s $`\nu=m`$ frequency ($`T=m^2`$). Class II is $`m=n`$. Class III ($`m\neq n`$, $`n>0`$) is chiral. $`\mathrm{GP}(12,6)`$ is Class III, not a $`12`$-frequency dome ($`\{3,5+\}_{12,0}`$ has $`T=144`$).

At $`(12,6)`$: geodesic $`V^*=2522=12+2510`$, $`F^*=5040`$ triangles. Equivalently $`V^*=10T+2=7!/2+2=2520+2`$, where $`2520=7!/2`$ is Identity 9.9 and the $`+2`$ is Euler. Dual of dual returns $`\mathrm{GP}(12,6)`$. Truncation of the geodesic is the Goldberg; kis of the Goldberg is a geodesic (generally a different $`T`$). No map from the $`71`$-walk torus to this spherical mesh is claimed.

---

## 14. Archive map (Master 10 and 11)

Master 10 (20 Aug 2026) is entries 1–105. Master 11 (11 Sep 2026) keeps those and adds 106–159. Statuses in those files are the record. This explorer regenerates the $`\mathbb{Z}`$ layer; it does not recompute Golay/Leech/octonion certificates.

| Cluster | Entries | Explorer | Grade |
|---|---|---|---|
| Cells, SG, totient, CRT, sandwich, 71-walk, Goldberg, $`t_0`$ | 3–5, 8–11, 71, 74–75, 106–113, 129–134 | Cells, Lattice, Lab, Ring | Theorem / Computational |
| Heegner split, Euler-11 spine | 17, 114, 127 | Cells, NMC, Lab | Computational |
| Mersenne / Wagstaff / NMC / Jacobsthal | 112, 118–121, 144–154 | NMC | Computational + Cited |
| Period spectrum, base 2 | 67–70 | Lab | Theorem (67) / Computational |
| Pisano | 41–43 | Lab | Computational |
| Twin-admissible 360; Carmichael 561 | 14–15, 98 | Lab | Theorem / Logged |
| Sandwich $`S(5040)`$; split vs NMC; $`x^2-y^2=5040`$ | 9.4, 9.4.1, 9.4.2 | NMC / Brocard / Lab | Identity / Census |
| $`\sum_{i\le 1152} p_i`$; $`n!+k`$ channels; DR of primes | 9.24–9.27 | Lab / Briefing Archive | Census / Correction |
| $`n!`$ Brocard–Pell | 74, 87, 90–91; Supplement 12 | Brocard | Theorem on $`4\le n\le 14`$; infinite case open |
| Named families, richness | — | Kinds | Instrument, not a theorem |
| $`\varphi(5040)=\lvert W(F_4)\rvert=1152`$ | 10, 158–159 | Ring / Lab | Integer identity; groups not isomorphic (master, Correction 20.2) |
| Golay, Steiner, Leech, octavian $`E_8`$, MOG, transfer | 18–32, 44–55, 63–66 | **not in explorer**; regenerated in master Supplements 19–23 | Master 10 certificates; Golay standard 22.1; $`H\cong2{\cdot}A_8`$ 23.1 |
| Supersingular / Ogg / $`j(-163)`$ | 33–39, 48–50, 89, 122–123 | Inspector tags; not a moonshine proof | Cited / Logged |
| Refuted (kept on file) | 2, 6, 40, 50, 51, 65, 85, 93–96, 105, 124 | not promoted | Refuted |
| Logged, no map | 1, 36, 58, 70, 80, 87, 97–101, 122–125 | shown as Logged where they appear | Logged |

Correction to Registry 157: $`\lambda(720720)=60`$, not $`5!=120`$.

---

## 10. Classification instrument

The explorer attaches named prime families to an integer (91 families in `prime-kinds.ts`). Richness is the count of *intrinsic* families, excluding:

- residue partitions that split the odd primes evenly ($`4k\pm 1`$, $`3k+2`$);
- with an optional toggle, purely decimal properties (emirp, palindrome, truncatable), tagged base 10.

This is a lookup and a counting function. It is not a theorem about the distribution of primes and does not enter §§1–8.

Worked point: $`71`$ is prime, Brocard $`m`$, Chen, Eisenstein, Gaussian, lucky, Pillai, Ramanujan, safe (Sophie parent $`35`$ is not prime — $`71`$ is not Sophie Germain), sandwich of $`5040`$, supersingular, in cells $`29`$ and $`41`$. It is not a sexy prime ($`71\pm 6 = 65, 77`$, both composite).

---

## 11. What this document is not

- Not a substitute for the master reference `RECORD-PART-1-FOUNDATIONS.tex`.
- Not a proof of Brocard–Ramanujan for all $`n \ge 8`$.
- Not a derivation of physical constants.
- Not an assertion that high classification-richness detects a generative process.

Verified infinite statements are Theorems 2.1, 4.1 (with Proposition 3.1, proved in 43.2), Lemma 5.1 as corrected (43.4), Propositions 6.1 (every order, 43.3), 6.3, 7.1. Everything in §§1–8 that is labelled Census is a finite exact computation.

---

## 12. File map (kernel)

```
src/lib/framework/brocard-field.ts        CF, Pell, kernels, V_k, 2-adic, kernelStep
src/lib/framework/brocard-field.test.ts   Theorems 2.1, 4.1, Lemma 5.1, A055204, Prop 2.5
src/lib/framework/arith.ts                φ, λ, CRT, Legendre ν_p, sandwich
src/lib/framework/arith.test.ts           λ(5040)=12, λ(720720)=60, Legendre parity
src/lib/framework/lll.ts                  LLL / integer relations (dim 2 = Gauss)
src/lib/framework/catalog.ts              5040 constants
src/lib/framework/prime-kinds.ts          named families
src/lib/framework/inspect.ts              integer notes
src/components/explorer/brocard-lab.tsx   census UI
src/components/explorer/lab-bench.tsx     λ, Legendre, CRT, LLL, Goldberg, order
```

All factorial identities above are regenerated by `brocardRow(n)`, not stored as literals except class numbers.

---

## 13. Session record (2026-09-17/18)

Master file `RECORD-PART-1-FOUNDATIONS.tex` is a $`\mathbb{Z}/5040\mathbb{Z}`$ document. This lemma file is the $`n!`$ supplement. Reduce-mod-$`5040`$ sees only $`n=7`$. Until a generating map is written, they stay two documents.

**Theorems added this session (not in the master).** Pell dictionary (2.1). Kernel recurrence (1.7). Square-free part $`K_n=`$ A055204 (1.8). Legendre parity $`\Leftrightarrow p\mid K_n`$ (1.2). Wall $`V_k=S_n`$ (4.1). $`Z`$-quadratic (5.1), a tautology with Brocard. Divisibility lemma (2.5). $`\lambda`$-family (9.1.1). $`n=7`$ unit identity (3.2).

**Finite censuses.** No Brocard for $`8\le n\le 14`$. $`\lambda(n!)=12`$ only at $`n=6,7`$. Unit orders on $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ (9.1.5). Kernel $`F_n,L_n`$ through $`n=16`$. Adic versus conductor $`k`$ through $`n=14`$.

**Correction to the master.** Registry 157: $`\lambda(55440)=\lambda(720720)=60`$ is true; $`60=5!`$ is false ($`60=5!/2`$). $`\lambda(9017)=630=7!/8`$ stands. Brocard search bound in Registry 87 is $`10^9`$; literature is $`10^{15}`$ (briefing §2). Theorem 2.1’s earlier fourth equivalent (bare period 2) is Correction 2.1.1.

**Logged, not promoted** (same grade as the master). Digit length $`127`$ of $`y`$ at $`n=13`$. $`71\mid y`$ at $`n=13`$ as a special $`n`$ (the equivalence $`71\mid y\Leftrightarrow x\equiv 1\pmod{71}`$ is proved; the landing is not). Cell offset $`12`$ versus $`\lambda=12`$. Leech $`196560=3\cdot13\cdot 7!`$ versus cond $`k=48`$. $`\varphi(5040)=|W(F_4)|`$ (Registry 158). Coxeter $`h(F_4)=12`$ versus $`\lambda=12`$. $`1001\mid 10^6-1`$ (T7) versus $`F_{13}=1001`$ (1.8): two jobs.

**Refuted as identifications.** Degree/radian substitution for $`S_n`$. Replacing the hex torus $`1008`$ by $`1080`$. Equating adic $`k=16`$ with the cell $`12`$-step. Equating cond $`k`$ with adic $`k`$. Treating $`4159`$ as Mersenne (Correction 81 stands). Four routes to $`71`$ growing a fifth: $`71+\sqrt{5040}=(6+\sqrt{35})^2`$ *is* Registry 74 in $`\mathbb{Q}(\sqrt{35})`$.

**Open, reduced not closed.** (1) Why the Brown partner of $`7!`$ is the largest supersingular prime. (2) A map from $`7!`$ to the NMC flags of the $`11`$-ray versus the silent $`41`$-hub (flags themselves are Registry 120). (3) Brocard for all $`n\ge 8`$: Open 7.3 is now Type C only (Proposition 7.13); Types A and B on $`8\le n\le 10^{15}`$ are empty. Not a proof for Type C.

**Instrument (this session, Lab / Brocard).** Carmichael $`\lambda`$ card with presets. Legendre $`\nu_p(n!)`$ table. Kernel sequence $`K,F,L`$ (A055204 / A055773). LLL integer-relation card (not a Brocard test). CRT reduced residues and the $`N/2`$ identity. Conductor versus adic column labels. Tests: `arith.test.ts` (λ, Legendre), `brocard-field.test.ts` (A055204, kernelStep, Prop 2.5). Independent check: `scripts/verify.gp` (PARI/GP) and `scripts/verify_pari.py` (stdlib Python).

---

## 15. PARI/GP verification

PARI/GP (Bordeaux, $`\ge 2.11`$) is the intended independent check. It is not installed in the explorer sandbox. Run locally:

```
gp -q scripts/verify.gp
```

A stdlib Python twin, `scripts/verify_pari.py`, regenerates the same census and exits 0. It was run 18 September 2026, 0 failures. Both files were missing from the working branch until October 2026, when they were restored; the twin now runs in CI (Supplement 42.7).

**Map (lemma $`\leftrightarrow`$ GP).**

| Lemma | GP | Notes |
|---|---|---|
| Brocard $`n!+1=m^2`$ | `issquare(n!+1)` | Exact. |
| $`K_n,S_n`$ | `core(n!, 1)` $`= [K,S]`$ | Square-free part, A055204. Not `rad`. |
| $`\nu_p(n!)`$ | `valuation(n!, p)` | Equals $`(n-s_p(n))/(p-1)`$. |
| Period of $`\sqrt{n!}`$ | integer $`(m,d,a)`$-loop | **Not** `contfrac(sqrt(n!))`. |
| Pell of $`\mathbb{Z}[\sqrt{N}]`$ | `u=quadunit(4*N); if(norm(u)<0,u=u^2)` | Disc of $`\mathbb{Z}[\sqrt{N}]`$ is $`4N`$ (Belabas, pari-users 18 Dec 2023). |
| $`\lambda(n)`$ | `lcm` of `znstar(n).cyc` | No built-in Carmichael. Not `eulerphi`. |
| $`\varphi(5040)`$ | `eulerphi(5040)` | 1152. |
| $`\mathrm{ord}_{5040}(71)`$ | `znorder(Mod(71,5040))` | 2. |
| CRT $`2520`$ | `chinese(Mod(8,16), Mod(0,315))` | Identity 9.9. |

**What not to call.**

1. `contfrac(sqrt(n!))` is a *floating* continued fraction. At $`n=13`$, $`y`$ has 127 digits; default precision is not a proof. Use `quadunit(4*n!)` or the integer CF in `verify.gp`.
2. `quadunit(K)` is the unit of the order of discriminant $`K`$ (or the maximal order when $`K`$ is a fundamental discriminant). For $`K=5\equiv 1\pmod 4`$ this is $`\varphi=(1+\sqrt5)/2`$, not the unit of $`\mathbb{Z}[\sqrt5]`$. The explorer uses $`\mathbb{Z}[\sqrt{K_n}]`$, discriminant $`4K_n`$: call `quadunit(4*K)`. Remark 3.3: `quadunit(20)` is $`2+\sqrt5=\varphi^3`$.
3. `bnfinit` / `quadclassunit` for class numbers assume GRH once $`D`$ is large. This document does not compute $`h(\mathbb{Q}(\sqrt{K}))`$ in-app; it cites OEIS A003649 for the small kernels. `qfbclassno` on a positive discriminant uses $`L(1,\chi)`$ and is the ordinary class number, not the narrow one.
4. `qfbsolve(Qfb(1,0,-N), 1)` solves a norm equation up to units; it is not simpler than `quadunit(4*N)` for Pell $`+1`$.

**Complexity.** `quadunit(D)` is $`\tilde O(\sqrt D)`$ via CF of the quadratic. For $`N=13!`$ one has $`D=4\cdot13!\approx 2.5\cdot 10^{10}`$, $`\sqrt D\sim 1.6\cdot 10^5`$, feasible. The Python twin computed the $`n=13`$ unit (127-digit $`y`$) in well under a second.

**Expected output (load-bearing).** `issquare` true only at $`n=4,5,7`$; those periods equal 2. `core(13!,1)=[3003,1440]`. `lambda(5040)=12`, `lambda(720720)=60`. Order counts on $`(\mathbb{Z}/5040\mathbb{Z})^\times`$: $`1,31,8,96,248,768`$. At $`n=13`$: $`y\equiv 0\pmod{71}`$, $`x\equiv 1\pmod{71}`$, $`x\equiv 1\pmod{1440}`$, $`\gcd(y,13!)=1`$, $`127\nmid y`$.

## 15. Supplement, 22 September 2026

Not a rewrite of Master 10 or Master 11. Those files stay the archive. The statements below are what the explorer now computes and Master 12 (18 September) did not record.

**Identity 15.1 (the exponent is already at $`7\#`$).** $`\lambda(210)=\lambda(720)=\lambda(5040)=12`$. Passing from $`7\#`$ to $`7!=7\#\times 24`$ raises the powers of $`2`$ and $`3`$ and does not raise the exponent:
```math
\lambda(5040)=\mathop{\mathrm{lcm}}\nolimits (\lambda(16),\lambda(9),\lambda(5),\lambda(7))=\mathop{\mathrm{lcm}}\nolimits (4,6)=4\cdot 3=12,
```
because $`\gcd(4,6)=2`$. The lane step $`12`$ and the exponent $`12`$ are the same integer. There is no map from units to cell offsets.

**Computation 15.2 (orders, extending 9.1.5).** The least unit of order $`12`$ is $`11`$. Also $`\mathop{\mathrm{ord}}\nolimits (83)=12`$. $`\mathop{\mathrm{ord}}\nolimits (41)=\mathop{\mathrm{ord}}\nolimits (1361)=6`$: both residues are $`1`$ on the $`C_4`$ gears (modulo $`16`$ and modulo $`5`$), so the factor $`4`$ in $`\mathop{\mathrm{lcm}}\nolimits (4,6)`$ is missing. $`\mathop{\mathrm{ord}}\nolimits (71)=2`$, hence $`71^2\equiv 1\pmod{5040}`$. A divisor of $`5040`$ satisfies $`\lambda=12`$ if and only if it is divisible by $`5`$ or $`16`$, and by $`7`$ or $`9`$: $`24`$ of the $`60`$ divisors.

**Identity 15.3 ($`w^3`$ and the fixed set).** $`w=1361`$ has order $`6`$. Then $`w^3=881\equiv -1\pmod 9`$, $`881\equiv -1\pmod 7`$, and $`881\equiv 1`$ modulo $`16`$ and modulo $`5`$. The fixed points of multiplication by $`w`$ on $`\mathbb{Z}/5040\mathbb{Z}`$ are exactly the multiples of $`63`$: $`80`$ residues. The nontrivial powers are $`1361,2641,881,4561,3281`$. The prime ones are $`1361,881,4561`$. Factorizations: $`2641=19\cdot 139`$, $`3281=17\cdot 193`$.

**Computation 15.4 (the gap $`12`$ is a diameter, not $`\lambda`$).** Gaps are unbounded: for $`n\ge 2`$ the integers $`n!+2,\ldots,n!+n`$ are composite. The liminf is a different claim. The left-to-right admissible fill of $`[0,12]`$ is exactly $`\{0,2,6,8,12\}`$, and $`H(5)=12`$. Maynard’s symmetric test function
```math
F=70\,P_1 P_2-49\,P_1^2-75\,P_2+83\,P_1-34
```
on the $`5`$-simplex has ratio $`\rho=1417255/708216=2+823/708216`$. The Elliott–Halberstam conjecture, at any level past $`1416432/1417255`$, puts two primes in this tuple for infinitely many $`n`$. Bombieri–Vinogradov, which is proved, reaches only levels below $`1/2`$, and that needs $`\rho>4`$, hence $`k=50`$ rather than $`k=5`$. $`\lambda`$ and $`w`$ do not evaluate $`\rho`$.

**Computation 15.5 (the cell does not beat $`240`$).** $`\{0,12,30,42\}`$ sits inside the greedy tuples of diameters $`42`$ ($`k=12`$), $`210`$ ($`k=44`$), and $`246`$ ($`k=50`$). At diameter $`240`$ that greedy set has $`48`$ points. It first reaches $`49`$ at diameter $`242`$. Keeping only the cell and appending after $`42`$ reaches $`49`$ at diameter $`284`$.

**Remark 15.6 ($`360`$ is not a sieve integral).** Twin-admissible residues modulo $`5040`$ number $`360=8\cdot 3\cdot 3\cdot 5`$, the product of the local counts modulo $`16,9,5,7`$. No Maynard weight is stored on those residues, and no integral is evaluated there. $`196560=39\cdot 7!`$ does not convert the Leech minima into sieve weights.

**Identity 15.7 (hexagonal, classical).** $`H_n=n(2n-1)`$ is never prime for $`n\ge 2`$. The centered hexagonal numbers $`3n(n-1)+1=n^3-(n-1)^3`$ sum to $`n^3`$; the prime values are the cuban primes. $`71`$ and $`83`$ are $`2\pmod 3`$, hence inert in the Eisenstein integers, and neither is centered hexagonal.

---

## 16. Supplement, 23 September 2026

Session ledger. Grades as in the master. Not merged into Master 11. The floor is restated at the end so the next pass does not start from the last picture.

**Refuted 16.1 (full-height lanes are the sieve).** On a grid whose width $`W`$ is divisible by $`6`$, a column $`x`$ is composite in every row once the entry exceeds $`3`$, if and only if $`\gcd(x,W)>1`$. For $`W=72`$ that is $`48`$ columns. The $`24`$ live columns are the residues coprime to $`6`$, and $`\varphi(72)=24`$. The repeating block dead, live, dead, dead, dead, live is the sieve of $`2`$ and $`3`$. A prime cannot fall inside a packed composite block, because the block is built only from composite cells. The eighteen $`5\times 5`$ squares seen before packing each crossed a $`3`$-wide lane; largest-first packing gives the lane the space, and those squares do not survive. Not a prime law.

**Computation 16.2 (pairs in the live classes, modulo $`72`$).** Up to $`10^6`$, $`\mathrm{li}(x)/24=3276`$ and the $`24`$ class counts run from $`3234`$ to $`3294`$ (mean $`3271`$). On the $`72\times 70`$ sheet the expectation is $`28.7`$ and the counts run from $`25`$ to $`32`$. Prime pairs at distance $`72g`$, to $`10^6`$, match the Hardy–Littlewood series $`\mathfrak{S}(\{0,72g\})`$:

| $`g`$ | distance | series | observed | predicted |
|---|---|---|---|---|
| $`1`$ | $`72`$ | $`2.641`$ | $`16443`$ | $`16490`$ |
| $`2`$ | $`144`$ | $`2.641`$ | $`16338`$ | $`16490`$ |
| $`3`$ | $`216`$ | $`2.641`$ | $`16431`$ | $`16490`$ |
| $`4`$ | $`288`$ | $`2.641`$ | $`16413`$ | $`16490`$ |
| $`5`$ | $`360`$ | $`3.521`$ | $`21838`$ | $`21987`$ |
| $`6`$ | $`432`$ | $`2.641`$ | $`16305`$ | $`16490`$ |

The jump at $`g=5`$ is $`(5-1)/(5-2)=4/3`$, because $`5\mid 360`$. A model that only uses $`3/\log n`$ misses it ($`18679`$ against $`16443`$ at $`g=1`$). The short vertical runs on the sheet are this series, read too low. Classical. Not a new bias.

**Logged 16.3 ($`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ under a square, then it stops).** For $`n\in\{8,16,24,32\}`$, $`\mathop{\mathrm{lcm}}\nolimits (1..n)=m^2-k^2`$ with $`k^2`$ the distance to the next square.

| $`n`$ | $`m`$ | $`k`$ | reading |
|---|---|---|---|
| $`8`$ | $`29`$ | $`1`$ | $`\mathop{\mathrm{lcm}}\nolimits (1..8)=840`$ |
| $`16`$ | $`849`$ | $`9`$ | $`849=840+9=3\cdot 283`$, and $`283`$ is prime |
| $`24`$ | $`73173`$ | $`243`$ | $`243=3^5`$, so the distance is $`3^{10}`$ |
| $`32`$ | $`12016803`$ | $`1203`$ | $`1203=3\cdot 401`$, and $`401`$ is prime |

The only step with a mechanism is $`8\to 16`$:
```math
(840+9)^2-9^2=840\cdot 858=\mathop{\mathrm{lcm}}\nolimits (1..16),\qquad 858=2\cdot 3\cdot 11\cdot 13.
```
At $`n=48`$ and $`n=64`$ the distance to the nearest square is not a square. Finite run. Not promoted. Why the pure power of $`3`$ breaks between $`24`$ and $`32`$ is open.

**Computation 16.4 (where $`849^2`$ sits).** $`849^2=720801=\mathop{\mathrm{lcm}}\nolimits (1..16)+81`$. Also $`720720=720\cdot 1001=72\cdot 10010`$ and $`10010=10\cdot 1001`$, so the row count $`10010`$ is the side $`1001`$ scaled by the choice of width $`72`$. On the $`720\times 1001`$ rectangle the block covers $`0`$ through $`720719`$; $`849^2`$ is the next row, column $`81`$. $`\gcd(81,720)=9`$, a dead column, because $`849^2=9\cdot 283^2`$. Same fact on width $`72`$: row $`10011`$, column $`9`$.

**Computation 16.5 (Registry 80, exact).** Primes below $`10^7`$ in the $`1152`$ classes coprime to $`5040`$: mean $`576.89`$, minimum $`537`$, maximum $`616`$, spread $`79`$. The seven anchors, off that mean:

| lane | count | off the mean | first prime |
|---|---|---|---|
| $`11`$ | $`603`$ | $`+26.1`$ | $`11`$ |
| $`71`$ | $`590`$ | $`+13.1`$ | $`71`$ |
| $`83`$ | $`584`$ | $`+7.1`$ | $`83`$ |
| $`41`$ | $`572`$ | $`-4.9`$ | $`41`$ |
| $`29`$ | $`567`$ | $`-9.9`$ | $`29`$ |
| $`53`$ | $`556`$ | $`-20.9`$ | $`53`$ |
| $`17`$ | $`552`$ | $`-24.9`$ | $`17`$ |

The lead group $`11,71,83`$ matches the master. The anchor spread is $`51`$, which is the master's "$`\sim 50`$". $`41`$ is only five under the mean. The latest class opens at $`75539`$ (residue $`4979`$). Counted here, a non-residue among $`\{3,5,7,16\}`$ (odd squares modulo $`16`$ are $`1`$ and $`9`$) averages $`1.98`$ on the top $`100`$ classes and $`1.83`$ on the bottom $`100`$. The master recorded $`2.08`$ and $`1.88`$; the direction agrees, and the figure depends on the character. Pearson correlation of that count with the class size is $`0.034`$ over all $`1152`$ classes and $`-0.09`$ on the seven anchors. The master's $`r=-0.49`$ was a different score and is not recomputed here.

$`83`$ is third and is not supersingular. $`11`$ is first and is not the Brown partner of $`7!`$. The race does not feed Open Problem 71. Logged census, sharpened. The open problem stays open.

**Correction 16.6 (the parenthetical in Computation 15.2).** $`41\equiv 9\pmod{16}`$, and $`9`$ has order $`2`$, not $`1`$. $`41\equiv 1\pmod 5`$ only. The idle order-$`4`$ clock is the mod-$`5`$ gear, not both. $`1361\equiv 1`$ modulo $`16`$ and modulo $`5`$. Both residues still have order $`6`$: an order-$`2`$ reading on the mod-$`16`$ clock adds no new prime to $`\mathop{\mathrm{lcm}}\nolimits (2,6,1,2)`$.

**Computation 16.7 (four clocks).** The order in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ is the lcm of the orders on the four gears. Readings $`(\mathrm{mod}\,16,\mathrm{mod}\,9,\mathrm{mod}\,5,\mathrm{mod}\,7)`$, then the order:

| residue | gears | order |
|---|---|---|
| $`11`$ | $`11/4,\ 2/6,\ 1/1,\ 4/3`$ | $`12`$ |
| $`17`$ | $`1/1,\ 8/2,\ 2/4,\ 3/6`$ | $`12`$ |
| $`29`$ | $`13/4,\ 2/6,\ 4/2,\ 1/1`$ | $`12`$ |
| $`41`$ | $`9/2,\ 5/6,\ 1/1,\ 6/2`$ | $`6`$ |
| $`53`$ | $`5/4,\ 8/2,\ 3/4,\ 4/3`$ | $`12`$ |
| $`71`$ | $`7/2,\ 8/2,\ 1/1,\ 1/1`$ | $`2`$ |
| $`83`$ | $`3/4,\ 2/6,\ 3/4,\ 6/2`$ | $`12`$ |
| $`w=1361`$ | $`1/1,\ 2/6,\ 1/1,\ 3/6`$ | $`6`$ |
| $`w^3=881`$ | $`1/1,\ 8/2,\ 1/1,\ 6/2`$ | $`2`$ |
| $`t_0=4159`$ | $`15/2,\ 1/1,\ 4/2,\ 1/1`$ | $`2`$ |
| $`-1=5039`$ | $`15/2,\ 8/2,\ 4/2,\ 6/2`$ | $`2`$ |

$`71`$ squares to $`1`$ on every clock, so $`71^2\equiv 1\pmod{5040}`$. Up to $`10^6`$, after removing $`2,3,5,7`$, the remaining $`78494`$ primes are flat across the legal residues modulo $`9`$, $`5`$, and $`7`$. On modulo $`16`$ the tilt is the ordinary one: residue $`1`$ is $`51`$ short of $`9812`$, and residues $`3`$ and $`15`$ are $`25`$ long. Not a framework deviation.

**Already computed, now pointed at from this ledger.** Lemke Oliver–Soundararajan hour offsets live in the CF lab and in `arith.test.ts`: offset $`0`$ is suppressed, and the three odd offsets exceed the two even ones. Classical, 2016. Identity 15.3, Computation 15.4, Computation 15.5, and Correction 9.1.3 ($`\lambda(720720)=60`$) stand.

**Still open.** (1) Why the Brown partner of $`7!`$ is the largest supersingular prime. The race is not a mechanism. (2) Why the stabilizer is required to contain $`-I`$. Uniqueness given that criterion is already proved. (3) A generating set for $`\mathrm{Co}_0`$ from two-constant maps. (4) Which of the $`1344`$ Fano dictionaries carries Wilson's basis. (5) A map from $`7!`$ to the NMC split between the $`11`$-ray and the silent $`41`$-hub. (6) Why the square distance in 16.3 stops being a pure power of $`3`$ between $`n=24`$ and $`n=32`$.

**Floor, for the next pass.** Four clocks, exponent $`12`$, $`1152`$ legal readings. Live columns are the sieve of $`2`$ and $`3`$. Pair counts are the Hardy–Littlewood series. Deviations still without a full reason: $`71^2=7!+1`$ as an Ogg fact; the cell offsets past Computation 15.5; the criterion $`-I`$; the lcm run in 16.3.

---

## 17. Supplement, 23 September 2026, floor ledger

Filed from the floor benches the same day. Each row was regenerated before it was written. Grades as in that ledger.

**Theorem 17.1 (seven-smooth neighbors, Størmer–Lehmer).** The primes $`p`$ with $`p^2-1`$ seven-smooth are exactly
```math
2,3,5,7,11,13,17,19,29,31,41,71,97,127,251,449,4801.
```
Lehmer’s form of Størmer’s theorem puts every consecutive $`\{2,3,5,7\}`$-smooth pair among the first $`M=4`$ solutions of the $`15`$ equations $`x^2-2qy^2=1`$, $`q`$ square-free and $`7`$-smooth, $`q\neq 2`$. An odd prime $`p`$ has $`p^2-1`$ seven-smooth exactly when $`p`$ equals such an $`x`$ and both $`(x\pm 1)/2`$ are $`7`$-smooth. That search, rerun here through `lehmerConsecutivePairs(7)`, returns these sixteen odd primes. The even prime is the check $`2^2-1=3`$.

**Identity 17.2.** $`S(5040)`$ is that list with prime powers capped by $`2^4\cdot 3^2\cdot 5\cdot 7`$:
```math
2,3,5,7,11,13,17,19,29,41,71.
```
The six that fail the cap are $`31`$ (excess $`2^5`$), $`97`$ (excess $`2^5\cdot 7^2`$), $`127`$ (excess $`2^7`$), $`251`$ (excess $`5^3`$), $`449`$ (excess $`2^6\cdot 5^2`$), $`4801`$ (excess $`2^6\cdot 5^2\cdot 7^4`$). Nothing outside the seventeen can be added by raising a power of $`2`$, $`3`$, $`5`$, or $`7`$: a higher power is still $`7`$-smooth, and every $`7`$-smooth neighbor is already on the list.

**Logged 17.3.** A named residue lies on the list only when the largest prime factor of $`p^2-1`$ allows it. Bound $`7`$ contains $`41`$ and $`71`$, and does not contain $`53`$, $`83`$, $`881`$, $`1361`$, or $`4159`$. Bound $`11`$ adds $`881`$. Bound $`13`$ adds $`53`$ and $`4159`$. The same factor sends $`83`$ to smoothness $`41`$ and $`1361`$ to smoothness $`227`$. No Pell search is required at those two bounds, and no map from the cell offsets is claimed.

**Correction 17.4 (of Computation 16.3).** The square distance from $`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ up to the next square is not a pure power of $`3`$. The sample $`n=8,16,24,32`$ read $`k=1,9,243,1203`$. On the full jump list the pure powers of $`3`$ are only $`n=8`$ ($`k=1`$), $`n=9`$ ($`k=9`$), $`n=16`$ ($`k=9`$), and $`n=23`$ ($`k=243`$). Other jumps where the distance is nevertheless a square: $`n=4,5`$ ($`k=2`$); $`n=11`$ ($`k=13`$); $`n=13`$ ($`k=29`$); $`n=17`$ ($`k=69=3\cdot 23`$); $`n=25`$ ($`k=181`$); $`n=27`$ ($`k=653`$); $`n=29`$ ($`k=1236=2^2\cdot 3\cdot 103`$); $`n=31`$ ($`k=1613`$); $`n=32`$ ($`k=1203=3\cdot 401`$). The $`8\to 16`$ shift by $`9`$ stands. The $`3`$-power reading was the sample. Open item (6) of Supplement 16 is retired.

**Census 17.5.** The square distance stops at $`n=36`$, through the limit $`n=4000`$. From $`n=37`$ through $`4000`$ it is not a square. $`\mathop{\mathrm{lcm}}\nolimits `$ is constant between prime powers, so $`n=33,34,35,36`$ repeat the gap at $`n=32`$, and $`37`$ is the first prime that moves it. This does not say the gap never returns past $`4000`$.

**Open 17.6.** Why the square distance stops is not identified. The stop at $`37`$ is a computed fact inside the limit. No local rule at the prime $`37`$ is claimed.

**Theorem 17.7.** Two primes in $`(n/2,n]`$ make the kernel $`K_n`$ composite. Such a prime has valuation $`1`$ in $`n!`$, so it divides $`K_n`$. Two of them divide the square-free kernel. A prime kernel can occur only for those $`n`$ where $`(n/2,n]`$ contains at most one prime, and even then only if every smaller valuation is even.

**Theorem 17.8.** $`K_n`$ is prime if and only if $`n\in\{2,6,10\}`$, with $`K_2=2`$, $`K_6=5`$, $`K_{10}=7`$. For $`n\ge 50`$, Nagura (1952) gives a prime in $`(x,6x/5)`$ whenever $`x\ge 25`$; at $`x=n/2`$ and at $`x=3n/5`$ the two primes are distinct and both lie in $`(n/2,n]`$. Nagura is cited, not reproved. For $`11\le n\le 49`$ the same count was checked by sieve: every such $`n`$ has two primes in the half-interval. Among $`n\le 10`$ the half-interval is thin only at $`1,2,4,6,10`$, and the valuations leave a prime kernel only at $`2,6,10`$.

**Theorem 17.9.** A prime $`x`$-coordinate of $`x^2-5040 y^2=1`$ can occur only at a power-of-two index. Write $`x_k+y_k\sqrt{5040}=(71+\sqrt{5040})^k`$, so $`x_0=1`$, $`x_1=71`$, and $`x_{k+1}=142 x_k-x_{k-1}`$. Then $`x_d\mid x_n`$ whenever $`d\mid n`$ and $`n/d`$ is odd. If $`k=2^a\cdot m`$ with $`m>1`$ odd, $`d=2^a`$ gives $`1<x_d<x_k`$, so $`x_k`$ is composite. If $`k>1`$ is odd, $`71\mid x_k`$.

**Census 17.10.** The only prime $`x`$-coordinate through $`k=256`$ is $`x_1=71`$. Checked factors: $`k=2`$ is $`17\cdot 593`$; $`k=4`$ is $`97\cdot 383\cdot 5471`$; $`k=8`$ is $`641\cdot 32833\cdot 3925869377`$; $`k=32`$ is divisible by $`257`$ (cofactor $`67`$ digits); $`k=64`$ by $`348671`$ (cofactor $`132`$ digits); $`k=128`$ by $`73727`$ (cofactor $`271`$ digits). A base-$`2`$ Miller–Rabin witness proves $`x_{16}`$ and $`x_{256}`$ composite. These are Pell solutions with $`y_k>1`$ for $`k>1`$. They are not further solutions of $`7!+1=m^2`$, which is the case $`y=1`$, index $`k=1`$.

---

## 18. Supplement, 24 September 2026

The two counts were already in the explorer. The quotient was not. The square-distance census was already Census 17.5. The factor-pair form was not.

**Identity 18.1.** Let $`A(N)`$ be the number of residues modulo $`N`$ coprime to $`N`$ at both $`x`$ and $`x+2`$. For $`7\le n\le 10`$ the primes dividing $`n!`$ are exactly $`\{2,3,5,7\}`$, so the ratios do not depend on the exponents:
```math
\frac{\varphi(n!)}{n!}=\frac{8}{35},\qquad \frac{A(n!)}{n!}=\frac{1}{14}.
```
Hence $`n!\cdot 4!/\varphi(n!)=7\#/2=105`$ and $`10\bigl(\varphi(n!)+A(n!)\bigr)=3\cdot n!`$. On $`11\le n\le 12`$ the extra prime is $`11`$ and $`(\varphi+A)/n!=41/154`$. At $`n=13`$ the ratio is $`69/286`$.

**Identity 18.2.** $`72=3\times 4!`$. Then $`16\times 72=1152=\varphi(5040)`$ and $`5\times 72=360=A(5040)`$. Also $`7\times 71=497`$, $`7\times 72=504`$, $`7\times 73=511`$, and $`10\times 504=5040`$. And $`111=3\times 37`$, so $`7\times 111=777`$. These are products. No map is claimed.

**Identity 18.3.** Let $`L=\mathop{\mathrm{lcm}}\nolimits (1..n)`$ for $`n\ge 4`$, so $`4\mid L`$, and let $`c=\lceil\sqrt{L}\rceil`$. Write $`M=L/4`$. Then $`c^2-L`$ is a square if and only if some positive integers $`a,b`$ satisfy $`ab=M`$ and $`a+b=c`$. In that case $`c^2-L=(b-a)^2`$, and the $`k`$ of Census 17.5 is $`\lvert b-a\rvert`$.

*Proof.* If $`a+b=c`$ and $`ab=L/4`$, then $`(b-a)^2=(a+b)^2-4ab=c^2-L`$. Conversely if $`c^2-L=y^2`$, squares modulo $`4`$ force $`c`$ and $`y`$ both even or both odd, so $`a=(c-y)/2`$ and $`b=(c+y)/2`$ are integers, $`a+b=c`$, and $`ab=L/4`$.

**Computation 18.4.** On $`4\le n\le 40`$ the distance is a square exactly when the closest factor pair sums to $`c`$. At $`n=37`$, $`L=5342931457063200`$, $`c=73095359`$, and the closest pair is $`36538425+36556936=c+2`$. The miss is $`+2`$. The same $`L`$ runs through $`n=40`$. This is the factor-pair form of Open 17.6. It does not say why the miss is $`2`$, and it does not extend Census 17.5 past $`4000`$. Open 17.6 stays open.

## 24. Supplement, 1 October 2026 (record only; statements in master Supplement 24)

| Item | Grade | Statement |
|---|---|---|
| 24.A1 | Identity | $`M_{11}=23\cdot89`$; the two order-23 irreducibles of degree 11 are the Golay generators |
| 24.A3 | Theorem (cited, Gross–Zagier 1985) | $`p\mid J(d_1,d_2)`$ only if $`p\le D/4`$ and $`p`$ non-split; exponent computed in advance |
| 24.A4 | Computation | first appearances of 1361, 4159; cell primes not enriched (1.30 vs 4.56) |
| 24.1 | Computation | GS density $`40/144`$ is fixed by the choice of $`S_{210}`$ (13 of 14 residues $`\equiv1\bmod3`$) |
| 24.2 | Correction | GS classes are depleted for twins (0.66) and Sophie Germain primes (0.06), not enriched |
| 24.3 | Correction | 71 and 83 are not GS; 71 is not Sophie Germain |
| 24.5 | Correction / Logged | $`(84+\ln2)\varphi=137.036391`$, 2.86 ppm off; near miss only |
| 24.8 | Lemma | $`p,p+16,p+40,p+56`$ all prime forces $`p=3`$ |

## 25. Supplement, 1 October 2026 (record only; statements in master Supplement 25)

Naming: GS$`_+`$ $`=-`$GS (first kind, $`2p+1`$); GS$`_-`$ $`=`$ the original GS (second kind, $`2p-1`$). Unsigned "GS" after this date means GS$`_+`$.

| Item | Grade | Statement |
|---|---|---|
| 25.1 | Lemma | $`r\mapsto-r`$ is an automorphism of $`(\mathbb Z/630)^\times`$; both sets have 40 classes, density $`5/18`$ |
| 25.3 | Identity | primes below 100 in GS$`_+`$: 11, 23, 41, 53, 71, 83 |
| 25.4 | Lemma | 45 classes mod 630 admit $`(p,2p+1)`$; GS$`_+`$ holds 30, GS$`_-`$ holds 1 |
| 25.5 | Prediction (Hardy–Littlewood) | SG ratio GS$`_+`$ $`=26/5`$; share $`2/3`$ |
| 25.6 | Computation | to $`10^7`$: 5.24, share 0.669 |
| 25.8 | Lemma | $`2(-r)+1=-(2r-1)`$: the half-turn swaps the kinds; GS$`_-`$ holds 30 of 45 classes for $`(p,2p-1)`$, observed ratio 5.17 |
| 25.9 | Lemma | doubling depth mod 210 splits 33/7/4/4; chains of length $`\ge4`$ lie in $`\{89,149,179,209\}`$ mod 210, outside both sets |

