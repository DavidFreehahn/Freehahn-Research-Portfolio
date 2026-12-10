**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 16 of 19** · [← Chapter 15](chapter-15.md) · [Chapter 17 →](chapter-17.md)

---

## 56. Supplement, 2 December 2026: the quaternionic side — Wilson's Hurwitz Leech lattice, $`W`$ as a scalar, and the Hurwitz order inside $`2{\cdot}A_7`$

D. F. asked to build out the quaternion side, then to run the open questions this raised before filing. Everything below is computed in exact arithmetic except where marked Cited. In short:
- **$`\Lambda_{\mathbb H}`$ certified.** Wilson's quaternionic Leech lattice, built from the congruences printed by Basak, is the Leech lattice (56.1). Reduced modulo powers of $`\mathfrak p=(1+i)`$ it gives the repetition code, the hexacode and the sum-zero code over $`\mathbb F_4`$; the middle one is Registry 45's hexacode under an explicit monomial map (56.2).
- **$`W`$ is a Hurwitz scalar.** $`W=R_{q_H}`$ (Registry 12), applied in every slot, is an automorphism of $`\Lambda_{\mathbb H}`$ with frame shape $`1^{12}6^{12}/2^{12}3^{12}`$. Its square fixes no vector, so $`W`$ generates the centre of a $`6{\cdot}\mathrm{Suz}`$ (56.3, identification Cited). Exactly 288 of the 1152 elements of $`W(F_4)`$ act slotwise: the maps $`x\mapsto axb`$ (56.4). That is a count in Basak's coordinates; with signs and slot permutations all 1152 occur (Correction 57.1.1).
- **The same class on $`\Lambda_{\mathbb O}`$.** $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$ has 5040 elements. Its 70 elements with minimal polynomial $`\Phi_6`$ all act diagonally on $`\Lambda_{\mathbb O}`$ with the traces of $`W`$ (56.5). They are the lifts of the 35 three-cycles of $`A_7`$ on the letters $`i_0,\dots,i_6`$. A Fano line gives a right multiplication on its own quaternion subalgebra; a triangle gives a left multiplication on the subalgebra of the one line disjoint from it (56.6).
- **$`E_8`$ over the Hurwitz order.** The three-cycles on the four letters off a line generate a $`2{\cdot}A_4`$ whose integral span is the Hurwitz order $`\mathcal H`$. It commutes with $`R_s`$, and $`L`$ is free of rank 1 over $`\mathcal H\otimes\mathbb Z[s]`$ and free of rank 2 over the integers of $`\mathbb Q(\sqrt{-3},\sqrt{-7})`$ (56.7).
- **An explicit dictionary.** An isometry $`\varphi:\Lambda_{\mathbb H}\to\Lambda_{\mathbb O}`$ carries right multiplication by $`\mathcal H`$ to that Hurwitz order acting diagonally, and carries $`W`$ to the lift of the three-cycle $`(i_4\,i_5\,i_6)`$ (56.8).
- **Corrections.** The closing sentence of Registry 51 is reversed (56.9). A convention note fixes which $`2{\cdot}G_2(4)`$ the $`6{\cdot}\mathrm{Suz}`$ of $`W`$ contains (56.10).
- **Literature.** Review 56.11 records an external literature check. Two-sided closure, uniqueness of the Hurwitz structure, $`\Lambda_{24}`$ as a trace of $`P_b\otimes P_c`$, and one example each of the line and triangle cases are in print. The counts and 56.6–56.8 were not found. The check also closes the Hashimoto item left open in Supplement 51.

Certificate: `scripts/quaternionic_leech.py` (standard library, exact, 33 checks, about 3 minutes). Four planted copies (`PLANT=1` a weakened congruence, `PLANT=2` a wrong kissing number, `PLANT=3` a wrong conjugation verdict, `PLANT=4` one dictionary vector moved) each exit 1.

### Part A. The lattice

**Setting.** $`\mathcal H`$ is the Hurwitz order, $`\mathfrak p=(1+i)\mathcal H`$ (two-sided), $`\omega=\tfrac12(-1+i+j+k)`$, $`q_H=\tfrac12(1+i+j+k)=-\bar\omega`$. Following Basak (arXiv:math/0511650, §2.3; after Wilson, *J. Algebra* 77, 1982), $`\Lambda_{\mathbb H}`$ is the set of $`(v_\infty,v_0,\dots,v_4)\in\mathcal H^6`$ with
- $`v_2\equiv v_3\equiv v_4\pmod{\mathfrak p}`$;
- $`(v_1+v_4)\bar\omega+(v_2+v_3)\omega\equiv(v_0+v_1)\omega+(v_2+v_4)\bar\omega\equiv0\pmod 2`$;
- $`-v_\infty(i+j+k)+v_0+v_1+v_2+v_3+v_4\equiv0\pmod{2+2i}`$,

with the form $`\langle x,y\rangle=\tfrac12\mathop{\mathrm{Re}}\nolimits \sum\bar x_ty_t`$. (Cited: the definition.)

**Computation 56.1 ($`\Lambda_{\mathbb H}`$ is the Leech lattice).**
- The solution lattice has rank 24 and its Gram matrix is integral, even, of determinant 1.
- Its vectors with $`\sum N(v_t)\le8`$ are $`0`$ and exactly $`196560`$ vectors with $`\sum N(v_t)=8`$, that is, of norm 4. So it is even, unimodular and rootless: the Leech lattice (Conway 1969).
- The same holds with the coefficients $`\omega,\bar\omega,i+j+k`$ placed on the left.
- **Method.** Each condition is additive across the six slots, so a vector's residue state is the sum of six slot states. The count is a meet-in-the-middle join over states. The state test agrees with direct membership on 1500 test vectors.

**Computation 56.2 (the filtration by powers of $`\mathfrak p`$).** For $`k=0,1,2`$, the image of $`\Lambda_{\mathbb H}\cap\mathfrak p^k\mathcal H^6`$ in $`(\mathfrak p^k/\mathfrak p^{k+1})^6\cong\mathbb F_4^6`$ is:
- $`k=0`$: the repetition code $`[6,1,6]`$;
- $`k=1`$: a $`[6,3,4]`$ code with weights $`0^1\,4^{45}\,6^{18}`$;
- $`k=2`$: the sum-zero code $`[6,5,2]`$, weights $`0^1\,2^{45}\,3^{120}\,4^{315}\,5^{360}\,6^{183}`$.

The dimensions add to $`9=\log_4[\Lambda_{\mathbb H}:(2\mathfrak p)^6]`$. The $`k=1`$ code is exactly Registry 45's hexacode after exchanging the last two coordinates and scaling by $`(1,\bar\omega,1,\bar\omega,\bar\omega,1)`$. So Registry 44 ($`\mathcal H/\mathfrak p\cong\mathbb F_4`$) and Registry 45 (the hexacode) are the middle layer of $`\Lambda_{\mathbb H}`$.

### Part B. $`W`$ on $`\Lambda_{\mathbb H}`$

**Proposition 56.3 ($`W`$ generates the centre of a $`6{\cdot}\mathrm{Suz}`$).**
1. $`W=R_{q_H}`$, applied in every slot, maps $`\Lambda_{\mathbb H}`$ onto itself. $`W^3=-1`$, and the traces of $`W^n`$, $`n=1,\dots,6`$, are $`12,-12,-24,-12,12,24`$. The frame shape is $`1^{12}6^{12}/2^{12}3^{12}`$.
2. $`W^2=R_{q_H^2}=R_\omega`$ fixes no nonzero vector ($`\det(W^2-1)\ne0`$).
3. $`\mathrm{Co}_0`$ has exactly four classes of elements of order 3, and only one acts without fixed vectors. That class, $`3A`$, defines the complex Leech lattice, whose automorphism group is $`6{\cdot}\mathrm{Suz}`$ (Cited: ATLAS; Conway–Sloane, *Trans. AMS* 280 (1983), p. 472). So $`C(W^2)\cong6{\cdot}\mathrm{Suz}`$.
4. $`W=-(W^2)^2`$ is a polynomial in $`W^2`$, so it is central in $`C(W^2)`$. It has order 6, so it generates the centre.

*Proof.* Items 1 and 2 are exact computations on the lattice basis (certificate). Item 3 is cited. Item 4: $`q_H^2=\omega`$ and $`q_H^3=-1`$ give $`q_H=-\omega^{-1}=-\omega^2`$. □

