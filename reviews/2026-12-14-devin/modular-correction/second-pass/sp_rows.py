#!/usr/bin/env python3
"""Independent rerun of all 103 positions.json rows with the FROZEN first-pass qdlib (no Astra code, no archive code, no FLINT
in the arithmetic).  Inputs are regenerated here by a sequential replay written independently of lift.fixtures().
Per row:
  (1) exact integer norms, d = gcd(n(f), n(g)) against positions.json; gcd(n(g), n(f + a g)), a = 1, -1; orientation gcds
      gcd(n(f), n(f + g)); f, g units mod q; parity of f(1), g(1);
  (2) one determinant-qd tower solve + frozen modular conversion: exact equations, residual in [-1/2, 1/2);
  (3) digest (Astra's format) against the bundled results.jsonl;
  (4) INDEPENDENT OUTPUT COMPARISON (mine, for every row): ordinary d = 1 tower solve on the first usable shift
      h = f + a g, F = U - a G, one exact reduction -> must be the same (F, G);
  (5) for rows with gcd(n(f), n(f + g)) = 1 (this includes the four prior_bezout rows): a second independent route through
      the other orientation, tower solve of f G0 - h F0 = q, (F, G) = (F0, G0 - F0), one exact reduction.
usage: python3 sp_rows.py [nproc]   -> sp_rows.jsonl"""
import sys, json, math, time, re
from multiprocessing import Pool
from sp_common import *
from qdlib import *
N = 2048
def rows():
    pos = json.load(open(BUNDLE + "/positions.json"))
    for name, Lst in pos.items():
        q = 16760833 if name == "norm_pass" else int(name.split("_")[-1]); sig = 1.17 * math.sqrt(q / (2 * N))
        rng = np.random.default_rng([0x50434133, q, N]); at = 0
        for seed, i, d in Lst:
            if seed is not None: rng = np.random.default_rng(seed); at = 0
            assert at < i
            while at < i:      # one proposal = N normals for f, then N normals for g (as in the archive's p4_refusals.py replay)
                f = [int(x) for x in np.rint(rng.normal(0, sig, N))]; g = [int(x) for x in np.rint(rng.normal(0, sig, N))]; at += 1
            yield name, seed, i, f, g, q, d
def work(row):
    name, seed, i, f, g, q, d0 = row; t0 = time.time(); R = {"population": name, "seed": seed, "position": i, "q": q}
    nf, ng = abs(absnorm(f)), abs(absnorm(g)); d = math.gcd(nf, ng); assert d == d0 > 1 and d % 2 == 1; R["d"] = d
    np1, nm1 = abs(absnorm(shift(f, g, 1))), abs(absnorm(shift(f, g, -1)))
    R["gcd(n(g), n(f+g))"] = math.gcd(ng, np1); R["gcd(n(g), n(f-g))"] = math.gcd(ng, nm1); R["gcd(n(f), n(f+g))"] = math.gcd(nf, np1)
    R["f, g units mod q"] = [normm(f, q) != 0, normm(g, q) != 0]; assert all(R["f, g units mod q"])
    R["f(1), g(1) parity"] = [sum(f) % 2, sum(g) % 2]
    TOP[0] = N; Fq, Gq, dd = tower_solve_qd(f, g, q); assert dd == d
    assert sub(mul(f, Gq), mul(g, Fq)) == [q * d] + [0] * (N - 1) and in_interval(f, g, Fq, Gq)[0]
    R["naive division by d exact"] = not any(x % d for x in Fq + Gq)
    F, G, cert = convert(f, g, Fq, Gq, d); R["qdlib certificate [(a, m_a)]"] = cert
    assert check_equation(f, g, F, G, q); ok, r, nh = in_interval(f, g, F, G); assert ok
    R["equation exact"] = True; R["residual in [-1/2, 1/2)"] = True; R["max |residual|"] = r
    R["max |F|, |G|"] = [max(map(abs, F)), max(map(abs, G))]; R["digest"] = digest(f, g, F, G)
    # (4) independent route through a single usable shift
    for a in shift_list(N):
        if math.gcd({1: np1, -1: nm1}.get(a) or abs(absnorm(shift(f, g, a))), ng) == 1: break
    h = shift(f, g, a); U, Gw, dw = tower_solve_qd(h, g, q); assert dw == 1
    assert tuple(reduce_exact(f, g, [u - a * v for u, v in zip(U, Gw)], Gw)) == (F, G); R["equal to d = 1 solve on shift a, then reduction"] = a
    # (5) other orientation
    if R["gcd(n(f), n(f+g))"] == 1:
        h = shift(f, g, 1); F0, G0, dw = tower_solve_qd(f, h, q); assert dw == 1      # f G0 - h F0 = q
        assert tuple(reduce_exact(f, g, F0, sub(G0, F0))) == (F, G); R["equal to d = 1 solve on (f, f+g), then reduction"] = True
    R["seconds"] = round(time.time() - t0, 1); return R
if __name__ == "__main__":
    L = list(rows()); bund = [json.loads(l) for l in open(BUNDLE + "/results.jsonl")]; assert len(L) == len(bund) == 103
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 6) as p, open("sp_rows.jsonl", "w") as out:
        for R, b in zip(p.imap(work, L, chunksize=1), bund):
            assert (R["population"], R["seed"], R["position"], R["q"], R["d"]) == (b["population"], b["seed"], b["position"], b["q"], b["d"])
            R["digest equals bundled results.jsonl"] = R["digest"] == b["digest"]; R["astra tries"] = b["tries"]; assert R["digest equals bundled results.jsonl"]
            out.write(json.dumps(R) + "\n"); out.flush(); print(R["population"], R["seed"], R["position"], R["d"], R["digest"][:16], "match", flush=True)
    print("ALL 103 ROWS PASSED")
