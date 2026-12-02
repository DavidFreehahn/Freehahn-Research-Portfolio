\\ Freehahn Master Supplement 12 — independent PARI/GP verification
\\ Run:  gp -q scripts/verify.gp
\\ Needs PARI/GP ≥ 2.11 (core, znstar, quadunit, eulerphi, znorder).
\\
\\ Do not use contfrac(sqrt(n!)): that is a floating continued fraction.
\\ Pell units of Z[sqrt(N)] come from quadunit(4*N) (Belabas, pari-users 2023).
\\ Class numbers of Q(sqrt(K)) are not computed here; they are OEIS A003649.

default(debug, 0);

lambda(n) = {
  my(c = znstar(n).cyc, e = 1);
  for(i = 1, #c, e = lcm(e, c[i]));
  e;
};

\\ Square-free kernel and conductor: n! = S^2 * K, K = core(n!).
KS(n) = core(n!, 1);  \\ [K, S]

\\ Period of sqrt(N) by the integer algorithm (m,d,a)-states. 0 if square.
cfperiod(N) = {
  my(a0 = sqrtint(N), m = 0, d = 1, a, seen, per = List());
  if (a0^2 == N, return(0));
  a = a0;
  seen = Map();
  while (1,
    m = a*d - m;
    d = (N - m^2)/d;
    a = (a0 + m)\d;
    if (mapisdefined(seen, [m, d, a]), break);
    mapput(seen, [m, d, a], 1);
    listput(per, a);
  );
  #per;
};

\\ +1 Pell unit of Z[sqrt(N)]: (x,y) with x^2 - N y^2 = 1, y > 0 minimal.
pell(N) = {
  my(u = quadunit(4*N));
  if (norm(u) < 0, u = u^2);
  [real(u), imag(u)];
};

digit_sum(n, b) = {
  my(s = 0, x = n);
  while (x, s += x % b; x \= b);
  s;
};

print("=== 1. Brocard n!+1 square, 4..14 ===");
{
  my(ok = 1);
  for(n = 4, 14,
    my(hit = issquare(n! + 1));
    print("n=", n, "  issquare=", hit, "  period=", cfperiod(n!));
    if (hit != (n==4 || n==5 || n==7), ok = 0);
    if (hit && cfperiod(n!) != 2, ok = 0);
    if (!hit && cfperiod(n!) == 2, ok = 0);
  );
  print("Thm 2.1 on 4..14: ", if(ok, "PASS", "FAIL"));
}

print("=== 2. Kernel core(n!,1) = [K,S] ===");
{
  my(expect = [
    [4,6,2],[5,30,2],[6,5,12],[7,35,12],[8,70,24],
    [9,70,72],[10,7,720],[11,77,720],[12,231,1440],
    [13,3003,1440],[14,858,10080]
  ]);
  my(ok = 1);
  for(i = 1, #expect,
    my(n = expect[i][1], K = expect[i][2], S = expect[i][3], ks = KS(n));
    print("n=", n, "  K=", ks[1], "  S=", ks[2]);
    if (ks[1] != K || ks[2] != S, ok = 0);
    if (S^2 * K != n!, ok = 0);
    if (!issquarefree(ks[1]), ok = 0);
  );
  print("Prop 1.8 / A055204: ", if(ok, "PASS", "FAIL"));
}

print("=== 3. Legendre valuation parity ===");
{
  my(ok = 1);
  for(n = [7,10,12,13,16],
    my(K = core(n!));
    forprime(p = 2, n,
      my(v = valuation(n!, p), sp = digit_sum(n, p));
      if (v*(p-1) != n - sp, ok = 0);
      if ((v%2==1) != (K%p==0), ok = 0);
    );
  );
  print("Identity 1.2: ", if(ok, "PASS", "FAIL"));
}

print("=== 4. Pell of n! via quadunit(4*n!) ===");
{
  my(ok = 1);
  for(n = 4, 11,  \\ 12..14 are large but should still finish
    my(xy = pell(n!), x = xy[1], y = xy[2]);
    if (x^2 - n!*y^2 != 1, ok = 0);
    print("n=", n, "  y_digits=", #Str(y), "  y==1? ", y==1);
    if ((y==1) != (n==4 || n==5 || n==7), ok = 0);
  );
  print("Pell 4..11: ", if(ok, "PASS", "FAIL"));
}

print("=== 5. n=13: 71 | y, leftover = y, x ≡ 1 mod 71 and 1440 ===");
{
  my(xy = pell(13!), x = xy[1], y = xy[2]);
  print("y_digits=", #Str(y));
  print("y % 71 = ", y % 71, "  x % 71 = ", x % 71, "  x % 1440 = ", x % 1440);
  print("gcd(y, 13!) = ", gcd(y, 13!));
  print("127 | y ? ", y % 127 == 0, "  127 | x ? ", x % 127 == 0);
}

print("=== 6. Unit 71 + sqrt(5040) = (6+sqrt(35))^2 ===");
{
  my(u = 6 + quadgen(4*35));  \\ 6 + sqrt(35)
  print(u^2);
  print("norm field unit = ", norm(quadunit(4*35)));
}

print("=== 7. Carmichael λ ===");
{
  print("lambda(5040)=", lambda(5040), "  eulerphi=", eulerphi(5040));
  print("lambda(720720)=", lambda(720720), "  (must be 60, not 120)");
  print("lambda(55440)=", lambda(55440));
  print("lambda(9017)=", lambda(9017), "  (630 = 7!/8)");
  print("lambda(1440)=", lambda(1440), "  lambda(1080)=", lambda(1080));
  print("lambda(n!) 6,7,8 = ", lambda(6!), " ", lambda(7!), " ", lambda(8!));
  print("znorder(Mod(71,5040))=", znorder(Mod(71,5040)));
  print("znorder(Mod(127,5040))=", znorder(Mod(127,5040)));
}

print("=== 8. Unit-order census on (Z/5040)* ===");
{
  my(c = [0,0,0,0,0,0,0,0,0,0,0,0]);
  for(a = 1, 5039,
    if (gcd(a,5040)==1,
      my(o = znorder(Mod(a,5040)));
      c[o]++;
    )
  );
  print("orders 1,2,3,4,6,12 = ", c[1], " ", c[2], " ", c[3], " ", c[4], " ", c[6], " ", c[12]);
  print("sum = ", vecsum(c), "  (phi=1152)");
}

print("=== 9. CRT midpoint ===");
print(chinese(Mod(8,16), Mod(0,315)));

print("=== 10. Sandwich / 71 involution ===");
print("Mod(71,5040)^2 = ", Mod(71,5040)^2);

print("=== 11. Orders mod 71 ===");
print("znorder(Mod(16,71))=", znorder(Mod(16,71)), "  inv=", 1/Mod(16,71));
print("znorder(Mod(70,71))=", znorder(Mod(70,71)));

print("=== 12. Forced primes A055773 at n=13 ===");
{
  my(F = 1);
  forprime(p = 7, 13, if (p > 13/2, F *= p));
  print("F_13=", F, "  leftover=", core(13!)/F);
}

print("done.");
quit;