- **Grade.** Proposition: computation exact, identification Cited.
- **For the framework.** Registry 12's operator, defined on one copy of $`\mathcal H`$ ($`D_4`$), is a scalar of the Leech lattice in Hurwitz coordinates. No map from the residue-side $`w=1361`$ to this lattice is claimed (Registry 158 stands).

**Computation 56.4 (which of the 1152 act slotwise).** All 24 left and all 24 right unit multiplications preserve $`\Lambda_{\mathbb H}`$. Of the 1152 automorphisms of $`\mathcal H`$ (the group $`W(F_4)`$), applied in every slot, exactly the 288 maps $`x\mapsto axb`$ ($`a,b`$ units) preserve $`\Lambda_{\mathbb H}`$. Conjugation $`x\mapsto\bar x`$ does not, and no element of determinant $`-1`$ does. *Correction 57.1.1: true for uniform, unsigned, unpermuted maps only; with one sign flip, conjugation preserves $`\Lambda_{\mathbb H}`$ (57.1).*
- **Credit.** Two-sided closure is stated by Conway–Sloane (1983, §2.6, p. 469) for their MOG model of the Hurwitz Leech lattice (Cited). It is verified here for Basak's model. "Exactly 288" and the failure of conjugation are new as far as we know (withdrawn, 57.1.1).

**Note 56.10 (which $`2{\cdot}G_2(4)`$).**
- In Basak's convention the coefficients sit on the right. So the left multiplications are the scalars, and the Hermitian group $`2{\cdot}G_2(4)`$ (Nebe–Sloane catalogue, entry "LAMBDA24 (The Leech lattice as a Hurwitzian lattice)") consists of maps commuting with them. It contains the right multiplications, so it contains $`W=R_{q_H}`$.
- The $`6{\cdot}\mathrm{Suz}=C(W^2)`$ of 56.3 therefore does **not** contain that $`2{\cdot}G_2(4)`$, whose centre is $`\pm1`$.
- Since $`\Lambda_{\mathbb H}`$ is two-sided (56.4), it is also a right $`\mathcal H`$-lattice. For that structure $`W`$ is a scalar, and $`C(W^2)`$ contains the group of right-$`\mathcal H`$-linear maps. By uniqueness of the Hurwitz structure (Cited, 56.11) that group is also a $`2{\cdot}G_2(4)`$; it contains the left multiplications.
- **Rule for write-ups.** Name the module structure before naming the $`2{\cdot}G_2(4)`$. The statement "$`2{\cdot}G_2(4)\subset6{\cdot}\mathrm{Suz}`$" (Wilson 2011, §5) refers to the $`6{\cdot}\mathrm{Suz}`$ of a left scalar in Basak's convention.

### Part C. The same class on $`\Lambda_{\mathbb O}`$

**Computation 56.5 (the $`\Phi_6`$-elements of $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$).** In the convention of Supplement 23, with the octonion lines $`\{t,t+1,t+3\}`$:
1. **The lattice.** $`\Lambda_{\mathbb O}`$ is even, unimodular and rootless. Counted again through the classes of $`L/2L`$, it has exactly 196560 minimal vectors. $`R_s`$ and $`L_s`$ preserve it, which reproduces Supplement 36.
2. **The group.** $`\mathrm{Aut}_{\mathbb Z[s]}(L)=\{g\in\mathrm{Aut}(L):gR_s=R_sg\}`$ has 5040 elements, by backtracking on the images of four roots. That is the order of $`2{\cdot}A_7`$ (Bachoc–Nebe 1998, Cited in 35.2; Hentschel–Krieg–Nebe give the order 5040, Cited). Element census by (order, trace on $`\mathbb R^8`$):
   - order 1 or 2: $`(1,8)^1`$, $`(2,-8)^1`$;
   - order 3: $`(3,-4)^{70}`$, $`(3,2)^{280}`$;
   - order 4 to 7: $`(4,0)^{210}`$, $`(5,-2)^{504}`$, $`(6,-2)^{280}`$, $`(6,4)^{70}`$, $`(7,1)^{720}`$;
   - order 8 to 14: $`(8,0)^{1260}`$, $`(10,2)^{504}`$, $`(12,0)^{420}`$, $`(14,-1)^{720}`$.
3. **The 70 $`\Phi_6`$-elements.** The 70 elements of type $`(6,4)`$ satisfy $`M^2-M+1=0`$, the minimal polynomial of $`W`$. All 70 act diagonally on $`\Lambda_{\mathbb O}`$. The traces of the diagonal action are $`12,-12,-24,-12,12,24`$, as for $`W`$ on $`\Lambda_{\mathbb H}`$.
4. **Not single products.** None of the 70 is $`x\mapsto ux`$ or $`x\mapsto xu`$ on all of $`\mathbb O`$, consistent with Computation 23.0.1.

- **Reading.** By Conway's uniqueness and the uniqueness of the class $`3A`$, these 70 and $`W`$ lie in one class of $`\mathrm{Co}_0`$. Computation 56.8 shows it without the citation, for one of them.

**Computation 56.6 (the line/triangle rule).** Group the 70 into 35 cyclic subgroups $`\langle M\rangle`$, and let $`T=M^2`$ be the element of order 3 in each.
1. **The seven letters.** Two of the 35 commute iff their $`T`$'s commute. The commuting graph is 4-regular. There are exactly 7 families of 15 pairwise non-commuting subgroups, and each subgroup lies in exactly 3 of them. Call the families letters, so that each subgroup gets a 3-set of letters.
2. **The labelling.** The index shift $`g:i_t\mapsto i_{t+1}`$ permutes the letters in one 7-cycle. Exactly one letter is fixed by the doubling $`d:i_t\mapsto i_{2t}`$; call it 0 and call $`g^t(0)`$ letter $`t`$. Then $`d`$ acts as $`t\mapsto2t`$.
3. **Three-cycle relations.** Two subgroups commute iff their 3-sets are disjoint. If the 3-sets meet in one letter, $`T_aT_b`$ has order 5 modulo $`\pm1`$; if they meet in two, it has order 2 or 3. These are the relations of 3-cycles in $`A_7`$, so the labelling is the action of $`2{\cdot}A_7`$ on the letters $`i_0,\dots,i_6`$.
4. **The rule.** Each subgroup preserves exactly one quaternion subalgebra $`Q_\ell=\langle1,i_a,i_b,i_c\rangle`$, $`\ell=\{a,b,c\}`$ a Fano line, and on it acts as one-sided multiplication by $`u=M(1)`$, with $`\mathop{\mathrm{Re}}\nolimits u=\tfrac12`$.
   - **A line $`\ell`$.** The subgroup preserves $`Q_\ell`$ and acts there as $`x\mapsto xu`$. There are 7 such subgroups, 14 elements.
   - **A triangle $`\Delta`$.** The subgroup preserves $`Q_\ell`$ for the unique line $`\ell`$ disjoint from $`\Delta`$, and acts there as $`x\mapsto ux`$. There are 28 such subgroups, 56 elements.
   - **Per line.** $`\ell`$ is preserved by its own 3-cycle and by the 3-cycles on the four triangles inside its complementary oval. That is $`2+8`$ elements.

- **Grade.** Computation, exact (certificate C1). Proved as Theorem 57.2.
- **Credit.** Wilson ("Conway's group and octonions", *J. Group Theory* 14, 2011, §§2, 4, 5) labels the letters of $`A_8\supset A_7`$ by $`1,i_0,\dots,i_6`$. He has $`2{\cdot}A_7`$ act diagonally on his octonionic Leech lattice, and gives one triangle that becomes a left multiplication and one line that becomes a right multiplication, in the $`\mathcal H^6`$ coordinates of his 1982 paper (Cited). The classification of all 70 is new as far as we know.

