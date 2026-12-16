#!/usr/bin/env python3
"""Construct N = 2048 inputs (f, g) for proto_2048.py by rejection from rounded Gaussians of the pilot's width
sigma = 1.17 sqrt(q / (2N)) (numpy default_rng, seed below).  These are constructed inputs, NOT keys of any generator and
NOT a sample of any proposal law: candidates are selected on root patterns modulo completely split primes.
Kinds:  pm1   : mod P1 the polynomials g, f, f+g, f-g each have a root, f and g have no common root
        deep  : as pm1 and also f+2g, f-2g have a root mod P1
        crt   : mod P1: g, f, f+g have a root, f-g none;  mod P2: g, f, f-g have a root, f+g none;  no common root
        common: f and g have a common root mod P1 (so (f, g) != R), f(1) odd
        even  : f(1) and g(1) both even
usage: python3 gen_inputs.py Q   -> inputs_qQ.json"""
import sys, json, hashlib
from math import sqrt
import numpy as np
N = 2048; P1, P2 = 12289, 40961; SEED = 2026121401
def isprime(p): return p > 1 and all(p % t for t in range(2, int(p ** .5) + 1))
def vandermonde(p):
    assert isprime(p) and (p - 1) % (2 * N) == 0
    for c in range(2, p):
        z = pow(c, (p - 1) // (2 * N), p)
        if pow(z, N, p) == p - 1: break
    roots = [pow(z, 2 * i + 1, p) for i in range(N)]; assert len(set(roots)) == N
    V = np.ones((N, N), dtype=np.int64); r = np.array(roots, dtype=np.int64)
    for i in range(1, N): V[:, i] = V[:, i - 1] * r % p
    return V
def main(q):
    rng = np.random.default_rng([SEED, q]); sig = 1.17 * sqrt(q / (2 * N)); V1, V2 = vandermonde(P1), vandermonde(P2)
    def pool(cnt): X = np.rint(rng.normal(0, sig, (N, cnt))).astype(np.int64); return X, V1 @ X % P1, V2 @ X % P2
    out = {}; drawn = 0
    def put(kind, f, g): out.setdefault(kind, {"f": [int(x) for x in f], "g": [int(x) for x in g]})
    while len(out) < 5:
        X, E1, E2 = pool(1024); drawn += 1024; r1 = (E1 == 0).any(0); r2 = (E2 == 0).any(0)
        idx = [int(i) for i in np.nonzero(r1)[0]]
        for i in idx:
            for j in idx:
                if i == j: continue
                f, g = X[:, i], X[:, j]; z = lambda a, E=E1, p=P1: bool((((E[:, i] + a * E[:, j]) % p) == 0).any())
                common = bool(((E1[:, i] == 0) & (E1[:, j] == 0)).any()); odd = bool((f.sum() % 2) or (g.sum() % 2))
                if common:
                    if f.sum() % 2: put("common", f, g)
                    continue
                if not odd: put("even", f, g); continue
                if z(1) and z(-1):
                    put("pm1", f, g)
                    if z(2) and z(-2): put("deep", f, g)
                if r2[i] and r2[j] and z(1) and not z(-1):
                    z2 = lambda a: z(a, E2, P2)
                    if z2(-1) and not z2(1) and not bool(((E2[:, i] == 0) & (E2[:, j] == 0)).any()): put("crt", f, g)
        print("drawn", drawn, sorted(out), flush=True)
    doc = {"N": N, "q": q, "seed": [SEED, q], "sigma": sig, "P1": P1, "P2": P2, "candidates drawn": drawn, "inputs": out}
    s = json.dumps(doc, sort_keys=True); open("inputs_q%d.json" % q, "w").write(s)
    print("inputs_q%d.json sha256 %s" % (q, hashlib.sha256(s.encode()).hexdigest()))
if __name__ == "__main__": main(int(sys.argv[1]))
