#!/usr/bin/env python3
"""Numerical evaluation of the bounds of FIRST_PASS.md, sections 3-5 (N = 2048).

Usage: python3 bounds.py            (deterministic; no randomness)
Outputs, for q in {16760833, 8380417} and b in {1,2,4}:
  proved upper bounds U1/L, U2/L   (Theorem 2; arithmetic done in 60-digit mpmath / float64 sums
                                    inflated by 1e-9, see comments)
  model values                      (uniform residues, independent rational primes)
"""
import math, sys
from fractions import Fraction
import numpy as np
import mpmath as mp
mp.mp.dps = 60

N = 2048
QS = [16760833, 8380417]
BS = [1, 2, 4]
NMAX = 9                     # largest number of shifts 2b+1
B1 = 10**11                  # d=1 primes (p = 1 mod 4096) enumerated up to B1
B2 = 10**6                   # all odd primes enumerated up to B2 (for d >= 2 classes)
BK = 10**6                   # d=1 primes <= BK get Bonferroni order K, the others order 1
K = 5
T1_BITS = 300                # main stage: prime ideals of norm <= 2^300
C0 = 0.45                    # Banaszczyk constant c used for the uniform regime
INFL = 1 + 1e-9              # inflation applied to float64 sums

def order(p, m):
    k, x = 1, p % m
    while x != 1: x = x*p % m; k += 1
    return k

# ---------------- primes
def sieve_small(n):
    s = np.ones(n+1, dtype=bool); s[:2] = False
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

def primes_1_mod_4096(B):
    J = (B - 1)//4096                         # candidates n = 1 + 4096 j, 1 <= j <= J
    ok = np.ones(J+1, dtype=bool); ok[0] = False
    for l in sieve_small(int(math.isqrt(B))+1):
        l = int(l)
        if l == 2: continue
        j0 = (-pow(4096, -1, l)) % l          # 1 + 4096 j = 0 mod l
        if 1 + 4096*j0 == l: j0 += l
        ok[j0::l] = False
    return 1 + 4096*np.nonzero(ok)[0].astype(np.int64)