**Computation 56.7 ($`E_8`$ over $`\mathcal H\otimes\mathbb Z[s]`$).** Let $`\tau`$ be the element of order 3 on the line $`\{0,1,3\}`$.
1. **The centralizer.** $`C(\tau)`$ in $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$ has 72 elements.
2. **The $`2{\cdot}A_4`$.** The 3-cycles on the four letters of the oval $`\{2,4,5,6\}`$ generate a group $`G`$ of order 24. It commutes with $`\tau`$ and with $`R_s`$.
3. **The Hurwitz order.** The integral span of $`G`$ is a ring of rank 4 with basis $`1,I,J,\tfrac12(1+I+J+K)`$, where $`I^2=J^2=-1`$, $`IJ=-JI=K`$, and its 24 units are exactly $`G`$. So it is the Hurwitz order $`\mathcal H`$, with $`G=2{\cdot}A_4=\mathrm{SL}_2(3)`$ its unit group. In the certificate's choice, $`I`$ and $`J`$ are signed permutations of the basis $`1,i_0,\dots,i_6`$. On $`Q_{013}`$ they are left multiplication by $`-i_3`$ and by $`i_0`$.
4. **$`E_8`$ is free over $`\mathcal H\otimes\mathbb Z[s]`$.** $`L`$ is free of rank 1 over $`\mathcal H\otimes\mathbb Z[s]`$, acting through $`G`$ and $`R_s`$. 144 of the 240 roots generate it.
5. **$`E_8`$ is free over $`\mathcal O_K`$.** $`\tau`$ and $`R_s`$ commute, with $`\tau^2+\tau+1=0`$ and $`R_s^2+R_s+2=0`$. So $`\mathbb Z[\tau,R_s]\cong\mathbb Z[\omega]\otimes\mathbb Z[\alpha]`$. That is the ring of integers $`\mathcal O_K`$ of $`K=\mathbb Q(\sqrt{-3},\sqrt{-7})`$, the discriminants $`-3`$ and $`-7`$ being coprime. $`L`$ is free of rank 2 over $`\mathcal O_K`$, with explicit generators.

- **Remark.** $`2{\cdot}A_7`$ is transitive on 4-subsets. So conjugation gives 35 Hurwitz orders in $`\mathrm{End}(L)`$ commuting with $`R_s`$, one for each 4-subset of the letters.
- **With 35.2.** $`\Lambda_{\mathbb O}=P_b\otimes_{\mathbb Z[\alpha]}(E_8,R_s)`$, so as a right $`\mathcal H`$-module $`\Lambda_{\mathbb O}\cong P_b\otimes_{\mathbb Z}\mathcal H`$. Computation 56.8 makes this an explicit isometry with $`\Lambda_{\mathbb H}`$.
- **Grade.** Computation, exact (certificate C2). New as far as we know; Kirschmer's habilitation (Ch. 8–9) and Elkies–Gross (1996) were not read. The trace form and the Hermitian group are Proposition 57.3; existence is probably folklore.

**Computation 56.8 (the dictionary $`\varphi:\Lambda_{\mathbb H}\to\Lambda_{\mathbb O}`$).** Let $`\rho(i)=I`$, $`\rho(j)=J`$ as in 56.7, extended to a ring map $`\rho:\mathcal H\to\mathrm{End}(L)`$.
1. **Definition.** The certificate lists six minimal vectors $`v_1,\dots,v_6`$ of $`\Lambda_{\mathbb H}`$ and six minimal vectors $`w_1,\dots,w_6`$ of $`\Lambda_{\mathbb O}`$. Define $`\varphi(v_mb)=w_m\rho(b)`$ for $`b=1,i,j,k`$, and extend linearly.
2. **An isometry onto.** $`\varphi`$ maps a basis of $`\Lambda_{\mathbb H}`$ into $`\Lambda_{\mathbb O}`$, preserves the form, and has $`|\det|`$ equal to that of a basis of $`\Lambda_{\mathbb O}`$. So it is an isometry onto $`\Lambda_{\mathbb O}`$. The entries of its matrix have denominators 1, 2 and 4.
3. **Equivariance.** $`\varphi(xh)=\varphi(x)\rho(h)`$ for all $`h\in\mathcal H`$.
4. **Where $`W`$ goes.** $`\varphi\circ W=\rho(q_H)\circ\varphi`$. $`\rho(q_H)=\tfrac12(1+I+J+IJ)`$ lies in $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$ and generates the $`\Phi_6`$-subgroup of the triangle $`\{4,5,6\}`$. By 56.6 it acts on $`Q_{013}`$ as a left multiplication.

- **How it was found** (exploration).
  - All 196560 minimal vectors of both lattices were enumerated through residue states.
  - The $`v_m`$ were chosen in turn with the rarest inner-product signature against the earlier ones. The multiplicities were 40, 32, 2, 2 and 1.
  - A backtracking search for the $`w_m`$ under the constraints $`\langle w_m\rho(b),w_n\rangle=\langle v_mb,v_n\rangle`$ succeeded after 10 nodes.
  - The certificate checks only the result.
- **Reading.** $`W`$ on the quaternionic Leech lattice and the three-cycle $`(i_4\,i_5\,i_6)`$ of $`2{\cdot}A_7`$ on the octonionic one are the same automorphism of $`\Lambda_{24}`$, carried by an explicit map. Registry 12 now has an octonionic form that Registry 53 and Computation 23.0.1 could not reach with single products.
- **Not settled.** With this $`\varphi`$, $`\varphi^{-1}\tau\varphi`$ commutes with right multiplication by $`\mathcal H`$ but is not a left unit multiplication of $`\Lambda_{\mathbb H}`$ (Open 56.12(2)). *Closed by 57.4: it is a diagonal left multiplication by conjugates of $`\omega`$, and $`\varphi'=\varphi\circ D`$ turns it into $`L_\omega`$.*
- **Grade.** Computation, exact (certificate C3). New as far as we know.

### Part D. Corrections and review

**Correction 56.9 (Registry 51, its closing sentence).** Master 11 concludes that quaternionic structure "cannot be retrofitted onto the binary coordinates; it requires the native octavian coordinates".
- **Not the octavian coordinates.** No slotwise unit multiplication acts on $`\Lambda_{\mathbb O}`$ (Registry 53, Computation 23.0.1). The Hurwitz order acts there only through $`2{\cdot}A_4\subset2{\cdot}A_7`$ (56.7, 56.8).
- **The Hurwitz coordinates do.** Quaternionic structure is native to Hurwitz coordinates $`\mathcal H^6`$, where both one-sided unit actions hold (56.1–56.4).
- **MOG coordinates.** Conway–Sloane (1983, §2.6) give a MOG-based model in which the Leech lattice is a two-sided Hurwitz module (Cited; their map was not checked here). Registry 51's test covered the 384 uniform signed-unit row assignments only, so its conclusion is wider than its test.
- **Status.** The refutation as tested stands; the conclusion is replaced by the three points above.

**Review 56.11 (literature check, 2 December 2026).** A literature report was obtained on 56.1–56.8 and on the Hashimoto item of Supplement 51. Verdicts:

