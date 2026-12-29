# Certificate scripts

Python 3, standard library only. Each exits `0` when every check passes and `1` otherwise.

| Script | Certifies | Reference |
|---|---|---|
| `framework_defs.py` | Canonical definitions: GS, GS$_-$, the 45 Sophie Germain classes, chain lanes mod 210, Euler cells, the 31-cell. Import it instead of re-typing residue lists; run it to self-check | Baseline §§3–4 |
| `master11_checks.py` | Part 1 theorems: R3, 5, 8, 9, 14, 15, 67, 75, 90, 92, 107 | Current results §8; Part 2 §R |
| `supp26_checks.py` | Exact CF of $\log_2 3$, $\log_7 2$; Rabinowitsch for $A<5000$; the 720720 / 1001 ladder; Registry 73 | Supplement 26 |
| `octoleech_bars.py` | Same bar gives $E_8\oplus E_8\oplus E_8$ (720 roots); opposite bars give Leech (0 roots); exact, ~1 min | Supplement 26.8 |
| `octoleech_tensor.py` | $s^2+s+2=0$: $L$ is a free $\mathbb{Z}[\alpha]$-module, $\alpha=\tfrac12(-1+\sqrt{-7})$; $2=s\bar s$ splits, $L/Ls\cong L/L\bar s\cong\mathbb{F}_2^4$; the code-to-lattice map on all 16 codes of length 3 (even unimodular; 2 Leech, 14 $E_8^3$); the isometries commuting with $s$ form $2{\cdot}A_7$ (5040); exact, ~80 s | Supplement 27 |
| `nebe72_counts.py` | $R_s$, $L_s$ are Hermitian $\mathbb{Z}[\alpha]$-structures on Wilson's $\Lambda_{\mathbb O}$ (196560 minimal vectors rebuilt); norm-6 vectors of Barnes $\otimes\Lambda_{\mathbb O}$: 1008000 and 612864, Nebe's Table 1 rows 8 and 7; exact, ~2 min | Supplement 28 |
| `nebe72_extremal.py` | $\Lambda'$ from $\Lambda_{\mathbb O}$ and two octonion triples: even unimodular, $s$-stable, rootless, 196560 minimal vectors; Wilson's rule $W(\Lambda')$ has no norm-6 vectors (extremal rank 72, Nebe's $\Gamma$); slot negation breaks $\Lambda'$; exact, ~1 min | Supplement 29 |
| `left_right_split.py` | Hand-proof ingredients for $sL\subseteq L$ and $Ls\subseteq L$; all 128 elements $\tfrac12(-1\pm i_0\pm\cdots)$ preserve $L$; $L_s,R_s$ commute, agree on $\mathbb Z\cdot2+\mathbb Z s$, are conjugate on $A_6$, $D^3=-7D$; $\Lambda_{\mathbb O}$ = Barnes (rank 6, 42) + rank 18 (5418) up to index $7^3$; $L_s$ does not preserve $\Lambda'$ | Supplement 36 |
| `s_to_monster.py` | $w=i_0+\cdots+i_6=2s+1$, $w^2=-7$; $L_w,R_w$ agree on $V_+$, opposite on $V_-$; $x\mapsto sxs^{-1}$ fixes $V_+$ and turns $V_-$ with cosine $-3/4$ (infinite order); $\pm\mathrm{PSL}_2(7)\times2{\cdot}A_7$ in $\mathrm{Co}_0$ from $s$; 54 frame shapes checked against Duncan–Mack-Crane Table 1; 39 Monster classes via Table 2; exact, ~20 s | Supplement 37 |
| `s_twist.py` | $\tau=\pi\circ\rho_s$ (reflect in $s$, $i_t\mapsto i_{-t}$) with $\tau(xs)=\tau(x)\bar s$, $\tau^2=1$; $\kappa(a)=\bar aC$ on the Barnes lattice; $\sigma=\kappa\otimes\tau$ is an involution of $\Lambda_{\mathbb O}$ normalizing $\mathrm{PSL}_2(7)\times2{\cdot}A_7$ with outer action; coset: 18 frame shapes, 12 Monster classes (7 new), 46 in all; exact, ~1 min | Supplement 38 |
| `co1_maximal.py` | Exactly 35280 automorphisms of $\Lambda_{\mathbb O}$ commute with an order-7 element of frame shape $7^4/1^4$, and 2352 with one of shape $1^37^3$ (counted over images of spanning minimal vectors, up to a known subgroup); so $C_{\mathrm{Co}_1}=7\times A_7$ and $7\times L_2(7)$, which with two cited facts proves $H/\lbrace\pm1\rbrace$ is the maximal $(A_7\times L_2(7)){:}2$; on $\Lambda'$, $R_s,R_{\bar s}$ integral, two generators give 15600 $=|\mathrm{SL}_2(25)|$, and $\sigma'$ ($\sigma'^2=1$, $\sigma'R_s=R_{\bar s}\sigma'$) normalizes it | Supplement 39 (39.1–39.4) |
| `lab_certify.py` | The Lab observations of 37.8: 1026 of $256^3$ slot-wise operators preserve $\Lambda_{\mathbb O}$ (1024 left, $R_s$, $R_{\bar s}$), 2 preserve $\Lambda'$; diagonal $L_t$ exactly for the 16 Hamming-code sign patterns; norm-6 counts class by class for $R_s$, $L_s$; code map at length 4: 67 codes, 16 classes, 8 rootless with 146880 norm-4 vectors (character-sum theta); the root criterion | Supplement 39 (39.6–39.10) |
| `twist_codes.py` | Codes $C_1=[I\mid B_1]$ (bordered circulant $0;2;(-1,1,-2,3,-1)$), $C_8=[I\mid N_8]$ (negacirculant $(3,-1,-3,-3,-2,3)$), $C_9=[I\mid 2S_6]$ (Paley): self-dual $[12,6,6]$ over $\mathbb F_7$, one weight distribution, pairwise inequivalent, invariant under signed-permutation groups of orders 120 (binary icosahedral), 144, 480; $\Lambda(D_{12}^\pm,C)=D_{12}^\pm\otimes\mathbb Z[\alpha]+w^{-1}E_C$ is Leech with norm-6 counts 0, 1008000, 2419200; isometries $\Lambda'\to\Lambda(D_{12}^+,C_1)$ and $\Lambda_{\mathbb O}\to\Lambda(D_{12}^-,C_8)$ carrying $R_s\mapsto\alpha$ and $\sigma',\sigma\mapsto$ complex conjugation | Supplement 40 |
| `twisted_structures.py` | The 64 classes of self-dual $[12,6]$ codes over $\mathbb F_7$ under signed permutations: automorphism groups by orbit-stabilizer backtracking, inequivalence, and $\sum1/|\mathrm{Aut}|=2\prod(7^i+1)/(2^{12}12!)$; for all 128 pairs (code, glue of $D_{12}^\pm$), an explicit norm-2 vector or a Leech lattice; norm-6 counts of the eight Leech lattices give Nebe's nos. 1, 2, 3, 6, 7 (twice), 8, 9 | Supplement 41 |
| `k3_order7.py` | The index shift $g:i_t\mapsto i_{t+1}$ fixes $s$, has frame shape $1^37^3$ on $\Lambda_{\mathbb O}$, fixes $\Lambda_+$ and moves $\Lambda_-$; on $\Lambda_-$, $R_s=g^3+g^5+g^6$ and $L_s=g+g^2+g^4$; an explicit isometry $\Lambda_-\cong\Omega_7(-1)$ (Garbagnati–Sarti's K3 lattice); all 392 twists of no. 7 ($\sigma pf$, two classes of 196), each inverting $g$; the Klein quartic K3 checks; Garbagnati–Sarti's $\sigma^*$ rebuilt from their elliptic K3 surface, and an explicit isometry $X$ of $\Lambda_-$ with $X\circ g=\sigma^*\circ X$; the discriminant action of $g$, $d$, $\sigma$, $-1$ and a Barnes-side element of order 7; the two twist classes of no. 7 matched to $(D_{12}^\mp,C_{39})$ by explicit isometries; exact, ~40 s | Supplements 50–52 |
| `registry_logged_sweep.py` | The 14 Logged entries of Part 1 regenerated with base-rate controls (Registry 36, 58, 80, 87, 97–101, 122–125, 135); 31 checks, ~2 s | Supplement 54 |
| `brocard_lock127.py` | The 71/127 lock on the Brocard–Pell unit for $4\le n\le55$: conductor $k$ as the lcm of prime-power ranks (checked against direct iteration and the exact Pell unit), $p\mid y$ iff rank divides $k$, ranks divide $p\mp1$, comparison with Proposition 45.2 and the quadratic-residue sieve, the 32 square roots of 1 mod 5040; 260 checks, ~5 s | Supplement 55 |
| `quaternionic_leech.py` | Wilson's quaternionic Leech lattice $\Lambda_{\mathcal H}$ from Basak's congruences: rank 24, det 1, 196560 vectors of norm 4; $W=R_{q_H}$ of order 6 with frame shape $1^{12}6^{12}/2^{12}3^{12}$; the layers mod $(1+i)$ are the repetition code, the hexacode and the sum-zero code over $\mathbb F_4$; $\lvert\mathrm{Aut}_{\mathbb Z[s]}(L)\rvert=5040$ and the 70 elements of $W$'s type (56 left, 14 right); the 35 Hurwitz orders in $2{\cdot}A_7$ and the 56/14 theorem; $E_8$ over $\mathcal H\otimes\mathbb Z[s]$ with explicit $c$; the explicit isometry $\Lambda_{\mathcal H}\to\Lambda_{\mathbb O}$ and $s$ as an Eisenstein block matrix; monomial automorphisms $\mathrm{PSL}_2(5)$, $\mathrm{PGL}_2(5)$; 46 checks, exact, about 3 to 5 minutes; `PLANT=1..7` must fail | Supplements 56–57 |
| `prime_word_psl2z.py` | The engine's $+$ mode in closed form and its return point; the prime word in $\mathrm{PSL}_2(\mathbb Z)$ ($S$ at a prime step, $T$ otherwise); twin absorption from $(ST)^3=1$; below $10^7$, 60178 absorptions = 58978 twins + 898 quadruplets + 161 + 159 quintuplets − 18 sextuplets, 17 merges; $\xi$ and its continued fraction; the word mod $m$; Hardy–Littlewood counts in $(10^7,10^8]$ with the box constants; 22 checks, about 30 seconds; `PLANT=1..3` must fail | Supplement 58 |
| `twin_box_variance.py` | The walk residual against null models; Theorem 59.2.1 (absorptions and merges for every $x$, from the nine admissible runs of gaps $\lbrace2,4\rbrace$ and walls $\ge6$); $\xi$ irrational; constellation counts in $(10^8,10^9]$ with `FULL=1`; the box's first and second moments; the twin variance identity and its Hardy–Littlewood prediction, no free parameters, ten moduli; 18 checks, about 20 seconds (19 with `FULL=1`, about 75 seconds); `PLANT=1..3` must fail | Supplement 59 |
| `kaprekar_collapse.py` | The base-free Kaprekar map on prime factors: the closed form equals the Lab's definition on five weight systems to $10^5$; the zero set is the prime powers; the 0-traps of $x\mapsto f(x+c)$ are $c\in\lbrace1,4,8,9\rbrace$; the collapse criterion (binary weights, 20 exact weight sets, necessity witnesses $f(53)=53$, $f(44)=45$, $f(24)=29$); 216,226 growers below $10^6$ on the primorial weights; the census of $2\le n\le2000$ (1,941 reach 0, 52 end in $(80,627)$, 6 in the 6-cycle); the audited shift report; 29 checks, about 15 s (`FULL=1` adds the recorded controls: 36 checks); `PLANT=1..3` must fail | Supplement 60 |
| `kaprekar_orbits.py` | The base-free Kaprekar map continued: the cofactor identity, the growth set at three to five factors and the finite sets $E_6,E_7,E_8$ (247, 13,449, 795,783); every start below $2^{22}$ under capped primorial, binary and four geometric weight systems (cycles, survival, basins, prime gaps); the 630 pair-power patterns for 200 gaps; the seeded samples of 61.6, 61.9, 62.3 and 62.4 redrawn; parity, the family $4P$, Table 62.1, the Dickman constants; the data files of `research/kaprekar/data/`. 140 checks, about 40 s on four cores. `FULL=1` (in CI) follows every start below $2^{25}$: 156 checks, about 3 min. `RUNS=1` replays the 25-digit runs with Node.js. Lines marked `[DIFF]` are recorded figures that do not reproduce; the claims it cannot check are printed at the end. `PLANT=1..3` must fail | Supplements 61, 62 |
| `supp63_checks.py` | Supplement 63: under weights with $W_1-W_0=1$ the shifted map $x\mapsto f(x+c)$ has cycles other than $\lbrace0\rbrace$ ($c=1$: every $p-1$; $c=4$: $(3,6)$; the family $(2c-5,3c-6)$), refuting Open 60.7(2); the finite steps of Theorem 63.2.1 (binary weights, $h(n)\le5$ for every $n\ge2$) and the census of $h$ below $2^{22}$; the regular continued fraction of $\xi$ (68,032 partial quotients) against Gauss–Kuzmin. Standard library; 16 checks, about 10 s | Supplement 63 |
| `kaprekar_descent.py` | Supplement 63.4: every start in a doubling range followed until an iterate drops below it, capped primorial weights; compares with the stored run in `research/kaprekar/data/`. CI runs $[2^{25},2^{26})$ (about 3 min); `24 25` reproduces Computation 62.3.1. NumPy for the sieve | Supplements 62, 63 |
| `adinkra_codes.py` | Adinkra codes and the lattices they build: κ(N), doubly-even self-dual code counts, Construction A roots, cospectral non-isomorphic N=16 graphs, N=4 Hurwitz order/W(F4)/3 frames/W, E8 frames, octavian 675 and the 27 of class 2A2, φ(m!) vs Weyl orders, Q⋊S4 ≅ Hamming stabiliser, ⟨R_q⟩ = W(E8)^+, the 3 completions, order 7, χ(T⁴/W(F4)) = 1, the 71×71 grid, order 7 in PSL(2,71), Pisano periods; 81 checks, ~10 s | Supplement 53 |
| `lab_observations.py` | $L\cdot L\subseteq L$ and the products of $L, Ls, L\bar s, D_8$; root products ($ab\in L\bar s$ iff $b\in D_8$); $\Lambda_{\mathbb O}$ and $\Lambda'$: 196560 each, 12240 shared, slot shapes, 12288 per nonzero character class; $s=-2$ on $\Lambda_{\mathbb O}/M$, $\bar s=-2$ on $\Lambda'/M$; 168 images of $\Lambda'$; exact, ~1 min | Supplement 30 |
| `code72.py` | Extended QR codes $p=7,23,31,47,71$: doubly even, self-dual, exact $d=4,8,8,12,12$ (two disjoint information sets); Gleason at length 72: $A_{16}=249849$ if extremal, QR72 has $A_{12}=2982$; ~10 s | Supplement 31 |
| `code72_order5.py` | Order-5 automorphism of a putative $[72,36,16]$ code: $\pi(F)\cong e_8\oplus e_8$; Burnside and 5-design congruences (all hold); the word filter keeps 1/2; $\ge 2.9\times10^{14}$ classes; seven-point Jacobi test, 815 survivors; ~50 s | Supplement 32 |
| `brocard_pell.py` | Theorems 2.1 and 4.1, Prop. 2.0, 2.5, Cor. 4.3: kernel $n!=S_n^2K_n$, integer CF of $\sqrt{n!}$, Pell unit, conductor $k$ and $V_k=S_n$; `--upto N`, `--prop20 D` | Part 2, §§1–5 |
| `brocard_audit.py` | The line-by-line audit of §§1–7, checking on finite ranges what the text proves: the unit of $\mathbb Z[S\sqrt K]$ is $\varepsilon_K^k$ with $k$ least such that $S\mid V_k$ and $N(\varepsilon_K)^k=1$ (3640 orders; Theorem 4.1 on $3\le n\le20$, false at $n=2$); Proposition 6.1 on $K\le3000$, $k\le64$, and 6.5 with equality on $4\le n\le28$; Lemma 5.1's counterexamples $n=4,5$; the rank of 71 at $n=13$ is 12; $p\mid y$ iff rank$(p)\mid k$ (every entry of Computation 2.9); even $k$ iff $(m\pm1)/2$ is a square; every table of §§1–7 recomputed; each helper against an independent route, and the boundary cases $n=1,2,3$; `--full` adds $n=21..23$. An independent SymPy cross-check is `research/brocard/crosscheck_sympy.py` (also in CI) | Supplement 43 |
| `brocard_hunter.py` | The hunter: for each $n$ the least prime $p>n$ with $((n!+1)\mid p)=-1$, by Wilson reflection; routes F (forward product), N (naive, recomputes logged blocks), D (direct); certificates and resumable hunt logs; `--selftest` | Supplement 44 |
| `brocard_bounds.py` | Local blindness; the conductor bound $j\in\lbrace1,2\rbrace$ or $3\le j\le(n+2)/4$; conductors to $n=28$; the exact kernel-unit test (`--kernel-test N`); Baker's explicit abc against Computation 44.4; the abc exponent a search bound buys; `--selftest` | Supplement 45 |
| `brocard_class.py` | The class groups behind Open 45.8: exact narrow class groups of $\mathbb Z[\sqrt{K_n}]$ by cycles of reduced forms (every $n\le40$ in the self-test, `--table N` beyond), genus theory checked class by class, the regulator on every cycle, the class number formula numerically, $N(\varepsilon_{K_n})=+1$ for $n\ge7$, Open 45.8 as $g_n<G_n$ and its 20 failures below 29; `--selftest` | Supplement 47 |
| `brocard_ledger.py` | The ledger for Open 46.6: the pool of the refined test split into large primes by interval parity, small primes by exponent parity, and the sign; Proposition 48.1 ($j=2$ is a balance); every-$n$ scans with and without the sign (`--scan N`, `--sign-scan A B`, `--candidates N W TOP`); the reach of explicit Dirichlet (`--project`); `--selftest` | Supplement 48 |
| `brocard_j.py` | The exponent of a Brocard solution: non-primitive parts of $\Phi_j(2u,1)$, signed rank halving; Theorem 46.3 ($j\in\lbrace1,2,3,6\rbrace$ for $n\ge2\cdot10^6$); survivors of the top-factor test; the refined test with $\nu_p(n!)$ even and $p\equiv(K_n/p)\pmod{2j}$; `--selftest` | Supplement 46 |
| `ring5040.py` | $\varphi(5040)=1152$, $\lambda=12$, unit-order census, 71 as the smallest involution, sandwich primes, $x^2-y^2=5040$, $\mathrm{GP}(12,6)$, $196560=39\cdot7!$ | Part 2, §9 |
| `gs_rotation.py` | Geometric Sorting: GS has density 5/18, contains 11, 23, 41, 53, 71, 83, holds 30 of the 45 Sophie Germain classes, predicted ratio 26/5 against primes; companion GS$_-$ is the second-kind ($2p-1$) set; chain lanes {89,149,179,209} mod 210; `--full` for $10^7$ | Baseline §3 (Supplement 25) |
| `golay_standard.py` | Golay standard $G=[I_{12}\mid A]$: self-dual, doubly-even, 759 octads, explicit map onto the cyclic Golay code | Part 2, Supplement 22 (Registry 32) |
| `octoleech_symmetry.py` | $g_1=G_1/2$, $g_2=G_2/2$ fix $L$, $Ls$, $L\bar s$, hence act diagonally on $\Lambda_{\mathbb O}$; `--order` regenerates $\lvert H\rvert=40320$ with centre $\lbrace\pm1\rbrace$ | Supplement 23 (Registry 66) |
| `gross_zagier.py` | Predicted factorization of $J(d_1,d_2)^2$ from $d_1,d_2$ alone; `--who p --upto N` lists pairs where $p$ divides $J$ | Supplement 24.A3 |
| `archive_checks.py` | Every number in the archive audit; `--full` sieves to $10^7$ | Supplement 24 Part B |
| `verify_pari.py` | The Appendix P census without PARI: square-free kernels, integer continued fractions and Pell units by convergents, Carmichael $\lambda$, CRT, Legendre; the twin of `verify.gp` (run with `gp -q scripts/verify.gp`); restored from `main` in October 2026 | Appendix P |
| `claims_index.py` | Not a certificate: checks that every program the documents cite exists, that CI runs every program here, and that every program a supplement of Part 2 cites runs in CI; fails if a withdrawn statement ("reduced to Type C", …) reappears unmarked; prints the supplement-to-program index. Runs on every change, text included (`claims.yml`) | Supplement 42 |

```bash
python3 scripts/framework_defs.py
python3 scripts/master11_checks.py
python3 scripts/supp26_checks.py
python3 scripts/octoleech_bars.py
python3 scripts/octoleech_tensor.py
python3 scripts/nebe72_counts.py
python3 scripts/nebe72_extremal.py
python3 scripts/left_right_split.py
python3 scripts/s_to_monster.py
python3 scripts/s_twist.py
python3 scripts/co1_maximal.py
python3 scripts/lab_certify.py
python3 scripts/twist_codes.py
python3 scripts/twisted_structures.py
python3 scripts/k3_order7.py
python3 scripts/lab_observations.py
python3 scripts/code72.py
python3 scripts/code72_order5.py
python3 scripts/brocard_pell.py                  # add --upto 16 --prop20 20000
python3 scripts/brocard_audit.py                 # add --full for n = 21..23
python3 scripts/brocard_hunter.py --selftest
python3 scripts/brocard_bounds.py --selftest     # --kernel-test N for the Pell route alone
python3 scripts/brocard_j.py --selftest          # --survivors N, --refined N
python3 scripts/brocard_class.py --selftest      # --table N for the exact class groups to n = N
python3 scripts/brocard_ledger.py --selftest     # --ledger N [--sign], --scan N, --sign-scan A B, --project
python3 scripts/quaternionic_leech.py
python3 scripts/prime_word_psl2z.py
python3 scripts/twin_box_variance.py              # FULL=1 adds the 10^9 counts
python3 scripts/kaprekar_collapse.py              # FULL=1 adds the recorded controls
python3 scripts/kaprekar_orbits.py                # FULL=1 follows every start below 2^25; RUNS=1 needs Node.js
python3 scripts/supp63_checks.py
python3 scripts/kaprekar_descent.py 25 26         # NumPy; also 24 25, 26 27, 27 28 (about 11 min)
node research/kaprekar/shift-lab/test.js
python3 scripts/ring5040.py                       # add --orders
python3 scripts/gs_rotation.py                    # add --full for 10^7
python3 scripts/golay_standard.py
python3 scripts/octoleech_symmetry.py            # add --order for the full closure
python3 scripts/gross_zagier.py -43 -163
python3 scripts/gross_zagier.py --who 71 --upto 200
python3 scripts/archive_checks.py                 # add --full for 10^7
python3 scripts/verify_pari.py
python3 scripts/claims_index.py
```

Expected: `DEFINITIONS CONSISTENT`, `CERTIFIED: Brocard-Pell dictionary`, `CERTIFIED: Supplement 43 (Brocard-Pell audit)`, `CERTIFIED: brocard_hunter self-test`, `CERTIFIED: Supplement 45 (bounds)`, `CERTIFIED: Supplement 46 (the exponent j)`, `CERTIFIED: Supplement 47 (class groups)`, `CERTIFIED: Supplement 48 (the ledger)`, `CERTIFIED: Z/5040Z identities`, `CERTIFIED: GS rotation`, `CERTIFIED GOLAY STANDARD`, `CERTIFIED: diagonal action fixes Lambda_O`, `J(-43,-163)^2 = +- 2^38 * 3^12 * 5^6 * 7^6 * 37^2 * 433^2`, `ALL CHECKS PASS`, `FAILS 0`, `CLAIMS INDEX CONSISTENT`.

CI runs all forty-one on every push: [`.github/workflows/verify.yml`](../.github/workflows/verify.yml).