print("enumerating primes ...", flush=True)
P1 = primes_1_mod_4096(B1)
small = [int(p) for p in sieve_small(B2) if p > 2]
PD = [(p, order(p, 2*N)) for p in small]
PD2 = [(p, d, N//d) for p, d in PD if d >= 2]
assert [int(p) for p in P1[:4]] == [12289, 40961, 61441, 65537]
assert all(order(int(p), 2*N) == 1 for p in P1[:2000])
assert sorted(p for p, d in PD if d == 1) == [int(p) for p in P1 if p <= B2]
print(f"primes = 1 mod 4096 up to {B1:.0e}: {len(P1)}; smallest {P1[:6].tolist()}")
print(f"odd primes <= {B2:.0e} with residue degree >= 2: {len(PD2)}; smallest norms: "
      + ", ".join(f"p={p} d={d} r={r}" for p, d, r in sorted(PD2, key=lambda t: t[1]*math.log(t[0]))[:4]))

# ---------------- local quantities
def falling(r, j):
    out = mp.mpf(1)
    for i in range(j): out *= (r - i)
    return out if j <= r else mp.mpf(0)

def bonf_coeffs(m, Kord, absolute=False):
    """coefficients c_j of (sum_{k=1..K} (+-1)^{k-1} x^k/k!)^(m+1)"""
    base = [Fraction(0)] + [Fraction((1 if absolute else (-1)**(k-1)), math.factorial(k)) for k in range(1, Kord+1)]
    out = [Fraction(1)]
    for _ in range(m+1):
        new = [Fraction(0)]*(len(out)+Kord)
        for i, a in enumerate(out):
            for k, b in enumerate(base): new[i+k] += a*b
        out = new
    return out
COEF = {(m, a): bonf_coeffs(m, K, a) for m in range(1, NMAX+1) for a in (False, True)}

def beta(pd, r, m, Kord, absolute=False):
    """upper bound for the uniform-law expectation of prod_i B_K(Y_i): m shift classes + class 'infinity'"""
    u = (pd - 1)/mp.mpf(pd)**2
    if Kord == 1: return falling(r, m+1)*u**(m+1)
    c = COEF[(m, absolute)]
    return sum(mp.mpf(c[j].numerator)/c[j].denominator*falling(r, j)*u**j for j in range(m+1, len(c)) if j <= r)

def pi_exact(pd, r, m, no00=True):
    """uniform-law probability: some prime contains g, every one of m classes is hit (and no common prime)"""
    u = (pd - 1)/mp.mpf(pd)**2; w = 1/mp.mpf(pd)**2 if no00 else 0
    return sum((-1)**k*mp.binomial(m+1, k)*(1 - w - k*u)**r for k in range(m+2))

def series_mul(a, b):
    out = [mp.mpf(0)]*(NMAX+1)
    for i, x in enumerate(a):
        if x == 0: continue
        for j, y in enumerate(b):
            if i+j <= NMAX: out[i+j] += x*y
    return out

def series_exp(a):                    # a[0] = 0
    out = [mp.mpf(1)] + [mp.mpf(0)]*NMAX; term = out[:]
    for k in range(1, NMAX+1):
        term = [t/k for t in series_mul(term, a)]
        out = [x+y for x, y in zip(out, term)]
    return out

FACT = [mp.factorial(m) for m in range(NMAX+1)]
P1f = P1.astype(np.float64)

def gap_delta(s, l0):
    """sup over ideals Q with N(Q)^(1/N) >= l0 of sup_c P(f in c+Q)  (Lemma G); returns (log delta, k, c')"""
    cs = [0.40 + 0.005*i for i in range(1, 521)]
    def logR(n):
        if n == 0: return 0.0
        best = math.inf
        for c in cs:
            C = c*math.sqrt(2*math.pi*math.e)*math.exp(-math.pi*c*c)
            if C >= 1: continue
            v = n*max(0.0, math.log(s*c*math.sqrt(n)/l0)) - math.log1p(-C**n)
            best = min(best, v)
        return best
    R = [logR(n) for n in range(0, 401)]
    best = (math.inf, None)
    for k in range(1, 401):
        v = max(-k*math.log(s) + R[n] for n in range(0, k+1))
        if v < best[0]: best = (v, k)
    return best

results = {}
for q in QS:
    print("\n" + "="*100)
    sigma = 1.17*math.sqrt(q/4096); s = sigma*math.sqrt(2*math.pi)
    Cc = C0*math.sqrt(2*math.pi*math.e)*math.exp(-math.pi*C0*C0)
    eps0 = mp.mpf(Cc)**N/(1 - mp.mpf(Cc)**N)
    l0 = s/(C0*math.sqrt(N)); cap_bits = N*math.log2(l0)
    need_bits = 1 + 2*NMAX*max(T1_BITS, K*math.log2(BK))
    print(f"q = {q}  sigma = {sigma:.6f}  s = sigma*sqrt(2pi) = {s:.6f}")
    print(f"uniform regime (Lemma U, c={C0}): N(J)^(1/N) <= l0 = {l0:.6f}, i.e. N(J) <= 2^{cap_bits:.1f};  eps0 = {mp.nstr(eps0, 5)}")
    print(f"largest ideal used in the main stage: norm <= 2^{need_bits:.1f}")
    assert need_bits <= cap_bits and q % 4096 == 1
    # --- gap stage
    logdelta, kbest = gap_delta(s, l0)
    delta = mp.e**mp.mpf(logdelta)
    rho = s*math.sqrt(N)
    kappa = math.ceil(math.log(rho)/math.log(l0)) - 1
    x = ((s - 0.5)/sigma)**2
    chi = mp.e**(-mp.mpf(N)/2*(x - 1 - math.log(x)))
    pzero = mp.mpf(s)**(-N)
    print(f"gap stage (Lemma G): delta <= {mp.nstr(delta, 5)} (k = {kbest});  kappa = {kappa};  "
          f"P(|g|_2 >= s sqrt N) <= {mp.nstr(chi, 5)};  P(g = 0) <= {mp.nstr(pzero, 5)}")
    far_pair = (1 + eps0)**2*mp.mpf(N)**2/mp.mpf(2)**T1_BITS
    def gapF(nshift): return pzero + chi + nshift*kappa*(N-1)*delta

    # --- main stage: generating function  prod_p (1 + sum_m beta_p(m) x^m/m!)
    top = [int(p) for p in P1 if p <= BK and p != q]
    prod_s = [mp.mpf(1)] + [mp.mpf(0)]*NMAX; prod_abs = prod_s[:]
    gam = [mp.mpf(0)]*(NMAX+1); gam_abs = gam[:]
    for p in top:
        b_ = [mp.mpf(0)] + [beta(p, N, m, K) for m in range(1, NMAX+1)]
        ba = [mp.mpf(0)] + [beta(p, N, m, K, True) for m in range(1, NMAX+1)]
        prod_s = series_mul(prod_s, [mp.mpf(1)] + [b_[m]/FACT[m] for m in range(1, NMAX+1)])
        prod_abs = series_mul(prod_abs, [mp.mpf(1)] + [ba[m]/FACT[m] for m in range(1, NMAX+1)])
        gam = [x+y for x, y in zip(gam, b_)]; gam_abs = [x+y for x, y in zip(gam_abs, ba)]
    rest = [mp.mpf(0)]*(NMAX+1)
    mask = (P1 > BK) & (P1 != q); pf = P1f[mask]; u = (pf - 1)/pf**2
    for m in range(1, NMAX+1):
        fl = float(falling(N, m+1))
        v = mp.mpf(float(np.sum(fl*u**(m+1))))*INFL                                   # d=1, BK < p <= B1
        v += mp.mpf(N)**(m+1)/(4096*m*mp.mpf(B1 - 4096)**m)                            # d=1, p > B1
        for p, d, r in PD2:                                                           # d>=2, p <= B2
            if d*math.log2(p) <= T1_BITS: v += beta(mp.mpf(p)**d, r, m, 1)
        v += mp.mpf(N//2)**(m+1)/((2*m+1)*mp.mpf(B2)**(2*m+1))                         # d>=2, p > B2
        rest[m] = v
    ex = series_exp([mp.mpf(0)] + [rest[m]/FACT[m] for m in range(1, NMAX+1)])
    tot = series_mul(prod_s, ex); tot_abs = series_mul(prod_abs, ex)
    gam = [x+y for x, y in zip(gam, rest)]; gam_abs = [x+y for x, y in zip(gam_abs, rest)]
    X1 = [FACT[n]*tot[n] for n in range(NMAX+1)]; X1abs = [FACT[n]*tot_abs[n] for n in range(NMAX+1)]
    errf = (1 + eps0)**2 - 1

    # --- lower bound for P(E)
    PZ = mp.mpf(1)/4
    PZ += mp.mpf(float(np.sum(N/P1f**2)))*INFL + mp.mpf(N)/(4096*mp.mpf(B1 - 4096))
    for p, d, r in PD2: PZ += r/mp.mpf(p)**(2*d)
    PZ += mp.mpf(N//2)/(3*mp.mpf(B2)**3)
    L = 1 - 2*N*(1 + eps0)/q - (1 + eps0)**2*PZ - (pzero + chi + kappa*delta)
    print(f"sum over prime ideals of N(Q)^-2 <= {mp.nstr(PZ, 12)};   P(E) >= L = {mp.nstr(L, 12)}")
    p0 = 12289
    print("local quantities at p = 12289 (r = 2048, d = 1):")
    print("   m   union bound (K=1)   Bonferroni K=%d bound   exact uniform (no common prime)   exact uniform (unrestricted)" % K)
    for m in (1, 2, 3, 5, 9):
        print(f"   {m}   {mp.nstr(beta(p0, N, m, 1), 10):>16}   {mp.nstr(beta(p0, N, m, K), 10):>20}   "
              f"{mp.nstr(pi_exact(p0, N, m), 10):>20}   {mp.nstr(pi_exact(p0, N, m, False), 10):>20}")
    print("Gamma(m) = sum over main-stage primes of the local bound:")
    for m in range(1, NMAX+1): print(f"   Gamma({m}) = {mp.nstr(gam[m], 10)}")

    # --- model: uniform residues, independent rational primes, conditioned locally on E
    MP_LIM = 10**7
    logW = [mp.mpf(0)]*(NMAX+1); logW2 = {n: mp.mpf(0) for n in (1, 3, 5, 9)}
    plist = [(int(p), 1, N) for p in P1 if p <= MP_LIM and p != q] + \
            [(p, d, r) for p, d, r in PD2 if d*math.log2(p) <= 200]
    for p, d, r in plist:
        pd = mp.mpf(p)**d; e = (1 - 1/pd**2)**r
        pis = [None] + [pi_exact(pd, r, m)/e for m in range(1, NMAX+1)]
        for j in range(1, NMAX+1):
            xj = sum((-1)**(t+1)*mp.binomial(j, t)*pis[t] for t in range(1, j+1))
            logW[j] += mp.log(1 - xj)
        for n in logW2: logW2[n] += mp.log(1 - pis[n])
    mask = (P1 > MP_LIM) & (P1 != q); pf = P1f[mask]; u = (pf - 1)/pf**2
    lead = [None] + [float(falling(N, m+1))*u**(m+1) for m in range(1, NMAX+1)]   # leading term of pi_p(m)
    for j in range(1, NMAX+1):
        xj = sum((-1)**(t+1)*math.comb(j, t)*lead[t] for t in range(1, j+1))
        logW[j] += mp.mpf(float(np.sum(np.log1p(-xj))))
    for n in logW2: logW2[n] += mp.mpf(float(np.sum(np.log1p(-lead[n]))))
    W = [mp.e**v for v in logW]
    model1 = {n: sum((-1)**j*mp.binomial(n, j)*W[j] for j in range(n+1)) for n in (1, 3, 5, 9)}
    model2 = {n: 1 - mp.e**logW2[n] for n in logW2}

    print(f"\nsingle shift (context): P(gcd(n(g), n(f+a g)) > 1 | E) <= {mp.nstr((mp.mpf(3)/4*(X1[1] + errf*X1abs[1]) + far_pair + gapF(1))/L, 8)}"
          f"   model {mp.nstr(model1[1], 8)}")
    print("\n b  shifts | PROVED bound, P1 (every individual gcd > 1) | PROVED bound, P2 (combined gcd > 1) | MODEL P1 | MODEL P2")
    for b in BS:
        n = 2*b + 1
        U1 = mp.mpf(3)/4*(X1[n] + errf*X1abs[n]) + n*far_pair + gapF(n)
        U2 = mp.mpf(3)/4*(gam[n] + errf*gam_abs[n]) + far_pair + gapF(1)
        r1 = U1/L*INFL; r2 = U2/L*INFL
        results[(q, b)] = (r1, r2, model1[n], model2[n])
        print(f" {b}    {n}    |  {mp.nstr(r1, 6):>14}                             |  {mp.nstr(r2, 6):>14}"
              f"                     | {mp.nstr(model1[n], 6):>11} | {mp.nstr(model2[n], 6):>11}")
        print(f"            parts of U1: main {mp.nstr(mp.mpf(3)/4*X1[n], 6)}, uniformity error {mp.nstr(mp.mpf(3)/4*errf*X1abs[n], 3)}, "
              f"far {mp.nstr(n*far_pair, 3)}, gap {mp.nstr(gapF(n), 3)};  U2 main {mp.nstr(mp.mpf(3)/4*gam[n], 6)}")

print("\nSUMMARY (rounded up to 4 significant digits)")
def up(x):
    e = mp.floor(mp.log10(x)); m = mp.ceil(x/mp.mpf(10)**(e-3))
    return f"{int(m)/1000:.3f}e{int(e):+03d}"
for (q, b), (r1, r2, m1, m2) in results.items():
    print(f"q={q} b={b}: P1 <= {up(r1)}  P2 <= {up(r2)}   model P1 = {mp.nstr(m1, 5)}  model P2 = {mp.nstr(m2, 5)}")
