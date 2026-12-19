"""Deterministic search for illustrative sparse input pairs. No random-law inference."""

from math import gcd, isqrt
from random import Random

n = 2048
p, r = 12289, 40961


def rootset(p):
    return {i for i in range(1, p) if pow(i, n, p) == p - 1}


roots = {t: rootset(t) for t in (p, r)}


def divides(h, t):
    a, b = h
    return (a == b == 0) if not b else (a * pow(b, -1, t)) % t in roots[t]


def norm(h):
    return sum(a**n for a in h)


def find(q):
    # The two norm tests used here are independently rerun with the pinned arithmetic.
    rng = Random([16760833, 8380417].index(q) + 131072)
    eligible = []
    s = isqrt(q)
    for _ in range(2000000):
        f = (rng.randrange(-s, s + 1), rng.randrange(1, s + 1))
        if sum(f) % 2 == 0 or gcd(*f) != 1:
            continue
        if not (divides(f, p) and divides(f, r)):
            continue
        for g in eligible:
            E = sum(i * i for i in f + g)
            L = f[0] * f[1] + g[0] * g[1]
            if not (0.95 * q < E < 1.12 * q and abs(2 * L) < 0.2 * E):
                continue
            a, b = tuple(tuple(i + x * j for i, j in zip(f, g)) for x in (1, -1))
            if not (divides(a, p) and divides(b, r)):
                continue
            F, G = norm(f), norm(g)
            if (
                F % q
                and G % q
                and gcd(F, G) == p * r
                and gcd(norm(a), G) == p
                and gcd(norm(b), G) == r
            ):
                return f, g, E, L
        eligible.append(f)
    raise ValueError("none")


if __name__ == "__main__":
    for q in (16760833, 8380417):
        print(q, find(q), flush=True)
