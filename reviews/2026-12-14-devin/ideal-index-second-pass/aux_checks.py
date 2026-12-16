#!/usr/bin/env python3
"""SECOND PASS auxiliary checks.  usage: python3 aux_checks.py   (seed fixed below)
[1] Fourier budget arithmetic (float64 logs; margins are thousands of bits, so this is a finite check).
[2] Finite check: gcd(n(g), n(f+ag) : a in {0,1,X,...,X^(N-2)}) == [R:(f,g)] (monomial set of the preprint's
    Theorem 27, here WITHOUT assuming (f,g)=R), against the HNF index; N = 2 (exhaustive |coef|<=3), 4, 8.
[3] Gaussian-integer example of ideal-index.md and the shift -1.
[4] Lemma 28/29 mechanism with integer shifts: for random pairs with (f,g)=R, N=4,8, build h in Z by the
    support split + CRT from N consecutive integer shifts and check gcd(n(f+hg), n(g)) == 1.
"""
import math, random, itertools
from math import gcd
from flint import fmpz_poly, fmpz_mat
print("[1] Fourier budget")
for q in (16760833, 8380417):
    sig2 = 1.17**2 * q / 4096
    N = 2048
    for bits in (1024, 2048):
        lam = 2.0 ** (-2 * bits / N)                    # lower bound for ||z/D||^2
        ln_char = N * math.log(3) - 2 * math.pi**2 * sig2 * lam
        print(f"  q={q} W<=2^{bits}: ||z/D||^2 >= {lam:.4f}; log2(max character) <= {ln_char/math.log(2):.0f}; "
              f"log2(relative error W*max) <= {ln_char/math.log(2)+bits:.0f}")
    s1 = 1/(math.sqrt(2*math.pi*sig2))
    print(f"  q={q}: sigma={math.sqrt(sig2):.6f}  1/(sigma sqrt(2pi))={s1:.6f};  1/2^14+that={2**-14+s1:.6f} (<1/128={1/128:.6f});"
          f"  1/64+that={1/64+s1:.6f} (<1/32);  1/64+2*that={1/64+2*s1:.6f} (<1/32={1/32:.6f})")
    t = 1024.5 / math.sqrt(sig2)
    print(f"    P(some |coef|>1024) <= 2*2048*erfc({t:.3f}/sqrt2): log2 = {math.log2(2*2048*math.erfc(t/math.sqrt(2))):.1f}")
print("  0.75 - 4096/8380417 - 2^-14 - 1.5924e-7 - 2^-55 =", 0.75 - 4096/8380417 - 2**-14 - 1.5924e-7 - 2**-55)

def norm(h, N):
    mod = fmpz_poly([1] + [0]*(N-1) + [1])
    return abs(int(fmpz_poly(list(h)).resultant(mod)))
def mulx(h, k):
    N = len(h); out = [0]*N
    for i, c in enumerate(h):
        j = i + k; s = 1
        while j >= N: j -= N; s = -s
        out[j] += s*c
    return out
def index(f, g):
    N = len(f)
    rows = [mulx(f, k) for k in range(N)] + [mulx(g, k) for k in range(N)]
    H = fmpz_mat(rows).hnf()
    d = 1
    for i in range(N): d *= int(H[i, i])
    return abs(d)                                        # 0 if rank < N (only when f=g=0 here)
def Dmono(f, g):
    N = len(f); D = norm(g, N)
    cands = [[0]*N] + [[1 if i == k else 0 for i in range(N)] for k in range(N-1)]
    for a in cands:
        ag = [0]*N
        for k, c in enumerate(a):
            if c: ag = [x+y for x, y in zip(ag, mulx(g, k))]
        D = gcd(D, norm([x+y for x, y in zip(f, ag)], N))
    return D
print("[2] monomial hitting set vs HNF index")
cnt = prop = 0
for f in itertools.product(range(-3, 4), repeat=2):
    for g in itertools.product(range(-3, 4), repeat=2):
        I = index(list(f), list(g))
        assert Dmono(list(f), list(g)) == I, (f, g); cnt += 1; prop += I > 1
print(f"  N=2 exhaustive |coef|<=3: {cnt} equalities ({prop} with index >1 or zero ideal)")
rnd = random.Random(20261214)
for N, trials, B, mult in ((4, 20000, 4, 1), (8, 5000, 5, 1), (8, 2000, 3, 6), (4, 3000, 3, 2)):
    cnt = prop = 0
    for _ in range(trials):
        f = [mult*rnd.randint(-B, B) for _ in range(N)]; g = [mult*rnd.randint(-B, B) for _ in range(N)]
        I = index(f, g); assert Dmono(f, g) == I, (f, g); cnt += 1; prop += I > 1
    print(f"  N={N} random |coef|<={B} times {mult}: {cnt} equalities ({prop} with index >1)")
print("[3] Gaussian example f=11+10i, g=7-11i")
f, g = [11, 10], [7, -11]
ns = {a: norm([f[0]+a*g[0], f[1]+a*g[1]], 2) for a in (-1, 0, 1)}
print("  n(g) =", norm(g, 2), " n(f+ag) for a=-1,0,1:", ns, " gcds with n(g):", {a: gcd(v, norm(g, 2)) for a, v in ns.items()},
      " index:", index(f, g))
print("[4] single integer shear from N consecutive integer shifts (Lemma 28/29 mechanism)")
for N, trials, B in ((4, 3000, 6), (8, 1500, 6)):
    used = hard = 0
    for _ in range(trials):
        f = [rnd.randint(-B, B) for _ in range(N)]; g = [rnd.randint(-B, B) for _ in range(N)]
        if index(f, g) != 1 or not any(g): continue
        M = norm(g, N)
        if M == 1: continue
        shifts = list(range(N))
        d = [gcd(M, norm([f[0]+a*g[0]] + [f[i]+a*g[i] for i in range(1, N)], N)) for a in shifts]
        U = M; h = 0; parts = []
        for a, di in zip(shifts, d):
            if U == 1: break
            z = gcd(U, di); s = gcd(U, pow(z, U.bit_length()+1, U)) if z > 1 else 1
            if z > 1 and s == 0: s = U
            m = U // s; U = s
            if m > 1: parts.append((m, a))
        assert U == 1
        for m, a in parts:
            e = (M//m) * pow(M//m, -1, m); h += e*a
        h %= M
        assert gcd(norm([f[i]+h*g[i] for i in range(N)], N), M) == 1
        used += 1; hard += all(x > 1 for x in d[:3])
    print(f"  N={N}: {used} primitive pairs with n(g)>1, integer h found and verified in all; ({hard} had shifts 0,1,2 all failing individually)")