| Item | Verdict | Source |
|---|---|---|
| Two-sided unit closure (56.4) | Known | Conway–Sloane, *Trans. AMS* 280 (1983), §2.6, p. 469 |
| Exactly 288; conjugation fails (56.4) | Not found; withdrawn as new (57.1.1) | — |
| The three-code filtration (56.2) | Hexacode use known; the chain not found | Wilson 1982 not read; Bachoc, *JCTA* 78 (1997) seen as a snippet only |
| $`W`$ and $`6{\cdot}\mathrm{Suz}`$ (56.3) | Known in substance; see 56.10 | Wilson 2011 §5; Conway–Sloane 1983, pp. 468, 472 |
| Uniqueness of the Hurwitz structure on $`\Lambda_{24}`$ | Known (secondary chain) | Nebe–Sloane catalogue, citing Bachoc–Nebe, *Exp. Math.* 6 (1997), and Quebbemann |
| $`\Lambda_{24}`$ as a trace of $`P_b\otimes_{\mathbb Z[\alpha]}P_c`$ | Known | Nebe, Oberwolfach 2012 slides; Nebe, *Crelle* 673 (2012), Remark 2.7 (already 35.1) |
| Letters $`i_0,\dots,i_6`$; one line and one triangle example (56.6) | Partially known | Wilson 2011, §§2, 4, 5 |
| The 70 = 56 + 14 classification (56.6) | Not found | — |
| $`E_8`$ free over $`\mathcal H\otimes\mathbb Z[\alpha]`$ or over $`\mathcal O_K`$ (56.7) | Not found | Kirschmer habilitation, Elkies–Gross not read |
| Supplement 51: $`O_0(\Omega_7)=7{:}3`$ and $`\lvert O(\Omega_7)\rvert=14112`$ | Implied, not printed | Hashimoto, *Nagoya Math. J.* 206 (2012), Table 10.2 (#8, #33), Cor. 4.3, Thm. 5.1 |

- **For Supplement 51.** Hashimoto's tables give $`O_0(\Omega_7)\cong7{:}3`$, and his Theorem 5.1 gives $`|O(\Omega_7)|=21\cdot|O_3(\mathbb F_7)|=21\cdot672=14112`$. Neither number is printed as such. Computation 51.2 agrees with both. Its grade stays Computation, now with that derivation as a cross-check. The coinvariant lattice of a symplectic $`7{:}3`$ being $`\Omega_7`$ (51.3(2)) is implied by his Corollary 4.3.
- **Not read in full** by the report: Wilson 1982, SPLAG, the ATLAS, Bachoc 1997, Bachoc–Nebe 1997, Elkies–Gross 1996, Kirschmer's habilitation. Verdicts resting on them are marked.

**Open 56.12.**
1. Read Wilson (1982) for 56.2, and Kirschmer's habilitation (Ch. 8–9) and Elkies–Gross (1996) for 56.7.
2. Identify $`\varphi^{-1}\tau\varphi`$. It is an $`\mathcal H`$-linear automorphism of $`\Lambda_{\mathbb H}`$ of order 3 without fixed vectors. Is it conjugate, under maps commuting with right multiplication, to a left unit multiplication? *Closed by 57.4: yes.*
3. Write the form of $`E_8`$ on the free generator of 56.7 as a trace form on $`\mathcal H\otimes\mathbb Z[\alpha]`$. *Closed by 57.3.*

### Grade and scope
- **Grades.**
  - 56.1, 56.2, 56.4, 56.5, 56.6, 56.7 and 56.8 are Computations, exact.
  - 56.3 is a Proposition; its class identification is Cited.
  - 56.9 is a Correction to Registry 51, and 56.10 a convention note.
  - Review 56.11 is a review. Open 56.12 is open.
- **New here, as far as we know:**
  - the exact slotwise stabilizer, 288 of 1152 (56.4) — a coordinate count, Correction 57.1.1;
  - the three-code filtration of $`\Lambda_{\mathbb H}`$ with Registry 45's hexacode in the middle (56.2), pending Wilson 1982;
  - the line/triangle classification of the 70 $`\Phi_6`$-elements of $`2{\cdot}A_7`$ (56.6);
  - $`E_8`$ free of rank 1 over $`\mathcal H\otimes\mathbb Z[s]`$ and of rank 2 over $`\mathcal O_{\mathbb Q(\sqrt{-3},\sqrt{-7})}`$ (56.7);
  - the explicit isometry $`\varphi`$ carrying $`W`$ to $`(i_4\,i_5\,i_6)`$ (56.8).
- **Not new.**
  - Wilson's lattice and its $`2{\cdot}G_2(4)`$; two-sided closure.
  - The complex Leech lattice and $`6{\cdot}\mathrm{Suz}`$; the four classes of order 3 in $`\mathrm{Co}_0`$.
  - $`\mathrm{Aut}_{\mathbb Z[\alpha]}(E_8)`$ of order 5040.
  - Uniqueness of the Hurwitz structure; $`\Lambda_{24}=\mathop{\mathrm{Tr}}\nolimits (P_b\otimes P_c)`$.
  - The 5040 here is $`2\lvert A_7\rvert=7!`$, arithmetic; no link to Brocard's $`7!`$ is claimed, as in 49.2.
- **For the framework.**
  - The quaternionic and octonionic tracks are one picture. Registry 12's $`W`$ is a Hurwitz scalar of $`\Lambda_{24}`$.
  - On $`\Lambda_{\mathbb O}`$ the Hurwitz order sits inside $`2{\cdot}A_7=\mathrm{Aut}_{\mathbb Z[\alpha]}(E_8)`$, one copy for each 4-set of imaginary units.
  - The explicit $`\varphi`$ translates between the two.

**Floor, 2 December 2026 (quaternions).** The quaternion side is built and certified (33 checks). Registry 51's conclusion is corrected, and the Hashimoto item of Supplement 51 is closed as implied. Opens 56.12(1)–(3) are added. Opens 29.5, 31.5, 36.8 (second half), 39.11(1), 40.6(2), 41.5(1)–(3) and 50.6(1) are unchanged.

---

## 57. Supplement, 3 December 2026: the four "new as far as we know" items of Supplement 56, examined

D. F. asked to examine the four items Supplement 56 marked new as far as we know: the count 288, the 56/14 classification, $`E_8`$ over $`\mathcal H\otimes\mathbb Z[\alpha]`$, and the explicit isometry. Everything below is exact arithmetic unless marked Cited. In short:
- **The 288 is a count in Basak's coordinates (Correction 57.1.1).** Allow a sign pattern and a permutation of the six slots, and every one of the 1152 elements of $`W(F_4)`$ is the slot action of a monomial automorphism of $`\Lambda_{\mathbb H}`$. Conjugation needs one sign flip. The slot permutations form $`\mathrm{PGL}_2(5)`$ on $`\mathbb P^1(\mathbb F_5)`$ (57.1).
- **The 56/14 split is a theorem.** Each oval carries a Hurwitz order acting on the quaternion subalgebra of its complementary line by left multiplication; a line's own 3-cycle commutes with it and so acts on the right (57.2).
- **$`E_8`$ over $`\mathcal H\otimes\mathbb Z[\alpha]`$, written as a trace form.** The form is $`\mathop{\mathrm{Tr}}\nolimits _{K/\mathbb Q}\mathop{\mathrm{trd}}\nolimits (c\,x\,y^*)`$ for an explicit Hermitian $`c`$ with $`\mathop{\mathrm{nrd}}\nolimits (c)=1/14`$, and the Hermitian group is cyclic of order 6 (57.3). This closes Open 56.12(3).
- **The dictionary made two-sided.** $`\varphi^{-1}\tau\varphi`$ is a diagonal left multiplication by conjugates of $`\omega`$, and an explicit diagonal automorphism turns it into $`L_\omega`$. Under the new $`\varphi'`$, the octonion $`s`$ becomes a block matrix of Eisenstein units (57.4). This closes Open 56.12(2).
- **Novelty re-graded** item by item (57.5).

Certificate: `scripts/quaternionic_leech.py`, now 46 checks (Part D adds 13), about 3 to 4 minutes. Three new planted copies (`PLANT=5` the old reading that conjugation fails in every sign pattern, `PLANT=6` a wrong trace-form constant, `PLANT=7` the diagonal automorphism with $`k`$ in place of $`j`$) each exit 1, as do `PLANT=1`–`4`.

### Part A. The count 288

**Setting.** The slots $`(v_\infty,v_0,v_1,v_2,v_3,v_4)`$ are labelled by $`\mathbb P^1(\mathbb F_5)=\{\infty,0,1,2,3,4\}`$. Let $`\theta`$ be an automorphism of $`\mathcal H`$, applied in every slot, and let $`P`$ be a signed permutation of the slots. Write $`\sigma(x)=(1+i)x(1+i)^{-1}`$, an orientation-preserving automorphism of $`\mathcal H`$ not of the form $`x\mapsto axb`$; $`\sigma(i)=i`$, $`\sigma(j)=k`$.

**Computation 57.1 (monomial automorphisms of $`\Lambda_{\mathbb H}`$).**
1. **Counts.** For each $`\theta\in\{\mathrm{id},\ x\mapsto\bar x,\ \sigma,\ \sigma\circ\bar{\ }\}`$, exactly 1920 signed slot permutations $`P`$ make $`v\mapsto P(\theta(v))`$ an automorphism of $`\Lambda_{\mathbb H}`$: 60 permutations, each with 32 sign patterns.
2. **The permutations.** They are $`\mathrm{PSL}_2(5)`$, acting on $`\mathbb P^1(\mathbb F_5)`$, for $`\theta=\mathrm{id}`$ and $`\theta=\bar{\ }`$. They are the other coset $`\mathrm{PGL}_2(5)\setminus\mathrm{PSL}_2(5)`$ for $`\theta=\sigma`$ and $`\theta=\sigma\circ\bar{\ }`$.
3. **Conjugation.** $`(v_\infty,\dots,v_4)\mapsto(\bar v_\infty,\bar v_0,\bar v_1,\bar v_2,\bar v_3,-\bar v_4)`$ is an automorphism. No permutation is needed, only one sign.
4. **A $`\sigma`$-semilinear automorphism.** $`g(v)=(\sigma v_\infty,\ \sigma v_0,\ \sigma v_3,\ \sigma v_1,\ \sigma v_4,\ -\sigma v_2)`$ is an automorphism with $`g(xh)=g(x)\,\sigma(h)`$ for all $`h\in\mathcal H`$. Its slot permutation is $`x\mapsto2x`$ on $`\mathbb P^1(\mathbb F_5)`$; 2 is a non-square mod 5.
5. **All of $`W(F_4)`$.** Composing with the 288 maps $`x\mapsto axb`$, which preserve $`\Lambda_{\mathbb H}`$ slotwise (56.4), every one of the $`1152=4\cdot288`$ elements of $`W(F_4)`$ is the slot action of some monomial automorphism.
6. **Non-uniform units.** Diagonal automorphisms with different units in different slots also exist, for example $`\mathop{\mathrm{diag}}\nolimits (L_i,L_i,1,L_j,L_j,1)`$ (57.4).

- **Grade.** Computation, exact (certificate D1: all $`4\cdot720\cdot32`$ candidates tested, up to the global sign).
- **Reading.**
  - $`g`$ realizes the outer $`.2`$ of $`(2{\cdot}A_4\circ2{\cdot}G_2(4)).2`$, the normalizer of the Hurwitz structure (Cited: the maximal subgroup $`(A_4\times G_2(4)){:}2`$ of $`\mathrm{Co}_1`$, ATLAS), by an explicit monomial map.
  - The conjugation-type automorphism of item 3 sends right multiplication by $`h`$ to left multiplication by $`\bar h`$. So it conjugates the right-linear $`2{\cdot}G_2(4)`$ to the left-linear one: the two groups of Note 56.10 are conjugate in $`\mathrm{Co}_0`$ by an explicit signed conjugation.
  - The $`\mathrm{PSL}_2(5)`$ here comes from labelling the slots by $`\mathbb P^1(\mathbb F_5)`$, which Wilson and Basak do. No link to the Brocard solution $`m=5`$ is claimed (58.5).

**Correction 57.1.1 (to Computation 56.4 and Review 56.11).** 56.4 is true as written: among maps that act the same way in every slot, with no sign change and no slot permutation, exactly the 288 maps $`x\mapsto axb`$ preserve $`\Lambda_{\mathbb H}`$. Its last sentence, "Conjugation $`x\mapsto\bar x`$ does not, and no element of determinant $`-1`$ does", holds only in that sense; with one sign flip conjugation preserves $`\Lambda_{\mathbb H}`$ (57.1(3)). The count is a property of the coordinates, not of the lattice. The mark "new as far as we know" on "exactly 288; conjugation fails" is withdrawn.

### Part B. The 56/14 split

**Theorem 57.2 (the line/triangle rule).** Let $`2{\cdot}A_7=\mathrm{Aut}_{\mathbb Z[s]}(L)`$ act on the letters $`0,\dots,6`$ as in 56.6. For a 4-set $`C`$ of letters let $`G_C`$ be the group generated by the 3-cycle elements $`T`$ whose 3-sets lie in $`C`$.
1. **The 35 groups.** $`|G_C|=24`$ for every $`C`$. The $`\mathrm{SL}_2(3)`$ subgroups of $`2{\cdot}A_7`$ whose elements of order 3 fix no vector are exactly the 35 groups $`G_C`$, and $`2{\cdot}A_7`$ permutes them transitively.
2. **Ovals.** Let $`O`$ be an oval, the complement of a line $`\ell`$, and $`\mathcal H_O`$ the integral span of $`G_O`$, a Hurwitz order (56.7(3)). Then $`\{h(1):h\in\mathcal H_O\}`$ is a Hurwitz order in the quaternion subalgebra $`Q_\ell=\langle1,i_a,i_b,i_c\rangle`$, $`h\mapsto h(1)`$ is a ring anti-isomorphism, and every $`h\in\mathcal H_O`$ acts on $`Q_\ell`$ as left multiplication by $`h(1)`$.
3. **The other 28 four-sets** (a line plus a point). The span of the $`h(1)`$ is 4-dimensional but not closed under multiplication, and $`G_C`$ does not act on it by left multiplication.
4. **Lines.** The 3-cycle element $`\tau_\ell`$ of a line commutes with $`\mathcal H_{O}`$ for the complementary oval $`O`$, maps 1 into $`Q_\ell`$, and acts on $`Q_\ell`$ as $`x\mapsto x\,\tau_\ell(1)`$.
5. **The rule.** A triangle $`\Delta`$ misses exactly one line $`\ell'`$, so $`\Delta\subset O_{\ell'}`$, and its 3-cycle, a unit of $`\mathcal H_{O_{\ell'}}`$, acts on $`Q_{\ell'}`$ by left multiplication. Hence the 70 $`\Phi_6`$-elements split as $`28\times2=56`$ left and $`7\times2=14`$ right, as in 56.6.

*Proof.* Items 1–3 and the facts "$`\tau_\ell`$ commutes with $`\mathcal H_O`$" and "$`\tau_\ell(1)\in Q_\ell`$" in item 4 are exact computations (certificate D2: all 35 four-sets, all 7 lines). In item 4, write $`u=h(1)`$ for $`h\in\mathcal H_O`$. Then $`\tau_\ell(u)=\tau_\ell h(1)=h\,\tau_\ell(1)=u\,\tau_\ell(1)`$ by item 2, since $`\tau_\ell(1)\in Q_\ell`$. The $`u`$ span $`Q_\ell`$, so $`\tau_\ell`$ is right multiplication by $`\tau_\ell(1)`$ there. In item 5, the lines through at least one point of a triangle number $`3\cdot3-3=6`$ of the 7, so exactly one misses it. □

- **Grade.** Theorem; items 1–3 and the two facts in item 4 are exact computations (certificate D2). Computation 56.6 becomes its corollary.
- **Census, for the record** (exploration, not certified). $`2{\cdot}A_7`$ has 210 subgroups $`\mathrm{SL}_2(3)`$: the 35 above and 175 whose elements of order 3 have trace 2. It also has 35 subgroups $`Q_8\times C_3`$, the $`Q_8`$ of a 4-set with the 3-cycle on the complementary three letters.
- **Credit.** Not found in print (56.11). New as far as we know, now with a proof.

### Part C. $`E_8`$ over $`\mathcal H\otimes\mathbb Z[\alpha]`$

**Setting.** $`K=\mathbb Q(\sqrt{-7})`$, $`\alpha=s`$ acting as $`R_s`$, $`\sqrt{-7}=2s+1`$. $`B=(-1,-1)_{\mathbb Q}`$, $`A=\mathcal H\otimes\mathbb Z[\alpha]`$ with basis $`\{1,\rho(i),\rho(j),\rho(q_H)\}\otimes\{1,R_s\}`$ as in 56.7, and $`\rho(k)=\rho(i)\rho(j)`$. The involution $`x\mapsto x^*`$ is quaternion conjugation together with complex conjugation; on $`\mathrm{End}(L)`$ it is the transpose. $`T(x)=\mathop{\mathrm{Tr}}\nolimits _{K/\mathbb Q}\mathop{\mathrm{trd}}\nolimits (x)`$, which is half the trace of $`x`$ on $`L`$.

**Proposition 57.3 (the trace form).**
1. **A maximal order.** $`A`$ is a maximal order of $`B\otimes K`$, which is ramified exactly at the two primes of $`K`$ over 2.
2. **The form.** At the free generator $`v=(-1,0,0,-1,0,0,0,0)`$ of 56.7(4), for all $`x,y\in A`$,
```math
b(vx,vy)=T(c\,x\,y^*),\qquad c=\tfrac12+\sqrt{-7}\,w,\qquad w=-\tfrac1{14}\bigl(2\rho(j)+\rho(k)\bigr).
```
   $`c^*=c`$, $`T(c)=2`$, $`\mathop{\mathrm{nrd}}\nolimits (w)=5/196`$, $`\mathop{\mathrm{nrd}}\nolimits (c)=\tfrac14-7\cdot\tfrac5{196}=\tfrac1{14}`$, and $`cA=A^{\#}`$, the dual of $`A`$ under $`T(xy^*)`$.
3. **$`c`$ cannot be central.** The form $`T(xy^*)`$ on $`A`$ is the tensor product of $`\mathop{\mathrm{trd}}\nolimits (x\bar y)`$ on $`\mathcal H`$ (determinant 4) and $`\mathop{\mathrm{Tr}}\nolimits (x\bar y)`$ on $`\mathbb Z[\alpha]`$ (determinant 7), so its determinant is $`4^2\cdot7^4=38416`$. Unimodularity forces $`\mathop{\mathrm{nrd}}\nolimits (c)^4=1/38416`$, so $`\mathop{\mathrm{nrd}}\nolimits (c)=1/14`$. A Hermitian central $`c`$ lies in $`\mathbb Q`$ and would need $`c^2=1/14`$.
4. **The Hermitian group.** The centralizer of $`G_{\{2,4,5,6\}}`$ in $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$ is $`\{\pm1,\pm\tau,\pm\tau^2\}`$, cyclic of order 6, with $`\tau`$ the 3-cycle element of the complementary line $`\{0,1,3\}`$. So $`E_8`$ is a module over $`\mathbb Z[\tau]\otimes A\cong\mathbb Z[\omega]\otimes\mathcal H\otimes\mathbb Z[\alpha]`$, in agreement with 56.7(5).
5. **Uniqueness up to $`2{\cdot}A_7`$.** There are 35 such structures, one for each 4-set, permuted transitively (57.2(1)).

*Proof of 1.* $`-7\equiv1\pmod8`$, so 2 splits in $`K`$, and $`B\otimes K_{\mathfrak q}=B\otimes\mathbb Q_2`$ is a division algebra at both primes $`\mathfrak q`$ over 2. At odd $`p`$, $`\mathcal H\otimes\mathbb Z_p\cong M_2(\mathbb Z_p)`$. So the discriminant of $`A`$ over $`\mathbb Z[\alpha]`$ is $`2\,\mathbb Z[\alpha]`$, the product of the two ramified primes, which is the discriminant of a maximal order. Items 2 and 4 are exact (certificate D3); item 3 is the computation shown. □

- **Grade.** Proposition: items 1 and 3 proved, items 2 and 4 exact computations (certificate D3). Closes Open 56.12(3).
- **Credit.** Existence is a few lines from $`2{\cdot}A_7=\mathrm{Aut}_{\mathbb Z[\alpha]}(E_8)`$ (Cited, 56.7), and is probably folklore. The nearest printed analogue found: Nebe, "The unreasonable effectiveness of the tensor product" (arXiv:1201.1832, §4), a Hermitian Leech lattice over $`\mathbb Q(\sqrt{-11})`$ with automorphism group $`2{\cdot}G_2(4)`$ and endomorphism algebra the maximal order of $`\mathbb Q_{\infty,2}`$ (Cited, read 3 December 2026). The explicit $`c`$ and the group of order 6 were not found; explicit form new as far as we know.

### Part D. The dictionary made two-sided

**Computation 57.4 ($`\varphi^{-1}\tau\varphi`$, and $`\varphi'`$).** $`\varphi`$ is the isometry of 56.8; $`\tau`$ acts on $`\Lambda_{\mathbb O}`$ diagonally; slots are ordered $`(\infty,0,1,2,3,4)`$.
1. **$`\varphi^{-1}\tau\varphi`$.** It is left multiplication by $`\mathop{\mathrm{diag}}\nolimits (i\omega i^{-1},\ i\omega i^{-1},\ \omega,\ j\omega j^{-1},\ j\omega j^{-1},\ \omega)`$. All six entries are conjugate to $`\omega`$ in the unit group.
2. **The conjugator.** $`D=\mathop{\mathrm{diag}}\nolimits (L_i,L_i,1,L_j,L_j,1)`$ is an automorphism of $`\Lambda_{\mathbb H}`$. Of the $`6^6`$ diagonal maps $`\mathop{\mathrm{diag}}\nolimits (L_{g_a})`$ with $`g_a\omega g_a^{-1}`$ equal to the entries in item 1, exactly 96 are automorphisms.
3. **$`\varphi'=\varphi\circ D`$.** $`\varphi'(\omega x)=\tau\,\varphi'(x)`$ and $`\varphi'(xh)=\varphi'(x)\rho(h)`$ for all $`h\in\mathcal H`$. So left $`\omega`$ corresponds to $`\tau`$ and right $`\mathcal H`$ to $`\rho(\mathcal H)`$. This answers Open 56.12(2): yes.
4. **The octonion $`s`$ in Hurwitz coordinates.** $`\varphi'^{-1}R_s\varphi'`$ is left multiplication by the block matrix $`S=S_{\infty0}\oplus S_{13}\oplus S_{24}`$ on the slot pairs $`(\infty,0)`$, $`(1,3)`$, $`(2,4)`$, with rows indexing the output slot:
```math
S_{\infty0}=S_{24}=\begin{pmatrix}\bar\omega&-\omega\\ \bar\omega&\omega\end{pmatrix},\qquad
S_{13}=\begin{pmatrix}\omega&\bar\omega\\ -\omega&\bar\omega\end{pmatrix}.
```
   Each block has trace $`-1`$ and determinant 2, and $`S^2+S+2=0`$. All entries are Eisenstein units.

- **Reading.** In Basak's coordinates the Leech lattice is a module over $`\mathbb Z[\omega]\otimes\mathbb Z[\alpha]\otimes\mathcal H`$: $`\omega`$ acts on the left in every slot, $`\alpha`$ as the block matrix $`S`$, and $`\mathcal H`$ on the right.
- **How it was found** (exploration). $`\varphi^{-1}\tau\varphi`$ was computed from $`\varphi`$ directly, and $`D`$ read off its diagonal. A blind search over three generators of $`\mathbb Z[\omega]\otimes\mathcal H`$ was started first and stopped once the direct route worked.
- **Grade.** Computation, exact (certificate D4). Existence of some such $`\varphi'`$ follows from uniqueness of the Hurwitz structure (Cited, 56.11). The explicit $`\varphi`$, $`\varphi'`$ and $`S`$ are new as far as we know.

### Part E. Novelty, re-graded

**Review 57.5.**

| Item of 56 marked new | Status now |
|---|---|
| Exactly 288; conjugation fails (56.4) | Correction 57.1.1: a coordinate count; conjugation works with one sign flip. Withdrawn as new; 57.1 enters the Highlights instead |
| The 70 = 56 + 14 classification (56.6) | Theorem 57.2, with proof. New as far as we know |
| $`E_8`$ over $`\mathcal H\otimes\mathbb Z[\alpha]`$ (56.7) | Proposition 57.3. Existence probably folklore; the explicit $`c`$ and the group of order 6 new as far as we know |
| The isometry $`\varphi`$ (56.8) | Computation 57.4. Existence follows from uniqueness; the explicit $`\varphi'`$ and $`S`$ new as far as we know |

**Open 57.6.**
1. Carried from 56.12(1): read Wilson (1982), Kirschmer's habilitation (Ch. 8–9) and Elkies–Gross (1996).
2. Identify the structure of 57.4 over the integers of $`\mathbb Q(\sqrt{-3},\sqrt{-7})`$ on $`\Lambda_{24}`$: its automorphism group, the centralizer of $`\langle L_\omega,S\rangle`$ in $`\mathrm{Co}_0`$.
3. The full monomial automorphism group of $`\Lambda_{\mathbb H}`$ in Basak's coordinates, with non-uniform units: its order and structure.

### Grade and scope
- **Grades.** 57.1 Computation; 57.1.1 Correction to 56.4; 57.2 Theorem; 57.3 Proposition; 57.4 Computation; 57.5 review; 57.6 open.
- **Opens closed.** 56.12(2) by 57.4; 56.12(3) by 57.3. 56.12(1) carried as 57.6(1).
- **Not new.** $`\mathrm{PGL}_2(5)`$ acting on $`\mathbb P^1(\mathbb F_5)`$; the normalizer $`(A_4\times G_2(4)){:}2`$ in $`\mathrm{Co}_1`$; maximal orders of $`B\otimes K`$.

**Floor, 3 December 2026 (quaternions, second pass).** The four items of 56 are examined and re-graded; the certificate has 46 checks, all passing, and seven planted copies, all failing. Opens 56.12(2) and (3) are closed. Opens 29.5, 31.5, 36.8 (second half), 39.11(1), 40.6(2), 41.5(1)–(3), 50.6(1) and 57.6(1)–(3) are open.

---

## 58. Supplement, 3 December 2026: the prime word in the modular group

D. F. brought a side project: a visualizer engine that walks $`n=1,2,\dots`$ and treats prime steps differently. A parallel session audited the engine and proposed reading it in the modular group. This supplement checks that audit, tests whether 71, 5040 or 24 play any role, and ties the result to the twin-admissible box (Registries 14–15), the twin splitting law (Registry 90) and the Hardy–Littlewood conjecture. In short:
- **The engine** (58.1). Its $`+`$ mode has a closed form; its flip does nothing in $`\times/\div`$ mode; one reported census is corrected.
- **The prime word** (58.2). With $`B=1`$, a prime step is $`S:x\mapsto-1/x`$ and any other step is $`T:x\mapsto x+1`$. Between primes with gap $`g`$ the state moves by $`ST^{g-1}`$. Gap 1 gives $`S`$ (order 2), gap 2 gives $`ST`$ (order 3), gaps $`\ge4`$ are hyperbolic.
- **Twins are where the relations fire** (58.3). The pile-ups that would collapse the word have a full axis in the twin-admissible box. Each twin gap is absorbed into its neighbours by $`(ST)^3=1`$, and the extra absorptions are exactly the prime quadruplets, quintuplets and sextuplets.
- **A boundary point** (58.4). The backward limit $`\xi=0.72954836537051\ldots`$ has a continued fraction read off the reduced gap list.
- **71, 5040 and 24** (58.5). They were inputs to the engine, not outputs (Refuted). Brocard gives the honest bridge: modulo $`m=5,11,71`$ the vector state space has $`4!,5!,7!`$ elements. The word does not notice it.
- **Hardy–Littlewood** (58.6). With the box constants, the constellation counts and the absorption count agree with prediction to $`10^8`$.

Certificate: `scripts/prime_word_psl2z.py` (standard library; exact for every promoted claim; 22 checks; about 20 seconds). Three planted copies (`PLANT=1` a wrong absorption rule, `PLANT=2` the step $`n=1`$ read as prime and 18 merges expected, `PLANT=3` 71 recorded as an outlier) each exit 1.

### 58.1 The engine

**Computation 58.1 (audit of the engine).** $`B`$ is the engine's scale; a normal step adds or multiplies by $`n/B`$; a flipped step uses $`B/n`$ instead.
1. **$`\times/\div`$ mode.** Dividing by $`B/n`$ equals multiplying by $`n/B`$, so the flipped and normal paths agree at every step, for every $`B`$ and every trigger. The engine's "symmetry" note is this identity. (Identity.)
2. **$`+`$ mode.** A flipped step changes the result by $`-(n/B+B/n)`$. With the prime trigger,
```math
\Delta_N=-\frac1B\sum_{p\le N}p\;-\;B\sum_{p\le N}\frac1p .
```
   At $`B=71`$, $`N=24`$ this is $`-107.8343`$. The second sum is Mertens'; the first grows like $`N^2/(2\log N)`$, so the flipped path at $`B=71`$, started at 1, turns negative and returns to $`\ge0`$ at $`n=154`$ (at $`n=155`$ from 0).
3. **A prime $`B`$.** $`n/B+B/n\ge2`$, with equality only at $`n=B`$. So a prime $`B`$ matters at one step; otherwise $`B`$ sets the scale. Over $`60\le B\le80`$ the return point divided by $`B`$ runs smoothly between 2.145 and 2.188; $`B=71`$ gives 2.169 (exploration).
4. **Mode 3.** The audit described mode 3 two ways: "flips everything except multiples of $`B`$" and "fires exactly when $`n/\gcd(n,B)`$ is prime". These disagree. The second rule fires 3213 times per period at $`B=5040`$, not the 3220 reported. By firing rate, 5040 ranks 36th among $`B\le12000`$; 120 is first, then 360, 240, 180. *Correction 58.1.1.*
5. **Steps of $`1/B`$.** $`z\mapsto z+1/B`$ and $`z\mapsto-1/z`$ generate the Hecke group $`G(1/B)`$. For $`\lambda<2`$, $`G(\lambda)`$ is discrete only at $`\lambda=2\cos(\pi/q)\ge1`$ (Hecke, Cited), so not for $`B\ge2`$. Keep $`B=1`$.
6. **Interface bugs** reported by the audit (Step Shift column cumulative; values below $`10^{-9}`$ rounded to 0; a floating symmetry test; a parser crash on `1e3`) were not re-checked here; the code was not available. Logged.

- **Grade.** Identities (1, 3, 5) and Computation (2, 4), exact (certificate 58.1).

### 58.2 The prime word

**Proposition 58.2.** Take $`B=1`$, the projective state $`(p:q)`$, $`T=\begin{pmatrix}1&1\\0&1\end{pmatrix}`$ at a step $`n`$ that is not prime (including $`n=1`$), and $`S=\begin{pmatrix}0&-1\\1&0\end{pmatrix}`$ at a prime step.
1. **Letters.** Between consecutive primes with gap $`g`$, the state moves by $`A_g=ST^{g-1}=\begin{pmatrix}0&-1\\1&g-1\end{pmatrix}`$, that is $`x\mapsto-1/(x+g-1)`$. Its trace is $`g-1`$.
2. **Types.** Gap 1 (only $`2\to3`$) gives $`S`$, of order 2 in $`\mathrm{PSL}_2(\mathbb Z)`$, the rotation about $`i`$. Gap 2 gives $`ST:z\mapsto-1/(z+1)`$, of order 3, the rotation about its fixed point $`\omega=e^{2\pi i/3}`$. Gaps $`g\ge4`$ give hyperbolic elements. $`S`$ and $`ST`$ generate $`\mathrm{PSL}_2(\mathbb Z)\cong C_2*C_3`$.
3. **Start.** The steps $`n=2,3`$ cancel ($`S^2=-I`$). From the state 1 the state first reaches $`\infty`$ at $`n=17`$, so plain fractions fail and projective coordinates are needed.
4. **Twin absorption.** $`ST^b\cdot ST\cdot ST^a=\pm\,ST^{b-1}\cdot ST^{a-1}`$, from $`(ST)^3=\pm I`$. In the notation of minus continued fractions, $`[[a_1,a_2,\dots]]=a_1-1/(a_2-1/(\cdots))`$, with entries $`a=g-1`$:
```math
[[\dots,b,1,a,\dots]]=[[\dots,b-1,a-1,\dots]],\qquad [[\dots,b,0,a,\dots]]=[[\dots,b+a,\dots]].
```

- **Grade.** Proposition, proved by the matrix identities; items 3 and 4 also checked exactly (certificate 58.2).
- **What the word adds.** It is written letter by letter from the gap list, so on its own it is a re-encoding. What is new are its relations (58.3) and the limit point of its backward products (58.4); both are functions of the gaps.

### 58.3 Reduction and prime constellations

**Theorem 58.3.1 (blocked pile-ups are full axes of the box).**
1. Two gap-1 letters in a row need $`n,n+1,n+2`$ prime. The pattern $`\{0,1,2\}`$ fills the mod-2 axis, so its admissible set is empty for every even modulus.
2. Two twin letters in a row need $`p,p+2,p+4`$ prime. The pattern $`\{0,2,4\}`$ fills the mod-3 axis; this happens only at $`3,5,7`$.
3. So neither $`S^2`$ nor $`(ST)^3`$ ever collapses a run of letters past the start. Registry 90's Eisenstein half (the lower twin is $`\equiv2\pmod3`$) is the same mod-3 axis with one admissible tick, $`A_{\{0,2\}}(3)=\{2\}`$.

*Proof.* Lemma 1.2 of the twin-box note (Registries 14–15): the axis at $`p`$ has length $`p^{a-1}(p-\nu_p(H))`$, which is 0 when $`H`$ meets every class mod $`p`$. □

**Computation 58.3.2 (the reduction below $`10^7`$).** Reduce the word for the gaps from $`7\to11`$ on by the two rules of 58.2(4).
1. **Absorptions.** There are 58,978 twin gaps and 60,178 absorptions.
2. **The extras are constellations.** The 1,200 extra absorptions equal 898 quadruplets (gaps $`2,4,2`$) plus 161 and 159 quintuplets ($`4,2,4,2`$ and $`2,4,2,4`$) minus 18 sextuplets ($`4,2,4,2,4`$).
3. **Merges.** There are exactly 17 zero entries, hence 17 merges. They are exactly the 17 prime sextuplets that start above 7.
4. **After reduction** every interior entry is $`\ge2`$.
5. **An example.** The sextuplet $`97,101,103,107,109,113`$ fuses the gaps $`89\to97`$ and $`113\to127`$ into one reduced entry $`19=7+13-1`$.

- **Grade.** Computation, exact (certificate 58.3). Item 2 is an identity of counts below $`10^7`$; whether it holds for all $`x`$ is Open 58.7(4).

**Identity 58.3.3 (box counts on 5040).** By the product formula of Registry 14, $`\varphi_H(5040)`$ is: twin 360 ($`8\cdot3\cdot3\cdot5`$), quadruplet 72 ($`8\cdot3\cdot1\cdot3`$), each quintuplet 48 ($`8\cdot3\cdot1\cdot2`$), sextuplet 24 ($`8\cdot3\cdot1\cdot1`$); and 0 for $`\{0,1,2\}`$ and $`\{0,2,4\}`$. The 72 and 24 come from the mod-5 and mod-7 axes shrinking. They are not Registry 91's twin-pivot 72 or the Leech dimension 24.

### 58.4 The boundary point $`\xi`$

**Computation 58.4.1.** Let $`a_k=g_k-1`$ for the gaps from $`3\to5`$ on, so $`(a_k)=(1,1,3,1,3,1,3,5,1,5,\dots)`$, and $`\xi=\lim_K[[a_1,\dots,a_K]]`$.
1. $`\xi=0.72954836537051\ldots`$. The truncations at 200 and 400 terms agree to $`10^{-25}`$, whatever tail is appended.
2. Its regular continued fraction begins $`[0;1,2,1,2,3,3,1,2,1,2,2,2,1,1,1,3,1,17,\dots]`$. The 17 is the sextuplet of 58.3.2(5).

**Proposition 58.4.2 (the continued fraction from the gaps).** If $`[[c_1,c_2,\dots]]`$ has $`c_k\ge2`$ for $`k\ge2`$, its regular continued fraction is $`[c_1-1;\,1,\,c_2-2,\,1,\,c_3-2,\,\dots]`$, with each $`0`$ merged into its neighbours ($`[\dots,x,0,y,\dots]=[\dots,x+y,\dots]`$).

*Proof.* $`a-1/y=(a-1)+\cfrac1{1+\cfrac1{y-1}}`$, and $`y-1=[[c-1,\dots]]`$ when $`y=[[c,\dots]]`$. Induct. □

- **Use.** Fully reduce the gap word (58.3.2), then read the regular continued fraction of $`\xi`$ off it. Checked exactly on 78 tails (certificate 58.4).
- **Irrationality.** $`\xi`$ is irrational if the reduced entries are not eventually all 2. Gaps are unbounded and each reduction changes an entry by an amount bounded by the local constellation, which admissibility mod 3 and 5 limits. That is a sketch, not a proof (Open 58.7(1)).
- **Grade.** 58.4.1 Computation, exact (certificate 58.4); 58.4.2 Proposition (classical form).

### 58.5 The word mod $`m`$, and the numbers 71, 5040, 24

**Identity 58.5.1 (Brocard's bridge).** The solutions of $`n!+1=m^2`$ have $`m=5,11,71`$, all prime. So $`|\mathbb F_m^2\setminus0|=m^2-1=n!`$: the vector state of the word modulo $`m`$ has exactly $`4!=24`$, $`5!=120`$ or $`7!=5040`$ values, and $`|\mathrm{SL}_2(\mathbb F_{71})|=71\cdot7!`$. This is Brocard's equation restated.

**Computation 58.5.2 (the word mod $`m`$).** Run the word modulo $`m`$ from $`(1,1)`$ and record the state after each of the 664,579 prime steps below $`10^7`$. Every state is visited, and $`\chi^2`$ per degree of freedom (1 for uniform) is:

| $`m`$ | states | primes | random model |
|---|---|---|---|
| 5 | 24 | 0.802 | 1.013 |
| 7 | 48 | 0.873 | 0.755 |
| 11 | 120 | 0.992 | 1.000 |
| 13 | 168 | 1.086 | 1.046 |
| 67 | 4488 | 0.978 | 0.994 |
| **71** | **5040** | **0.990** | **0.976** |
| 73 | 5328 | 0.992 | 0.984 |
| 79 | 6240 | 1.027 | 1.022 |

The random model declares $`n\ge3`$ prime with probability $`1/\ln n`$ (seed 1). The word spreads evenly for every $`m`$; 71 is ordinary.

**Refuted 58.5.3 ("71, 5040 and 24 came out of the engine").** They were the engine's settings: $`B=71`$, $`N=24`$, and $`B=5040`$ for mode 3. The return point and the mode-3 rate are smooth in $`B`$ (58.1), and the word modulo 71 behaves like the word modulo 67 or 73 (58.5.2).

- **Cautions** (Logged). 5, 11 and 71 are all supersingular, which is not significant: 15 of the 20 primes up to 71 are. The modular group's own 24 (the $`\eta`$ multiplier is a 24th root of unity; $`\eta^{24}=\Delta`$) is the same for every word and every $`N`$. The $`\mathrm{PSL}_2(5)`$ of 57.1 comes from the coordinate labels.
- **Grade.** 58.5.1 Identity; 58.5.2 Computation (counts exact, $`\chi^2`$ recorded to three places); 58.5.3 Refuted.

### 58.6 Hardy–Littlewood with the box constants

**Computation 58.6.1.** For a pattern $`H`$ of size $`k`$, the Hardy–Littlewood constant is the product over all primes of the box's local factors, $`(1-\nu_p(H)/p)(1-1/p)^{-k}`$. The prediction for $`(x_1,x_2]`$ is that constant times $`\int_{x_1}^{x_2}dt/\log^kt`$.
1. **Constants.** 1.3203 (twins), 4.1512 (quadruplets), 10.1318 (each quintuplet), 17.2986 (sextuplets), matching the published values (Cited).
2. **Counts in $`(10^7,10^8]`$.**

| Pattern | Count | Count ÷ prediction |
|---|---|---|
| Twin | 381,332 | 0.999 |
| Quadruplet $`2,4,2`$ | 3,869 | 0.999 |
| Quintuplet $`2,4,2,4`$ | 537 | 0.999 |
| Quintuplet $`4,2,4,2`$ | 525 | 0.976 |
| Sextuplet | 64 | 1.223 |
| Extra absorptions (58.3.2) | 4,867 | 0.994 |

   The sextuplet excess is 1.6 standard deviations, ordinary for about 52 expected.
3. **Method note.** Count over intervals. Measured from 2, the integral over-weights small $`t`$ for dense patterns; sextuplets then come out at 0.07 and 0.24 of prediction below $`10^6`$ and $`10^7`$.
4. **The box ladder.** The constant truncated at the primes of $`N`$, $`\varphi_H(N)N^{k-1}/\varphi(N)^k`$, as a multiple of the true one:

| Pattern | 5040 | 55440 | 720720 | 12252240 |
|---|---|---|---|---|
| Twin | 1.035 | 1.025 | 1.018 | 1.014 |
| Quadruplet | 1.261 | 1.175 | 1.120 | 1.092 |
| Quintuplet | 1.507 | 1.324 | 1.215 | 1.162 |
| Sextuplet | 1.930 | 1.554 | 1.353 | 1.260 |

- **Reading.** The box's shape is exact at every level; its volume at 5040 stands in well only for twins. The denser the pattern, the more the primes from 11 on matter. This agrees with Proposition 4.1 of the twin-box note, where the truncated products decrease to $`2C_2`$.
- **Grade.** Computation: counts exact; constants and predictions floating, so recorded, not promoted (certificate 58.6).

**Open 58.7.**
1. Write the irrationality proof of $`\xi`$ (bound the reduction cascades by admissibility).
2. Compare the partial quotients of $`\xi`$ with the Gauss–Kuzmin law.
3. Extend 58.6 to $`10^9`$ with a segmented sieve; sextuplets would then number in the hundreds.
4. Prove that the extra absorptions equal quadruplets plus quintuplets minus sextuplets for all $`x`$, or find the first denser constellation that breaks it.

*Status after Supplement 59:* (1) closed by Theorem 59.3.1; (3) closed by Computation 59.4.1; (4) closed by Theorem 59.2.1; (2) carried as Open 59.7(3). The interface bugs of 58.1(6) are confirmed and fixed (Correction 59.0).

### Grade and scope
- **Grades.** 58.1 Identities and Computation, with Correction 58.1.1; 58.2 Proposition; 58.3.1 Theorem; 58.3.2 Computation; 58.3.3 Identity; 58.4.1 Computation; 58.4.2 Proposition; 58.5.1 Identity; 58.5.2 Computation; 58.5.3 Refuted; 58.6.1 Computation; 58.7 open.
- **New here, as far as we know:** reading the twin-admissible box as the obstruction to collapsing the prime word in $`\mathrm{PSL}_2(\mathbb Z)`$, with the absorption count split by constellation type (58.3), and the boundary point $`\xi`$ with its continued fraction read off the reduced gaps (58.4). Both are statements about the gap list, and their rates are those Hardy–Littlewood predicts (58.6).
- **Not new.** $`\mathrm{PSL}_2(\mathbb Z)\cong C_2*C_3`$; minus continued fractions and their conversion; Hecke's discreteness criterion; the Hardy–Littlewood constants; Brocard's three solutions.

**Floor, 3 December 2026 (prime word).** The side project is filed with a 22-check certificate, all passing, and three planted copies, all failing. The claim that 71, 5040 and 24 came out of the engine is refuted. Opens 58.7(1)–(4) are added.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 16 of 19** · [← Chapter 15](chapter-15.md) · [Chapter 17 →](chapter-17.md)
