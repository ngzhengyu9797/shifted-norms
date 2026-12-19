#!/usr/bin/env python3
"""SECOND PASS: reconcile the reviewer's short-shift bounds (short-shifts.md / shifts_bound.py) with the
first-pass bounds (FIRST_PASS.md Theorem 2).  Standard library only; exact integers / fractions with upward
rounding (scale Z = 2^200).  Written from the formulas, not by importing either party's code.

Variant A  reviewer's formula: first-order (union) weights (r)_{t+1}/Q^{t+1} at every prime, factor
           (3/4)(1+2^-100), + m 2^-59, denominator 0.749.
Variant B  identical to A except that at the 42 split primes below 10^6 the first-order weight is replaced
           by the order-5 Bonferroni weight beta^(5)_p(t) of FIRST_PASS.md section 4.
Variant C  first-pass assembly: as B, plus exact enumeration of the non-split primes below 10^6, the
           modulus q removed from the prime list, allowance 2e-14 for the uniformity/far/gap terms
           (value imported from out_bounds.txt, not recomputed here) and denominator L(q) recomputed here.
usage: python3 reconcile.py
"""
from fractions import Fraction as F
from math import comb, perm, isqrt, factorial, gcd
import sys
N, M, B = 2048, 4096, 10**9
Z = 1 << 200
L9 = 9
def cdiv(a, b): return -(-a // b)
def upF(x): return cdiv(Z * x.numerator, x.denominator)          # scaled, rounded up
def dec_up(x, sig=4):                                             # Fraction -> decimal string rounded up
    assert x > 0
    e = 0
    while x >= 10: x /= 10; e += 1
    while x < 1: x *= 10; e -= 1
    m = cdiv(x.numerator * 10**(sig-1), x.denominator)
    if m == 10**sig: m //= 10; e += 1
    s = str(m)
    return f"{s[0]}.{s[1:]}e{e:+03d}"
def dec_dn(x, sig=6):
    e = 0
    while x >= 10: x /= 10; e += 1
    while x < 1: x *= 10; e -= 1
    m = (x.numerator * 10**(sig-1)) // x.denominator
    s = str(m)
    return f"{s[0]}.{s[1:]}e{e:+03d}"

# ---- primes -------------------------------------------------------------------------------------
def small_primes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
SP = small_primes(10**6)
def split_primes():
    K = (B - 1) // M
    fl = bytearray([1]) * (K + 1); fl[0] = 0
    for p in SP:
        if p == 2 or p > isqrt(B): continue
        k = (-pow(M, -1, p)) % p                  # 1 + M k = 0 mod p
        if 1 + M * k == p: k += p
        fl[k::p] = bytearray(len(fl[k::p]))
    return [1 + M * k for k in range(1, K + 1) if fl[k]]
P = split_primes()
print("split primes p = 1 mod 4096, p <= 1e9:", len(P), "smallest", P[:4])
assert len(P) == 24732 and P[0] == 12289
assert 16760833 in P and 8380417 in P
P42 = [p for p in P if p <= 10**6]
print("split primes <= 1e6:", len(P42))
def order(p):
    d, x = 1, p % M
    while x != 1: x = x * x % M; d *= 2
    return d
for p in P42: assert order(p) == 1

# ---- weights ------------------------------------------------------------------------------------
def w_union(p, t):                                 # reviewer's w_{p,t} for a split prime
    return F(perm(N, t + 1), p**(t + 1))
def beta(p, r, d, m, K):
    """order-K Bonferroni bound for P(Z>=1 and Y_a>=1 for m classes) under the uniform law at p:
       sum over k in {1..K}^(m+1) of (-1)^sum(k_i-1) r!/(prod k_i! (r-sum k_i)!) u^sum(k_i), u=(Q-1)/Q^2."""
    Q = p**d; u = F(Q - 1, Q * Q)
    base = [F(0)] + [F((-1)**(k - 1)) * u**k / factorial(k) for k in range(1, K + 1)]
    poly = [F(1)]
    for _ in range(m + 1):
        new = [F(0)] * (len(poly) + K)
        for i, a in enumerate(poly):
            if a:
                for k in range(1, K + 1): new[i + k] += a * base[k]
        poly = new
    return sum(c * perm(r, s) for s, c in enumerate(poly) if c and s <= r)
def exact_local(p, r, d, m):
    Q = p**d; u = F(Q - 1, Q * Q)
    return sum((-1)**j * comb(m + 1, j) * (1 - j * u)**r for j in range(m + 2))

# toy check of the Bonferroni bound against brute-force enumeration of types (r small)
from itertools import product as iprod
def toy():
    bad = 0
    for r in (3, 4, 5, 6):
        for m in (1, 2, 3):
            for un, ud in ((1, 5), (1, 7), (2, 9), (1, 4)):
                u = F(un, ud)
                if (m + 1) * u > 1: continue
                ex = F(0)                       # types: 0 = infinity, 1..m = classes, m+1 = other
                for ty in iprod(range(m + 2), repeat=r):
                    if all(c in ty for c in range(m + 1)):
                        pr = F(1)
                        for c in ty: pr *= u if c <= m else 1 - (m + 1) * u
                        ex += pr
                assert ex == sum((-1)**j * comb(m + 1, j) * (1 - j * u)**r for j in range(m + 2))
                for K in (1, 3, 5):
                    base = [F(0)] + [F((-1)**(k - 1)) * u**k / factorial(k) for k in range(1, K + 1)]
                    poly = [F(1)]
                    for _ in range(m + 1):
                        new = [F(0)] * (len(poly) + K)
                        for i, a in enumerate(poly):
                            for k in range(1, K + 1): new[i + k] += a * base[k]
                        poly = new
                    b = sum(c * perm(r, s) for s, c in enumerate(poly) if s <= r)
                    if b < ex: bad += 1
    return bad
print("toy brute-force check (r<=6, m<=3, K=1,3,5): Bonferroni value >= exact local probability; violations:", toy())

print("\nlocal values at p = 12289 (uniform law, no parity factor):  t, union (r)_{t+1}/p^{t+1}, beta^(5), exact, union/exact")
for t in (1, 3, 5, 9):
    wu, b5, ex = w_union(12289, t), beta(12289, N, 1, t, 5), exact_local(12289, N, 1, t)
    assert b5 >= ex and wu >= b5
    print(f"  t={t}: {dec_up(wu,6)}  {dec_up(b5,6)}  {dec_dn(ex,6)}  ratio {float(wu/ex):.4f}")

# ---- tails (reviewer's formulas, re-derived and re-implemented) ------------------------------------
Kc = (B - 1) // M
def split_tail(t):
    if t > 1: return F(N**(t + 1), M**(t + 1) * t * Kc**t)
    W = 3 * 5 * 7 * 11 * 13
    z = sum(cdiv(Z * (W + k), W * k * k) for k in range(Kc + 1, Kc + W + 1) if gcd(1 + M * k, W) == 1)
    return F(N * N * z, M * M * Z)
def nonsplit_rev(t):
    v = F(0)
    for d in (2, 4, 8):
        H = M // d; h = H - 1; l = d * (t + 1)
        v += 2 * (N // d)**(t + 1) * (F(1, h**l) + F(1, H * (l - 1) * h**(l - 1)))
    return v
# first-pass style: exact enumeration of non-split odd primes < 1e6 with Q <= 2^300, crude tail beyond
T1 = 1 << 300
NS = [(p, order(p)) for p in SP if p > 2 and p % M != 1]
NS = [(p, d) for p, d in NS if p**d <= T1]
print("\nnon-split primes < 1e6 with p^d <= 2^300:", len(NS), "smallest (p,d):", NS[:5])
def nonsplit_enum(t):
    s = sum(upF(F(perm(N // d, t + 1), p**(d * (t + 1)))) for p, d in NS)
    return F(s, Z) + F((N // 2)**(t + 1), (2 * t + 1) * 10**(6 * (2 * t + 1)))
for t in (1, 2, 3):
    print(f"  non-split weight sum t={t}: reviewer progression bound {dec_up(nonsplit_rev(t),5)}, enumeration bound {dec_up(nonsplit_enum(t),5)}")

# ---- EGF machinery --------------------------------------------------------------------------------
def egf_product(weight_rows):
    e = [Z] + [0] * L9
    for w in weight_rows:                         # w[t] scaled ints, t = 1..9
        for m in range(L9, 0, -1):
            e[m] += cdiv(sum(comb(m, t) * e[m - t] * w[t] for t in range(1, m + 1)), Z)
    return e
def egf_exp(w):
    b = [Z]
    for m in range(1, L9 + 1):
        b.append(cdiv(sum(comb(m - 1, t - 1) * b[m - t] * w[t] for t in range(1, m + 1)), Z))
    return b
def combine(e, b, m): return F(sum(comb(m, t) * e[t] * b[m - t] for t in range(m + 1)), Z * Z)

rowsU = {p: [0] + [upF(w_union(p, t)) for t in range(1, L9 + 1)] for p in P}
rowsB = {p: [0] + [upF(beta(p, N, 1, t, 5)) for t in range(1, L9 + 1)] for p in P42}
c34 = F(3, 4) * (1 + F(1, 2**100))

def variant(name, use_b5, q=None, nonsplit=nonsplit_rev, denom=F(749, 1000), extra=lambda m: F(m, 2**59)):
    plist = [p for p in P if p != q]
    rows = [(rowsB[p] if (use_b5 and p in rowsB) else rowsU[p]) for p in plist]
    e = egf_product(rows)
    wrest = [0] + [upF(split_tail(t) + nonsplit(t)) for t in range(1, L9 + 1)]
    b = egf_exp(wrest)
    out = {}
    for m in range(1, L9 + 1):
        p1 = (c34 * combine(e, b, m) + extra(m)) / denom
        gam = F(sum(r[m] for r in rows) + wrest[m], Z)
        p2 = (c34 * gam + extra(m)) / denom
        out[m] = (p1, p2)
    return out

print("\nVariant A (reviewer's formula re-implemented): m, E_A bound, C_A bound   [compare shifts_bound.txt]")
A = variant("A", False)
for m in range(1, L9 + 1): print(f"  {m}  {dec_up(A[m][0],13)}  {dec_up(A[m][1],13)}")
print("\nVariant B (A with order-5 Bonferroni at the 42 split primes <= 1e6): m, E_A bound, C_A bound")
Bv = variant("B", True)
for m in range(1, L9 + 1): print(f"  {m}  {dec_up(Bv[m][0],6)}  {dec_up(Bv[m][1],6)}")

# ---- Variant C: first-pass assembly ---------------------------------------------------------------
def Lbound(q):
    # L = 1 - 2N(1+eps)/q - (1+eps)^2 sum_Q N(Q)^-2 - 1e-14 ; sum_Q <= 1/4 + sum_{p odd} r p^{-2d}
    s = sum(cdiv(Z * N, p * p) for p in P)
    spl = F(s, Z) + F(N, M * M * Kc)                       # split tail: N sum_{k>Kc} (Mk)^-2 <= N/(M^2 Kc)
    ns = F(sum(upF(F(N // d, p**(2 * d))) for p, d in NS), Z)
    ns += F(N // 2, 3 * 10**18)                            # d>=2, p > 1e6: (N/2) sum p^-4 <= (N/2)/(3e18)
    ns += F(2 * N, 3**32)                                  # non-split p < 1e6 with p^d > 2^300: these have
                                                           # d >= 16 (checked below), r p^-2d <= (N/16) p^-32
    eps = F(1, 10**14)
    return 1 - 2 * N * (1 + eps) / q - (1 + eps)**2 * (F(1, 4) + spl + ns) - F(1, 10**14), F(1, 4) + spl + ns
for p in SP:
    if p > 2 and p % M != 1 and p**order(p) > T1: assert order(p) >= 16, p
assert sum(F(1, p**32) for p in SP[1:40]) + F(1, 31 * 173**31) < F(16 * 2, 3**32)   # sum_{p>=3} p^-32 < 2*3^-32
print("\nVariant C (first-pass assembly, exact arithmetic, primes to 1e9 + tails):")
C = {}
for q in (16760833, 8380417):
    Lq, sq = Lbound(q)
    print(f"  q={q}: sum_Q N(Q)^-2 <= {dec_up(sq,10)}   L >= {dec_dn(Lq,7)}")
    C[q] = variant("C", True, q=q, nonsplit=nonsplit_enum, denom=Lq, extra=lambda m: F(2, 10**14))
    for m in (1, 3, 5, 9):
        print(f"    m={m}: P1 <= {dec_up(C[q][m][0],4)}   P2 <= {dec_up(C[q][m][1],4)}")

print("\nSummary (conditional upper bounds; m = 2b+1):")
print("  b  reviewer E_A / C_A      A(re-impl.)             B (A + Bonferroni-5)     C q=16760833            C q=8380417")
for b_, m in ((1, 3), (2, 5), (4, 9)):
    print(f"  {b_}  ", "   ".join(f"{dec_up(v[m][0],4)} / {dec_up(v[m][1],4)}" for v in (A, A, Bv, C[16760833], C[8380417])))
print("\nratios A/B (pure effect of Bonferroni order at 42 primes): ",
      ", ".join(f"m={m}: P1 {float(A[m][0]/Bv[m][0]):.4f} P2 {float(A[m][1]/Bv[m][1]):.4f}" for m in (1, 3, 5, 9)))
print("ratios B/C at q=16760833 (denominator 0.749 vs L, tails, q removed): ",
      ", ".join(f"m={m}: P1 {float(Bv[m][0]/C[16760833][m][0]):.5f} P2 {float(Bv[m][1]/C[16760833][m][1]):.5f}" for m in (3, 5, 9)))
