#!/usr/bin/env python3
"""Monte Carlo with exact integer norms at N = 2048 (no model): the actual events of FIRST_PASS.md section 3.

Usage: python3 sim_exact_norm.py Q SAMPLES SEED [WORKERS]
Sampling: coefficients = rint(Normal(0, sigma)), sigma = 1.17*sqrt(q/4096), numpy default_rng(SeedSequence([SEED, worker])).
Conditioning (event E): n(f), n(g) not divisible by q, and (f,g) = R.
(f,g) = R is certified by a combined gcd over consecutive shifts reaching 1 (Theorem 1: the ideal index divides it);
(f,g) != R is certified by f(1), g(1) both even (common prime above 2) or by a common root of f, g modulo a prime p | gcd.
"""
import sys, math, time
from math import gcd
from multiprocessing import Pool
import numpy as np
from flint import fmpz_poly, nmod_poly

N = 2048
BMAX = 4

def norm(v):
    """absolute norm of sum v_i X^i in Z[X]/(X^N+1) via the tower of relative norms"""
    f = fmpz_poly([int(x) for x in v]); n = len(v)
    while n > 1:
        c = f.coeffs(); c += [0]*(n - len(c))
        fe = fmpz_poly(c[0::2]); fo = fmpz_poly(c[1::2])
        h = n//2
        t = (fe*fe).coeffs(); u = (fo*fo).coeffs()           # N(f)(y) = fe^2 - y fo^2  mod y^h + 1
        t += [0]*(2*h - len(t)); u += [0]*(2*h - len(u))
        u = [0] + u                                           # multiply by y
        r = [0]*h
        for i in range(2*h):
            if i < h: r[i] += t[i] - u[i]
            else:     r[i-h] -= t[i] - u[i]
        assert len(u) <= 2*h or u[2*h] == 0                   # deg fo^2 <= 2h-2
        f = fmpz_poly(r); n = h
    c = f.coeffs()
    return abs(int(c[0])) if c else 0

def common_root_prime(f, g, G):
    """True if f, g have a common root of X^N+1 modulo some prime factor of G (trial division up to 10^7)."""
    p = 3; found = None
    while p < 10**7 and G > 1:
        if G % p == 0:
            while G % p == 0: G //= p
            m = nmod_poly([1] + [0]*(N-1) + [1], p)
            d = nmod_poly([int(x) % p for x in f], p).gcd(nmod_poly([int(x) % p for x in g], p)).gcd(m)
            if d.degree() > 0: return True, G
        p += 2
    return False, G

def worker(args):
    q, samples, seed, wid = args
    rng = np.random.default_rng(np.random.SeedSequence([seed, wid]))
    sigma = 1.17*math.sqrt(q/4096)
    st = dict(samples=0, nonunit=0, common2=0, common_other=0, undetermined=0, E=0, single0=0,
              P1={1: 0, 2: 0, 4: 0}, P2={1: 0, 2: 0, 4: 0}, events=[])
    for _ in range(samples):
        f = np.rint(rng.normal(0.0, sigma, N)).astype(np.int64)
        g = np.rint(rng.normal(0.0, sigma, N)).astype(np.int64)
        st['samples'] += 1
        ng = norm(g); nf = norm(f)
        if ng % q == 0 or nf % q == 0: st['nonunit'] += 1; continue
        if int(f.sum()) % 2 == 0 and int(g.sum()) % 2 == 0: st['common2'] += 1; continue
        g0 = gcd(ng, nf)
        gc = {0: g0}
        if g0 == 1:
            st['E'] += 1; continue                            # coprime; shift 0 succeeds: no event for any b
        # certify (f,g) = R with further shifts
        comb = g0; order_ = [1, -1, 2, -2, 3, -3, 4, -4] + list(range(5, 41))
        for a in order_:
            gc[a] = gcd(ng, norm(f + a*g)); comb = gcd(comb, gc[a])
            if comb == 1: break
        if comb != 1:
            bad, rem = common_root_prime(f, g, comb)
            if bad: st['common_other'] += 1; continue
            st['undetermined'] += 1; st['events'].append(('undetermined', wid, str(comb)[:60])); continue
        st['E'] += 1; st['single0'] += 1
        for b in (1, 2, 4):
            sh = range(-b, b+1)
            allfail = True; c = 0
            for k in sh:
                if k not in gc: gc[k] = gcd(ng, norm(f + k*g))
                if gc[k] == 1: allfail = False; break
            if not allfail: break                             # larger b cannot have all shifts failing either
            c = 0
            for k in sh: c = gcd(c, gc[k])
            st['P1'][b] += 1; st['P2'][b] += c > 1
            st['events'].append((b, wid, [gc[k] if gc[k] < 10**12 else -1 for k in sh], c if c < 10**12 else -1))
    return st

if __name__ == "__main__":
    q, samples, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    W = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    # self-test of the norm tower against the resultant
    r = np.random.default_rng(1)
    for n in (2, 4, 8, 64):
        for _ in range(20):
            v = r.integers(-9, 10, n)
            ref = abs(int(fmpz_poly([int(x) for x in v]).resultant(fmpz_poly([1] + [0]*(n-1) + [1]))))
            assert norm(v) == ref, (n, v)
    v = r.integers(-200, 201, N)
    assert norm(v) == abs(int(fmpz_poly([int(x) for x in v]).resultant(fmpz_poly([1] + [0]*(N-1) + [1]))))
    print("norm tower self-test (n=2,4,8,64 and one n=2048 instance) vs resultant: ok", flush=True)
    t0 = time.time()
    per = samples//W
    with Pool(W) as pool: res = pool.map(worker, [(q, per, seed, w) for w in range(W)])
    tot = dict(samples=0, nonunit=0, common2=0, common_other=0, undetermined=0, E=0, single0=0)
    P1 = {1: 0, 2: 0, 4: 0}; P2 = {1: 0, 2: 0, 4: 0}; ev = []
    for st in res:
        for k in tot: tot[k] += st[k]
        for b in P1: P1[b] += st['P1'][b]; P2[b] += st['P2'][b]
        ev += st['events']
    print(f"q={q} seed={seed} workers={W} samples={tot['samples']} time={time.time()-t0:.0f}s")
    print(f"rejected: nonunit mod q {tot['nonunit']}, common prime above 2 {tot['common2']}, other common prime {tot['common_other']}, undetermined {tot['undetermined']}")
    print(f"accepted (event E): {tot['E']}  ({tot['E']/tot['samples']:.5f})")
    print(f"shift 0 fails: {tot['single0']}  ({tot['single0']/tot['E']:.5f})")
    for b in (1, 2, 4):
        print(f"b={b}: all {2*b+1} individual gcds > 1: {P1[b]}  ({P1[b]/tot['E']:.3e});  combined gcd > 1: {P2[b]}  ({P2[b]/tot['E']:.3e})")
    print("events (b, worker, individual gcds [-1 = larger than 1e12], combined gcd):")
    for e in ev: print("  ", e)
