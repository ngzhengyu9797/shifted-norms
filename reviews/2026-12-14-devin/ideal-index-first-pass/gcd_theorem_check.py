#!/usr/bin/env python3
"""Small-degree exact checks of Theorem 1 (FIRST_PASS.md).

Compares  D_A(f,g) = gcd( n(g), n(f+a g) : a in A )   (norms = resultants with X^N+1)
against   [R : (f,g)]  computed independently as the determinant of the Hermite normal
form of the 2N x N integer matrix whose rows are X^i f, X^i g (ideal lattice).

Usage: python3 gcd_theorem_check.py [seed]      (default seed 20261214)
"""
import sys, random, itertools
from math import gcd, prod
from flint import fmpz_poly, fmpz_mat, nmod_poly

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 20261214
rng = random.Random(SEED)

def mulx(v):                       # multiply by X in Z[X]/(X^N+1)
    return [-v[-1]] + v[:-1]

def norm_res(v):                   # absolute norm via resultant (method A)
    N = len(v)
    if not any(v): return 0
    return abs(int(fmpz_poly(v).resultant(fmpz_poly([1] + [0]*(N-1) + [1]))))

def norm_det(v):                   # absolute norm via det of multiplication matrix (method B)
    N = len(v); rows = []; w = list(v)
    for _ in range(N):
        rows.append(w); w = mulx(w)
    return abs(int(fmpz_mat(rows).det()))

def ideal_index(f, g):             # [R:(f,g)] via HNF; 0 encodes "infinite index" (f=g=0)
    N = len(f); rows = []
    for v in (f, g):
        w = list(v)
        for _ in range(N):
            rows.append(w); w = mulx(w)
    H = fmpz_mat(rows).hnf()
    d = 1
    for i in range(N):
        piv = int(H[i, i])
        if piv == 0: return 0
        d *= abs(piv)
    return d

def shift(f, g, a): return [x + a*y for x, y in zip(f, g)]

def D(f, g, A):
    d = norm_res(g)
    for a in A:
        d = gcd(d, norm_res(shift(f, g, a)))
    return d

def order(p, m):
    k, x = 1, p % m
    while x != 1: x = x*p % m; k += 1
    return k

