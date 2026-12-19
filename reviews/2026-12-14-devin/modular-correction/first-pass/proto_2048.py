#!/usr/bin/env python3
"""N = 2048 prototype: one determinant-qd tower solve + modular conversion, verified exactly.
usage: python3 proto_2048.py Q      (reads inputs_qQ.json, writes proto_2048_qQ.json and solutions_qQ.json)"""
import sys, json, time, hashlib, platform
from math import gcd
from qdlib import *
import qdlib
N = 2048
def sha(o): return hashlib.sha256(json.dumps(o, sort_keys=True).encode()).hexdigest()
def unit_mod_q(f, q): return normm(f, q) != 0          # q prime (asserted below)
def main(q):
    assert all(q % t for t in range(3, int(q ** .5) + 1, 2)) and q % 2
    doc = json.load(open("inputs_q%d.json" % q)); res = {}; sols = {}
    for kind in ("pm1", "deep", "crt", "common", "even"):
        f, g = doc["inputs"][kind]["f"], doc["inputs"][kind]["g"]; R = {"sha256 (f, g)": sha([f, g])}
        R["f, g units mod q"] = [unit_mod_q(f, q), unit_mod_q(g, q)]; R["f(1), g(1) parity"] = [sum(f) % 2, sum(g) % 2]
        nf, ng = abs(absnorm(f)), abs(absnorm(g)); d0 = gcd(nf, ng)
        R["gcd(n(f), n(g))"] = d0
        R["gcd(n(f+g), n(g))"] = gcd(abs(absnorm(shift(f, g, 1))), ng); R["gcd(n(f-g), n(g))"] = gcd(abs(absnorm(shift(f, g, -1))), ng)
        R["refused by: plain tower / h = f+g / h = f-g"] = [d0 > 1, R["gcd(n(f+g), n(g))"] > 1, R["gcd(n(f-g), n(g))"] > 1]
        t = time.time(); TOP[0] = N; Fq, Gq, d = tower_solve_qd(f, g, q); R["seconds: tower solve of determinant qd"] = round(time.time() - t, 2)
        assert d == d0 and sub(mul(f, Gq), mul(g, Fq)) == [q * d] + [0] * (N - 1); R["f Gq - g Fq = q d exact"] = True
        okI, r, nh = in_interval(f, g, Fq, Gq); assert okI; R["(Fq, Gq) residual in [-1/2, 1/2): max |.|"] = r
        R["naive division of (Fq, Gq) by d exact"] = not any(x % d for x in Fq + Gq)
        t = time.time()
        try: F, G, cert = convert(f, g, Fq, Gq, d); R["converted"] = True
        except NotCoprime as e: R["converted"] = False; R["refusal"] = str(e)
        R["seconds: modular conversion"] = round(time.time() - t, 2)
        if not R["converted"]:
            # independent witness that (f, g) != R
            if d % 2 == 0: R["witness"] = "f(1), g(1) both even"
            else:
                import gen_inputs; p = doc["P1"]; z = gen_inputs.vandermonde(p)[:, 1]
                w = [int(r) for r in z if sum(c * pow(int(r), i, p) for i, c in enumerate(f)) % p == 0 and sum(c * pow(int(r), i, p) for i, c in enumerate(g)) % p == 0]
                assert w; R["witness"] = "f(z) = g(z) = 0 mod %d at z = %d (exact evaluation)" % (p, w[0])
            res[kind] = R; print(kind, json.dumps(R), flush=True); continue
        R["certificate [(a, m_a)]"] = cert; P = 1
        for a, m in cert:
            assert gcd(m, abs(absnorm(shift(f, g, a)))) == 1 and gcd(m, P) == 1; P *= m     # exact integer norms
        assert P == d; R["certificate verified with exact norms"] = True
        assert check_equation(f, g, F, G, q); R["f G - g F = q exact"] = True
        okI, r, nh = in_interval(f, g, F, G); assert okI
        R["(F, G) residual in [-1/2, 1/2)"] = True; R["max |residual|"] = r; R["coefficients equal to -1/2"] = nh
        assert (F, G) == tuple(reduce_exact(f, g, F, G)); R["fixed by one more exact reduction"] = True
        R["max |F|, |G| coefficient"] = [max(map(abs, F)), max(map(abs, G))]; R["max |f|, |g| coefficient"] = [max(map(abs, f)), max(map(abs, g))]
        # independent path: the smallest shift a with gcd(n(f + a g), n(g)) = 1, ordinary tower solve (d = 1), F = U - a G, one exact reduction
        t = time.time()
        for a in shift_list(N):
            h = shift(f, g, a)
            if gcd(abs(absnorm(h)), ng) == 1: break
        TOP[0] = N; U, Gw, dw = tower_solve_qd(h, g, q); assert dw == 1
        Fw, Gw = reduce_exact(f, g, [u - a * v for u, v in zip(U, Gw)], Gw)
        assert (Fw, Gw) == (F, G); R["equal to second tower solve on h = f + a g, then reduction"] = {"a": a, "seconds": round(time.time() - t, 2)}
        R["sha256 (F, G)"] = sha([F, G]); sols[kind] = {"F": F, "G": G, "d": d, "cert": cert}
        res[kind] = R; print(kind, json.dumps(R), flush=True)
    import gmpy2, numpy
    out = {"N": N, "q": q, "inputs": "inputs_q%d.json" % q, "python": platform.python_version(), "gmpy2": gmpy2.version(), "gmp": gmpy2.mp_version(),
           "numpy": numpy.__version__, "qdlib sha256": hashlib.sha256(open(qdlib.__file__, "rb").read()).hexdigest(), "results": res}
    json.dump(out, open("proto_2048_q%d.json" % q, "w"), indent=1); open("solutions_q%d.json" % q, "w").write(json.dumps(sols, sort_keys=True))
    print("DONE")
if __name__ == "__main__": main(int(sys.argv[1]))
