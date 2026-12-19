"""Q3: constructed inputs where the default shift list needs exactly n-1 tries (p = 17 splits completely),
plus the odd-d 'no certificate but solvable' example f = g = 3, q = 3."""
import json, random, sys
sys.dont_write_bytecode = True
from pathlib import Path
sys.path.insert(0, str(Path.home() / "repos/shifted-norms/experiments/correction"))
import lift
from flint import fmpz_poly as P, nmod_poly
from run_small import unit_ideal


def interp(vals, roots, p):
    """Return integer coefficients (centered mod p) of h with h(r_i) = vals_i, deg < n."""
    n = len(roots)
    h = nmod_poly([0], p)
    for i, r in enumerate(roots):
        li = nmod_poly([1], p)
        for j, s in enumerate(roots):
            if j != i:
                li *= nmod_poly([-s % p, 1], p) * pow(r - s, -1, p)
        h += li * vals[i]
    c = [int(x) for x in h.coeffs()] + [0] * n
    return [x - p if x > p // 2 else x for x in c[:n]]


out = {}
p = 17
for n in (4, 8):
    roots = [x for x in range(p) if pow(x, n, p) == p - 1]
    assert len(roots) == n
    bad = [0] + [a for i in range(1, n) for a in (i, -i)][: n - 2]   # n-1 bad residues incl. 0
    fv = [1] + [(-a) % p for a in bad]
    gv = [0] + [1] * (n - 1)
    f0, g0 = interp(fv, roots, p), interp(gv, roots, p)
    rng = random.Random(n)
    for attempt in range(200):
        f = P([x + p * rng.randint(-1, 1) for x in f0]) if attempt else P(f0)
        g = P([x + p * rng.randint(-1, 1) for x in g0]) if attempt else P(g0)
        F, G, d = lift.scaled(f, g, n, 1)
        if d % 2 == 0 or not unit_ideal(f, g, n):
            continue
        c, t = lift.certificate(f, g, n, d)
        U, V = lift.finish(f, g, n, 1, F, G, d, c)
        short, ts = lift.certificate(f, g, n, d, shifts=[a for i in range(1, n) for a in (i, -i)][: n - 2])
        out["n=%d" % n] = dict(f=[int(x) for x in f.coeffs()], g=[int(x) for x in g.coeffs()], d=d,
                               d_mod_17=d % 17, bad_residues_mod17=bad, tries_default=t,
                               n_minus_1=n - 1, short_list_len=n - 2,
                               short_list_result=None if short is None else "certificate")
        break
# odd d, certificate impossible, NTRU equation still solvable
for n in (2, 4, 8):
    f = g = P([3])
    F, G, d = lift.scaled(f, g, n, 3)
    c, t = lift.certificate(f, g, n, d)
    U, V = P([]), P([1])
    out["f=g=3,q=3,n=%d" % n] = dict(d=d, certificate=c is not None, tries=t,
                                     explicit_solution_ok=lift.mul(f, V, n) - lift.mul(g, U, n) == P([3]))
# even d, q even: no certificate, but f G - g F = 2 solvable (f = g = 1 + X)
for n in (2, 4, 8):
    f = g = P([1, 1])
    F, G, d = lift.scaled(f, g, n, 2)
    c, _ = lift.certificate(f, g, n, d)
    # 2/(1+X) in R_n: solve (1+X) w = 2 via (1+X)^{-1} = adj/N
    B, z = lift.adj(f, n)
    w = P([int(x) * 2 // int(z) for x in lift.mul(B, P([1]), n).coeffs()])
    ok = lift.mul(f, w, n) == P([2])
    out["f=g=1+X,q=2,n=%d" % n] = dict(d=d, certificate=c is not None, solution_G_minus_F=[int(x) for x in w.coeffs()], solution_ok=ok)
print(json.dumps(out, indent=1))