def r_formula(p, N):               # number of primes of Z[X]/(X^N+1) above odd p (N>=2)
    if p % 4 == 1:
        s = ((p-1) & -(p-1)).bit_length() - 1
        return min(N, 2**(s-1))
    s = ((p+1) & -(p+1)).bit_length() - 1
    return min(N//2, 2**(s-1))

fails = 0
def check(cond, msg):
    global fails
    if not cond:
        fails += 1; print("FAIL:", msg)

print("seed", SEED)

# ---- 0. splitting data: r_p = N/ord_{2N}(p), closed formula, r_p <= (p+1)/2, vs factorisation
cnt = 0
for k in range(1, 13):
    N = 2**k
    for p in range(3, 3000, 2):
        if all(p % t for t in range(3, int(p**.5)+1, 2)):
            r = N // order(p, 2*N)
            check(r == r_formula(p, N), f"r formula N={N} p={p}")
            check(r <= (p+1)//2 and r <= N, f"r bound N={N} p={p}")
            if N <= 64:
                fac = nmod_poly([1] + [0]*(N-1) + [1], p).factor()[1]
                check(len(fac) == r and all(e == 1 for _, e in fac), f"factor N={N} p={p}")
            cnt += 1
print(f"[0] r_p checks (N=2..4096, odd primes p<3000; factorisation for N<=64): {cnt} cases")

# ---- 1. random checks of D_A = [R:(f,g)] for N consecutive shifts
tot = 0; nontrivial = 0; nonsqfree = 0
for N, trials, B in [(1, 2000, 60), (2, 6000, 12), (4, 6000, 6), (8, 3000, 4), (16, 1000, 3), (32, 150, 2)]:
    for t in range(trials):
        f = [rng.randint(-B, B) for _ in range(N)]
        g = [rng.randint(-B, B) for _ in range(N)]
        mode = t % 6
        if mode == 1:              # force a common factor (prime-power tests)
            h = [rng.randint(-2, 2) for _ in range(N)]
            e = rng.randint(1, 3)
            for _ in range(e):
                f = [int(c) for c in (fmpz_poly(f)*fmpz_poly(h) % fmpz_poly([1]+[0]*(N-1)+[1])).coeffs()] ; f += [0]*(N-len(f))
                g = [int(c) for c in (fmpz_poly(g)*fmpz_poly(h) % fmpz_poly([1]+[0]*(N-1)+[1])).coeffs()] ; g += [0]*(N-len(g))
        elif mode == 2:            # common rational integer factor
            c = rng.choice([2, 3, 4, 5, 8, 9, 17, 25])
            f = [c*x for x in f]; g = [c*x for x in g]
        elif mode == 3 and N > 1:  # common power of the ramified prime (1+X)
            e = rng.randint(1, 2*N)
            for _ in range(e):
                f = [a+b for a, b in zip(f, mulx(f))]; g = [a+b for a, b in zip(g, mulx(g))]
        a0 = rng.randint(-50, 50)
        A = range(a0, a0+N)
        d = D(f, g, A); idx = ideal_index(f, g)
        check(d == idx, f"N={N} f={f} g={g} a0={a0}: D={d} index={idx}")
        check(norm_res(g) == norm_det(g), "norm methods disagree")
        tot += 1; nontrivial += idx > 1
        nonsqfree += any(idx % (q*q) == 0 for q in (2, 3, 5, 7, 17))
print(f"[1] D_A = [R:(f,g)] for N consecutive shifts: {tot} random pairs, {nontrivial} with index>1, "
      f"{nonsqfree} with index divisible by a square of 2,3,5,7 or 17")

# ---- 2. zero inputs
for N in (1, 2, 4, 8):
    for _ in range(200):
        f = [rng.randint(-5, 5) for _ in range(N)]; z = [0]*N
        a0 = rng.randint(-9, 9); A = range(a0, a0+N)
        check(D(z, z, A) == 0 and ideal_index(z, z) == 0, "f=g=0")
        check(D(f, z, A) == norm_res(f) == ideal_index(f, z), "g=0")
        check(D(z, f, A) == norm_res(f) == ideal_index(z, f), "f=0")
        a = rng.choice(list(A)); f2 = [-a*x for x in f]          # f + a g = 0 for one shift in the window
        check(D(f2, f, A) == norm_res(f) == ideal_index(f2, f), "f=-a g")
print("[2] zero inputs (f=g=0 -> 0; g=0; f=0; f=-a g with a in the window): ok")

# ---- CRT helpers for constructions
def roots(N, p):                   # roots of X^N+1 mod p (p = 1 mod 2N)
    return [x for x in range(1, p) if pow(x, N, p) == p-1]

def interp(N, p, vals):            # coefficients mod p of the degree<N polynomial with h(root_j)=vals[j]
    rts = roots(N, p); assert len(rts) == N
    M = [[pow(r, i, p) for i in range(N)] + [v % p] for r, v in zip(rts, vals)]
    for c in range(N):
        piv = next(i for i in range(c, N) if M[i][c]); M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], -1, p); M[c] = [x*inv % p for x in M[c]]
        for i in range(N):
            if i != c and M[i][c]:
                m = M[i][c]; M[i] = [(x - m*y) % p for x, y in zip(M[i], M[c])]
    return [M[i][N] for i in range(N)]

