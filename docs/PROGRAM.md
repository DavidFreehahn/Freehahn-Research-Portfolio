# Research program

**Perception Research Group.** David Freehahn. New Philadelphia, Ohio.

This instrument is a computational laboratory for exact statements about primes, the factorial $`7! = 5040`$, and Brocard’s equation $`n!+1=m^2`$. Every identity the laboratories display is regenerated from integer arithmetic. Nothing is stored as a decorated caption.

**Status of Brocard–Ramanujan.** Open. This application does not prove there is no fourth solution. It recasts the equation and verifies the recasting on $`4\le n\le 14`$.

---

The current statements, with the definitions in force, are in the baseline [CURRENT-RESULTS.md](CURRENT-RESULTS.md).

## 1. Premise

A common classroom claim is that the primes are unstructured (“random chaos”). The working hypothesis of this program is narrower and testable: **named structure on a small set of primes is not evidence of a generative law until it is separated from base-rate, from base-dependent digit artefacts, and from residue partitions that split the odds evenly.**

That is an operations rule applied to integers: establish the baseline, count how often an apparent pattern occurs by chance, name the confounds, retire what the data does not support. The laboratories implement the arithmetic. This page is the only place a hypothesis is stated.

What is **not** claimed: a derivation of physical constants, a proof of Brocard–Ramanujan for all $`n\ge 8`$, or that high classification-richness detects a process.

---

## 2. Brocard–Ramanujan: what is known, with sources

The equation $`n!+1=m^2`$ was posed by Brocard (1876, 1885) and independently by Ramanujan (1913). The only known positive solutions are

```math
(n,m)\in\{(4,5),\ (5,11),\ (7,71)\}.
```

Erdős conjectured there are no others (see Guy, *Unsolved Problems in Number Theory*, D25; Erdős problem 398).

**Finiteness, conditional.** Overholt (1993) proved there are only finitely many solutions if a weak form of the abc conjecture holds. Dabrowski (1996) and Luca (2002) extended the abc implication to $`n!+A=k^2`$ and to $`n!=P(x)`$ for $`\deg P\ge 2`$.

**Computation of a fourth solution.** No further $`n`$ is known. The searches below test modular obstructions (quadratic non-residues of $`-1`$ after cancelling the factorial’s small primes). They do **not** compute $`n!`$ as an integer for large $`n`$.

| Bound | Result | Source |
|---|---|---|
| $`n\le 63`$ | no new solution | Gupta, 1935 |
| $`n\le 10^9`$ | no new solution | Berndt–Galway, *Ramanujan J.* **4** (2000), 41–42 |
| $`n\le 4\cdot 10^9`$ | no new solution | T. Peters, OEIS A085692 (2006) |
| $`n\le 10^{12}`$ | no new solution | Matson (2017), quadratic residues |
| $`n\le 10^{15}`$ | no new solution | Epstein–Glickman (2020); code: github.com/jhg023/brocard |

OEIS: A146968 ($`n`$), A216071 ($`m`$), A085692 ($`m^2`$). Wikipedia (Brocard’s problem, accessed 2026-09) records the $`10^{15}`$ bound.

This explorer’s own census is **$`4\le n\le 14`$**, by continued fraction of $`\sqrt{n!}`$ and by the Lucas coefficient $`V_k`$ of the unit of $`\mathbb{Z}[\sqrt{K_n}]`$. It is independent of, and much smaller than, the residue searches above. A fourth solution, if it exists, satisfies $`n>10^{15}`$.

Withdrawn or unrefereed “proofs” of the infinite statement (e.g. Cerdá arXiv:1504.06694, withdrawn; various Zenodo notes) are not used.

---

## 3. What this instrument proves

