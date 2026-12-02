#!/usr/bin/env python3
"""twisted_structures.py -- every Hermitian Leech structure that can be twisted, and all of its twists (Master 12, Supplement 41).

By Theorem 40.1 a Hermitian Z[alpha]-structure on the Leech lattice together with an antilinear involutive isometry (a twist)
is the same thing as a pair (E, C): E = D12+ or D12- (the fixed lattice) and C a self-dual code of length 12 over F_7 with
Lambda(E, C) = E (x) Z[alpha] + w^{-1} E_C free of roots.

41.1  The self-dual [12, 6] codes over F_7 fall into exactly 64 classes under signed permutations. Certified by the mass
      formula: the number of self-dual codes is 2 prod_{i=1}^{5} (7^i + 1), and sum 1/|Aut(C)| over the 64 listed codes equals
      that number over 2^12 12!. Automorphism groups by backtracking (orbit-stabilizer); inequivalence by invariants and an
      exhaustive search.
41.3  Of the 128 lattices Lambda(D12+-, C), 120 contain an explicit vector of norm 2; the other 8 are Leech lattices.
41.4  Their norm-6 counts identify them: Nebe's structures nos. 1, 2, 3, 6, 8, 9 once each and no. 7 twice. So every
      structure that is Galois-invariant has a twist that is an involution, and there are exactly 8 twisted Hermitian Leech
      lattices up to isometry.

Exact arithmetic, standard library only, about three minutes. Exit 0 iff every check passes.
"""
import itertools
import math
import sys
from fractions import Fraction as F

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")


