**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 9 of 18** · [← Chapter 8](chapter-08.md) · [Chapter 10 →](chapter-10.md)

---

## 43. Supplement, 12 October 2026: the Brocard–Pell reduction, audited line by line

Open 42.8(1) asked for every implication of §§1–7 to be checked by hand, not by census. This supplement does that. Each numbered statement was reread against its proof, and every table was recomputed. In short:
- **The dictionary is sound.** Proposition 2.0, Theorem 2.1, Proposition 2.5 and Corollary 4.3 are correct as proved. Theorem 4.1 is correct for $`n\ge3`$. Its proof, however, rested on Proposition 3.1, which was recorded only as a census. 43.2 proves it for every order, so Theorem 4.1 now has a complete proof.
- **One lemma is false as stated.** Lemma 5.1 makes Brocard at $`n`$ equivalent to "$`k=2`$ and $`V_2=S_n`$". The solutions $`n=4`$ and $`n=5`$ refute that (Correction 43.4).
- **The reduction to Type C does not hold** (Correction 43.5). By Theorem 4.1, all three types are Brocard solutions. The $`10^{15}`$ search excludes all three below $`10^{15}`$ and none above it. Open 7.3 is restated with the conditions the record actually proves.
- **One computation was wrong.** At $`n=13`$, the rank of 71 is 12, not 48 (Correction 43.6).
- **Two elementary results are new to the record.** One explains every entry of Computation 2.9, including why $`x\equiv1\pmod{71}`$ at $`n=13`$, which §8 listed as not proved (43.7). The other characterises the even $`k`$ (43.9).
- **Smaller fixes** to hypotheses, an index, a sign and wording are collected in 43.8.

Certificate: `scripts/brocard_audit.py` (standard library, exact, about 20 seconds; `--full` adds $`n=21,22,23`$). Independent cross-check with SymPy: `research/brocard/crosscheck_sympy.py` (Part D). The general statements are proved in the text; the programs check them on the ranges they print.

### Part A. What holds

**43.1 (statements checked and found correct).**
- **Section 1.** Identity 1.1 and Propositions 1.7 and 1.8 are correct. Proposition 1.7 was stated with a census only; here is the proof. Write $`n+1=u^2v`$ with $`v`$ square-free and $`g=\gcd(K_n,v)`$. Then $`(n+1)!=(S_nu)^2K_nv=(S_nug)^2\,(K_n/g)(v/g)`$. The factors $`K_n/g`$ and $`v/g`$ are square-free and coprime: a prime dividing both would divide $`g`$, so its square would divide $`K_n`$. □
- **Section 2.**
  - The proof of Proposition 2.0 is complete, given Proposition 2.0.1(5).
  - Proposition 2.0.2 is correct, and so is Identity 2.0.3.
  - Theorem 2.1 is correct for $`n\ge2`$, and is classical: $`\sqrt{m^2-1}=[m-1;\overline{1,2m-2}]`$.
  - Proposition 2.5 is correct.
- **Sections 4–7.**
  - Corollary 4.3 holds; directly, $`n!+1`$ is not a square for $`8\le n\le14`$.
  - Propositions 6.3, 7.1, 7.18, 7.23, 7.24, 7.26 and 7.29 are correct. In 7.1, a primitive divisor in the record's sense ($`p\mid V_k`$, $`p\nmid V_d`$ for $`d<k`$) cannot divide $`v`$, which divides $`V_1`$; if it divides $`K_n`$, its rank is $`p`$ itself, so $`k=p\ge k-1`$ still holds. Bilu–Hanrot–Voutier applies: $`(\alpha,\beta)=(\varepsilon_K,\bar\varepsilon_K)`$ is a Lucas pair, since $`(\alpha+\beta)^2=4u^2`$ and $`\alpha\beta=\pm1`$ are coprime nonzero integers and $`\alpha/\beta=\varepsilon_K^2/N(\varepsilon_K)`$ is not a root of unity; and a primitive divisor in their sense ($`p\nmid(\alpha-\beta)^2L_1\cdots L_{k-1}`$) is primitive in the record's sense. (Clarified 13 October, Part D.)
- **Recomputed tables.** Every table that the record states was recomputed, and all agree:
  - Table 1.1; Census 2.2; Table 3.1; Censuses 4.2, 5.3 and 6.2;
  - the conductors and 2-adic indices of Computation 7.12 through $`n=28`$;
  - Proposition 7.18(3) and Computation 7.19;
  - Computations 2.4, 2.8 and 2.10;
  - all 11 rows of Computation 2.9, including the periods $`13469268`$, $`2684084`$ and $`2418800`$ at $`n=21,22,23`$.

  The one exception is a single entry of Computation 7.5 (43.6).

**Proposition 43.2 (the unit of an order; replaces Census 3.1).** Let $`K>1`$ be square-free and $`S\ge1`$, and let $`\varepsilon=u+v\sqrt K>1`$ be the fundamental unit of $`\mathbb Z[\sqrt K]`$, with $`\varepsilon^j=U_j+V_j\sqrt K`$. Let $`k`$ be the least $`j\ge1`$ with $`S\mid V_j`$ and $`N(\varepsilon)^j=1`$. Then:
1. The fundamental solution of $`x^2-S^2Ky^2=1`$ is $`(U_k,\,V_k/S)`$.
2. If $`x^2-S^2Ky^2=-1`$ has no solution, the norm condition is automatic. For $`S^2K=n!`$, $`n\ge3`$, that is the case (Proposition 2.0.2, and mod 3 at $`n=3`$), so $`k`$ is the least $`j`$ with $`S_n\mid V_j`$.

*Proof.*
- **The exponents form a group.** $`\mathbb Z[S\sqrt K]=\{a+b\sqrt K: S\mid b\}`$ is a ring. If $`\varepsilon^i`$ and $`\varepsilon^j`$ lie in it, so does their product, and so does $`\varepsilon^{-j}=N(\varepsilon)^j\,\overline{\varepsilon^j}`$. So the $`j`$ with $`\varepsilon^j\in\mathbb Z[S\sqrt K]`$ and $`N(\varepsilon^j)=1`$ form a subgroup $`J`$ of $`\mathbb Z`$.
- **It is not trivial.** The group $`(\mathbb Z[\sqrt K]/S)^\times`$ is finite, so some $`\varepsilon^j\equiv1\pmod S`$, and then $`\varepsilon^{2j}\in J`$. So $`J=k\mathbb Z`$.
- **The Pell solutions are exactly its positive elements.** A solution $`x,y>0`$ of $`x^2-S^2Ky^2=1`$ gives a unit $`\eta=x+yS\sqrt K>1`$ of $`\mathbb Z[\sqrt K]`$. The units are $`\pm\varepsilon^{\mathbb Z}`$, so $`\eta=\varepsilon^j`$ with $`j\ge1`$ and $`j\in J`$. Conversely every such $`\varepsilon^j`$ is a solution.
- **The least one is $`\varepsilon^k`$,** so (1) holds.
- **(2).** If $`\mathbb Z[S\sqrt K]`$ has no unit of norm $`-1`$, every $`\varepsilon^j`$ in it has norm $`+1`$. □

