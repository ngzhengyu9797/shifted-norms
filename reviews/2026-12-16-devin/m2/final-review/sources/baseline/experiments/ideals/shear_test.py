"""Synthetic public seed replay. Evaluate norms only, no change to IB-BP.
The two 'filtered' lists come from the previous independent P3 experiments.
Positions are one-based in the pre-filter stream. No selection by shear success.
"""

import itertools
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np
from tower import res

assert __debug__
N = 2048


def eval_zeros(f, p):
    # Direct Horner at all odd powers of an exact order-4096 element mod p.
    assert (p - 1) % (2 * N) == 0 and p < 2**30 and min(f) > -(2**20) and max(f) < 2**20
    z = next(
        t
        for i in range(2, p)
        if pow((t := pow(i, (p - 1) // (2 * N), p)), N, p) == p - 1
    )
    roots = np.array([pow(z, j, p) for j in range(1, 2 * N, 2)], dtype=np.int64)
    assert len(set(roots)) == N
    val = np.zeros(N, dtype=np.int64)
    for c in reversed(f):
        val = (val * roots + c) % p
    return set(roots[val == 0])


def direct_check(f, g, d):
    seen = []
    i = 2
    while i * i <= d:
        if d % i == 0:
            seen.append(i)
            while d % i == 0:
                d //= i
        i += 1
    if d > 1:
        seen.append(d)
    assert seen
    for p in seen:
        assert p > 2 and all(p % j for j in range(2, math.isqrt(p) + 1))
        u, v = eval_zeros(f, p), eval_zeros(g, p)
        assert u and v and not (u & v)
        yield (len(u), len(v))


def check(f, g, q, d):
    a, b = res(f), res(g)
    assert a % q and b % q and math.gcd(a, b) == d > 1
    assert d % 2
    last = d
    for t in (1, -1, 2, -2, 3, -3):
        h = res([x + t * y for x, y in zip(f, g)])
        last = math.gcd(last, h)
        if last == 1:
            return t, math.gcd(h, b) == 1
    return None, False


def micro():
    # Exhaust all pairs with coefficients in [-2,2] in Z[i].
    # Direct Euclidean algorithm (independent of the integer resultant criterion).
    def coprime(f, g):
        while any(g):
            a, b = f
            c, d = g
            u = c * c + d * d
            x = (2 * (a * c + b * d) + u) // (2 * u)
            y = (2 * (b * c - a * d) + u) // (2 * u)
            f, g = g, (a - c * x + d * y, b - c * y - d * x)
        return sum(z * z for z in f) == 1

    v = list(itertools.product(range(-2, 3), repeat=2))
    for f, g in itertools.product(v, v):
        d = math.gcd(res(f), res(g), res([x + y for x, y in zip(f, g)]))
        assert (d == 1) == coprime(f, g)
    print("degree 2 exact cross-checks", len(v) ** 2)


def trial(k, V):
    q = 16760833 if k == "norm_pass" else int(k.split("_")[-1])
    rng = np.random.default_rng([0x50434133, q, N])
    sigma = 1.17 * math.sqrt(q / (2 * N))
    start = 0
    counts = Counter()
    roots = Counter()
    for seed, i, d in V:
        if seed is not None:
            rng = np.random.default_rng(seed)
            start = 0
        assert start < i
        while start < i:
            m = min(i - start, 64)
            draw = rng.normal(0, sigma, (m, 2, N))
            start += m
        f, g = np.rint(draw[-1]).astype(np.int64).tolist()
        t, one = check(f, g, q, d)
        roots.update(direct_check(f, g, d))
        counts[t, one] += 1
    print(
        k,
        "cases",
        len(V),
        "(last shear, last alone coprime to norm of g)",
        dict(counts),
    )
    print("distinct zero counts (f,g), empty intersection", dict(roots))
    assert not any(t is None for t, ok in counts)


if __name__ == "__main__":
    print("NumPy", np.__version__)
    micro()
    for k, V in json.loads(
        (Path(__file__).resolve().parents[1] / "positions.json").read_text()
    ).items():
        trial(k, V)
