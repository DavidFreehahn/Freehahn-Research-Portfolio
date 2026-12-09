# Proofs for Proposition 2.0, Theorem 2.1, Proposition 3.1, Theorem 4.1, Lemma 5.1, Proposition 2.5

Perception Research Group · from Part 2 of the research record / Lemmas  
Correction 2.1.1 (18 September 2026): an earlier wording of Theorem 2.1 listed $`\mathrm{period}(\sqrt{n!})=2`$ as equivalent to Brocard. That is false. The statements below are the repaired ones.  
Audit (Part 2, Supplement 43, 12 October 2026): every implication below was rechecked by hand. Theorem 2.1 needs $`n\ge2`$. Theorem 4.1 needs $`n\ge3`$, and its proof now rests on Proposition 3.1, proved for every order, rather than on a census. Lemma 5.1 is corrected: Brocard alone does not give $`k=2`$. Certificate: `scripts/brocard_audit.py`.

Notation. $`n! = S_n^2 K_n`$ with $`K_n`$ square-free. $`\varepsilon_K = u+v\sqrt{K_n}>1`$ is the fundamental unit of $`\mathbb{Z}[\sqrt{K_n}]`$, and $`\varepsilon_K^k = U_k + V_k\sqrt{K_n}`$. Then $`V_k=vL_k`$, with $`(L_k)`$ the Lucas sequence with $`P=2u`$, $`Q=N(\varepsilon_K)`$. The $`+1`$ Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ is written $`X+Y\sqrt{n!}`$. For non-square $`D>0`$, $`a_0=\lfloor\sqrt{D}\rfloor`$, $`\delta=D-a_0^2`$, so $`1\le\delta\le 2a_0`$.

---

## Proposition 2.0

$`\mathrm{period}(\sqrt{D})=2`$ if and only if $`\delta\ge 2`$ and $`\delta\mid 2a_0`$. In that case $`\sqrt{D}=[a_0;\overline{2a_0/\delta,\ 2a_0}]`$. If $`\delta=1`$ ($`D=a_0^2+1`$) the period is $`1`$: $`\sqrt{D}=[a_0;\overline{2a_0}]`$. (Correction 22.2, 30 September 2026. Checked on every non-square $`D\le 200000`$. Among factorials only $`n=2`$ has $`\delta=1`$: $`n!-1\equiv 3\pmod 4`$ for $`n\ge 4`$.) Brocard’s shape $`\overline{1,2a_0}`$ is the subcase $`\delta=2a_0`$.

*Proof.* The first complete quotient has $`d_1=\delta`$ and $`a_1=\lfloor 2a_0/\delta\rfloor`$. If $`\delta\mid 2a_0`$ and $`\delta\ge 2`$, set $`t=2a_0/\delta\le a_0<2a_0`$. Then $`a_1=t`$; the next state is $`m=a_0`$, $`d=1`$, $`a=2a_0`$; the following state returns to $`(a_0,\delta,t)`$. Conversely, period 2 forces the last term $`2a_0`$ at $`d=1`$, which happens exactly when $`P_2=a_0`$, that is $`a_1\delta=2a_0`$ (Proposition 2.0.1(5)); and $`a_1\neq 2a_0`$ forces $`\delta\ge 2`$. □

Instances with period 2 and $`\delta\neq 2a_0`$: $`\sqrt{39}=[6;\overline{4,12}]`$; $`\sqrt{6}=[2;\overline{2,4}]`$ ($`3!`$).

---

## Theorem 2.1

For $`n\ge 2`$ the following are equivalent. (At $`n=1`$, $`1!=1`$ is a square, and (2), (3) are undefined.)

1. $`n!+1=m^2`$ for some integer $`m>1`$.
2. $`\sqrt{n!}=[a_0;\overline{1,\ 2a_0}]`$ with $`m=a_0+1`$.
3. The $`+1`$ Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ has $`y=1`$.

Bare period length 2 is not in the list.

*Proof.* (1)$`\Rightarrow`$(3). $`m^2-n!\cdot 1^2=1`$, and no positive $`y`$ is smaller than 1, so $`(m,1)`$ is the $`+1`$ unit.

(3)$`\Rightarrow`$(1). Immediate.

(1)$`\Rightarrow`$(2). $`m-1<\sqrt{n!}<m`$ (as $`m>1`$), so $`a_0=m-1`$ and $`\delta=n!-a_0^2=2a_0\ge2`$. Proposition 2.0 gives the block $`\overline{1,2a_0}`$.

(2)$`\Rightarrow`$(1). The period is $`\ell=2`$, so the convergent $`p_1/q_1=(a_0+1)/1`$ satisfies $`p_1^2-n!\,q_1^2=(-1)^2=1`$. □

