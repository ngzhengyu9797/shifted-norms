"""Directed upper bounds under independent ideal rounded normal proposals only.
Assumes the Fourier and very-large-prime lemmas in the accompanying notes.
All costs are probabilities per pair or conditional as labelled. No float arithmetic.
"""

from fractions import Fraction as F
from math import comb, gcd, perm

import prime_model as pm
from prime_model import K, M, N, Z, ceildiv, sieve, up

P = sieve()
assert len(P) == 24732 and P[0] == 12289


def split_tail(t):
    # k>=K+1 for 1+M*k > B, wheel only at order 1.
    if t > 1:
        return F(N ** (t + 1), M ** (t + 1) * t * K**t)
    W = 3 * 5 * 7 * 11 * 13
    # For each surviving first k, bound the sum by first term plus decreasing integral.
    z = sum(
        ceildiv(Z * (W + k), W * k * k)
        for k in range(K + 1, K + W + 1)
        if gcd(1 + M * k, W) == 1
    )
    return F(N * N * z, M * M * Z)


def nonsplit(t):
    v = F(0)
    for j in range(1, 4):
        d = 2**j
        H = 4096 // d
        h = H - 1
        l = d * (t + 1)
        v += 2 * (N // d) ** (t + 1) * (F(1, h**l) + F(1, H * (l - 1) * h ** (l - 1)))
    return v


assert split_tail(1) < F(41, 10**8)
assert nonsplit(1) == pm.tails()[1]
print(
    "split tail at 1e9 <=",
    up(split_tail(1), 16),
    "nonsplit d=2,4,8 <=",
    up(nonsplit(1), 16),
)
print(
    "total old-note unlisted allowance with wheel <=",
    up(split_tail(1) + nonsplit(1) + F(1, 2**59), 16),
)
old = pm.tails
pm.tails = lambda: (split_tail(1), nonsplit(1), F(1, 2**59))
for q in (16760833, 8380417):
    pm.calc(P, q)
pm.tails = old
L = 9
# e[m] bounds Z*m!*[x^m] product_p(1+sum_t (N)_(t+1)/p^(t+1)*x^t/t!).
e = [Z] + [0] * L
for p in P:
    w = [0] + [ceildiv(Z * perm(N, t + 1), p ** (t + 1)) for t in range(1, L + 1)]
    for m in range(L, 0, -1):
        e[m] += ceildiv(sum(comb(m, t) * e[m - t] * w[t] for t in range(1, m + 1)), Z)
# Remaining primes via exponential majorant. w[t] now upper-bounds sums over the rest.
w = [0] + [
    ceildiv(
        Z * (split_tail(t) + nonsplit(t)).numerator,
        (split_tail(t) + nonsplit(t)).denominator,
    )
    for t in range(1, L + 1)
]
b = [Z]
for m in range(1, L + 1):
    b.append(
        ceildiv(sum(comb(m - 1, t - 1) * b[m - t] * w[t] for t in range(1, m + 1)), Z)
    )
# Uniform lower bound on q-unit, coprime. Use loose elementary progression for split ideal pairs.
miss = F(2 * N, 8380417) + F(1, 8 * N) + nonsplit(1) + F(1, 2**55)
assert F(3, 4) - miss > F(749, 1000)
print(
    "m, any one shift succeeds criterion: all m fail (joint upper, conditional upper), combined-gcd failure conditional upper"
)
for m in range(1, L + 1):
    v = F(sum(comb(m, t) * e[t] * b[m - t] for t in range(m + 1)), Z**2)
    single = F(3, 4) * (1 + F(1, 2**100)) * v + F(m, 2**59)
    # One prime must block all m shifts at once for the running gcd to stay >1.
    combined = (
        F(3, 4)
        * (1 + F(1, 2**100))
        * F(
            e[1]
            if m == 1
            else sum(ceildiv(Z * perm(N, m + 1), p ** (m + 1)) for p in P),
            Z,
        )
    )
    combined += F(3, 4) * (1 + F(1, 2**100)) * F(w[m], Z) + F(m, 2**59)
    print(
        m,
        up(single, 14),
        up(single / F(749, 1000), 14),
        up(combined / F(749, 1000), 14),
    )