This is classical: units of an order of conductor $`S`$. The certificate checks it on all 3640 orders with $`K\le150`$ square-free and $`S\le40`$, and on $`\mathbb Z[\sqrt{n!}]`$ for $`3\le n\le20`$.

**The hypothesis $`n\ge3`$ is needed.** At $`n=2`$, $`\varepsilon=1+\sqrt2`$ has norm $`-1`$, and the least $`j`$ with $`S_2=1\mid V_j`$ is $`j=1`$, with $`V_1=1=S_2`$. Yet $`2!+1=3`$ is not a square. Theorem 4.1 is false at $`n=2`$.

**43.3 (Theorem 4.1, with its proof; Proposition 6.1 for every order).**
- **Theorem 4.1.** For $`n\ge3`$, Brocard holds at $`n`$ iff $`V_k=S_n`$, where $`k`$ is least with $`S_n\mid V_k`$.

  *Proof.* By 43.2 the Pell unit is $`X+Y\sqrt{n!}=\varepsilon_K^k`$, so $`V_k=YS_n`$. By Theorem 2.1, Brocard is $`Y=1`$. □

  The proofs file used to say that the existence of $`k`$ is "Census 3.1 / 4.2, not this theorem". That is now superseded: both the existence of $`k`$ and the identification hold for every $`n\ge3`$.
- **Proposition 6.1 holds for every order, not only on the census.** Let $`\tau`$ be the least $`k`$ with $`V_k`$ even. Then:
  - $`\tau\in\{1,2\}`$, because $`V_2=2uv`$;
  - $`V_k`$ is odd unless $`\tau\mid k`$;
  - for $`\tau\mid k`$, $`\nu_2(V_k)=\nu_2(V_\tau)+\nu_2(k)-\nu_2(\tau)`$.

  *Proof.*
  - **Doubling.** $`V_{2j}=2U_jV_j`$. If $`V_j`$ is even then $`U_j`$ is odd, since $`U_j^2=\pm1+KV_j^2`$. So each doubling adds exactly 1 to $`\nu_2`$.
  - **Odd multiples.** For odd $`m`$, $`V_{mj}=V_j\,(mU_j^{m-1}+\binom m3U_j^{m-3}V_j^2K+\cdots)`$. When $`V_j`$ is even, the bracket is odd, so $`\nu_2(V_{mj})=\nu_2(V_j)`$.
  - **When $`v`$ is odd.** Then $`V_k/v`$ is the Lucas sequence with $`P=2u`$, which is $`\equiv k\pmod2`$.
  - **Together** these give the formula. □

  Hence Proposition 6.5 holds with **equality** whenever $`\mu=\nu_2(S_n)\ge1`$, that is for every $`n\ge4`$: the 2-adic index is $`k_2=\tau\cdot2^{\max(0,\mu-\nu_2(V_\tau))}`$. Indeed a $`k`$ with $`\nu_2(V_k)\ge\mu\ge1`$ must be a multiple of $`\tau`$ (otherwise $`V_k`$ is odd), and on the multiples of $`\tau`$ the valuation $`\nu_2(V_\tau)+\nu_2(k)-\nu_2(\tau)`$ depends only on $`\nu_2(k)`$; the least admissible $`k`$ is the stated one. (Derivation written out 13 October, Part D.) The certificate checks 6.1 on 88896 cases ($`K\le3000`$, $`k\le64`$) and 6.5 on $`4\le n\le28`$; those are checks of the proof, not the proof.

### Part B. Corrections

**Correction 43.4 (Lemma 5.1).**
- *Old.* Assume $`N(\varepsilon_K)=+1`$. The following are equivalent: (1) $`k=2`$ and $`V_2=S_n`$; (2) $`2uv=S_n`$; (3) $`Z^2+2Z=n!`$ for $`Z=2K_nv^2`$; (4) $`n!+1`$ is a square.
- *Found.* (4) does not imply (1). At $`n=4`$ and $`n=5`$, $`N(\varepsilon_K)=+1`$ and Brocard holds, but $`k=1`$, and (1)–(3) are all false. For example, at $`n=4`$, $`Z=2\cdot6\cdot2^2=48`$ and $`48^2+96\ne24`$.
  - The proof's last step was "an integer $`Z`$ exists iff $`1+n!`$ is a square; the converse retraces the same algebra".
  - An integer $`Z`$ does exist, namely $`Z=m-1`$. But (3) asks for $`Z=2K_nv^2`$, with $`v`$ taken from $`\varepsilon_K`$, and nothing ties $`m-1`$ to that.
- *Corrected.* Under $`N(\varepsilon_K)=+1`$, statements (1), (2) and (3) are equivalent, and they hold exactly when Brocard holds at $`n`$ and $`k=2`$.
  - (2)⇒(1): if $`k=1`$, then $`S_n\mid v`$ and $`v\mid 2uv=S_n`$, so $`v=S_n`$ and $`2u=1`$, which is impossible.
  - (3)⇒(2): $`S_n^2=4v^2(K_nv^2+1)=4u^2v^2`$.
  - "Brocard and $`k=2`$" is Theorem 4.1 at $`k=2`$.
- *Consequences.*
  - Corollary 5.2 now says that the lemma restates Theorem 4.1 in the case $`k=2`$. It does not identify the case $`k=2`$ with Brocard.
  - In 7.7, Type B "is a Brocard solution (Theorem 4.1)", not "equivalent to Brocard".
  - The tests listed in the file map that encode Lemma 5.1 live in the explorer, which is not in this repository. Whoever maintains them should check which direction they test.

**Correction 43.5 (the reduction to Type C).**
- *Old.*
  - Proposition 7.13, Remainder 7.9 and §8 say Types A and B "are Brocard's equation itself", so the $`10^{15}`$ search excludes them, and Open 7.3 "is reduced to Type C".
  - The baseline (Proposition 2.5, Open 2.6, §7) and the README say the same.
- *Found.*
  - By Theorem 4.1, $`V_k=S_n`$ is equivalent to Brocard for **every** $`k`$. Types A, B and C are the cases $`k=1`$, $`k=2`$ and $`3\le k\le n+1`$ of one hypothetical solution. Each is "Brocard's equation itself" to exactly the same degree.
  - So the $`10^{15}`$ search excludes all three types for $`8\le n\le10^{15}`$, and none above $`10^{15}`$. Nothing in the record excludes a Type A or Type B solution with $`n>10^{15}`$. Proving that Type C is empty would not prove Brocard.
  - The finite censuses 7.12, 7.19, 7.28 and 7.30 are therefore consistency checks. Below $`10^{15}`$, the search already excludes every type.