The statement is classical: $`\sqrt{m^2-1}=[m-1;\overline{1,2m-2}]`$.

---

## Proposition 3.1 (the unit of an order)

Let $`K>1`$ be square-free, $`S\ge1`$, and $`\varepsilon=u+v\sqrt K>1`$ the fundamental unit of $`\mathbb Z[\sqrt K]`$, $`\varepsilon^j=U_j+V_j\sqrt K`$. Let $`k`$ be the least $`j\ge1`$ with $`S\mid V_j`$ and $`N(\varepsilon)^j=1`$. Then the fundamental solution of $`x^2-S^2Ky^2=1`$ is $`(U_k,V_k/S)`$. If $`x^2-S^2Ky^2=-1`$ has no solution, the norm condition is automatic. For $`S^2K=n!`$ with $`n\ge3`$ that is the case (Proposition 2.0.2; mod 3 at $`n=3`$), so $`k`$ is the least $`j`$ with $`S_n\mid V_j`$.

*Proof.* $`\mathbb Z[S\sqrt K]=\{a+b\sqrt K:S\mid b\}`$ is a ring. The $`j`$ with $`\varepsilon^j\in\mathbb Z[S\sqrt K]`$ and $`N(\varepsilon^j)=1`$ form a subgroup $`J`$ of $`\mathbb Z`$, since $`\varepsilon^{-j}=N(\varepsilon)^j\,\overline{\varepsilon^j}`$. It is nonzero: $`(\mathbb Z[\sqrt K]/S)^\times`$ is finite, so some $`\varepsilon^j\equiv1\pmod S`$, and then $`2j\in J`$. So $`J=k\mathbb Z`$. A solution $`x,y>0`$ gives a unit $`\eta=x+yS\sqrt K>1`$ of $`\mathbb Z[\sqrt K]`$, hence $`\eta=\varepsilon^j`$ with $`j\ge1`$, $`j\in J`$. Conversely each such $`\varepsilon^j`$ is a solution. The least is $`\varepsilon^k`$. If $`\mathbb Z[S\sqrt K]`$ has no unit of norm $`-1`$, every $`\varepsilon^j`$ in it has norm $`+1`$. □

At $`n=2`$ the hypothesis fails: $`1+\sqrt2`$ has norm $`-1`$, and $`V_1=1=S_2`$ although the Pell unit is $`(1+\sqrt2)^2=3+2\sqrt2`$.

---

## Theorem 4.1

For $`n\ge3`$, Brocard holds at $`n`$ if and only if $`V_k=S_n`$, where $`k`$ is the least integer with $`S_n\mid V_k`$.

*Proof.* By Proposition 3.1, $`X+Y\sqrt{n!}=\varepsilon_K^k`$. Writing both sides in $`\mathbb Z[\sqrt{K_n}]`$,
```math
U_k+V_k\sqrt{K_n}=X+Y\sqrt{n!}=X+YS_n\sqrt{K_n},
```
so $`V_k=YS_n`$. Brocard is $`Y=1`$ by Theorem 2.1(3). Hence $`V_k=S_n`$. Conversely, if $`V_k=S_n`$ then $`Y=1`$. □

At $`n=2`$ the statement is false: $`V_1=1=S_2`$, but $`3`$ is not a square. (This file used to say that the existence of $`k`$ on $`4\le n\le14`$ was "Census 3.1 / 4.2, not this theorem". Proposition 3.1 now proves it for every $`n\ge3`$.)

---

## Lemma 5.1 (corrected)

Assume $`N(\varepsilon_K)=+1`$, so $`V_2=2uv`$. The following are equivalent.

1. $`k=2`$ and $`V_2=S_n`$.
2. $`2uv=S_n`$ and $`u^2-K_nv^2=1`$.
3. $`Z^2+2Z-n!=0`$ for $`Z=2K_nv^2`$, with $`Z`$ a positive integer.
4. $`n!+1`$ is a perfect square, and $`k=2`$.

Brocard alone does not imply (1)–(3). At $`n=4`$ and $`n=5`$, $`N(\varepsilon_K)=+1`$ and Brocard holds, but $`k=1`$. (The old item (4) was "$`n!+1`$ is a perfect square"; Part 2, Correction 43.4.)

*Proof.* (1)$`\Rightarrow`$(2) is the definition of $`V_2`$. (2)$`\Rightarrow`$(1): $`S_n\mid V_2`$, so $`k\le2`$; if $`k=1`$ then $`S_n\mid v\mid 2uv=S_n`$, so $`v=S_n`$ and $`2u=1`$, impossible. From (2), $`u=S_n/(2v)`$. Substitute into the Pell equation:

```math
\frac{S_n^2}{4v^2}-K_nv^2=1\implies S_n^2-4K_nv^4=4v^2.
```

