#!/usr/bin/env python3
"""Cross-check qdlib against the archive's exact-reduction code and falcon.py's tower, at small degree.
The archive functions _nmul, _adj, _rdiv, adjdet, projection, reduce_exact are taken textually from n2048.py at archive
commit c57941c (path given as argv[1]; the module itself is not imported, so none of its side effects run), with _nmul
replaced by falcon.py's karamul as n2048_p2.py does.  falcon.py (argv[2]) at 5145a81 supplies field_norm, lift,
galois_conjugate, karamul, xgcd.  The archive tower is ntrugen.ntru_solve with ntrugen.reduce = reduce_exact; here the same
recursion is written with the refusal `if d != 1: raise ValueError` removed.
usage: python3 xcheck_archive.py /path/n2048.py /path/falcon.py"""
import sys, random, re
from math import gcd
src = open(sys.argv[1]).read(); sys.path.insert(0, sys.argv[2])
import ntrugen
blk = src[src.index("def _nmul(a, b):"):src.index("def reduce(f, g, F, G):")]
A = {"gcd": gcd}; exec(blk, A); A["_nmul"] = ntrugen.karamul
import qdlib
def archive_tower(f, g, q):
    n = len(f)
    if n == 1:
        d, u, v = ntrugen.xgcd(f[0], g[0])
        if d < 0: d, u, v = -d, -u, -v
        return [-q * v], [q * u], d
    Fp, Gp, d = archive_tower(ntrugen.field_norm(f), ntrugen.field_norm(g), q)
    F = ntrugen.karamul(ntrugen.lift(Fp), ntrugen.galois_conjugate(g)); G = ntrugen.karamul(ntrugen.lift(Gp), ntrugen.galois_conjugate(f))
    F, G = A["reduce_exact"](f, g, F, G); return F, G, d
rng = random.Random(7); tot = 0; dgt1 = 0
for n in (2, 4, 8, 16, 32, 64):
    for q in (8380417, 16760833):
        for _ in range(12 if n < 64 else 4):
            f = [rng.randint(-60, 60) for _ in range(n)]; g = [rng.randint(-60, 60) for _ in range(n)]
            F0, G0, d0 = archive_tower(f, g, q); qdlib.TOP[0] = n; F1, G1, d1 = qdlib.tower_solve_qd(f, g, q)
            assert (F0, G0, d0) == (F1, G1, d1); tot += 1; dgt1 += d0 > 1
            num, det = A["projection"](f, g, F0, G0); assert all(-det <= 2 * x < det for x in num)
print("archive-code tower == qdlib tower on %d inputs (%d with d > 1), residual check by the archive's projection" % (tot, dgt1))