- *What the record does prove about a fourth solution* $`(n,m)`$. All of the following apply to every type:
  1. $`n>10^{15}`$ (Epstein–Glickman, Cited).
  2. $`k\le n+1`$. If $`k>n+1>30`$, Bilu–Hanrot–Voutier gives a primitive divisor $`p\ge k-1>n`$ of $`V_k`$, and $`p\nmid S_n`$ (Proposition 7.1, Remark 7.4).
  3. $`v\mid S_n`$, so $`v`$ is $`(n/2)`$-smooth (7.18).
  4. $`m\equiv\pm1\pmod{2^{\nu_2(n!)-1}}`$, and $`m\equiv\pm1\pmod{p^{\nu_p(n!)}}`$ for every odd $`p\le n`$, since $`\gcd(m-1,m+1)=2`$.
  5. $`k`$ is even iff $`(m+1)/2`$ or $`(m-1)/2`$ is a square (43.9).
  6. For $`k=3,\dots,6`$, the size and smoothness constraints 7.23–7.26 hold.

  None of these excludes any value of $`k`$.
- *Open 7.3, restated.* Show that no $`n>10^{15}`$ has $`V_k=S_n`$ for any $`1\le k\le n+1`$. This is Brocard–Ramanujan beyond the search, neither more nor less.

**Correction 43.6 (Computation 7.5, row $`n=13`$).**
- *Old.* "$`71\mid y`$; rank of 71 is 48 by Prop 2.5", offered as the primitive divisor of $`V_{48}`$.
- *Found.*
  - Proposition 2.5 says nothing about ranks.
  - The rank of 71 in the Lucas sequence of $`274+5\sqrt{3003}`$ is **12**. It must divide $`71-(D/71)=72`$, and 48 does not divide 72.
  - So 71 divides $`V_{12}`$ and is not a primitive divisor of $`V_{48}`$.
- *Still true.* The row's conclusion stands: $`48>30`$, so Bilu–Hanrot–Voutier supplies a primitive divisor $`p\ge47>13`$. It is not identified.

**Proposition 43.7 (when $`p\mid y`$, and the sign of $`x`$).** Let $`n\ge3`$ and let $`x+y\sqrt{n!}`$ be the Pell unit, so that $`x=U_k`$ and $`y=V_k/S_n=v\,L_k/S_n`$ (43.2). Let $`p>n`$ be prime with $`p\nmid v`$, and let $`r`$ be the rank of $`p`$: the least $`r\ge1`$ with $`p\mid L_r`$, equivalently $`p\mid V_r`$ since $`p\nmid v`$. It exists for every prime, because $`Q=\pm1`$. Then:
- $`p\mid y`$ if and only if $`r\mid k`$;
- in that case $`x\equiv U_r^{\,k/r}\pmod p`$, and $`U_r\equiv\pm1\pmod p`$ when $`N(\varepsilon_K)=+1`$.

*Proof.*
- **Divisibility.** $`V_j=vL_j`$, with $`L`$ the Lucas sequence with $`P=2u`$ and $`Q=\pm1`$. For $`p\nmid Q`$, $`p\mid L_j`$ iff $`r\mid j`$. In $`y=vL_k/S_n`$ the prime $`p`$ can come only from $`L_k`$: $`p\nmid v`$ by hypothesis, and $`p\nmid S_n`$ because $`p>n`$. So $`p\mid y`$ iff $`p\mid L_k`$ iff $`r\mid k`$.
- **The sign.** If $`r\mid k`$, then $`\varepsilon^r\equiv U_r`$ modulo $`p\,\mathbb Z[\sqrt K]`$, so $`x=U_k\equiv U_r^{k/r}\pmod p`$. Also $`U_r^2=N(\varepsilon)^r+KV_r^2\equiv N(\varepsilon)^r\pmod p`$. □

**At $`n=13`$, $`p=71`$.** The rank is $`r=12`$, which divides $`k=48`$, so $`71\mid y`$. Since $`48/12=4`$ is even, $`x\equiv1\pmod{71}`$, and $`x\equiv1\pmod{71^2}`$ by Proposition 2.5. That is the reason §8 asked for ("a reason that $`x\equiv1\pmod{71}`$ at $`n=13`$").

**The rest of Computation 2.9.** The hypotheses hold on all 22 entries ($`13\le n\le23`$, $`p=71,127`$). The rule predicts the divisibility in all 22, and the residue of $`x`$ in the 13 entries with $`r\mid k`$; in the other 9 it says only that $`p\nmid y`$, and their residues come from $`\varepsilon_K^k\bmod p`$ (43.2), not from 43.7. (Clarified 13 October: this said the rule "predicts all 22 entries".) Examples:
- At $`n=17`$, $`p=127`$: $`r=32`$ and $`k=1440`$. Since $`1440/32=45`$ is odd, $`x\equiv U_{32}\equiv-1`$.
- At $`n=14`$, $`p=71`$: $`r=7`$ does not divide $`k=12`$, so $`71\nmid y`$.

The pattern "absent at $`14,15,16`$, present at $`17`$–$`23`$" is the ranks dividing, or not dividing, the conductor indices.

**43.8 (smaller corrections).**
1. **Theorem 2.1** holds for $`n\ge2`$. At $`n=1`$, $`1!=1`$ is a square, so (2) and (3) are undefined.
2. **Proposition 2.0.1(4).** For odd period $`\ell`$, the $`+1`$ solution is $`p_{2\ell-1}/q_{2\ell-1}`$, as the preamble of §2 says. "At $`2\ell`$" was an index slip (checked for every non-square $`D\le2000`$).
3. **The sign in Proposition 2.5.** The remark after Proposition 2.5 and Refuted 7.16 say "$`71\mid y\Leftrightarrow x\equiv1\pmod{71}`$". By 2.5(1) the equivalence is with $`x\equiv\pm1`$. At $`n=13`$ the sign is $`+`$ (43.7), and $`-`$ occurs elsewhere ($`n=17`$, $`p=127`$).
4. **§1, the asymptotics.**
   - $`\theta(n)-\theta(n/2)\sim n/2`$, not $`(n/2)\log2`$.
   - The alternating expansion $`\sum(-1)^{k+1}\theta(n/k)`$ is exact only on primes $`p>\sqrt n`$; smaller primes have $`\nu_p(n!)\ne\lfloor n/p\rfloor`$.
   - $`\log K_n\sim n\log2`$ stands.