# ---------------- data ----------------
# the 64 classes of self-dual codes (6 generator rows, digits mod 7), found by sampling and certified complete below
CODES = [
    "100006056513 010004016601 001006024211 000106032662 000016015465 000000111646",
    "100002006543 010005045401 001004026612 000101035266 000014011066 000000124415",
    "100000104661 010000214115 001000315121 000100316262 000010444326 000001363234",
    "100000554161 010000531566 001000035513 000100361601 000010136610 000001442441",
    "100000652146 010000466515 001000215114 000100626312 000010141526 000001513156",
    "100000042124 010000654450 001000460524 000100413445 000010211531 000001252052",
    "100000443642 010000351665 001000644250 000100413324 000010554161 000001302214",
    "100004053506 010005062311 001003006245 000105034346 000011053053 000000133625",
    "100000461221 010000456305 001000533634 000100106164 000010550143 000001041523",
    "100000153023 010000213053 001000123305 000100334632 000010562440 000001666666",
    "100000242223 010000041542 001000364505 000100302263 000010554422 000001620345",
    "100000154024 010000534105 001000355553 000100102435 000010662241 000001235360",
    "100000446234 010000631221 001000020521 000100403212 000010261465 000001256311",
    "100000560445 010000262366 001000263420 000100203513 000010412662 000001431423",
    "100000155646 010000344326 001000353644 000100231651 000010220252 000001055552",
    "100000311655 010000535545 001000403152 000100446505 000010665635 000001401410",
    "100000556646 010000411526 001000230456 000100116640 000010454501 000001016614",
    "100000561312 010000161401 001000036422 000100412420 000010305653 000001564203",
    "100000314502 010000340512 001000415334 000100101646 000010513121 000001365121",
    "100000535422 010000324341 001000502620 000100136300 000010021342 000001416262",
    "100000651315 010000464505 001000600144 000100142665 000010244102 000001225234",
    "100000365434 010000501453 001000602550 000100213112 000010633432 000001140306",
    "100000310603 010000606663 001000613101 000100541530 000010540246 000001603410",
    "100000024264 010000465450 001000463435 000100154112 000010216426 000001244464",
    "100000445650 010000310140 001000462612 000100555335 000010620022 000001416101",
    "100004030106 010001035615 001002011623 000102053325 000014022031 000000104141",
    "100000504415 010000212403 001000354346 000100046360 000010640532 000001425604",
    "100000656000 010000411622 001000153333 000100632615 000010015354 000001161041",
    "100000325545 010000023315 001000564320 000100431001 000010613625 000001564530",
    "100000352545 010000130306 001000310036 000100426126 000010216264 000001360352",
    "100000543021 010000245401 001000036352 000100561451 000010622005 000001031014",
    "100000412305 010000431544 001000216263 000100665415 000010423015 000001356162",
    "100000234252 010000365204 001000600056 000100356420 000010523425 000001032123",
    "100000143533 010000055206 001000335436 000100661401 000010026202 000001306535",
    "100006044505 010003045026 001006060200 000101004460 000011056321 000000155620",
    "100000125613 010000333451 001000666242 000100124343 000010264433 000001563343",
    "100000400131 010000332341 001000333645 000100645216 000010506234 000001303122",
    "100000101304 010000403606 001000640406 000100564420 000010110361 000001536211",
    "100000402546 010000056600 001000662000 000100056544 000010333564 000001631061",
    "100020043225 010010066611 001000035365 000110002423 000001026010 000000121544",
    "100000611661 010000500562 001000100102 000100602243 000010455161 000001212361",
    "100000406616 010001400046 001001500600 000100202336 000015100323 000000011021",
    "100000434315 010000100051 001000000665 000100101340 000010336250 000001034212",
    "100000511462 010000514230 001000206335 000100556311 000010400403 000001301104",
    "100000656635 010000352455 001000500040 000100533364 000010312054 000001034606",
    "100000300141 010000014310 001000335056 000100054000 000010656623 000001135333",
    "100006001141 010002064024 001005016236 000103030265 000014043541 000000100032",
    "100000025331 010000651263 001000625020 000100450642 000010425554 000001000305",
    "100000242630 010000120220 001000616460 000100262164 000010664660 000001454255",
    "100000621564 010000541023 001000463345 000100601020 000010220015 000001136011",
    "100000136160 010000502510 001000534144 000100161410 000010416562 000001102100",
    "100360002126 010410002126 001320000000 000001004131 000000101144 000000014316",
    "100000400664 010000100436 001000400613 000100355553 000010564665 000001360553",
    "100000065550 010000015502 001000360310 000100520150 000010046603 000001055120",
    "100000436453 010000514035 001000165536 000100402000 000010263023 000001060065",
    "100004006014 010000000054 001004003256 000100035142 000014005514 000000123214",
    "100020300000 010050600010 001060306515 000150604121 000001004500 000000016506",
    "100000632530 010000545310 001000513334 000100326665 000010053000 000001400500",
    "100000020101 010004001542 001006005423 000104005000 000011002502 000000130404",
    "100000350241 010000300005 001005500364 000100230653 000013100245 000000001450",
    "100000040005 010000306360 001000304110 000100050003 000010606430 000001603140",
    "100000602010 010000000204 001000622020 000100000302 000010212050 000001066020",
    "100000005606 010040020000 001050040000 000100001441 000001002152 000000105400",
    "104500000000 012400000000 000010000305 000001002030 000000103050 000000010504",
]
# the 8 rootless lattices: code number, glue sign, Nebe structure, LLL-reduced basis in coordinates 14 (a | b), x = a + b alpha
ROOTLESS = [{"code":1,"glue":1,"structure":8,"basis":[[0,2,0,0,0,10,0,8,10,8,0,2,0,4,0,0,0,6,0,2,6,2,0,4],[0,-2,0,2,-2,-2,0,-4,-2,-4,0,-2,0,-4,0,4,-4,-4,0,6,-4,6,0,-4],[0,-2,0,2,0,-8,-2,-6,-8,2,10,0,0,-4,0,4,0,-2,-4,2,-2,4,6,0],[0,0,0,0,2,8,-2,-2,8,6,10,2,0,0,0,0,4,2,-4,-4,2,-2,6,4],[-1,-1,-1,1,-1,-7,-1,1,-3,-3,1,3,-2,-2,-2,2,-2,0,-2,2,-6,8,2,6],[1,1,1,-1,1,-7,1,-1,3,-11,-1,-3,2,2,2,-2,2,0,2,-2,6,-8,-2,-6],[0,0,0,-2,0,-2,2,-2,-2,4,4,-2,0,0,0,-4,0,-4,4,-4,-4,-6,-6,-4],[0,2,0,0,0,10,0,-6,-4,8,0,2,0,4,0,0,0,6,0,2,6,2,0,4],[1,-1,-1,1,-1,-3,3,9,-3,-5,-1,1,2,-2,-2,2,-2,-6,6,4,-6,4,-2,2],[-1,-1,1,-1,-1,-1,-1,-1,-1,-9,5,-5,-2,-2,2,-2,-2,-2,-2,-2,-2,-4,-4,-10],[1,1,-1,-1,1,-1,-1,-9,-3,-3,-5,-3,2,2,-2,-2,2,-2,-2,-4,-6,-6,4,-6],[1,-1,1,1,1,-1,-3,3,1,11,-7,1,2,-2,2,2,2,-2,-6,6,2,8,0,2],[-1,1,1,-1,-1,9,1,-3,3,7,7,-7,-2,2,2,-2,-2,4,2,-6,6,0,0,0],[-1,1,1,-1,-1,9,1,-3,3,7,-7,7,-2,2,2,-2,-2,4,2,-6,6,0,0,0],[-1,-3,1,1,1,-1,-7,1,5,-9,-5,1,-2,-6,2,2,2,-2,0,2,-4,-4,4,2],[0,0,2,0,-2,0,10,8,8,10,0,0,0,0,4,0,-4,0,6,2,2,6,0,0],[0,0,0,0,0,0,-2,-4,6,6,-2,4,0,0,0,0,0,0,-4,-8,-2,-2,-4,8],[1,-1,3,1,1,-7,1,1,1,11,-1,-3,2,-2,6,2,2,0,2,2,2,8,-2,-6],[3,-1,-1,-1,1,-7,1,1,-7,-7,5,-3,6,-2,-2,-2,2,0,2,2,0,0,-4,-6],[-2,0,-2,0,-8,-2,0,2,-4,-8,-2,-2,-4,0,-4,0,-2,-4,0,4,-8,-2,-4,-4],[-5,-3,-3,-3,-1,5,-5,11,-1,3,-3,-3,-3,1,1,1,5,3,-3,1,5,-1,1,1],[-3,3,-3,-3,1,5,3,11,5,-1,-3,5,1,-1,1,1,-5,3,-1,1,3,5,1,3],[-2,-4,4,-4,2,10,4,4,4,6,2,6,3,-1,1,-1,-3,-1,1,1,1,5,-3,5],[4,4,4,-2,-4,-2,-4,6,10,-2,-6,-4,1,1,1,3,-1,3,-1,5,-1,3,-5,-1]]},{"code":4,"glue":1,"structure":2,"basis":[[-1,1,-1,-1,-1,-1,5,7,3,1,-5,9,-2,2,-2,-2,-2,-2,-4,0,6,2,4,4],[0,0,0,0,0,0,0,14,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,14,0,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,-14,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,-14,-14,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,14,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,-8,2,2,2,0,0,8,-10,6,0,-2,0,-2,4,4,4,0,0,2,-6,-2,0,-4],[0,8,-2,-2,-2,0,0,6,10,8,0,2,0,2,-4,-4,-4,0,0,-2,6,2,0,4],[4,4,4,4,2,4,-4,12,6,-2,-4,6,1,1,1,1,-3,1,-1,3,5,3,-1,5],[4,4,2,4,4,4,8,4,-2,6,-2,-4,1,1,-3,1,1,1,-5,1,3,5,3,-1],[0,-8,2,2,0,2,8,2,-6,-2,6,-2,0,-2,4,4,0,4,2,4,2,-4,-2,-4],[2,-2,4,4,4,-2,2,10,6,-2,-2,-4,-3,3,1,1,1,3,-3,-1,5,3,3,-1],[-1,1,-1,1,-1,-3,7,-5,-5,5,1,1,-2,2,-2,2,-2,-6,0,4,4,-4,2,2],[-2,-4,-4,-2,-2,-2,-4,-10,2,-2,-4,-6,3,-1,-1,3,3,3,-1,1,-3,3,-1,-5],[-1,-7,1,-1,-3,5,-9,1,-5,1,1,1,-2,0,2,-2,-6,-4,-4,2,4,2,2,2],[1,1,-1,1,-1,-3,-9,5,-1,7,9,-1,2,2,-2,2,-2,-6,-4,-4,-2,0,4,-2],[0,0,-2,0,-2,0,8,4,2,2,8,8,0,0,-4,0,-4,0,2,-6,4,4,2,2],[2,0,-2,0,0,0,8,-6,-6,0,-8,4,4,0,-4,0,0,0,2,2,2,0,-2,8],[1,1,-1,-1,-9,-7,7,7,9,-1,-1,7,2,2,-2,-2,-4,0,0,0,4,-2,-2,0],[-1,1,-1,-3,3,-1,-3,5,9,1,1,1,-2,2,-2,-6,6,-2,-6,-4,4,2,2,2],[3,-1,5,3,-5,3,3,3,5,-3,3,13,-1,5,3,-1,-3,-1,-1,-1,3,1,-1,5],[-2,0,-2,2,0,-8,-2,-2,2,8,8,-8,-4,0,-4,4,0,-2,-4,-4,4,2,2,-2],[1,-3,-5,3,3,-3,11,-3,-1,-5,-3,5,-5,1,-3,-1,-1,1,1,1,5,-3,1,3],[0,0,0,-4,2,0,-8,0,6,-2,0,-10,0,0,0,6,4,0,-2,0,-2,-4,0,-6]]},{"code":5,"glue":-1,"structure":3,"basis":[[0,0,0,-2,0,2,-4,8,-2,-8,2,8,0,0,0,-4,0,4,6,2,-4,-2,4,2],[0,0,0,0,0,0,-14,14,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,-14,0,0,0,-14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,-14,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,-14,0,14,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[-1,-1,1,-1,1,-1,-13,-1,-3,1,3,1,-2,-2,2,-2,2,-2,2,-2,-6,2,6,2],[0,0,0,0,0,0,0,-14,14,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,2,0,0,0,-2,8,0,4,-6,0,10,0,4,0,0,0,-4,2,0,-6,2,0,6],[-1,-1,1,-1,-1,-3,7,1,-9,-9,1,9,-2,-2,2,-2,-2,-6,0,2,-4,-4,2,4],[-1,-1,-1,1,-1,-1,-3,1,1,3,1,-13,-2,-2,-2,2,-2,-2,-6,2,2,6,2,2],[-2,-8,0,0,-2,2,8,2,-6,-2,2,-6,-4,-2,0,0,-4,4,2,4,2,-4,4,2],[1,1,1,1,-1,1,7,-1,-11,-5,1,7,2,2,2,2,-2,2,0,-2,-8,4,2,0],[0,-6,2,-2,0,4,0,0,-8,-8,0,6,0,2,4,-4,0,8,0,0,-2,-2,0,-2],[0,0,2,2,-2,2,2,-6,-6,-6,2,6,0,0,4,4,-4,4,4,2,2,2,4,-2],[0,8,-2,0,2,0,2,2,-8,-10,0,-6,0,2,-4,0,4,0,4,4,-2,-6,0,2],[0,0,0,-6,-2,6,-2,-6,-8,8,0,-6,0,0,0,2,-4,-2,-4,2,-2,2,0,2],[2,2,4,4,4,-2,6,12,-4,-4,-2,2,-3,-3,1,1,1,3,5,3,-1,-1,3,-3],[-3,1,-1,-9,1,-1,1,-5,-9,-7,1,1,-6,2,-2,-4,2,-2,2,4,-4,0,2,2],[4,2,6,6,4,-4,4,10,2,2,4,-4,1,-3,5,5,1,-1,1,-1,-3,-3,1,-1],[0,2,0,-2,0,2,8,-10,-8,0,-2,-6,0,4,0,-4,0,4,2,-6,-2,0,-4,2],[0,-2,0,-10,8,0,-8,2,-2,6,2,0,0,-4,0,-6,2,0,-2,4,-4,-2,4,0],[1,-1,1,1,-1,7,7,-9,-7,1,7,-9,2,-2,2,2,-2,0,0,-4,0,2,0,-4],[-5,-5,-3,-3,-3,5,-1,5,3,3,5,9,-3,-3,1,1,1,3,5,3,-1,-1,3,-3],[3,-3,-3,5,3,-1,1,3,3,11,-5,5,-1,1,1,3,-1,5,-5,-1,-1,1,-3,3]]},{"code":39,"glue":1,"structure":7,"basis":[[-1,-1,1,-1,-11,-1,-1,3,1,-7,3,-1,-2,-2,2,-2,-8,-2,-2,6,2,0,6,-2],[-1,-1,-1,-1,-11,-1,1,1,-7,-3,-1,-3,-2,-2,-2,-2,-8,-2,2,2,0,-6,-2,-6],[0,-2,0,0,-2,2,0,-8,0,-12,0,-2,0,-4,0,0,-4,4,0,-2,0,-10,0,-4],[0,0,0,0,0,0,0,0,-14,14,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,-14,0,0,0,-14,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[1,-1,1,1,9,3,-1,5,7,5,1,1,2,-2,2,2,4,6,-2,-4,0,-4,2,2],[0,0,0,-2,-2,-2,2,0,0,-12,2,2,0,0,0,-4,-4,-4,4,0,0,4,4,4],[1,-1,1,-1,7,1,1,-9,7,7,3,3,2,-2,2,-2,0,2,2,-4,0,0,6,6],[0,-2,2,2,0,2,0,-2,0,-12,2,0,0,-4,4,4,0,4,0,-4,0,4,4,0],[0,0,0,0,0,-2,0,-4,-12,0,-2,0,0,0,0,0,0,-4,0,-8,4,0,-4,0],[-1,1,-1,-1,-9,-1,-1,9,3,-1,7,-9,-2,2,-2,-2,-4,-2,-2,4,6,-2,0,-4],[0,-2,2,0,-2,0,0,-6,-2,-6,10,-6,0,-4,4,0,-4,0,0,2,-4,2,6,2],[0,0,0,2,2,0,0,0,-10,8,4,6,0,0,0,4,4,0,0,0,-6,2,-6,-2],[-3,-1,-1,-1,-1,-1,-1,3,-1,-3,1,-7,-6,-2,-2,-2,-2,-2,-2,6,-2,8,2,0],[0,0,0,-2,-2,2,0,-10,-6,-8,-2,8,0,0,0,-4,-4,4,0,-6,2,-2,-4,2],[-1,1,1,1,-7,-9,1,3,-1,-5,-5,1,-2,2,2,2,0,-4,2,6,-2,4,4,2],[-2,-2,-2,-4,4,-2,-4,4,4,12,-2,6,3,3,3,-1,1,3,-1,1,1,3,3,5],[-3,-1,-3,3,3,-5,3,-3,5,13,-5,-3,1,5,1,-1,-1,-3,-1,1,3,5,-3,1],[0,2,0,0,2,0,10,-10,-6,6,0,0,0,4,0,0,4,0,6,-6,2,-2,0,0],[0,-2,0,-2,-4,-6,-2,0,2,-2,-6,-2,0,-4,0,-4,-8,2,-4,0,4,-4,2,-4],[0,0,-2,-6,8,2,0,-2,4,-2,6,0,0,0,-4,2,2,4,0,-4,-6,-4,-2,0],[1,-1,-1,-7,1,1,1,-1,-1,5,7,3,2,-2,-2,0,2,2,2,-2,-2,10,0,6],[5,3,-5,5,-3,-3,3,-5,3,-1,-5,-5,3,-1,-3,3,1,1,-1,-3,-1,-9,-3,-3],[-3,5,-3,-3,3,3,-3,-5,1,9,1,3,1,3,1,1,-1,-1,1,-3,-5,-3,-5,-1]]},{"code":39,"glue":-1,"structure":7,"basis":[[-1,1,-1,-1,-9,-1,-1,9,3,-1,-7,-9,-2,2,-2,-2,-4,-2,-2,4,6,-2,0,-4],[0,0,0,0,14,0,0,0,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,-14,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,14,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,-14,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,14,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[1,-1,1,1,9,3,-1,-9,7,5,1,1,2,-2,2,2,4,6,-2,-4,0,-4,2,2],[0,0,0,0,-14,0,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,-2,-2,0,0,0,-4,6,-4,-6,0,0,0,-4,-4,0,0,0,6,-2,6,2],[-2,-2,-2,-2,6,2,0,-8,-6,-2,8,0,-4,-4,-4,-4,-2,4,0,-2,2,-4,2,0],[2,0,2,2,6,-2,2,0,-4,0,-2,6,4,0,4,4,-2,-4,4,0,-8,0,-4,-2],[0,0,0,-2,-2,-2,-2,-8,-4,-4,0,0,0,0,0,-4,-4,-4,-4,-2,6,-8,0,0],[0,2,-2,-2,0,0,0,-8,12,-2,0,0,0,4,-4,-4,0,0,0,-2,10,-4,0,0],[-1,-1,1,1,-9,-3,-1,-1,-7,1,-9,-9,-2,-2,2,2,-4,-6,-2,-2,0,2,-4,-4],[-4,-2,-2,-2,2,-4,-4,6,4,2,-4,-12,-1,3,3,3,-3,-1,-1,5,1,-3,-1,-3],[3,3,3,3,5,-1,3,-13,3,-3,-5,5,-1,-1,-1,-1,3,5,-1,-5,-1,1,-3,3],[1,-1,-1,-1,-7,1,5,-7,1,7,-7,-5,2,-2,-2,-2,0,2,-4,0,2,0,0,4],[-3,1,1,-1,1,-3,-1,3,9,1,-1,-9,-6,2,2,-2,2,-6,-2,6,4,2,-2,-4],[3,3,1,-5,-3,5,-5,5,5,3,-3,9,-1,-1,-5,-3,1,3,-3,3,3,-1,1,-3],[2,0,0,8,-2,0,0,8,8,-6,-8,6,4,0,0,2,-4,0,0,2,2,2,-2,-2],[2,-2,-2,-2,0,0,0,4,8,6,0,6,4,-4,-4,-4,0,0,0,-6,2,-2,0,-2],[-1,1,-1,1,7,-9,3,1,5,-1,5,-1,-2,2,-2,2,0,-4,6,2,-4,-2,-4,-2],[0,-2,-6,2,0,0,0,-2,4,6,8,2,0,-4,2,4,0,0,0,-4,-6,-2,2,4],[0,-8,2,2,-6,0,0,0,-6,8,-6,-6,0,-2,4,4,2,0,0,0,2,2,2,2]]},{"code":3,"glue":-1,"structure":6,"basis":[[0,0,-2,0,2,0,2,0,2,2,0,-6,0,0,-4,0,4,0,4,0,4,4,0,-12],[-1,1,1,1,-3,1,-3,-5,1,1,9,3,-2,2,2,2,-6,2,-6,4,2,2,4,6],[2,-2,0,0,2,6,-2,6,2,0,-2,-4,4,-4,0,0,4,-2,-4,-2,4,0,-4,-8],[-1,-3,1,-1,1,7,-1,-7,3,3,-1,-3,-2,-6,2,-2,2,0,-2,0,6,6,-2,-6],[2,2,0,2,0,0,-2,0,-2,-4,-4,2,4,4,0,4,0,0,-4,0,-4,-8,-8,4],[2,-2,0,2,0,6,2,-2,6,0,-4,-2,4,-4,0,4,0,-2,4,-4,-2,0,-8,-4],[2,2,-2,2,0,0,-2,-6,2,0,-6,-4,4,4,-4,4,0,0,-4,2,4,0,2,-8],[0,0,0,2,-2,0,4,6,-10,0,-2,2,0,0,0,4,-4,0,8,-2,-6,0,-4,4],[-1,-1,1,-1,1,-7,9,-1,5,-1,-3,9,-2,-2,2,-2,2,0,4,-2,-4,-2,-6,4],[-1,-1,1,-1,-1,7,7,-7,7,1,9,9,-2,-2,2,-2,-2,0,0,0,0,2,4,4],[-1,1,-1,1,1,1,1,1,1,1,-17,-3,-2,2,-2,2,2,2,2,2,2,2,-6,-6],[-1,-1,1,-1,-1,-7,7,-7,-7,1,-5,-5,-2,-2,2,-2,-2,0,0,0,0,2,4,4],[0,2,0,0,0,-8,-8,2,0,-8,8,4,0,4,0,0,0,-2,-2,4,0,-2,2,8],[2,0,-2,4,2,0,10,6,0,0,-2,0,4,0,-4,8,4,0,6,-2,0,0,-4,0],[0,-2,0,-2,4,-2,8,0,2,8,-2,-2,0,-4,0,-4,8,-4,2,0,4,2,-4,-4],[1,-1,3,-1,1,-1,1,-3,7,7,-7,-5,2,-2,6,-2,2,-2,2,-6,0,0,0,4],[-3,-1,1,-1,1,1,3,-7,-1,1,3,1,-6,-2,2,-2,2,2,-8,0,-2,2,6,2],[2,0,2,0,2,0,-2,8,2,-4,2,8,4,0,4,0,4,0,-4,2,4,-8,4,2],[1,-3,3,1,-1,7,-1,1,-3,1,-3,7,2,-6,6,2,-2,0,-2,2,-6,2,-6,0],[1,1,-9,1,-1,-1,1,1,-5,-1,5,1,2,2,-4,2,-2,-2,2,2,4,-2,10,2],[4,2,4,4,4,-4,2,2,2,-4,0,0,1,-3,1,1,1,-1,-3,-3,-3,-1,-7,7],[3,3,5,-5,3,3,-5,-5,3,1,-7,-1,-1,-1,3,-3,-1,-1,-3,-3,-1,-5,-7,5],[1,-5,1,3,-3,5,-1,1,-1,1,1,3,2,4,2,6,-6,-4,-2,2,-2,2,2,6],[-1,-1,1,1,-7,-1,3,-3,-1,1,-1,3,-2,-2,2,2,0,-2,6,-6,-2,2,-2,-8]]},{"code":0,"glue":1,"structure":9,"basis":[[0,0,0,-2,2,0,0,-4,6,-4,0,6,0,0,0,-4,4,0,0,-8,-2,-8,0,-2],[0,0,0,0,0,0,0,0,14,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,14,0,0,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[1,1,1,1,-1,-5,1,-3,7,-7,-1,1,2,2,2,2,-2,4,2,8,0,0,-2,2],[0,0,0,0,0,0,0,14,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[1,1,1,1,-1,-5,1,11,7,7,-1,1,2,2,2,2,-2,4,2,8,0,0,-2,2],[0,0,0,0,0,0,0,-14,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,-2,2,-2,0,6,2,-2,8,6,-2,8,0,-4,4,-4,0,-2,4,-4,2,-2,-4,2],[-1,1,-3,3,-3,1,-1,-5,-1,9,-1,1,-2,2,-6,6,-6,2,-2,4,-2,4,-2,2],[-1,1,1,-1,-1,-1,1,-5,5,-1,-1,-9,-2,2,2,-2,-2,-2,2,-10,-4,-2,-2,-4],[0,2,0,0,2,-8,0,4,8,-8,-2,-2,0,4,0,0,4,-2,0,-6,2,-2,-4,-4],[-1,-7,3,1,-3,7,1,9,1,1,1,7,-2,0,6,2,-6,0,2,4,2,2,2,0],[-5,3,-5,-3,-5,9,3,-1,3,5,3,5,-3,-1,-3,1,-3,-3,-1,5,-1,3,-1,3],[-5,-3,-3,-3,-5,11,1,-5,1,3,-3,3,-3,1,1,1,-3,1,-5,-3,-5,-1,1,-1],[-4,-4,-2,-6,2,8,-2,-4,-4,-4,4,-4,-1,-1,3,-5,-3,-5,3,-1,-1,-1,1,-1],[1,-1,-1,1,-1,3,-9,-5,-9,1,-1,-7,2,-2,-2,2,-2,6,-4,4,-4,2,-2,0],[-3,5,-3,-3,5,3,3,-3,1,1,-3,9,1,3,1,1,3,-1,-1,1,-5,-5,1,-3],[0,2,-2,-2,0,-2,-2,-10,-2,-2,6,-2,0,4,-4,-4,0,-4,-4,-6,-4,-4,-2,-4],[-5,-5,-5,-3,-5,5,3,5,-3,-1,3,11,-3,-3,-3,1,-3,3,-1,3,1,5,-1,1],[2,0,-2,0,0,0,0,6,4,6,0,4,4,0,-4,0,0,0,0,-2,-6,-2,0,-6],[-1,-1,-3,-1,1,7,-1,-1,-1,-11,-1,-3,-2,-2,-6,-2,2,0,-2,-2,-2,-8,-2,-6],[-1,-1,3,1,-1,1,1,3,-9,3,-1,9,-2,-2,6,2,-2,2,2,6,-4,6,-2,4],[4,-4,4,-4,4,4,-6,-4,8,2,-2,2,1,-1,1,-1,1,1,-5,-1,-5,-3,3,-3],[4,-2,-4,2,6,-2,-6,2,-4,0,-4,4,1,3,-1,-3,5,3,-5,-3,-1,-7,-1,1]]},{"code":2,"glue":-1,"structure":1,"basis":[[0,-2,0,2,0,0,2,0,4,2,10,-6,0,-4,0,4,0,0,4,0,8,4,6,2],[0,0,0,0,0,0,0,0,0,0,-14,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,14,0,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,14,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,-14,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0,0],[-4,2,-6,-2,-4,-4,4,-4,6,4,4,12,-1,-3,-5,3,-1,-1,1,-1,5,1,1,3],[0,6,0,0,0,-2,6,8,4,2,0,8,0,-2,0,0,0,-4,-2,2,8,4,0,2],[0,-2,-2,2,0,0,10,-2,8,0,6,-8,0,-4,-4,4,0,0,6,-4,2,0,-2,-2],[0,0,0,0,0,0,0,0,14,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[-3,3,3,-3,-3,-5,-3,3,5,5,1,-1,1,-1,-1,1,1,-3,1,-1,3,3,9,5],[0,-6,8,-2,0,0,-8,0,-10,-2,-2,2,0,2,2,-4,0,0,-2,0,-6,-4,-4,4],[-3,1,5,-3,-3,-5,-1,3,7,5,3,5,1,-5,3,1,1,-3,5,-1,7,3,-1,3],[-2,0,-2,-2,0,2,6,-6,-10,0,6,0,-4,0,-4,-4,0,4,-2,2,-6,0,-2,0],[-1,-3,5,-3,-5,-3,5,3,-3,-3,13,-3,5,1,3,1,-3,1,3,-1,1,1,5,1],[1,-7,1,1,1,1,7,5,1,-7,5,-7,2,0,2,2,2,2,0,-4,2,0,-4,0],[-1,7,-1,-1,-1,-1,7,-5,-1,-7,9,-7,-2,0,-2,-2,-2,-2,0,4,-2,0,4,0],[1,-3,1,1,1,3,-7,7,-5,1,1,-7,2,-6,2,2,2,6,0,0,4,2,2,0],[5,-3,-3,3,3,5,-9,-3,3,-7,-3,3,3,1,1,-1,-1,3,3,1,-1,-7,1,-1],[4,-6,-2,4,4,2,6,-4,0,-2,-4,-2,1,-5,3,1,1,-3,5,-1,7,3,-1,3],[1,-1,-1,1,1,-3,1,-1,3,3,-5,-9,2,-2,-2,2,2,-6,2,-2,6,6,4,-4],[1,-3,3,3,-3,3,3,-5,1,-5,-5,-11,-5,1,-1,-1,1,-1,-1,-3,-5,-3,-3,-1],[-1,7,1,-1,1,-1,-7,-9,3,1,3,-7,-2,0,2,-2,2,-2,0,-4,6,2,6,0],[3,3,-3,-3,3,3,5,-1,5,-1,5,11,-1,-1,1,1,-1,-1,3,5,3,5,3,1],[4,4,-2,4,4,-4,-6,-2,-6,-4,-12,-4,1,1,3,1,1,-1,-5,3,-5,-1,-3,-1]]}]


# ---------------- codes under signed permutations ----------------
P = 7
INV7 = {a: pow(a, 5, 7) for a in range(1, 7)}


def all_words(G):
    out = [(0,) * 12]
    for r in G:
        out = [tuple((w[i] + a * r[i]) % P for i in range(12)) for w in out for a in range(P)]
    return out


class Code:
    def __init__(self, G):
        self.G = [list(r) for r in G]
        W = all_words(G)
        self.words = set(W)
        wt = [sum(1 for x in w if x) for w in W]
        self.wd = tuple(sum(1 for k in wt if k == j) for j in range(13))
        self.cinv = [tuple(sum(1 for w, k in zip(W, wt) if w[i] and k == j) for j in range(3, 9)) for i in range(12)]
        N = [[[0] * P for _ in range(12)] for _ in range(12)]
        for w, k in zip(W, wt):
            if 0 < k <= 7:
                nz = [i for i in range(12) if w[i]]
                for i in nz:
                    iv = INV7[w[i]]
                    for j in nz:
                        if j != i:
                            N[i][j][w[j] * iv % P] += 1
        self.N = N
        self.low = [w for w, k in zip(W, wt) if 0 < k <= 6]

    def invariant(self):
        pin = [[tuple(sorted(self.N[i][j][r] + self.N[i][j][P - r] for r in (1, 2, 3))) for j in range(12)] for i in range(12)]
        return (self.wd, tuple(sorted(tuple(sorted((self.cinv[j], pin[i][j]) for j in range(12) if j != i)) + (self.cinv[i],)
                                      for i in range(12))))


def extend(A, B, prefix, parity=None):
    """Is there a signed permutation carrying A onto B that agrees with prefix [(i, q, s), ...]?
    parity = -1 asks for one with an odd number of sign changes."""
    fixed = {x[0] for x in prefix}
    order = [i for i, _, _ in prefix] + sorted((i for i in range(12) if i not in fixed), key=lambda i: -sum(1 for w in A.low if w[i]))
    pos = {i: k for k, i in enumerate(order)}
    by_depth = [[] for _ in range(12)]
    for w in A.low:
        by_depth[max(pos[i] for i in range(12) if w[i])].append(w)
    p = [None] * 12
    s = [0] * 12
    used = [False] * 12

    def consistent(k):
        i = order[k]
        for m in range(k):
            j = order[m]
            a, b = A.N[j][i], B.N[p[j]][p[i]]
            sg = s[i] * s[j]
            for r in range(1, P):
                if a[r] != b[(sg * r) % P]:
                    return False
        for w in by_depth[k]:
            y = [0] * 12
            for t in range(12):
                if w[t]:
                    y[p[t]] = (s[t] * w[t]) % P
            if tuple(y) not in B.words:
                return False
        return True

    found = []

    def rec(k):
        if k == 12:
            if parity is not None:
                prod = 1
                for x in s:
                    prod *= x
                if prod != parity:
                    return False
            for r in A.G:
                y = [0] * 12
                for t in range(12):
                    y[p[t]] = (s[t] * r[t]) % P
                if tuple(y) not in B.words:
                    return False
            found.append((tuple(p), tuple(s)))
            return True
        i = order[k]
        if k < len(prefix):
            cands = [(prefix[k][1], prefix[k][2])]
        else:
            cands = [(q, sg) for q in range(12) if not used[q] and B.cinv[q] == A.cinv[i] for sg in (1, -1)]
        for q, sg in cands:
            if used[q]:
                continue
            p[i], s[i] = q, sg
            if consistent(k):
                used[q] = True
                if rec(k + 1):
                    return True
                used[q] = False
        p[i] = None
        return False

    return found[0] if rec(0) else None


def aut_order(A):
    """|Aut(A)| by orbit-stabilizer along the base 0, 1, ..., 11, and whether some automorphism has an odd number of
    sign changes (the transversal elements generate the group, so it suffices to look at them)."""
    prefix, size, odd = [], 1, False
    for b in range(12):
        taken = {x[1] for x in prefix}
        orb = 0
        for q in range(12):
            if q in taken or A.cinv[q] != A.cinv[b]:
                continue
            for sg in (1, -1):
                g = extend(A, A, prefix + [(b, q, sg)])
                if g is not None:
                    orb += 1
                    prod = 1
                    for x in g[1]:
                        prod *= x
                    odd |= prod == -1
        size *= orb
        prefix.append((b, b, 1))
    return size, odd


def rank7(rows):
    M = [[x % 7 for x in r] for r in rows]
    rk = 0
    for c in range(12):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], 5, 7)
        M[rk] = [x * iv % 7 for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % 7 for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


# ---------------- lattices ----------------
def hnf(rows):
    A = [list(r) for r in rows if any(r)]
    n = len(A[0])
    out, r0 = [], 0
    for c in range(n):
        idx = [i for i in range(r0, len(A)) if A[i][c]]
        if not idx:
            continue
        while True:
            idx = [i for i in range(r0, len(A)) if A[i][c]]
            if len(idx) == 1:
                break
            m = min(idx, key=lambda i: abs(A[i][c]))
            for i in idx:
                if i != m:
                    q = A[i][c] // A[m][c]
                    A[i] = [a - q * b for a, b in zip(A[i], A[m])]
        i = idx[0]
        A[r0], A[i] = A[i], A[r0]
        if A[r0][c] < 0:
            A[r0] = [-a for a in A[r0]]
        for k in range(r0):
            q = A[k][c] // A[r0][c]
            A[k] = [a - q * b for a, b in zip(A[k], A[r0])]
        r0 += 1
    return [r for r in A[:r0]]


def d12(sign):
    B = []
    for i in range(11):
        r = [0] * 12
        r[i], r[i + 1] = 1, -1
        B.append(r)
    r = [0] * 12
    r[10] = r[11] = 1
    B.append(r)
    B.append([F(1, 2)] * 11 + [F(sign, 2)])
    return B


def model_gens(G, sign):
    gens = []
    for e in d12(sign):
        gens.append([F(x) * 14 for x in e] + [0] * 12)
        gens.append([0] * 12 + [F(x) * 14 for x in e])
    for c in G:
        u = list(c)
        if sum(u) % 2:
            u[0] += 7                                   # an even-sum lift: u lies in D12, u = c mod 7
        gens.append([-2 * x for x in u] + [-4 * x for x in u])    # 14 w^{-1} u = -2(1 + 2 alpha) u
    assert all(F(x).denominator == 1 for g in gens for x in g), "a model generator is not integral"
    return [[int(x) for x in g] for g in gens]


Q = [[0] * 24 for _ in range(24)]
for i in range(12):
    Q[i][i], Q[12 + i][12 + i], Q[i][12 + i], Q[12 + i][i] = 2, 4, -1, -1   # b(x, y) = Tr h(x, y) per coordinate
ALPHA = [[0] * 24 for _ in range(24)]
CONJ = [[0] * 24 for _ in range(24)]
for i in range(12):
    ALPHA[12 + i][i], ALPHA[i][12 + i], ALPHA[12 + i][12 + i] = -2, 1, -1     # (a, b) -> (-2b, a - b)
    CONJ[i][i], CONJ[12 + i][i], CONJ[12 + i][12 + i] = 1, -1, -1            # (a, b) -> (a - b, -b)
T_ = lambda M: [list(r) for r in zip(*M)]
dot = lambda a, b: sum(x * y for x, y in zip(a, b))


def mm(X, Y):
    Yt = T_(Y)
    return [[dot(r, c) for c in Yt] for r in X]


def finv(M):
    m = len(M)
    A = [[F(x) for x in M[i]] + [F(int(i == j)) for j in range(m)] for i in range(m)]
    for c in range(m):
        p = next(r for r in range(c, m) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(m):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [row[m:] for row in A]


def det_int(M):
    A = [list(r) for r in M]
    n, sgn, prev = len(A), 1, 1
    for k in range(n - 1):
        if A[k][k] == 0:
            p = next((i for i in range(k + 1, n) if A[i][k]), None)
            if p is None:
                return 0
            A[k], A[p] = A[p], A[k]
            sgn = -sgn
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sgn * A[-1][-1]


def short_vectors(G, bound):
    n = len(G)
    Qf = [[float(x) for x in r] for r in G]
    for i in range(n):
        for j in range(i + 1, n):
            Qf[j][i] = Qf[i][j]
            Qf[i][j] = Qf[i][j] / Qf[i][i]
        for k in range(i + 1, n):
            for l in range(k, n):
                Qf[k][l] -= Qf[k][i] * Qf[i][l]
    out, x, eps = [], [0] * n, 1e-6

    def rec(i, rem):
        c = -sum(Qf[i][j] * x[j] for j in range(i + 1, n))
        r = math.sqrt(max(rem, 0.0) / Qf[i][i])
        for xi in range(math.ceil(c - r - eps), math.floor(c + r + eps) + 1):
            x[i] = xi
            t = rem - Qf[i][i] * (xi - c) ** 2
            if t < -eps:
                continue
            if i == 0:
                if any(x):
                    out.append(x[:])
            else:
                rec(i - 1, t)
        x[i] = 0

    rec(n - 1, bound + eps)
    keep = []
    for v in out:
        nv = sum(v[a] * G[a][b] * v[b] for a in range(n) if v[a] for b in range(n) if v[b])
        if nv <= bound:
            keep.append((nv, v))
    return keep


def null2(rows):
    R_, piv = [], []
    for v in rows:
        for r, p in zip(R_, piv):
            if (v >> p) & 1:
                v ^= r
        if not v:
            continue
        p = v.bit_length() - 1
        for i in range(len(R_)):
            if (R_[i] >> p) & 1:
                R_[i] ^= v
        R_.append(v)
        piv.append(p)
    out = []
    for f in range(24):
        if f in piv:
            continue
        v = 1 << f
        for r, p in zip(R_, piv):
            if (r >> f) & 1:
                v |= 1 << p
        out.append(v)
    return out


def norm6(M, HALF):
    """norm-6 vectors of the Barnes product for the structure M (Lemma 28.1, as in lab_certify.py)"""
    rows = [sum(1 << j for j in range(24) if M[i][j] % 2) for i in range(24)]
    rowsb = [sum(1 << j for j in range(24) if (-(i == j) - M[i][j]) % 2) for i in range(24)]
    fu, fv = null2(rows), null2(rowsb)
    groups = {}
    for x in HALF:
        m = sum(1 << j for j in range(24) if x[j] % 2)
        u = sum((bin(m & f).count('1') & 1) << k for k, f in enumerate(fu))
        v = sum((bin(m & f).count('1') & 1) << k for k, f in enumerate(fv))
        groups.setdefault(u, []).append(v)
    total = 0
    for u in range(1, 1 << len(fu)):
        vs = groups.get(u, [])
        cnt = {}
        for v in vs:
            cnt[v] = cnt.get(v, 0) + 1
        total += 8 * sum(cnt.get(a ^ b, 0) for a in vs for b in vs)
    return total



# ================= 41.1 the classification of the codes =================
print("41.1 self-dual codes of length 12 over F_7, up to signed permutations")
N_SD = 2 * math.prod(7 ** i + 1 for i in range(1, 6))
MASS = F(N_SD, 2 ** 12 * math.factorial(12))
check("number of self-dual codes of length 12 over F_7 (2 prod (7^i + 1), i < 6) and the mass N / (2^12 12!)", (N_SD, MASS),
      (11110598963200, F(9863813, 1741824)))
GENS = [[[int(ch) for ch in row] for row in code.split()] for code in CODES]
selfdual = all(len(G) == 6 and all(sum(a * b for a, b in zip(r, s_)) % 7 == 0 for r in G for s_ in G) and rank7(G) == 6 for G in GENS)
OBJ, AUTS, ODD = [], [], []
for G in GENS:
    A = Code(G)
    n_, odd = aut_order(A)
    OBJ.append(A)
    AUTS.append(n_)
    ODD.append(odd)
check("the 64 listed codes are self-dual [12, 6] codes", (len(GENS), selfdual), (64, True))
inv = {}
for k, A in enumerate(OBJ):
    inv.setdefault(A.invariant(), []).append(k)
coll = [ks for ks in inv.values() if len(ks) > 1]
separated = all(extend(OBJ[a], OBJ[b], []) is None for ks in coll for a, b in itertools.combinations(ks, 2))
check("they are pairwise inequivalent: invariants separate all but " + str(sum(len(ks) for ks in coll)) +
      " codes, and an exhaustive search finds no signed permutation between those", (len(inv), separated), (63, True))
found = sum(F(1, a) for a in AUTS)
check("41.1 sum of 1/|Aut| over the 64 classes equals the mass: the list is complete", found, MASS)
print("       automorphism group orders:", sorted(AUTS))

# ================= 41.2 the lattices Lambda(D12+-, C) =================
print("\n41.3 Lambda(E, C) for all 64 codes and both glues: a root, or a Leech lattice")


def in_E(x, sign):
    """x in (1/2)Z^12 lies in D12 (+) (D12 + (1,...,1,sign)/2)?"""
    if all(v.denominator == 1 for v in x):
        return sum(x) % 2 == 0
    if all(v.denominator == 2 for v in x):
        g = [F(1, 2)] * 11 + [F(sign, 2)]
        return sum(a - b for a, b in zip(x, g)) % 2 == 0
    return False


md7 = lambda x: tuple(int(2 * v * 4) % 7 for v in x)          # (1/2)Z -> F_7
TEST7 = {}
for sign in (1, -1):
    lst = []
    for pos in itertools.combinations(range(12), 2):
        for sg in itertools.product((1, -1), repeat=11):
            x = [F(3 if i in pos else 1, 2) * (1 if i == 0 else sg[i - 1]) for i in range(12)]
            if in_E(x, sign):
                lst.append(x)
    TEST7[sign] = lst
TEST14 = []
for pattern in ((3, 2, 1), (2, 2, 2, 1, 1)):
    for pos in itertools.combinations(range(12), len(pattern)):
        for perm in sorted(set(itertools.permutations(pattern))):
            for sg in itertools.product((1, -1), repeat=len(pattern) - 1):
                x = [0] * 12
                for j, (p_, a) in enumerate(zip(pos, perm)):
                    x[p_] = a * (1 if j == 0 else sg[j - 1])
                TEST14.append(x)
for a in range(12):
    for b in range(12):
        if a != b:
            others = [i for i in range(12) if i not in (a, b)]
            for sg in itertools.product((1, -1), repeat=10):
                x = [0] * 12
                x[a] = 2
                for i, s_ in zip(others, sg):
                    x[i] = s_
                TEST14.append(x)
check("test vectors of E = D12+-: 2 x 67584 of norm 7 and 267168 of norm 14 of the types (3,2,1), (2,2,2,1,1), (2,1^10) (up to sign)",
      (len(TEST7[1]), len(TEST7[-1]), len(TEST14)), (67584, 67584, 267168))


def bnorm(a, b):
    """b(x, x) for x = a + b alpha (coordinatewise trace form 2a^2 - 2ab + 4b^2)"""
    return sum(2 * x * x - 2 * x * y + 4 * y * y for x, y in zip(a, b))


MOD7 = {sign: [md7(t) for t in TEST7[sign]] for sign in (1, -1)}
MOD14 = [tuple(v % 7 for v in t) for t in TEST14]


def root_witness(A, sign):
    """an explicit vector of norm 2 in Lambda(E, C), built from a short vector t of E with t mod 7 in C"""
    for t, m in zip(TEST7[sign], MOD7[sign]):
        if m in A.words:                                       # x = w^{-1} t, w^{-1} = -(1 + 2 alpha)/7
            a = [-v / 7 for v in t]
            b = [-2 * v / 7 for v in t]
            return ('w^-1 t', bnorm(a, b), in_E(t, sign))
    for t, m in zip(TEST14, MOD14):
        if m in A.words:
            tF = [F(v) for v in t]
            odd_ = [k for k in range(12) if t[k] % 2]
            pos_ = odd_ if len(odd_) == 2 else [k for k in range(12) if t[k] % 2 == 0]   # where a root r with t = r mod 2E sits
            for i, j in itertools.combinations(pos_, 2):
                for si, sj in itertools.product((1, -1), repeat=2):
                    r = [F(0)] * 12
                    r[i], r[j] = F(si), F(sj)
                    e1 = [(x - y) / 2 for x, y in zip(r, tF)]
                    if in_E(e1, sign):
                        e2 = [-x for x in tF]
                        u = [-4 * x for x in tF]                   # u in E, u = -4t mod 7 lies in C
                        a = [x - y / 7 for x, y in zip(e1, u)]      # x = e1 + e2 alpha + w^{-1} u
                        b = [x - 2 * y / 7 for x, y in zip(e2, u)]
                        ok = in_E(e2, sign) and in_E(u, sign) and md7(u) in A.words
                        return ('e1 + e2 alpha + w^-1 u', bnorm(a, b), ok)
    return None


rooted, leech, good = 0, [], True
for k, A in enumerate(OBJ):
    for sign in (1, -1):
        wit = root_witness(A, sign)
        if wit is None:
            leech.append((k, sign))
        else:
            good &= wit[1] == 2 and wit[2]
            rooted += 1
check("41.3 120 of the 128 lattices contain an explicit vector of norm 2 (each checked: in Lambda(E, C), norm 2)", (rooted, good), (120, True))
check("41.3 the other 8 (code number, glue) have no such vector", sorted(leech), sorted((r['code'], r['glue']) for r in ROOTLESS))

NEBE = {0: 1, 40320: 2, 104832: 3, 354816: 6, 612864: 7, 1008000: 8, 2419200: 9}
table = []
for r in ROOTLESS:
    k, sign, Bm = r['code'], r['glue'], r['basis']
    same = hnf(model_gens(GENS[k], sign)) == hnf(Bm)
    Gm = mm(mm(Bm, Q), T_(Bm))
    Gm = [[x // 196 for x in row] for row in Gm]
    A_ = mm(mm(Bm, ALPHA), finv(Bm))
    integral = all(x.denominator == 1 for row in A_ for x in row)
    A_ = [[int(x) for x in row] for row in A_]
    sv = short_vectors(Gm, 4)
    cnt = {}
    for nv, _ in sv:
        cnt[nv] = cnt.get(nv, 0) + 1
    n6 = norm6(A_, [v for nv, v in sv if nv == 4 and next(c for c in v if c) > 0])
    table.append((NEBE.get(n6), k, sign, AUTS[k], ODD[k]))
    check(f"   code {k:2d}, glue {sign:+d}: basis spans Lambda(E, C), det 1, even; {cnt.get(4, 0)} minimal vectors, "
          f"{cnt.get(2, 0)} roots; norm-6 count {n6} -> Nebe no. {NEBE.get(n6)}; |Aut(C)| = {AUTS[k]}",
          (same, det_int(Gm), all(Gm[i][i] % 2 == 0 for i in range(24)), integral, cnt.get(2, 0), cnt.get(4, 0), NEBE.get(n6)),
          (True, 1, True, True, 0, 196560, r['structure']))
per = {}
for st, k, sign, a, odd in table:
    per.setdefault(st, []).append((k, sign))
check("41.4 twisted Hermitian Leech lattices by structure: nos. 1, 2, 3, 6, 8, 9 once each, no. 7 twice, nos. 4 and 5 never",
      sorted((st, len(v)) for st, v in per.items()), [(1, 1), (2, 1), (3, 1), (6, 1), (7, 2), (8, 1), (9, 1)])
check("41.4 the eight are pairwise non-isometric: distinct code classes, or one class with both glues and no automorphism "
      "with an odd number of sign changes", all(not odd for *_, odd in table) and len({(k, s_) for _, k, s_, _, _ in table}) == 8)

# ---------------- weight distributions ----------------
dmin = lambda A: next(j for j in range(1, 13) if A.wd[j])
d6 = [k for k, A in enumerate(OBJ) if dmin(A) == 6]
twisted_codes = sorted({k for _, k, _, _, _ in table})
no7 = [k for st, k, _, _, _ in table if st == 7][0]
check("41.4 weight distributions: the code of no. 7 has minimum distance 4 with 18 words of weight 4; the six others are "
      "[12,6,6] with 432 words of weight 6 and 2160 of weight 7",
      (dmin(OBJ[no7]), OBJ[no7].wd[4], sorted({(dmin(OBJ[k]), OBJ[k].wd[6], OBJ[k].wd[7]) for k in twisted_codes if k != no7})),
      (4, 18, [(6, 432, 2160)]))
check("41.4 exactly 8 of the 64 classes have minimum distance 6: the 6 with 432 words of weight 6 are the codes of nos. 1, 2, 3, 6, 8, 9; "
      "the 2 with 480 give no Leech lattice",
      (len(d6), sorted(k for k in d6 if OBJ[k].wd[6] == 432) == sorted(k for k in twisted_codes if k != no7),
       [OBJ[k].wd[6] for k in d6 if OBJ[k].wd[6] != 432], any(k in {x for x, _ in leech} for k in d6 if OBJ[k].wd[6] == 480)),
      (8, True, [480, 480], False))


# ---------------- the readable forms used in the text ----------------
def circ(row, neg=False):
    out, r = [], list(row)
    for _ in range(len(row)):
        out.append(r[:])
        r = [(-r[-1] if neg else r[-1])] + r[:-1]
    return out


chi5 = lambda a: 0 if a % 5 == 0 else (1 if a % 5 in (1, 4) else -1)
gen = lambda M: [[int(i == j) for j in range(6)] + [x % 7 for x in M[i]] for i in range(6)]
FORMS = [   # (structure, glue, generator [I | M])
    (1, +1, gen([[0] + [2] * 5] + [[2] + r for r in circ([-1, 1, -2, 3, -1])])),
    (3, -1, gen(circ([3, 2, 3, -1, 2, 0], neg=True))),
    (6, -1, gen(circ([3, 2, -2, -1, -3, 0], neg=True))),
    (8, -1, gen(circ([3, -1, -3, -3, -2, 3], neg=True))),
    (9, +1, gen([[0] + [2] * 5] + [[2] + [2 * chi5(j - i) for j in range(5)] for i in range(5)])),
]
res = []
for st, glue, G in FORMS:
    k, g2 = next((k_, s_) for st_, k_, s_, _, _ in table if st_ == st)
    res.append(extend(Code(G), OBJ[k], [], parity=glue * g2) is not None)    # (D12^glue, form) = (D12^g2, listed code)
check("41.4 the forms in the text: bordered circulant (no. 1, D12+), negacirculants (nos. 3, 6, 8, D12-), Paley (no. 9, D12+) "
      "are carried onto the listed codes by signed permutations of the right sign parity", res, [True] * 5)

print("\nCERTIFIED: Supplement 41 (twisted_structures)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
