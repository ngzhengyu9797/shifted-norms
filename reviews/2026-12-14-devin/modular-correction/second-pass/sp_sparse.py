#!/usr/bin/env python3
"""Independent check of the two sparse degree-2048 fixtures of Astra's norm_fixture.py (values taken from norm_fixture.txt;
Astra's deterministic search is rerun separately, astra_rerun/norm_fixture.out).
Blocks, and whose code does the arithmetic:
  [mine]    exact norms two ways (integer powers c^2048 + b^2048 and the frozen qdlib norm tower), the scalar gcds for the
            shifts 0, 1, -1 (the three refusals), units mod q, the determinant-qd tower solve, the frozen conversion with
            shift lists [1], [-1] (must refuse), default and [-1, 1] (must agree), exact equations, exact residual,
            an independent d = 1 solve on the first individually usable shift, then one reduction (same output).
  [astra]   lift.scaled / certificate / finish on the same input: identical scaled pair, A f + B g = 1 mod d recomputed with
            qdlib arithmetic, k_astra = -k_qdlib, identical (F, G), digest against setup_<q>.txt of the bundle.
  [archive] pinned c57941c + falcon.py 5145a81, unmodified: gs_norm, invertible, ntru_solve refusals on f, f+g, f-g,
            n2048.projection on MY output, setup v1 classify on MY output.
usage: FALCON_PY=... PYTHONPATH=<archive extract>:$FALCON_PY SETUP_N=2048 Q2048=<q> KEYDIR2048=<tmp> python3 sp_sparse.py"""
import os, json, math, time, re
import setup_v1 as s, n2048, n2048_p2            # archive, must be imported first
from sp_common import *
from qdlib import *
import lift as L
N, q = s.N, s.Q; assert N == 2048 and q == int(os.environ["Q2048"])
FIX = {16760833: ((-1656, 1931), (3111, 1160)), 8380417: ((2346, 343), (-1781, 756))}
assert open(BUNDLE + "/norm_fixture.txt").read().count("%d (%r, %r," % (q, FIX[q][0], FIX[q][1])) == 1
f0, g0 = FIX[q]; f = list(f0) + [0] * (N - 2); g = list(g0) + [0] * (N - 2); R = {"q": q, "f": f0, "g": g0}
p1, p2 = 12289, 40961; D = p1 * p2
# ---- [mine] norms, gcds, refusals
pw = lambda h: h[0] ** N + h[1] ** N
nrm = {}
for a in (0, 1, -1):
    h = shift(f, g, a); nrm[a] = abs(absnorm(h)); assert nrm[a] == pw(h)                 # tower norm == closed form
ng = abs(absnorm(g)); assert ng == pw(g)
R["gcd(n(g), n(f + a g)), a = 0, 1, -1"] = [math.gcd(ng, nrm[a]) for a in (0, 1, -1)]; assert R["gcd(n(g), n(f + a g)), a = 0, 1, -1"] == [D, p1, p2]
R["gcd(n(f), n(f + a g)), a = 1, -1 (other orientation)"] = [math.gcd(nrm[0], nrm[a]) for a in (1, -1)]
R["combined gcd(n(g), n(f+g), n(f-g))"] = math.gcd(ng, nrm[1], nrm[-1]); assert R["combined gcd(n(g), n(f+g), n(f-g))"] == 1
R["f, g units mod q"] = [nrm[0] % q != 0, ng % q != 0]; assert all(R["f, g units mod q"]) and normm(f, q) and normm(g, q)
R["f(1), g(1) parity"] = [sum(f) % 2, sum(g) % 2]
R["first individually usable shift a (gcd(n(g), n(f + a g)) = 1)"] = a1 = next(a for a in shift_list(N) if math.gcd(ng, pw(shift(f, g, a))) == 1)
# ---- [mine] scaled solve and conversion
t = time.time(); TOP[0] = N; Fq, Gq, d = tower_solve_qd(f, g, q); R["seconds: qdlib tower solve qd"] = round(time.time() - t, 2)
assert d == D and sub(mul(f, Gq), mul(g, Fq)) == [q * d] + [0] * (N - 1); R["f Gq - g Fq = q d exact"] = True
ok, r, _ = in_interval(f, g, Fq, Gq); assert ok; R["scaled residual max"] = r
for sh in ([1], [-1]):
    try: convert(f, g, Fq, Gq, d, sh); raise AssertionError("single shift converted")
    except NotCoprime as e: R["single shift %r" % sh] = "refused: " + str(e)