5. **Notation.** §0 writes $`U_k`$ for the rational part of $`\varepsilon_K^k`$, and Remark 7.4 wrote $`U_k`$ for $`V_k/v`$. The Lucas sequence is now $`L_k=V_k/v`$.
6. **Proposition 7.7.**
   - Item (2): $`m\equiv\pm7\pmod{16}`$ cannot occur. One of $`m\pm1`$ carries $`2^{\nu_2(n!)-1}`$, so $`m\equiv\pm1\pmod{2^{\nu_2(n!)-1}}`$; for $`n\ge8`$ that already means $`m\equiv\pm1\pmod{64}`$.
   - Item (6): $`k\le n+1`$ needs Bilu–Hanrot–Voutier ($`k>30`$ has a primitive divisor) together with $`n>30`$, not Proposition 7.1 alone.
7. **Proposition 7.8(5)** is withdrawn. The 2-adic index never exceeds the conductor index, so the clause is vacuous, and "$`Y=1`$" is already item (2).
8. **Remark 7.10.** With $`N(\varepsilon_K)=-1`$ the conductor index is even (an odd power has norm $`-1`$, excluded by 43.2(2)). So the norm $`-1`$ polynomial for $`k=3`$ cannot arise. The norm $`-1`$ forms are $`n!=4u^2(u^2+1)`$ for $`k=2`$ and $`n!=16u^2(u^2+1)(2u^2+1)^2`$ for $`k=4`$.
9. **Proposition 7.25.** $`S_n=v(4u^2-1)`$, so $`4u^2-1`$ divides $`S_n`$ itself, with no factor $`3^{O(1)}`$. Hence $`2u\pm1`$ are $`(n/2)`$-smooth.
10. **Remainder 7.9.**
    - Naciri (2025), as reported on the Erdős problems page (#398): there is no fourth solution if "$`x\pm1`$ is 7-free".
    - If that means that both $`m-1`$ and $`m+1`$ are free of 7th powers, the case is empty for $`n\ge10`$, not $`n\ge16`$. One of $`m\pm1`$ carries $`2^{\nu_2(n!)-1}`$, and $`\nu_2(n!)\ge8`$ exactly from $`n=10`$.
    - If it means that one of them is, the case is not empty.
    - The primary source has not been read: Cited, reading unconfirmed.

**Proposition 43.9 (even $`k`$).** Let $`m`$ be odd with $`m^2-1=S^2K`$, $`K`$ square-free, and let $`m+S\sqrt K=\varepsilon_K^k`$. Then $`k`$ is even iff $`(m+1)/2`$ or $`(m-1)/2`$ is a perfect square. For a Brocard solution, write $`n!/4=d(d+1)`$; then $`k`$ is even iff $`d`$ or $`d+1`$ is a square.

*Proof.*
- **If $`k`$ is even.** Then $`m+S\sqrt K=\eta^2`$ with $`\eta=a+b\sqrt K`$ a unit, so $`m=a^2+Kb^2=2a^2-N(\eta)`$, and $`(m+N(\eta))/2=a^2`$.
- **If $`(m+1)/2=a^2`$.** Here $`a\ge2`$, since $`m\ge3`$. Then $`m^2-1=4a^2(a^2-1)`$, so $`a^2-1=K(S/2a)^2`$. Since $`K`$ is square-free, $`b=S/2a`$ is an integer. Then $`\eta=a+b\sqrt K`$ has norm 1 and $`\eta^2=m+S\sqrt K`$.
- **If $`(m-1)/2=a^2`$.** Then $`m^2-1=4a^2(a^2+1)`$, so $`a^2+1=Kb^2`$ with $`S=2ab`$, and $`\eta=a+b\sqrt K`$ has norm $`-1`$ and $`\eta^2=m+S\sqrt K`$.
- **In both cases** $`\eta>1`$ is a unit of $`\mathbb Z[\sqrt K]`$, so $`\eta=\varepsilon_K^j`$ with $`j\ge1`$, and $`m+S\sqrt K=\varepsilon_K^{2j}`$: $`k=2j`$ is even. □ (The last step was implicit before 13 October.)

**Instances.**
- The known solutions have $`d=2`$, $`5`$ and $`35`$. Only $`n=7`$ has a square, $`d+1=36`$, and only $`n=7`$ has even $`k`$, namely $`k=2`$ with $`\eta=6+\sqrt{35}`$.
- Type B ($`k=2`$) therefore requires $`d`$ or $`d+1`$ to be a square, together with $`\eta=\varepsilon_K`$.
- The certificate checks the equivalence for every odd $`m<20000`$.

### Grade and scope

- **Grade.**
  - 43.2, 43.3 (with Proposition 6.1 for every order), 43.7 and 43.9 are Propositions, proved here. They are elementary, and 43.2 and 43.7 are classical facts about units of orders and ranks in Lucas sequences.
  - 43.4, 43.5, 43.6 and 43.8 are Corrections.
  - The certificate checks every computation quoted, and checks the general statements on the ranges it prints. The proofs are the text; Part D lists, statement by statement, which is which.
- **What changes in the record.**
  - §8 now lists Theorem 4.1 (for $`n\ge3`$) and Propositions 3.1 and 6.1 as proved for all $`n`$. Lemma 5.1 is listed in its corrected form.
  - "Reduced to Type C" is withdrawn everywhere, in the baseline and the README too.
  - The item "a reason that $`x\equiv1\pmod{71}`$ at $`n=13`$" moves from "Not proved" to proved (43.7).
- **What does not change.** Brocard–Ramanujan for $`n>10^{15}`$ is as open as before. The dictionary of Theorems 2.1 and 4.1 recasts it as a statement about units; it proves no new case.
- **Not new.** None of this is claimed as new. Theorem 2.1, 43.2 and 43.7 are classical. 43.9 is elementary and probably known.
- **Credit.** The external review of Supplement 42 recommended this audit. The findings and the certificate are from carrying it out.
- **Open 43.10.**
  1. Read Naciri (2025) for the exact hypothesis (43.8, item 10).
  2. Open 7.3, as restated in 43.5.

**Floor, 12 October 2026.** The Brocard–Pell dictionary is fully proved for $`n\ge3`$. Lemma 5.1 and the reduction to Type C are corrected, and Open 42.8(1) is closed.

### Part D. Second review, 13 October 2026

On 13 October D. F. supplied three notes from the same external reviewer (GPT). The reviewer read the CI log of the `--full` run and made a first-pass reading of the proofs of 2.0, 2.1, 3.1, 4.1, 5.1 and 2.5, and found them sound. It then listed what a passing program does not establish. Its points were checked one by one. None exposed a wrong result; most were valid, and each was acted on.

**43.11 (the baseline, recorded).**
- *Run.* GitHub Actions run 38338122514, job 115102767250, commit `6fc988e`.
  - Command: `python3 scripts/brocard_audit.py --full`.
  - Python 3.12 per the workflow; the reviewer read 3.12.15 in the log.
  - Step time 24 s, exit 0, every check PASS, final line `CERTIFIED: Supplement 43 (Brocard-Pell audit)`.
- *From now on.* The certificate prints its Python version and the SHA-256 of its own source at the top of its output, so every log identifies what ran.

**43.12 (what the reviewer asked, and what was done).**

| Point | Verdict | Action |
|---|---|---|
| The program's headings claimed more than it checks ("Proposition 6.1 for every order") | Valid | Each heading now says "proved in the text, checked on …" with the range. The docstring states that a passing run is evidence and a regression test, not the proof. |
| `nu(0)` returned a sentinel, so a residue vanishing modulo $`2^{40}`$ could have been compared as if its valuation were known | Valid as a risk; no effect on the result | Of the 116672 residues used, none vanished; the largest exact valuation is 18. `nu(0)` now raises an error, every residue is checked to be nonzero, and 6.5 is tested by divisibility instead of by valuations of residues. |
| 43.7's hypotheses: how do $`v`$ and $`S_n`$ enter $`y`$? | Valid | The statement now writes $`y=vL_k/S_n`$ and says why $`p`$ can come only from $`L_k`$. The certificate checks the hypotheses ($`p>n`$, $`p\nmid v`$) on every entry, and separates the 13 predicted residues from the 9 that 43.7 does not predict. "Predicts all 22 entries" was imprecise and is corrected. |
| Universal proofs of 6.1, 6.5 and 43.9 | The proofs were in the text, but two steps were implicit | The derivation of the 6.5 equality and the last step of 43.9 ($`\eta=\varepsilon_K^j`$, so $`k=2j`$) are written out. |
| The rank routine could loop indefinitely | Valid hardening | It rejects a non-prime modulus or $`Q\ne\pm1`$, and stops with an error past $`p+1`$, a bound the theory guarantees. |
| Independent cross-checks: the expected values and the computed values should not depend on the same helpers | Valid | See 43.13. |
| Boundary cases | Valid | Added: $`n=1,2,3`$; $`S=1`$; norm $`-1`$; $`K=2,3,5`$. |
| Failures should name their inputs | Valid | Every check now prints the inputs that fail, with the values found and expected. To test this, two wrong expected values were planted: both were reported, with their inputs, and the run exited 1. |
| The Type C correction must hold everywhere | Valid | The claims index has a fifth check: a withdrawn phrase ("reduced to Type C", "not a separate family", "Equivalent to Brocard by Lemma 5.1", "rank of 71 is 48", "ordered phase") may appear only on a line that marks it as corrected or quoted. It passes now, and a test line restating the old claim makes it fail. |
| Proposition 7.1: do the Bilu–Hanrot–Voutier hypotheses hold? | Valid | Written out in 43.1: $`(\varepsilon_K,\bar\varepsilon_K)`$ is a Lucas pair, and their primitive divisors are primitive in 7.1's sense. |
| Corollary 4.3 is a finite check, not a consequence of Theorem 4.1 alone | Already the record's wording | No change. |

**43.13 (independent routes, and independent software).**
- *Inside the certificate (section 43.0).* Each helper is tested against a second route:
  - the continued-fraction Pell unit, against a search over $`y`$ for every non-square $`D\le200`$ (18 of them have $`y>20000`$, and the search confirms that none is smaller);
  - kernels by Legendre, against trial division of $`n!`$, $`n\le30`$;
  - the conductor index modulo $`S_n`$, against exact powers, $`n\le16`$;
  - two computations of the rank, for $`n=13..17`$ and four primes;
  - the period, against the first convergent of norm $`\pm1`$, $`D\le2000`$.
- *With SymPy (`research/brocard/crosscheck_sympy.py`, SymPy 1.14.0, in CI).* None of the certificate's routines is used. Square-free parts, periods, Pell units, valuations and Legendre symbols all come from SymPy. Against the numbers printed in the record, it agrees on twelve checks:
  - Table 1.1;
  - the periods for $`2\le n\le20`$;
  - the Pell units;
  - Table 3.1;
  - Proposition 43.2 on 720 orders and on $`n!`$;
  - the failure at $`n=2`$;
  - Computation 2.9 for $`13\le n\le20`$;
  - the rank of 71 at $`n=13`$;
  - Lemma 5.1's counterexamples;
  - Proposition 6.1 with exact valuations (7136 cases);
  - Proposition 43.9 for every odd $`m<2000`$.
- *A caught bug.* Its first run reported 684 mismatches. The cross-check had compared $`V`$, the coefficient of $`\sqrt K`$, with SymPy's $`y`$, the coefficient of $`\sqrt{S^2K}`$; it should have compared $`V`$ with $`Sy`$. The failure printed its inputs and the bug was found at once. It is kept here as evidence that these checks can fail.

**43.14 (ledger: proved, checked, cited, open).**

| Statement | Status |
|---|---|
| Proposition 2.0, 2.0.2; Theorem 2.1 ($`n\ge2`$); Proposition 2.5 | Proved, elementary or classical |
| Proposition 3.1 = 43.2; Theorem 4.1 ($`n\ge3`$) | Proved (43.2–43.3). Checked on 3640 orders and $`3\le n\le20`$; with SymPy on 720 orders and $`4\le n\le14`$ |
| Propositions 6.1 and 6.5 (with equality, $`n\ge4`$) | Proved (43.3). Checked on $`K\le3000`$, $`k\le64`$ (88896 cases) and $`4\le n\le28`$; with SymPy, exact valuations, $`K\le500`$, $`k\le32`$ |
| Lemma 5.1, corrected | Proved (43.4). The counterexamples $`n=4,5`$ are checked by both programs |
| Proposition 7.1, and $`k\le n+1`$ for a fourth solution | Proved, given Bilu–Hanrot–Voutier (Cited) |
| Propositions 7.18, 7.23, 7.24, 7.25 (as fixed), 7.26, 7.29 | Proved |
| Proposition 43.7 | Proved. Checked for $`p=71,127`$, $`13\le n\le23`$ |
| Proposition 43.9 | Proved. Checked for odd $`m<20000`$ (SymPy: $`m<2000`$) |
| Corollary 4.3; Censuses 2.2–7.19; Computations 2.4–2.10 | Computations, exact, on the stated ranges |
| No solution for $`8\le n\le10^{15}`$, every type | Cited (Epstein–Glickman 2020), with Theorem 4.1 |
| Naciri (2025): its exact hypothesis | Cited, reading unconfirmed (Open 43.10(1)) |
| Brocard–Ramanujan for $`n>10^{15}`$ | Open (7.3, restated in 43.5) |

The reviewer asked for a list of statements that pass computation but still lack a complete proof. For Supplement 43 that list is empty: each general statement above has a written proof, and the programs check it.

**Floor, 13 October 2026.** No result of Supplement 43 changes. Its programs now check their own inputs, say what they establish, and agree with an independent implementation.

---


## 44. Supplement, 13 October 2026: a hunter for $`n!+1=m^2`$

A search program for Brocard's equation. For each $`n`$ it finds the least prime $`p>n`$ modulo which $`n!+1`$ is not a square. Such a $`p`$ is a witness that $`n!+1`$ is not a square in $`\mathbb Z`$. Wilson's theorem makes each test cost a prime gap of multiplications, however large $`n`$ is, so a window at $`10^{15}`$ costs about what a window at $`10^6`$ costs. In short:
- **From 1.** On $`[1,10^9]`$ the only solutions are $`n=4,5,7`$. This reproduces Berndt–Galway's bound (2000) by a different route, in 29 minutes on two cores.
- **Past the published bound.** On $`[10^{15}-10^6,\,10^{15}+10^8)`$ there is no solution. Every block was recomputed by an independent route, and the witnesses matched. With Epstein–Glickman (Cited), no solution for $`8\le n<10^{15}+10^8`$. That is a relative extension of $`10^{-7}`$, and it is recorded as that.
- **Census.** How many primes an $`n`$ needs before a witness follows the coin-flip model, once the prime $`p=n+1`$ is accounted for: Wilson's theorem makes that one useless ($`\chi^2`$ p-values $`0.10`$ and $`0.60`$).
- **Pell reading.** A witness $`p`$ says $`Y\not\equiv\pm1\pmod p`$ for the Pell unit $`X+Y\sqrt{n!}`$ (Lemma 44.3). The Pell layer also prunes on its own, exactly, through the kernel unit (Proposition 45.4). (Correction 45.3: this said "The Pell layer explains; it does not prune.")

Program: `scripts/brocard_hunter.py` (standard library; runs in Pydroid3, with a menu when started without arguments; `--selftest`, 25 checks, about 10 s). Version 44.2 (17 October 2026) changes only the interface: the menu explains and checks ranges (a start and an end below $`3\times10^{24}`$, not an exponent), reads $`10`$^$`15`$ as well as $`10`$**$`15`$, shows the time left, stops cleanly, and has "extend the search", which starts at the record's frontier $`10^{15}+10^8`$ and continues a log where it stopped. The engine and its digests are unchanged. Hunt logs, in `research/brocard/hunts/`: `contig7.jsonl` ($`[1,10^7]`$), `contig9.jsonl` ($`[1,10^9]`$) and `probe15.jsonl` (near $`10^{15}`$), with the route N outputs `contig9.verify.out` and `probe15.verify.out`.

### Part A. The method

**Lemma 44.1 (the test; classical).** If $`p`$ is an odd prime and $`\bigl(\tfrac{n!+1}{p}\bigr)=-1`$, then $`n!+1`$ is not a square. *Proof.* A square is a square modulo every prime. □

Only primes $`p>n`$ can be witnesses, since $`n!+1\equiv1\pmod p`$ for $`p\le n`$. The program records, for each $`n`$, the least witness among the first $`K=48`$ odd primes above $`n`$. An $`n`$ with none is a survivor. A survivor up to $`50000`$ is settled by computing $`n!+1`$ exactly; a larger one is reported, never discarded.

**Lemma 44.2 (Wilson reflection).** Let $`p`$ be an odd prime and $`0\le n<p`$. Then
```math
n!\equiv(-1)^{n+1}\bigl((p-1-n)!\bigr)^{-1}\pmod p .
```
Hence, with $`c=(p-1-n)!\bmod p`$ and $`s=(-1)^{n+1}`$,
```math
\Bigl(\frac{n!+1}{p}\Bigr)=\Bigl(\frac{c\,(c+s)}{p}\Bigr).
```
*Proof.* $`(p-1)!=n!\prod_{j=1}^{p-1-n}(p-j)\equiv n!\,(-1)^{p-1-n}(p-1-n)!`$, and $`(p-1)!\equiv-1`$ (Wilson). So $`n!\equiv(-1)^{p-n}c^{-1}`$, and $`(-1)^{p-n}=(-1)^{n+1}`$ because $`p`$ is odd. Then $`n!+1\equiv c^{-1}(c+s)`$, and $`\bigl(\tfrac{c^{-1}}{p}\bigr)=\bigl(\tfrac{c}{p}\bigr)`$. □

Consequences:
- **The first prime can be useless.** The prime $`p=n+1`$, when it is prime, is never a witness: there $`c=1`$ and $`s=-1`$, so $`p\mid n!+1`$. That is Wilson's theorem itself.
- **Cost.** For the primes just above $`n`$, $`p-1-n`$ is a few prime gaps, about $`\ln n`$ each. The engine walks the primes upward. Each prime tests every live $`n`$ below it, building $`(p-1-n)!`$ one factor at a time, largest $`n`$ first.
  - Measured: 6–8 multiplications and about $`2+1/\ln n`$ symbol evaluations per $`n`$, at every height from $`1`$ to $`10^{24}`$.
  - Speed per core: about $`360000`$ values of $`n`$ per second near $`10^7`$, and $`93000`$ near $`10^{15}`$.
- **Primes.** A segmented sieve by the primes below $`2^{16}`$. Above $`2^{32}`$ its survivors are confirmed by Miller–Rabin with the 13 prime bases up to 41. That test is deterministic below $`\psi_{13}=3317044064679887385961981`$ (Sorenson–Webster 2015, Cited), and the program refuses larger $`n`$.

**Lemma 44.3 (the Pell reading of a witness).** Let $`n\ge3`$ and let $`X+Y\sqrt{n!}`$ be the fundamental $`+1`$ Pell unit. If $`p>n`$ is a witness for $`n`$, then $`Y\not\equiv\pm1\pmod p`$.

*Proof.* If $`Y\equiv\pm1`$, then $`X^2=1+n!\,Y^2\equiv n!+1\pmod p`$, a square modulo $`p`$. □

- **What it says.** Brocard is $`Y=1`$ (Theorem 2.1(3)). Each witness excludes $`Y\equiv\pm1`$ at one prime.
- **Checked.** On $`3\le n\le20`$, with the exact units: the units match the continued fraction of $`\sqrt{n!}`$; the Brocard rows are exactly $`4,5,7`$, which have no witness among 64 primes; every other row has a witness $`p`$ with $`Y\bmod p\notin\{\pm1\}`$. At $`n=13`$: $`p=23`$, the third prime above 13, and $`Y\equiv3\pmod{23}`$.
- **What the Pell layer can reach.** The kernel unit $`\varepsilon_{K_n}`$ is cheap to compute: the period of $`\sqrt{K_{21}}`$ is $`36`$, and $`\ln K_n`$ is about $`0.6n`$. It decides every $`n`$ up to the thousands exactly (Proposition 45.4), but it cannot reach the frontier: at $`n=10^{15}`$, $`\sqrt{K_n}`$ has about $`10^{14}`$ digits. Past $`10^9`$, the sieve is still the only route. (Correction 45.3: this said the unit is out of reach past $`n\approx20`$, citing the period of $`\sqrt{21!}`$, $`13469268`$. That period belongs to $`\sqrt{n!}`$, not to $`\sqrt{K_n}`$. It also said $`v`$ and $`k`$ are not available for large $`n`$.)

**The published searches.**
- Berndt and Galway (2000) call $`n`$ a candidate if $`n!+1`$ is a residue or $`0`$ for each of the first 40 primes after $`10^9`$, computing modulo those primes. That is route F below.
- Epstein and Glickman (2020) reached $`10^{15}`$ with an algorithm they describe as similar to Matson's (2017): 50 test primes, five months on a 32-core machine. Their hardest $`n`$ passed 49 of 50 tests.
- Matson's paper could not be read here: the archived copy is blocked. Whether it also uses the reflection is not known, and nothing is claimed new about the method. What the reflection gives is a cost per $`n`$ that does not grow with the height of the window.

### Part B. The program and its checks

Four routes compute the same witnesses in different ways:

| Route | $`n!\bmod p`$ | Primes | Symbol | Used for |
|---|---|---|---|---|
| W, the engine | reflection; $`(p-1-n)!`$ built up once per prime | segmented sieve, Miller–Rabin above $`2^{32}`$ | Euler below $`2^{31}`$, Jacobi above | every run |
| F, Berndt–Galway | forward product from 1 | 40 primes above the range, trial division | Jacobi | self-test, $`[1,20000]`$ |
| N, naive | reflection; $`(p-1-n)!`$ from scratch at every test | its own scan and its own primality routine | Jacobi below $`2^{31}`$, Euler above | self-test; recomputes logged blocks |
| D, direct | $`n!`$ itself | none needed | Jacobi | self-test, every witness for $`n\le3000`$ |

Route D needs neither Wilson's theorem nor a primality test: a Jacobi symbol $`-1`$ proves that $`n!+1`$ is not a square modulo $`p`$, for any odd $`p`$.

**Self-test (`--selftest`).** Twenty-two checks, about ten seconds:
- **Primes.** Both primality routines agree with trial division below $`200000`$. Nine strong pseudoprimes, up to $`\psi_{12}`$, and four Carmichael numbers are rejected. The routine refuses $`\psi_{13}`$. The segmented sieve agrees with the primality routine at $`10^{12}`$ and $`10^{15}`$.
- **Symbols.** The Jacobi symbol agrees with Euler's criterion on random residues, primes from 3 to $`10^{20}`$.
- **Lemma 44.2.** Checked for every odd prime $`p<1500`$ and every $`n<p`$. Remark 44.6.2 is checked for every odd prime $`p<3000`$ and offset $`m<60`$, against $`n!`$ computed directly.
- **The routes.** On $`[1,20000]`$, route W leaves exactly $`4,5,7`$, each an exact solution, and route F eliminates exactly the same $`n`$. Route D confirms every witness for $`n\le3000`$. Route N reproduces every witness and every count of primes tried, in windows at $`1,10^6,10^9,10^{12},10^{15},10^{18},10^{20}`$ and $`10^{24}`$.
- **Survivors.** With $`K=6`$, survivors appear (about $`2^{-6}`$ of a window) and routes W and N agree on them.
- **Certificates.** Certificates for $`[1,5000]`$ and $`[10^{15}-2000,10^{15}+2000]`$ verify. One altered witness is rejected, and the verifier names its $`n`$.
- **Lemma 44.3.** Checked on $`3\le n\le20`$.

**Certificates.** `--cert FILE` writes, for every $`n`$ of a range, the offset $`p-n`$ of its witness. `--verify-cert FILE` checks each witness from scratch: $`p`$ prime, and $`\bigl(\tfrac{n!+1}{p}\bigr)=-1`$ by the reflection, with the Jacobi symbol. Every $`n`$ without a witness must be an exact solution. A certificate therefore proves "no solution in $`[a,b]`$ other than those listed", given Wilson's theorem, the primality test and the symbol.

**Hunts.** `--hunt A B --log FILE` works in blocks and resumes where it stopped. Each block writes one JSON line: counts; survivors with their exact status; how many $`n`$ needed $`j`$ primes, for each $`j`$; the hardest $`n`$; and a SHA-256 digest of the block's witnesses. `--verify-log` recomputes blocks with route N and compares digests. `--report` prints coverage, solutions and the census. A certificate for $`10^8`$ values would be hundreds of megabytes, so the large runs keep digests, and route N is the second derivation.

### Part C. Runs (13 October 2026; two cores, Python 3.13)

**Computation 44.4 ($`[1,10^9]`$).**
- **Result.** Every $`n\le10^9`$ other than $`4,5,7`$ has a witness among the first 48 primes above it. The solutions $`4,5,7`$ are settled exactly: $`m=5,11,71`$.
- **Hardest $`n`$.** The hardest non-solution is $`n=826267555`$: its witness is the 31st prime above it, $`p=826268243`$.
- **Primes per $`n`$.** $`2.0507`$ on average. The runner-up is $`n=724128809`$, with 30. The single-$`n`$ route confirms both.
- **Time.** $`3468`$ s of engine time, 29 minutes on two workers.
- **Second derivation.** Route N recomputed 60 randomly chosen blocks of $`10^6`$ values, and all 60 digests match.

This reproduces Berndt–Galway's $`10^9`$ by a different route.

**Computation 44.5 ($`[10^{15}-10^6,\,10^{15}+10^8)`$).**
- **Result.** All $`101000000`$ values have a witness. None needed more than 30 primes.
- **Second derivation.** Route N recomputed all 101 blocks, and every digest matches.
- **Hardest $`n`$.** $`n=1000000075736931`$, whose witness is the 30th prime above it, $`p=1000000075737797`$. The single-$`n`$ route (`--at`) confirms it. The runners-up need 27, 26 and 26 primes.
- **Primes per $`n`$.** $`2.0290`$ on average.
- **Time.** $`1090`$ s of engine time and about $`2400`$ s for route N, both summed over blocks; about 30 minutes of wall time on two cores.
- **The junction.** Epstein–Glickman report "the first $`10^{15}`$" values tested (Cited). The run starts $`10^6`$ below $`10^{15}`$, so the junction does not depend on whether their bound is inclusive. Together: **no solution of $`n!+1=m^2`$ for $`8\le n<10^{15}+10^8`$**.
- **Scale.** The gain is $`10^8`$ values on top of $`10^{15}`$, a relative $`10^{-7}`$. It is recorded for what it is: the first values past the published bound, checked twice.

**Computation 44.6 (the census of primes needed).**
- **Model.** Each prime above $`n`$ is a witness with probability $`\tfrac12`$, independently. The one exception is $`p=n+1`$, which is never a witness (Lemma 44.2).
- **Prediction.** An $`n`$ with $`n+1`$ composite needs $`j`$ primes with probability $`2^{-j}`$. An $`n`$ with $`n+1`$ prime needs $`j\ge2`$, with probability $`2^{-(j-1)}`$. So the mean is $`2+w`$, where $`w`$ is the share of $`n`$ with $`n+1`$ an odd prime.

| Window | $`n`$ with $`n+1`$ prime | Predicted mean $`2+w`$ | Observed | $`\chi^2`$ | dof | p |
|---|--:|--:|--:|--:|--:|--:|
| $`[1,10^7]`$ | $`664578`$ | $`2.0665`$ | $`2.0663`$ | $`14.31`$ | 19 | $`0.77`$ |
| $`[1,10^9]`$ | $`50847533`$ | $`2.0508`$ | $`2.0507`$ | $`35.43`$ | 26 | $`0.10`$ |
| $`[10^{15}-10^6,10^{15}+10^8)`$ | $`2922847`$ | $`2.0289`$ | $`2.0290`$ | $`20.67`$ | 23 | $`0.60`$ |

The coin-flip heuristic, which every published search relies on for its efficiency, fits in all three windows. The correction for $`p=n+1`$ is not cosmetic. Without it the same histograms give $`\chi^2=44376`$ ($`[1,10^7]`$, 19 dof) and $`\chi^2=84765`$ (near $`10^{15}`$, 23 dof), and the predicted mean is off by $`w`$, about 200 standard errors near $`10^{15}`$.

**Logged 44.6.1 (two low bins at $`10^9`$).** In $`[1,10^9]`$ the overall fit is $`p=0.10`$, but two bins sit about $`3\sigma`$ low: $`j=3`$ ($`131321149`$ against $`131355941`$, $`z=-3.0`$) and $`j=6`$ ($`z=-3.4`$). Split into ten chunks of $`10^8`$, the $`j=3`$ deficit appears in all ten. Near $`10^{15}`$ the same bins give $`z=-0.4`$ and $`+0.8`$. The bins were picked after looking, among some twenty-five, so this is Logged, not promoted. A candidate mechanism, not tested: the verdict of $`p`$ on $`n`$ depends only on $`m=p-1-n`$ and $`p`$ (Remark 44.6.2), and the primes above one $`n`$ are tied together by local conditions (which of their neighbours are prime), so the flips need not be exactly independent. Such an effect should shrink as $`n`$ grows, which would fit its absence near $`10^{15}`$.

**Remark 44.6.2 (the verdict depends only on the offset).** By Lemma 44.2, with $`m=p-1-n`$ (and $`m\equiv n\pmod 2`$),
```math
\Bigl(\frac{n!+1}{p}\Bigr)=\Bigl(\frac{A_m}{p}\Bigr),\qquad A_m=m!\,\bigl(m!-(-1)^m\bigr),
```
an integer that depends on $`m`$ alone, and is not a square for $`m\ge1`$ (its two factors are coprime, and $`m!`$ is a square only for $`m\le1`$). By quadratic reciprocity, $`p\mapsto(A_m/p)`$ is a Dirichlet character, so for each fixed $`m`$, half the primes are witnesses at offset $`m`$ (Dirichlet). That part of the coin-flip model is a theorem; only the independence along one $`n`$'s primes is heuristic. The first values: $`A_0=0`$ (Wilson), $`A_1=A_2=2`$, $`A_3=42`$, $`A_4=24\cdot23`$, $`A_5=120\cdot11^2`$, $`A_7=5040\cdot71^2`$. At the odd offsets $`m=5,7`$, $`m!+1`$ is a square, by Brocard itself, so for $`p\ne11,71`$ the verdict is the kernel character $`(K_m/p)`$: $`(30/p)`$ and $`(35/p)`$ (Identity 1.1).

**Remark 44.7 (near misses depend on the primes).** Epstein–Glickman's hardest $`n`$, $`602723832772967`$, passed 49 of their 50 fixed test primes. Here the first prime above it, $`602723832772979`$, is already a witness. How many tests an $`n`$ survives depends on the primes chosen. Under the model, the hardest $`n`$ among $`L`$ values needs about $`\log_2L`$ primes: 25 observed at $`L=10^7`$ ($`\log_2L\approx23`$), 31 at $`L=10^9`$ ($`\approx30`$), and 30 at $`L\approx10^8`$ near $`10^{15}`$ ($`\approx27`$). No $`n`$ is close to a solution in any sense the sieve measures.

### Grade and scope

- **Grade.**
  - 44.1–44.3 are Lemmas, proved; they are classical or elementary.
  - 44.4 and 44.5 are Computations. Every witness is a proof given Wilson's theorem, the primality test (Sorenson–Webster, Cited) and the symbol; route N derived the same witnesses independently.
  - The bound $`8\le n<10^{15}+10^8`$ is Cited (Epstein–Glickman) together with Computation 44.5.
  - 44.6 is a Computation of a heuristic model's fit; the model is a heuristic, not a theorem. 44.6.1 is Logged; 44.6.2 is a Remark, proved.
  - 44.7 is a Remark.
- **Not new.** The quadratic-residue sieve (Berndt–Galway 2000; Matson 2017; Epstein–Glickman 2020), Wilson's theorem, and the deterministic Miller–Rabin bound.
- **New here, as far as we know:**
  - the program, with four independent routes, certificates and resumable logs, in standard-library Python;
  - the first $`10^8`$ values past the published bound, checked twice;
  - the census with the correction for $`p=n+1`$, and the offset form 44.6.2.
- **What does not change.** Open 7.3 is untouched. The combined computational bound is now $`10^{15}+10^8`$, and nothing here bears on a proof.
- **For CI.** `scripts/claims_index.py` (42.7) requires every program a supplement cites to run in CI. Add `python3 scripts/brocard_hunter.py --selftest` to the certificate workflow before this supplement is merged, or the index fails.
- **Open 44.8.**
  1. Going further needs compiled code, and buys little (Proposition 45.6). At about $`10^5`$ values per core-second near $`10^{15}`$, Python covers roughly $`8\times10^9`$ values per core-day. A tenfold extension of the published bound is a multi-core-year job, even compiled.
  2. Read Matson (2017) for the method actually used.
  3. Open 43.10(1) on Naciri (2025) is unchanged: the published abstract still reads "$`x\pm1`$ is a $`k`$-free integer".

**Floor, 13 October 2026.** No Brocard solution for $`8\le n\le10^9`$ (Computation 44.4, reproducing Berndt–Galway), or for $`10^{15}-10^6\le n<10^{15}+10^8`$ (Computation 44.5); with Epstein–Glickman, none for $`8\le n<10^{15}+10^8`$. Open 7.3 is unchanged.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 9 of 18** · [← Chapter 8](chapter-08.md) · [Chapter 10 →](chapter-10.md)
