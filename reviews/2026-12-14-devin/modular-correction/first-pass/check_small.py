#!/usr/bin/env python3
"""Small-degree exact checks of FIRST_PASS.md against integer linear algebra (Hermite normal form with transform).
usage: python3 check_small.py            (writes check_small.json; deterministic, seed below)"""
import sys, json, random, itertools
from math import gcd
from qdlib import *
SEED = 20261214

def hnf_solve(f, g, q):
    """Independent of the tower: the lattice L = {f G - g F} = column span of [M_f | -M_g] in Z^n.
    Returns (index of L in Z^n or 0 if rank < n, a solution (F, G) of f G - g F = q or None)."""
    n = len(f)
    def col(p, j):                       # coefficients of x^j p
        c = [0] * n
        for i, x in enumerate(p):
            if i + j < n: c[i + j] += x
            else: c[i + j - n] -= x
        return c
    rows = [col(f, j) + [1 if t == j else 0 for t in range(2 * n)] for j in range(n)] + \
           [[-x for x in col(g, j)] + [1 if t == n + j else 0 for t in range(2 * n)] for j in range(n)]
    piv = []; r = 0
    for c in range(n):
        while True:
            nz = [i for i in range(r, 2 * n) if rows[i][c]]
            if len(nz) <= 1: break
            i0 = min(nz, key=lambda i: abs(rows[i][c]))
            for i in nz:
                if i != i0:
                    t = rows[i][c] // rows[i0][c]; rows[i] = [x - t * y for x, y in zip(rows[i], rows[i0])]
        nz = [i for i in range(r, 2 * n) if rows[i][c]]
        if nz:
            rows[r], rows[nz[0]] = rows[nz[0]], rows[r]; piv.append((r, c)); r += 1
    if r < n: return 0, None
    index = 1
    for (i, c) in piv: index *= abs(rows[i][c])
    b = [q] + [0] * (n - 1); x = [0] * (2 * n)
    for (i, c) in piv:
        if b[c] % rows[i][c]: return index, None
        t = b[c] // rows[i][c]; b = [u - t * v for u, v in zip(b, rows[i][:n])]; x = [u + t * v for u, v in zip(x, rows[i][n:])]
    assert not any(b)
    G, F = x[:n], x[n:]                  # sum_j G_j x^j f - sum_j F_j x^j g = q
    assert check_equation(f, g, F, G, q)
    return index, (F, G)