Multiply by $`K_n`$: $`n!-4(K_nv^2)^2=4K_nv^2`$. Set $`Z=2K_nv^2`$. Then $`n!-Z^2=2Z`$, i.e. $`Z^2+2Z-n!=0`$. Conversely, (3) gives $`S_n^2=4v^2(K_nv^2+1)=4u^2v^2`$, which is (2). Finally (1)$`\Leftrightarrow`$(4) is Theorem 4.1 at $`k=2`$. □

The old proof ended "an integer $`Z`$ exists iff $`1+n!`$ is square; the converse retraces the same algebra". An integer does exist, $`Z=m-1`$, but (3) asks for $`Z=2K_nv^2`$ with $`v`$ taken from $`\varepsilon_K`$.

Corollary. This does **not** eliminate $`k=2`$ for $`n\ge 8`$. It restates Theorem 4.1 when $`k=2`$. Independently of Brocard one may have $`k=2`$ and $`V_2\neq S_n`$ ($`n=11`$). For a Brocard solution, $`k`$ is even iff $`(m+1)/2`$ or $`(m-1)/2`$ is a square (Part 2, Proposition 43.9).

---

## Proposition 2.5

Let $`x^2-n!\,y^2=1`$ with $`y>0`$, and let $`p`$ be an odd prime. Then $`\gcd(x-1,x+1)\mid 2`$. Hence:

1. If $`p>n`$, then $`p\nmid n!`$, so $`p\mid y`$ iff $`x\equiv\pm 1\pmod p`$.
2. If $`x\equiv 1\pmod p`$ and $`p>n`$, then $`v_p(x+1)=0`$ and $`v_p(x-1)=2v_p(y)\ge 2`$, so $`x\equiv 1\pmod{p^2}`$.
3. If $`x\equiv-1\pmod p`$ and $`p>n`$, then $`x\equiv-1\pmod{p^2}`$.

*Proof.* $`(x-1)(x+1)=n!\,y^2`$. For odd $`p`$, $`p`$ cannot divide both $`x-1`$ and $`x+1`$, so $`\gcd(x-1,x+1)\mid 2`$. If $`p>n`$ then $`p\nmid n!`$, hence the full even valuation of $`p`$ on the right sits on $`y^2`$ and therefore on exactly one of $`x\pm 1`$. That is (1). For (2): $`x\equiv 1\pmod p`$ puts all of $`v_p((x-1)(x+1))=2v_p(y)`$ onto $`x-1`$, and $`v_p(x+1)=v_p(2)=0`$, so $`v_p(x-1)=2v_p(y)\ge 2`$. (3) is symmetric. □

At $`n=13`$, $`71>13`$, so $`71\mid y\Leftrightarrow x\equiv \pm1\pmod{71}\Leftrightarrow x\equiv \pm1\pmod{71^2}`$, and the sign is $`+`$ ($`v_{71}(y)=1`$, $`v_{71}(x-1)=2`$). The reason for the landing is Part 2, Proposition 43.7: for $`p>n`$ with $`p\nmid v`$, $`p\mid y`$ iff the rank $`r`$ of $`p`$ in $`(L_k)`$ divides $`k`$, and then $`x\equiv U_r^{k/r}\pmod p`$. At $`n=13`$, $`r=12`$, $`k=48`$, and $`48/12=4`$ is even.

---

## What a computational audit does not replace

- Corollary 4.3 ($`8\le n\le 14`$ has no Brocard solution) is a finite check. Extending `issquare(n!+1)` to $`n=24`$ or $`n=30`$ is the same kind of check; the literature bound is $`n\le 10^{15}`$.
- Open 7.3 is Brocard–Ramanujan for $`n>10^{15}`$. It is not reduced to Type C: by Theorem 4.1, Types A ($`k=1`$), B ($`k=2`$) and C ($`3\le k\le n+1`$) are all Brocard solutions, so the $`10^{15}`$ search excludes each of them below $`10^{15}`$ and none above (Part 2, Correction 43.5). What is proved about a fourth solution: $`k\le n+1`$ (Bilu–Hanrot–Voutier), $`v\mid S_n`$, and the congruences of 43.5.
- Dirichlet + 2-adic “pressure” does not close it (Census 5.3, 6.2, 7.2: $`k=2`$ at $`n=11`$; adic $`k=2`$ at $`n=10,11`$; $`k\le n+1`$ at $`n=8,10,11,14`$).
- Theorems 2.1 and 4.1 recast Brocard; they do not bound the number of solutions.
- Period 2 for some later $`n!`$ with $`\delta\mid 2a_0`$ and $`\delta\neq 2a_0`$ is not excluded by anything in this file. It would not be a Brocard solution.
