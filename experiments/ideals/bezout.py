"""Constructive integer certificates for public synthetic, previously rejected pairs only.
Research arithmetic. Does not write keys to disk, run setup or change any generator.
"""

import json
import math
import time
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

import numpy as np
from flint import fmpz as Z
from flint import fmpz_poly as P
from gmpy2 import gcdext

assert __debug__


@lru_cache(None)
def m(n):
    return P([1] + [0] * (n - 1) + [1])


def co(a, n):
    v = a.coeffs()
    assert len(v) <= n
    return v + [Z(0)] * (n - len(v))


def adj(a, n):
    """a * u = Norm(a) over the integral cyclotomic ring."""
    if n == 1:
        return P([1]), a[0]
    ac = co(a, n)
    b = P([x if i % 2 == 0 else -x for i, x in enumerate(ac)])
    t = co((a * b) % m(n), n)
    assert not any(t[1::2])
    z, d = adj(P(t[::2]), n // 2)
    v = [Z(0)] * n
    v[::2] = co(z, n // 2)
    return (b * P(v)) % m(n), d


def norm(a, n):
    while n > 1:
        c = co(a, n)
        a = (P(c[::2]) ** 2 - P([0, 1]) * P(c[1::2]) ** 2) % m(n // 2)
        n //= 2
    return int(a[0])


def star(a, n):
    v = co(a, n)
    return P([v[0]] + [-c for c in v[:0:-1]])


def run(f, g, q, n, shift=1):
    def check(F, G):
        assert (f * G - g * F) % m(n) == P([q])

    h = f + shift * g
    (af, nf), (ag, ng), (ah, nh) = [adj(a, n) for a in [f, g, h]]
    nf, ng, nh = map(int, (nf, ng, nh))
    for a, u, z in ((f, af, nf), (g, ag, ng), (h, ah, nh)):
        assert (a * u) % m(n) == P([z])
    d, a, b = map(int, gcdext(nf, ng))
    e, j, k = map(int, gcdext(d, nh))
    assert e == 1 and d > 1 and j * a * nf + j * b * ng + k * nh == 1
    G = q * (j * a * af + k * ah)
    F = -q * (j * b * ag + shift * k * ah)
    check(F, G)
    fs, gs = star(f, n), star(g, n)
    D = (f * fs + g * gs) % m(n)
    ad, dd = adj(D, n)
    assert dd > 0 and (D * ad) % m(n) == P([dd])
    nums = co((((F * fs + G * gs) % m(n)) * ad) % m(n), n)
    mul = P([(2 * v + dd) // (2 * dd) for v in nums])
    F = (F - mul * f) % m(n)
    G = (G - mul * g) % m(n)
    check(F, G)
    nums = co((((F * fs + G * gs) % m(n)) * ad) % m(n), n)
    assert all(-dd <= 2 * t < dd for t in nums)
    return dict(
        d=d,
        gcd_g_h=math.gcd(ng, nh),
        gcd_f_h=math.gcd(nf, nh),
        combined=e,
        equation=True,
        residual=True,
        digest=sha256(
            np.array(
                [list(map(int, co(x, n))) for x in (f, g, F, G)], dtype="<i8"
            ).tobytes()
        ).hexdigest(),
    )


def fixtures():
    for name, V in json.loads(
        (Path(__file__).resolve().parents[1] / "positions.json").read_text()
    ).items():
        q = 16760833 if name == "norm_pass" else int(name.split("_")[-1])
        n = 2048
        rng = np.random.default_rng([0x50434133, q, n])
        sigma = 1.17 * math.sqrt(q / (2 * n))
        start = 0
        for seed, i, d in V:
            if seed is not None:
                rng = np.random.default_rng(seed)
                start = 0
            while start < i:
                k = min(i - start, 64)
                draw = rng.normal(0, sigma, (k, 2, n))
                start += k
            f, g = map(P, np.rint(draw[-1]).astype(np.int64).tolist())
            a, b, c = [norm(x, n) for x in (f, g, f + g)]
            assert a % q and b % q and math.gcd(a, b) == d
            yield (
                name,
                seed,
                i,
                q,
                n,
                f,
                g,
                d,
                math.gcd(a, b, c),
                math.gcd(b, c),
                math.gcd(a, c),
            )


if __name__ == "__main__":
    for name, seed, i, q, n, f, g, d, x, y, z in fixtures():
        if x == 1 and y > 1:
            print(
                name, i, q, "gcd(f,g)", d, "gcd(f+g,g)", y, "gcd(f+g,f)", z, flush=True
            )
            start = time.time()
            res = run(f, g, q, n)
            assert res["gcd_g_h"] == y and res["gcd_f_h"] == z
            print(
                "certificate", res, "seconds", round(time.time() - start, 3), flush=True
            )