F, G, cert = convert(f, g, Fq, Gq, d); R["qdlib certificate [(a, m_a)]"] = cert
assert sorted(cert) == [(-1, p1), (1, p2)]
F2, G2, cert2 = convert(f, g, Fq, Gq, d, [-1, 1]); assert (F2, G2) == (F, G); R["order [-1, 1] same output"] = True; R["qdlib certificate, order [-1, 1]"] = cert2
assert check_equation(f, g, F, G, q); R["f G - g F = q exact"] = True
ok, r, nh = in_interval(f, g, F, G); assert ok; R["residual in [-1/2, 1/2)"] = True; R["max |residual|"] = r; R["coefficients equal to -1/2"] = nh
num, det = projection(f, g, F, G); mx = max(num), min(num)
R["exact residual extremes (num/det as floats)"] = [float(mpz(mx[0]) / mpz(det)), float(mpz(mx[1]) / mpz(det))] if mpz is not int else None
R["max |F|, |G|"] = [max(map(abs, F)), max(map(abs, G))]
h = shift(f, g, a1); U, Gw, dw = tower_solve_qd(h, g, q); assert dw == 1
assert tuple(reduce_exact(f, g, [u - a1 * v for u, v in zip(U, Gw)], Gw)) == (F, G); R["equal to d = 1 solve on shift a, then reduction"] = a1
# ---- [astra] same input through lift.py
Pf, Pg = L.P(f), L.P(g); Fa, Ga, da = L.scaled(Pf, Pg, N, q); assert da == d and (tolist(Fa, N), tolist(Ga, N)) == (Fq, Gq); R["astra scaled pair identical to qdlib"] = True
for sh in ([1], [-1]): assert L.certificate(Pf, Pg, N, d, [sh[0]])[0] is None
(A, B), tries = L.certificate(Pf, Pg, N, d); assert tries == 2; Al, Bl = tolist(A, N), tolist(B, N)
assert [x % d for x in add(mul(Al, f), mul(Bl, g))] == [1] + [0] * (N - 1); R["astra A f + B g = 1 mod d (recomputed with qdlib arithmetic)"] = True
ka = tolist(L.red(L.mul(A, Fa, N) + L.mul(B, Ga, N), d), N)
assert sub(Fq, mul(f, ka)) == [d * x for x in F] and sub(Gq, mul(g, ka)) == [d * x for x in G]; R["k_astra = -k_qdlib"] = True
U_, V_ = L.finish(Pf, Pg, N, q, Fa, Ga, d, (A, B)); assert (tolist(U_, N), tolist(V_, N)) == (F, G); R["astra (F, G) identical to qdlib (F, G)"] = True
R["digest"] = digest(f, g, F, G); bd = re.findall(r"[0-9a-f]{64}", open(BUNDLE + "/setup_%d.txt" % q).read()); assert bd == [R["digest"]]; R["digest equals bundled setup_%d.txt" % q] = True
# ---- [archive] pinned sources, unmodified
b = n2048.ntrugen.gs_norm(f, g, q); assert b <= q * 1.17 ** 2 and s.eb.invertible(f) and s.eb.invertible(g)
R["archive: GS norm test / q"] = b / q; R["archive: f, g invertible mod q"] = True; R["archive ntru_solve refused on shift"] = []
for a in (0, 1, -1):
    try: n2048.ntrugen.ntru_solve(shift(f, g, a), g); raise AssertionError("solver returned")
    except ValueError: R["archive ntru_solve refused on shift"].append(a)
num, det = n2048.projection(f, g, F, G); assert all(-det <= 2 * x < det for x in num); R["archive n2048.projection of my (F, G) in [-1/2, 1/2)"] = True
assert [x - y for x, y in zip(n2048.karamul(f, G), n2048.karamul(g, F))] == [q] + [0] * (N - 1); R["archive karamul: f G - g F = q"] = True
t = time.time(); st, rec = s.classify((f, g, F, G)); R["setup v1 on my (F, G)"] = rec; R["seconds: setup v1"] = round(time.time() - t, 1)
R["setup_v1 SOURCES sha256"] = s.SOURCES; R["setup_v1.py sha256"] = sha_file(s.__file__); R["versions"] = versions()
import mpmath; R["versions"]["mpmath"] = mpmath.__version__
json.dump(R, open("sp_sparse_q%d.json" % q, "w"), indent=1, default=str); print(json.dumps(R, default=str)); print("ALL ASSERTIONS PASSED")
