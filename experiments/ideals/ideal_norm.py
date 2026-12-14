"""Independent index check. Positive norm convention. HNF uses integer rotation rows."""

from functools import lru_cache
from itertools import product
from math import gcd, prod
from random import Random

from flint import fmpz_mat

assert __debug__


@lru_cache(maxsize=100000)
def norm(x):
    n = len(x)
    if n == 2:
        return x[0] ** 2 + x[1] ** 2
    if n == 4:
        a, b, c, d = x
        return (a * a - c * c + 2 * b * d) ** 2 + (2 * a * c - b * b + d * d) ** 2
    half = [0] * (n // 2)
    for i, a in enumerate(x):
        for j in range(i % 2, n, 2):
            m = i + j
            half[m % n // 2] += (-1 if (m >= n) ^ (j % 2 == 1) else 1) * a * x[j]
    return norm(tuple(half))


@lru_cache(maxsize=10000)
def rows(x):
    out = []
    for _ in x:
        out.append(list(x))
        x = (-x[-1],) + x[:-1]
    return out


def check(n, pairs):
    unit = miss = nontrivial = zero = 0
    for count, (f, g) in enumerate(pairs, 1):
        H = fmpz_mat(rows(f) + rows(g)).hnf()
        J = abs(prod(int(H[i, i]) for i in range(n)))
        D = gcd(norm(g), norm(f))
        for a in range(1, n):
            if D == 1:
                break
            D = gcd(D, norm(tuple(x + a * y for x, y in zip(f, g))))
        assert D == J, (f, g, D, J)
        if D == 1:
            unit += 1
            if (
                gcd(
                    norm(g),
                    norm(f),
                    norm(tuple(x + y for x, y in zip(f, g))),
                    norm(tuple(x - y for x, y in zip(f, g))),
                )
                > 1
            ):
                miss += 1
        elif D == 0:
            zero += 1
        else:
            nontrivial += 1
    print(
        n,
        count,
        "equalities, index 1",
        unit,
        "index >1",
        nontrivial,
        "zero ideal",
        zero,
        "missed by 0,1,-1",
        miss,
        flush=True,
    )


r = Random(20261214)
for n, b in [(2, 6), (4, 2)]:
    check(n, ((v[:n], v[n:]) for v in product(range(-b, b + 1), repeat=2 * n)))


def trials():
    for _ in range(20000):
        a, b = (tuple(r.randint(-9, 9) for i in range(8)) for j in range(2))
        yield a, b


def scale(t):
    a, b = t
    return tuple(6 * x for x in a), tuple(6 * y for y in b)


check(8, trials())
check(8, (scale(t) for t in trials()))
a = (11, 10)
b = (7, -11)
A, B, C = norm(a), norm(b), norm((18, -1))
assert (A, B, C) == (221, 170, 325)
print(
    "Gaussian integer example",
    A,
    B,
    C,
    "pair gcds",
    gcd(A, B),
    gcd(B, C),
    gcd(A, C),
    "total",
    gcd(A, B, C),
)
