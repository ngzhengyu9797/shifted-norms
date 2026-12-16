#!/usr/bin/env python3
"""Frozen qdlib (additive k, CRT over shifts) against Astra's lift.py (subtractive k, Bezout certificate A f + B g = 1 mod d)
on the same inputs: same d, same classification, IDENTICAL (F, G), k_astra = -k_qdlib, and identical scaled pair when (f, g) = R.
usage: python3 sp_small.py > sp_small.log"""
import json
from itertools import product
from random import Random
from collections import Counter
from sp_common import *
from qdlib import tower_solve_qd, convert, NotCoprime, mul, sub, TOP
import lift as L
def one(f, g, n, q, C):
    f, g = list(f), list(g)
    if not any(f + g): C["zero pair skipped"] += 1; return
    TOP[0] = n; Fq, Gq, d = tower_solve_qd(f, g, q)
    Pf, Pg = L.P(f), L.P(g); Fa, Ga, da = L.scaled(Pf, Pg, n, q); assert da == d
    same_scaled = (tolist(Fa, n), tolist(Ga, n)) == (Fq, Gq)
    cert, tries = L.certificate(Pf, Pg, n, d)
    try: F, G, c = convert(f, g, Fq, Gq, d); ok = True
    except NotCoprime: ok = False
    assert ok == (cert is not None); C["classification agrees"] += 1
    if not ok:
        C["both refuse, d even" if d % 2 == 0 else "both refuse, d odd"] += 1
        if not same_scaled: C["refused inputs with DIFFERENT scaled pairs"] += 1
        return
    assert same_scaled; C["converted"] += 1
    if d > 1: C["converted with d > 1"] += 1
    U, V = L.finish(Pf, Pg, n, q, Fa, Ga, d, cert); assert (tolist(U, n), tolist(V, n)) == (F, G)
    if d > 1:
        A, B = cert; ka = tolist(L.red(L.mul(A, Fa, n) + L.mul(B, Ga, n), d), n)      # Astra: (F_d - k f)/d
        assert sub(Fq, mul(f, ka)) == [d * x for x in F] and sub(Gq, mul(g, ka)) == [d * x for x in G]   # so k_qdlib = -ka
        km = [-x for x in ka]; assert all(abs(x) <= (d - 1) // 2 for x in km); C["k_astra = -k_qdlib verified"] += 1
        if len(c) > 1: C["qdlib certificate with >= 2 moduli"] += 1
        if tries > 2: C["Astra tries > 2"] += 1
out = {}
for q in (1, 12289, 16760833):
    for n, r in ((2, 6), (4, 1)):
        C = Counter()
        for a in product(range(-r, r + 1), repeat=2 * n): one(a[:n], a[n:], n, q, C)
        out["q=%d n=%d full alphabet [-%d,%d]" % (q, n, r, r)] = dict(C); print(q, n, dict(C), flush=True)
    for n, cnt, seed in ((8, 20000, 20261214), (16, 2000, 20261215)):
        rng = Random(seed); C = Counter()
        for _ in range(cnt): one([rng.randrange(-9, 10) for _ in range(n)], [rng.randrange(-9, 10) for _ in range(n)], n, q, C)
        out["q=%d n=%d random [-9,9] seed %d count %d" % (q, n, seed, cnt)] = dict(C); print(q, n, dict(C), flush=True)
json.dump({"versions": versions(), "results": out}, open("sp_small.json", "w"), indent=1); print("ALL ASSERTIONS PASSED")
