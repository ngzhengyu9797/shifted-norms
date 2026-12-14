"""Full-alphabet and random comparisons with an independent integer matrix check."""

from collections import Counter
from itertools import product
from random import Random

from flint import fmpz_mat
from lift import P, certificate, finish, scaled


def rows(t):
    s = []
    for _ in t:
        s.append(list(t))
        t = (-t[-1],) + t[:-1]
    return s


def run(n, draws):
    counts = Counter()
    for f, g in draws:
        H = fmpz_mat(rows(f) + rows(g)).hnf()
        unit = all(H[i, i] == 1 for i in range(n))
        if not any(f + g):
            assert not unit
            counts["zero"] += 1
            continue
        # Right hand side 1 tests ideal generation itself, even for non-units modulo q.
        F, G, d = scaled(P(list(f)), P(list(g)), n, 1)
        c, t = certificate(P(list(f)), P(list(g)), n, d)
        assert unit == (c is not None)
        if unit:
            U, V = finish(P(list(f)), P(list(g)), n, 1, F, G, d, c)
            counts["original" if d == 1 else "recovered"] += 1
            if t > 2:
                counts["required_more_than_two_extra_shifts"] += 1
        else:
            counts["even_rejection" if d % 2 == 0 else "odd_rejection"] += 1
    print(n, dict(counts), flush=True)


for n, r in [(2, 6), (4, 1)]:
    run(n, ((a[:n], a[n:]) for a in product(range(-r, r + 1), repeat=2 * n)))
rng = Random(20261214)
run(
    8,
    (
        (
            tuple(rng.randrange(-9, 10) for _ in range(8)),
            tuple(rng.randrange(-9, 10) for _ in range(8)),
        )
        for _ in range(20000)
    ),
)