Exact statements, with proofs or finite verification, are in [Lemmas](#doc:lemmas). Summary:

| Id | Statement | Status |
|---|---|---|
| Prop 2.0 | period 2 iff $`\delta\ge 2`$ and $`\delta\mid 2a_0`$ (Corr 22.2); Brocard is $`\delta=2a_0`$ | Theorem |
| Thm 2.1 | Brocard $`\iff [a_0;\overline{1,2a_0}] \iff`$ Pell $`y=1`$ | Theorem |
| Corr 2.1.1 | period$`(\sqrt{n!})=2`$ is not equivalent (e.g. $`n=3`$, $`\sqrt{39}`$) | Correction |
| Thm 4.1 | Brocard $`\iff V_k=S_n`$ | Theorem |
| Lem 5.1 | $`k=2`$ and $`V_2=S`$ is Brocard (the $`Z`$-quadratic) | Theorem; tautology |
| Prop 1.7 | kernel step $`S'=Su g`$, $`K'=(K/g)(v/g)`$ | Theorem (recurrence) |
| Prop 1.8 | $`p\mid K_n`$ iff $`\nu_p(n!)`$ odd; $`K_n=`$ A055204 | Theorem |
| Prop 2.5 | odd $`p>n`$: $`p\mid y`$ iff $`x\equiv\pm 1\pmod p`$ | Theorem |
| Prop 9.1.1 | $`n\mid 5040\Rightarrow\lambda(n)\mid 12`$ | Theorem |
| Cor 4.3 | no solution for $`8\le n\le 14`$ | Finite |
| Prop 6.3 | 2-adic match does not force $`\lvert V_k\rvert>S_n`$ ($`n=10`$) | Theorem |
| Prop 7.1 | $`k>n+1`$ and a primitive prime $`\Rightarrow p>n`$ | Theorem |
| Open 7.3 | the remaining split for all $`n\ge 8`$ | **Open** |

Identities used as definitions, not as Brocard lemmas: $`71^2=5041`$, $`71+\sqrt{5040}=(6+\sqrt{35})^2`$, sandwich $`S(5040)`$, the four offset quadruples with common vertex 41, CRT $`5040=16\cdot 9\cdot 5\cdot 7`$, Cayley $`(n-a)(n-b)\equiv ab\pmod n`$.

---

## 4. Roadmap (laboratories)

Each link opens the corresponding view. All arithmetic there is live.

1. [Sieve](#view:sieve) — Eratosthenes. Baseline: every composite has a prime factor $`\le\sqrt{n}`$.
2. [Ring](#view:ring) — $`\mathbb{Z}/N\mathbb{Z}`$. For $`N=5040`$, CRT gears $`16,9,5,7`$ and $`\varphi(5040)=1152`$.
3. [Lattice](#view:lattice) — rectangle coverings of area 5040. Walk of 71 steps of stride 71: displacement $`71^2\equiv 1\pmod{5040}`$.
4. [Brocard](#view:brocard) — continued fraction of $`\sqrt{n!}`$, conductor $`S_n`$, $`V_k`$, 2-adic lifting, Zsigmondy split. This is the load-bearing view for §§2–3.
5. [Cells](#view:cells) — offset quadruples $`\{0,12,30,42\}`$ and sandwich $`S(N)`$. Direct primality checks.
6. [Kinds](#view:kinds) — 91 named families. Richness omits residue partitions; digit classes are tagged base 10. A count, not a theorem.
7. [Matrices](#view:matrices) — Cayley table of $`(\mathbb{Z}/n\mathbb{Z},\times)`$. Half-turn identity $`(n-a)(n-b)\equiv ab\pmod n`$.
8. [Lab](#view:lab) — Euler polynomial, CRT solver, Goldberg $`T(m,n)`$, multiplicative order, Carmichael $`\lambda`$, Legendre $`\nu_p(n!)`$, Sophie Germain chains, sandwich, LLL.
9. [Lemmas](#doc:lemmas) — the lemma document, including the 2026-09-17/18 session record (§13). Downloadable.

---

## 4.1 LLL (what it is and is not, here)

Lenstra–Lenstra–Lovász (1982) reduces a Euclidean lattice basis to a short, nearly orthogonal one, in polynomial time, with $`\lVert b_1\rVert \le 2^{(n-1)/2}\lambda_1`$. Original uses: factoring in $`\mathbb{Q}[x]`$, simultaneous Diophantine approximation, integer programming in fixed dimension.

For this program:

- Dimension 2, positive definite: Gauss reduction, equivalent in content to continued fractions. Brocard’s period-2 statement is CF of $`\sqrt{n!}`$, already in [Brocard](#view:brocard). LLL does not give a new test for $`n!+1=m^2`$.
- Dimension $`\ge 3`$: integer relations (HJLS lattice). The Lab card recovers $`x^2-142x+1`$ from a float for $`71+\sqrt{5040}`$; the identity is then checked in $`\mathbb{Q}(\sqrt{5040})`$, not trusted from the float.
- Baker / linear forms in logarithms: LLL is the standard tool that shrinks astronomical Baker bounds to a finite search (Smart, *Algorithmic Resolution of Diophantine Equations*, ch. VI). That is the honest place LLL would enter an *infinite* Brocard argument. It is not implemented as a Baker engine here, and it is not a substitute for the $`n\le 10^{15}`$ residue searches.

Surveys: Nguyen–Vallée (eds.), *The LLL Algorithm*, Springer 2010; Simon, “Selected applications of LLL in number theory”; Hanrot, “LLL: a tool for effective Diophantine approximation.” Coppersmith’s small-root method is LLL applied to modular polynomials; it does not search for a fourth Brocard number.

---

## 5. Reproducibility

- Arithmetic is exact (JavaScript `number` inside $`2^{53}`$, `bigint` for factorials and Pell units). No floating-point primality or totients.
- Tests: `src/lib/framework/brocard-field.test.ts`, `arith.test.ts`, `prime-kinds.test.ts`. They encode Theorems 2.1 and 4.1, Lemma 5.1, the $`n=10`$ 2-adic undershoot, and $`n=11`$ leftover 13.
- Period of $`\sqrt{n!}`$: OEIS A064025. Period of $`\sqrt{n!+1}`$: A078145 (0 exactly at Brocard $`n`$). Dual $`\sqrt{n!-1}`$: A078146. These are not Stieltjes’ CF for $`\Gamma`$.
- Independent check of $`V_k=S_n`$: Pell unit of $`K_n`$, raise to the least $`k`$ with $`S_n\mid V_k`$, compare. The explorer’s kernel is `brocard-field.ts`.
- Classification formulas are the standard ones (OEIS / Wikipedia / Guy). Digit families are marked base 10 on purpose.
- Golay standard (Registry 32): `scripts/golay_standard.py`, four gates, standard library only (master, Supplement 22).
- Octonionic Leech symmetries (Registry 66): `scripts/octoleech_symmetry.py`, $`H\cong 2{\cdot}A_8`$ acting diagonally, exact arithmetic (master, Supplement 23).
- Gross–Zagier predictor: `scripts/gross_zagier.py`, factorization of $`J(d_1,d_2)^2`$ in advance, 102/102 against direct evaluation (master, Supplement 24.A3).
- Geometric Sorting rotated: `scripts/gs_rotation.py`, GS$`_\pm`$, the half-turn, the second-kind duality and the chain lanes (master, Supplement 25).
- Archive audit: `scripts/archive_checks.py`, every number in master Supplement 24 Part B, standard library only.

If a statement in a laboratory disagrees with a lemma, the lemma and the test file are the authority.

---

## 6. Literature

1. H. Brocard, Question 166, *Nouv. Corresp. Math.* **2** (1876), 287; **4** (1885), 391.
2. S. Ramanujan, Question 469, *J. Indian Math. Soc.* **5** (1913), 59.
3. H. Gupta, On a Brocard–Ramanujan problem, *Math. Student* (1935).
4. M. Overholt, The Diophantine equation $`n!+1=m^2`$, *Bull. London Math. Soc.* **25** (1993), 104.
5. A. Dabrowski, On the Diophantine equation $`x!+A=y^2`$, *Nieuw Arch. Wisk.* **14** (1996), 321–324.
6. B. C. Berndt, W. F. Galway, On the Brocard–Ramanujan Diophantine equation $`n!+1=m^2`$, *Ramanujan J.* **4** (2000), 41–42. [doi:10.1023/A:1009873805276](https://doi.org/10.1023/A:1009873805276)
7. F. Luca, On a conjecture of Erdős, *Monatsh. Math.* (2002).
8. R. K. Guy, *Unsolved Problems in Number Theory*, 3rd ed., Springer, 2004, D25.
9. R. Matson, Brocard’s problem 4th solution search utilizing quadratic residues, Unsolved Problems (2017). Bound $`n\le 10^{12}`$ as recorded by OEIS A085692 / Wikipedia.
10. J. Epstein, J. Glickman, computational search to $`n\le 10^{15}`$ (2020), [github.com/jhg023/brocard](https://github.com/jhg023/brocard).
11. A. Makki Naciri, On the variant $`Q(n!)=P(x)`$, *Ramanujan J.* **65** (2024); related $`k`$-free finiteness, *Integers* (2025).
12. OEIS A146968, A085692, A216071, A055204 (square-free part of $`n!`$), A055773.
13. Wikipedia, “Brocard’s problem”; Erdős problems, no. 398.
14. K. A. Broughan, Asymptotic order of the square-free part of $`N!`$, *Integers* **2** (2002), A.10.
15. R. D. Carmichael, Note on a new number theory function, *Bull. Amer. Math. Soc.* **16** (1910), 232–238.

---

## 7. Architecture (short)

React laboratory, Zustand store, Canvas 2D, no accounts, no database. Kernel: `src/lib/framework/`. Views: `src/components/explorer/`. Constants from the Freehahn master reference are wired in `catalog.ts` as integers, not as narrative.

The master (`RECORD-PART-1-FOUNDATIONS.tex`) remains the $`\mathbb{Z}/5040\mathbb{Z}`$ archive. The lemma file is the $`n!`$ supplement from 2026-09-17/18. They are not merged: reduce-mod-$`5040`$ only sees $`n=7`$. Registry 157’s claim $`\lambda(720720)=5!`$ is corrected in lemmas Correction 9.1.3 ($`\lambda=60`$).