def one(f, g, q, S):
    n = len(f); nf, ng = abs(absnorm(f)), abs(absnorm(g))
    if nf == 0 and ng == 0: return
    d = gcd(nf, ng); units = gcd(nf, q) == 1 and gcd(ng, q) == 1
    index, sol = hnf_solve(f, g, q); coprime = index == 1; solvable = sol is not None
    S["pairs"] += 1; S["d>1"] += d > 1; S["coprime"] += coprime; S["units"] += units
    # shifted-norm criterion on three windows of n consecutive integers
    for start in (0, -n // 2 + 1, S["rng"].randint(-50, 50)):
        c = ng
        for a in range(start, start + n): c = gcd(c, abs(absnorm(shift(f, g, a))))
        assert (c == 1) == coprime, ("criterion", f, g, start)
    # d even iff f(1), g(1) both even; then not coprime
    assert (d % 2 == 0) == (sum(f) % 2 == 0 and sum(g) % 2 == 0)
    if d % 2 == 0: assert not coprime; S["d even"] += 1
    if units: assert solvable == coprime, ("units", f, g, q)
    elif solvable and not coprime: S["not units: solvable but (f,g) != R"] += 1; S["ex_nonunit"] = S.get("ex_nonunit") or (f, g, q)
    TOP[0] = n; Fq, Gq, d2 = tower_solve_qd(f, g, q); assert d2 == d
    assert sub(mul(f, Gq), mul(g, Fq)) == [q * d] + [0] * (n - 1) and in_interval(f, g, Fq, Gq)[0]
    try: F, G, cert = convert(f, g, Fq, Gq, d); ok = True
    except NotCoprime: ok = False
    assert ok == coprime, ("algorithm", f, g, q)            # success iff (f, g) = R, whatever q
    if not ok:
        S["refused"] += 1
        if d % 2: S["refused, d odd"] += 1; S["ex_refused_odd"] = S.get("ex_refused_odd") or (f, g, q, d)
        return
    S["converted"] += 1
    assert check_equation(f, g, F, G, q)
    okI, res, nhalf = in_interval(f, g, F, G); assert okI; S["max residual"] = max(S["max residual"], res); S["coefficients equal to -1/2"] += nhalf
    assert (F, G) == tuple(reduce_exact(f, g, *sol)), "differs from reduced HNF solution"
    assert (F, G) == tuple(reduce_exact(f, g, F, G))
    # certificate
    P = 1
    for a, m in cert:
        assert gcd(m, abs(absnorm(shift(f, g, a)))) == 1 and gcd(m, P) == 1; P *= m
    assert P == d
    if d > 1:
        S["converted, d>1"] += 1; S["distinct d"].add(d); S["max shifts used"] = max(S["max shifts used"], len(cert))
        S["max |a| used"] = max(S["max |a| used"], max(abs(a) for a, _ in cert))
        # unreduced lower degrees, reduced top: same answer
        Fu, Gu, _ = tower_solve_qd(f, g, q, reduce_every=False); assert (Fu, Gu) == (Fq, Gq)
        # naive division without k
        naive = not any(x % d for x in Fq + Gq); S["naive division exact (k = 0)"] += naive
        # short shift list {1, -1} (the existing workaround's list)
        try: F2, G2, _ = convert(f, g, Fq, Gq, d, shifts=[1, -1]); assert (F2, G2) == (F, G)
        except NotCoprime: S["solvable but a = +-1 both refused"] += 1; S["ex_pm1"] = S.get("ex_pm1") or (f, g, q, d, cert)
        # workaround cross-check with the first certified shift when it covers d: solve (f + a g, g) with d = 1, F = U - a G, reduce
        for a, m in cert:
            h = shift(f, g, a)
            if gcd(abs(absnorm(h)), ng) == 1:
                TOP[0] = n; U, Gw, dw = tower_solve_qd(h, g, q); assert dw == 1
                assert tuple(reduce_exact(f, g, [u - a * v for u, v in zip(U, Gw)], Gw)) == (F, G); S["workaround cross-checks"] += 1; break
        # uniqueness of k mod d by brute force (tiny cases only)
        if d ** n <= 5000:
            cnt = 0
            for k in itertools.product(range(d), repeat=n):
                k = list(k); cnt += not any(x % d for x in add(Fq, mul(f, k)) + add(Gq, mul(g, k)))
            assert cnt == 1; S["k unique mod d (brute force)"] += 1
    # even multiplier e = 2 (not a gcd: an artificial determinant 2q solve) to show where oddness is used
    if d == 1 and sum(f) % 2 == 1:
        F2, G2 = reduce_exact(f, g, [2 * x for x in F], [2 * x for x in G])      # the reduced determinant-2q solution
        k = [(-x) % 2 for x in mulm(F2, invm(f, 2), 2)]                         # k mod 2, from residues only
        num, det = projection(f, g, F2, G2)
        need = [(1 if c < 0 else -1) if ki else 0 for c, ki in zip(num, k)]     # the lift that lands in the interval
        assert not any(x % 2 for x in add(F2, mul(f, need)) + add(G2, mul(g, need)))
        assert [x // 2 for x in add(F2, mul(f, need))] == F
        S["e=2: cases"] += 1
        S["e=2: lift needs both +1 and -1 (sign of projection, not a residue)"] += (1 in need and -1 in need)

def run():
    rng = random.Random(SEED); out = {}
    for n, q, mode in [(2, 17, "box"), (2, 15, "box"), (2, 7, "box"), (2, 8380417, "box"), (2, 16760833, "box"),
                       (4, 17, "rand"), (4, 97, "rand"), (4, 15, "rand"), (4, 8380417, "rand"), (4, 16760833, "rand"),
                       (8, 17, "rand"), (8, 7, "rand"), (8, 8380417, "rand"), (8, 16760833, "rand"),
                       (16, 8380417, "rand"), (16, 16760833, "rand")]:
        S = dict.fromkeys(["pairs", "d>1", "d even", "coprime", "units", "refused", "refused, d odd", "converted", "converted, d>1",
                           "naive division exact (k = 0)", "solvable but a = +-1 both refused", "workaround cross-checks",
                           "k unique mod d (brute force)", "not units: solvable but (f,g) != R", "coefficients equal to -1/2",
                           "max shifts used", "max |a| used", "e=2: cases", "e=2: lift needs both +1 and -1 (sign of projection, not a residue)"], 0)
        S["max residual"] = 0.0; S["distinct d"] = set(); S["rng"] = rng
        if mode == "box":
            B = 5; rg = range(-B, B + 1)
            for f in itertools.product(rg, repeat=n):
                for g in itertools.product(rg, repeat=n): one(list(f), list(g), q, S)
        else:
            cnt = {4: 6000, 8: 2500, 16: 600}[n]
            for t in range(cnt):
                B = rng.choice([1, 2, 3, 5]); r = lambda: [rng.randint(-B, B) for _ in range(n)]
                kind = t % 4
                if kind == 0: f, g = r(), r()
                elif kind == 1: c = r(); f, g = mul(r(), c), mul(r(), c)               # common factor c
                elif kind == 2: c = r(); f, g = mul(r(), c), mul(r(), conj(c))         # conjugate factors: equal norms, usually coprime
                else:                                                                 # factors that are Galois conjugates x -> x^5
                    c = r(); c5 = [0] * n
                    for i, x in enumerate(c):
                        e = (5 * i) % (2 * n); c5[e % n] += x if e < n else -x
                    f, g = mul(r(), c), mul(r(), c5)
                one(f, g, q, S)
        del S["rng"]; S["distinct d"] = len(S["distinct d"]); out["N=%d q=%d (%s)" % (n, q, mode)] = S
        print("N=%d q=%d %s:" % (n, q, mode), json.dumps(S), flush=True)
    json.dump({"seed": SEED, "results": out}, open("check_small.json", "w"), indent=1)
    print("ALL ASSERTIONS PASSED")
if __name__ == "__main__": run()
