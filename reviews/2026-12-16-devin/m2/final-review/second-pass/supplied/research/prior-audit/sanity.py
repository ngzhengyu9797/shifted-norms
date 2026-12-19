"""Additional checks for the local truncation, examples and the size bound."""

from math import comb, gcd
from itertools import product
from intervals import S, N, local


def local_checks():
    count = 0
    for p in S:
        # Uniform exact occupancy by exclusion of missing labels, using integers.
        for n in (N - 1, N):
            den = p ** (2 * n)
            powers = [(p * p - j * (p - 1)) ** n for j in range(11)]
            for t in range(1, 10):
                h = t + 1
                x = sum((-1) ** j * comb(h, j) * powers[j] for j in range(h + 1))
                lo, hi = local(p, t, n)
                assert lo * den <= x <= hi * den
                count += 1
    print("Exact local uniform enclosures checked", count)
    # Pointwise alternating signs, independent of the expectation formula.
    trials = 0
    for h in range(2, 6):
        for v in product(range(1, 8), repeat=h):
            b = [1]
            for w in v:
                b = [
                    sum(b[j] * comb(w, i - j + 1) for j in range(min(i + 1, len(b))))
                    for i in range(10)
                ]
            for j in range(10):
                assert (-1) ** j * (
                    sum((-1) ** k * b[k] for k in range(j + 1)) - 1
                ) >= 0
            trials += 1
    print("Positive label count vectors with all truncations checked", trials)


def norm(a):
    n = len(a)
    if n == 1:
        return abs(a[0])
    z = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(a):
            z[(i + j) % n] += (-1) ** (j + (i + j) // n) * x * y
    assert not any(z[1::2])
    return norm(z[::2])


def examples():
    f, g = [-1, -1, 1, 0], [-1, 1, 1, 0]

    def v(a):
        return norm([x + a * y for x, y in zip(f, g)])

    print(
        "N=4 example. Norm of g, norms at shifts 0,3,6,9, and 1",
        norm(g),
        [v(a) for a in [0, 3, 6, 9, 1]],
    )
    assert gcd(norm(g), *(v(a) for a in [0, 3, 6, 9])) > 1 and gcd(norm(g), v(1)) == 1
    M, q = 2**21, 16760833
    T = M**N
    P = 2**N * T * T
    L = N * (N * T + q * T * T)
    print(
        "Illustrative height cap, bits of absolute value",
        (16 * (N + 1) * L * P * T).bit_length(),
    )
    assert all(
        -d * z <= 2 * (c + k * z) < d * z
        for z in range(1, 33)
        for c in range(-(z // 2), (z + 1) // 2)
        for d in range(1, 32, 2)
        for k in range(-(d // 2), d // 2 + 1)
    )
    print("Half-open interval check passed for small odd d and projection denominators")


if __name__ == "__main__":
    local_checks()
    examples()
