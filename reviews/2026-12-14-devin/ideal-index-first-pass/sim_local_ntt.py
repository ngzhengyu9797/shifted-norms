#!/usr/bin/env python3
"""Directed check of the uniform local law at completely split primes, N = 2048 (FIRST_PASS.md, section 5).

Usage: python3 sim_local_ntt.py Q SAMPLES SEED
For p in {12289, 40961}: evaluate f, g at the 2048 roots of X^2048+1 mod p and count
  E_p   : no root is a common zero of f and g
  Z>=1  : g vanishes at some root
  G(m)  : E_p, Z>=1 and every shift a in [-b,b] (m = 2b+1; also m=1, a=0) has f+a g = 0 at a root where g != 0
and compare with the uniform-law values (formula pi_p(m) of the note).
"""
import sys, math
import numpy as np
import mpmath as mp
N = 2048
q, samples, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
sigma = 1.17*math.sqrt(q/4096)
rng = np.random.default_rng(seed)
PR = [12289, 40961]
def vander(p):
    g = next(x for x in range(2, p) if pow(x, (p-1)//2, p) != 1 and pow(pow(x, (p-1)//4096, p), 2048, p) == p-1)
    w = pow(g, (p-1)//4096, p)                       # primitive 4096-th root of unity
    rts = [pow(w, 2*j+1, p) for j in range(N)]
    assert len(set(rts)) == N and all(pow(r, N, p) == p-1 for r in rts)
    V = np.empty((N, N), dtype=np.float64)           # V[i, j] = rts[j]^i mod p
    col = np.ones(N, dtype=np.int64); r = np.array(rts, dtype=np.int64)
    for i in range(N):
        V[i] = col; col = col*r % p
    return V
VS = {p: vander(p) for p in PR}
cnt = {p: dict(E=0, Z=0, G={1: 0, 3: 0, 5: 0, 9: 0}, zhist=np.zeros(8, dtype=np.int64)) for p in PR}
done = 0; BATCH = 4096
while done < samples:
    nb = min(BATCH, samples - done)
    f = np.rint(rng.normal(0.0, sigma, (nb, N))); g = np.rint(rng.normal(0.0, sigma, (nb, N)))
    for p in PR:
        fe = np.mod((f @ VS[p]).astype(np.int64), p); ge = np.mod((g @ VS[p]).astype(np.int64), p)
        gz = ge == 0
        common = (gz & (fe == 0)).any(axis=1)
        z = (gz & (fe != 0)).sum(axis=1)
        hit = {a: (((fe + a*ge) % p == 0) & ~gz).any(axis=1) for a in range(-4, 5)}
        E = ~common; c = cnt[p]
        c['E'] += int(E.sum()); c['Z'] += int((E & (z >= 1)).sum())
        c['zhist'] += np.bincount(np.minimum(z[E], 7), minlength=8)
        base = E & (z >= 1)
        c['G'][1] += int((base & hit[0]).sum())
        for b in (1, 2, 4):
            ok = base.copy()
            for a in range(-b, b+1): ok &= hit[a]
            c['G'][2*b+1] += int(ok.sum())
    done += nb
mp.mp.dps = 40
def pi_exact(p, m):
    u = (p - 1)/mp.mpf(p)**2; w = 1/mp.mpf(p)**2
    return sum((-1)**k*mp.binomial(m+1, k)*(1 - w - k*u)**N for k in range(m+2))
print(f"q={q} sigma={sigma:.6f} samples={samples} seed={seed} numpy={np.__version__}")
for p in PR:
    c = cnt[p]; e = (1 - 1/mp.mpf(p)**2)**N
    print(f"p={p}:")
    print(f"  E_p (no common root): observed {c['E']}  expected {float(samples*e):.1f}")
    pz = 1 - ((1 - 1/mp.mpf(p))/(1 - 1/mp.mpf(p)**2))**N if False else (e - (1 - 1/mp.mpf(p)**2 - (p-1)/mp.mpf(p)**2)**N)/e
    ex = float(c['E']*pz); print(f"  Z>=1 | E_p: observed {c['Z']}  expected {ex:.1f}  (sd {math.sqrt(ex):.1f})")
    print(f"  histogram of Z | E_p (0..6, >=7): {c['zhist'].tolist()}")
    for m in (1, 3, 5, 9):
        ex = float(c['E']*pi_exact(p, m)/e)
        print(f"  G({m}) | E_p: observed {c['G'][m]}  expected {ex:.3f}  (sd {math.sqrt(ex):.3f})")