def crt(vecs, primes):
    P = prod(primes); out = []
    for cs in zip(*vecs):
        x = 0
        for c, p in zip(cs, primes):
            m = P // p; x += c * m * pow(m, -1, p)
        x %= P
        out.append(x if x <= P//2 else x - P)
    return out, P

def make_coprime(f, g, M, N):      # f -> f + M h, h small, until (f,g)=R  (global coprimality)
    if ideal_index(f, g) == 1: return f
    for B in range(1, 6):
        for _ in range(4000):
            h = [rng.randint(-B, B) for _ in range(N)]
            f2 = [x + M*y for x, y in zip(f, h)]
            if ideal_index(f2, g) == 1: return f2
    raise RuntimeError("no coprime lift found")

# ---- 3. sharpness: N-1 consecutive shifts are not enough, with (f,g)=R globally
print("[3] sharpness of 'N consecutive' (prime p = 1 mod 2N, g in P_1, f+a_i g in P_{i+1}, (f,g)=R):")
for N, p in [(2, 5), (4, 17), (8, 17), (8, 97), (16, 97)]:
    A = list(range(0, N-1))
    gv = [0] + [1]*(N-1); fv = [1] + [(-a) % p for a in A]
    g = interp(N, p, gv); f = interp(N, p, fv)
    g = [x if x <= p//2 else x-p for x in g]; f = [x if x <= p//2 else x-p for x in f]
    f = make_coprime(f, g, p, N)
    idx = ideal_index(f, g); dshort = D(f, g, A); dfull = D(f, g, A + [N-1]); dfull2 = D(f, g, range(-3, N-3))
    check(idx == 1 and dshort % p == 0 and dfull == 1 and dfull2 == 1, f"sharpness N={N} p={p}")
    print(f"    N={N} p={p}: f={f} g={g}  index={idx}  gcd over a=0..{N-2}: {dshort}  gcd over a=0..{N-1}: {dfull}")
# without the global lift the local construction alone need not be coprime: count how often
bad = 0; tot3 = 0
for _ in range(300):
    N, p = 4, 17
    gv = [0] + [rng.randrange(1, p) for _ in range(N-1)]
    fv = [rng.randrange(1, p)] + [(-a*gv[a+1]) % p for a in range(N-1)]
    g = interp(N, p, gv); f = interp(N, p, fv)
    idx = ideal_index(f, g); tot3 += 1; bad += idx != 1
    check(idx % p != 0, "local construction should be coprime at p")
    check(D(f, g, range(N-1)) % p == 0, "local construction should give p | gcd over N-1 shifts")
    check(D(f, g, range(N)) == idx, "theorem")
print(f"    raw CRT lifts (N=4,p=17, coefficients in [0,17)): {bad}/{tot3} have (f,g) != R globally "
      f"(always coprime at p); a lift f+p*h was needed in those cases")

# ---- 4. combined gcd = 1 while every individual shift fails
print("[4] combined gcd versus individual shifts ((f,g)=R, each shift killed by a different prime):")
for N, primes in [(2, [5, 13]), (4, [17, 41, 73, 89]), (8, [17, 97, 113, 193, 241, 257, 337, 353])]:
    A = list(range(N)); fs = []; gs = []
    for a, p in zip(A, primes):
        gv = [0] + [1]*(N-1); fv = [1, (-a) % p] + [1]*(N-2)
        gs.append(interp(N, p, gv)); fs.append(interp(N, p, fv))
    g, M = crt(gs, primes); f, _ = crt(fs, primes)
    f = make_coprime(f, g, M, N)
    ind = [gcd(norm_res(g), norm_res(shift(f, g, a))) for a in A]
    comb = D(f, g, A); idx = ideal_index(f, g)
    check(idx == 1 and comb == 1 and all(x > 1 for x in ind), f"individual/combined N={N}")
    print(f"    N={N}: index={idx} combined gcd={comb} individual gcds={ind}")
    if N <= 4: print(f"       f={f} g={g}")

# ---- 5. exact criterion for an arbitrary shift set A at a split prime p (N=4, p=17, 41)
#      p | D_A / [R:(f,g)]-part  <=>  some root has g=0 and every a in A is -f/g at some root
tot5 = 0; ex5 = 0
for p in (17, 41):
    N = 4; rts = roots(N, p)
    for _ in range(6000):
        f = [rng.randrange(p) for _ in range(N)]; g = [rng.randrange(p) for _ in range(N)]
        ev = lambda v: [sum(c*pow(r, i, p) for i, c in enumerate(v)) % p for r in rts]
        fe, ge = ev(f), ev(g)
        if any(x == 0 and y == 0 for x, y in zip(fe, ge)): continue      # keep (f,g) coprime at p
        A = rng.sample(range(-8, 9), rng.randint(1, 3))
        t = {(-x * pow(y, -1, p)) % p for x, y in zip(fe, ge) if y}
        crit = (0 in ge) and all(a % p in t for a in A)
        d = D(f, g, A)
        check((d % p == 0) == crit, f"criterion p={p} f={f} g={g} A={A}")
        tot5 += 1; ex5 += crit
print(f"[5] local criterion for arbitrary shift sets (N=4, p=17,41, |A|<=3): {tot5} pairs, {ex5} exceptional")

# ---- 6. fewer than N shifts: the excess can be a proper prime power pattern; D_A always a multiple of the index
tot6 = 0
for _ in range(3000):
    N = rng.choice([2, 4, 8]); f = [rng.randint(-6, 6) for _ in range(N)]; g = [rng.randint(-6, 6) for _ in range(N)]
    A = rng.sample(range(-10, 11), rng.randint(1, N-1))
    idx = ideal_index(f, g); d = D(f, g, A)
    check((idx == 0 and d == 0) or (idx and d % idx == 0), "index | D_A"); tot6 += 1
print(f"[6] [R:(f,g)] divides D_A for arbitrary A: {tot6} pairs")
print("FAILURES:", fails)
sys.exit(1 if fails else 0)
