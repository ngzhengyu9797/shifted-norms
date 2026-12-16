"""Candidate two-sided probability bounds for the ideal, unfiltered law.
Standard library. Uses the integer sieve and tail sums from the archived package.
The output is conditional on the proof in bounds.md; no simulation data enter.
"""

import contextlib
import io
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, perm

with contextlib.redirect_stdout(io.StringIO()):
    from shifts_bound import P, split_tail, nonsplit
from prime_model import up, down

N = 2048
Q = (16760833, 8380417)
Z = 1 << 160
S = tuple(p for p in P if p < 10**6)
assert len(S) == 42 and S[0] == 12289
PAR = F(3, 4)
EPS = F(1, 1 << 58)
assert 2 * F(314, 100) ** 2 * 52**2 / 4 - 2048 * F(11, 10) > 15000 * F(7, 10)
assert 9 * 220 + 1 + 48 <= 2048


def ceilz(v):
    return -((-v * Z) // 1)


@lru_cache(None)
def onto(k, h):
    return sum((-1) ** i * comb(h, i) * (h - i) ** k for i in range(h + 1))


@lru_cache(None)
def local(p, t, n=N):
    # L9 <= truth <= U8 ; individual slope and infinity probabilities (p-1)/p^2.
    h = t + 1
    x = F(p - 1, p * p)
    u = sum(
        (-1) ** j * comb(n, h + j) * onto(h + j, h) * x ** (h + j) for j in range(9)
    )
    lower = u - comb(n, h + 9) * onto(h + 9, h) * x ** (h + 9)
    assert 0 < lower <= u
    return F((lower * Z) // 1, Z), F(ceilz(u), Z)


def weights():
    e = [Z] + [0] * 9
    together = [0] * 10
    for p in P:
        w = [0]
        for t in range(1, 10):
            v = local(p, t)[1] if p < 10**6 else F(perm(N, t + 1), p ** (t + 1))
            # Keeping the two q values in this nonnegative majorant is harmless.
            w.append(ceilz(v))
            together[t] += w[-1]
        for m in range(9, 0, -1):
            e[m] += -(-sum(comb(m, t) * e[m - t] * w[t] for t in range(1, m + 1)) // Z)
    w = [0] + [ceilz(split_tail(t) + nonsplit(t)) for t in range(1, 10)]
    b = [Z]
    for m in range(1, 10):
        b.append(
            -(-sum(comb(m - 1, t - 1) * b[m - t] * w[t] for t in range(1, m + 1)) // Z)
        )
    for m in (3, 5, 9):
        one = F(sum(comb(m, t) * e[t] * b[m - t] for t in range(m + 1)), Z**2)
        joint = F(together[m] + w[m], Z)
        yield m, one, joint


def product(xs):
    y = F(1)
    for x in xs:
        y *= x
    return y


def enclose(m, q, one, joint):
    # Split common ideal contribution, parity taken out. Includes q again for slack.
    common = F(1, 8 * N) + nonsplit(1)
    loss = F(2 * N, q) + common
    qhi = 1 - F(2 * N, q) + F(comb(2 * N, 2), q * q)
    umin = PAR * (1 - loss) - EPS
    umax = PAR * qhi + EPS
    assert umin > F(749, 1000) and umax < PAR

    @lru_cache(None)
    def event(*blocks):
        # Intersection of local coverage events and U. Up to three small primes.
        assert len(set(p for p, t in blocks)) == len(blocks) <= 3
        assert all(p in S and 1 <= t <= m for p, t in blocks)
        assert sum(t for p, t in blocks) <= 2 * m
        lower, u = zip(*(local(p, t) for p, t in blocks))
        top = product(u)
        bot = top - sum((hi - lo) * (top / hi) for lo, hi in zip(lower, u))
        # Collision with the same prime. Bound on N-1 free roots suffices.
        for p, t in blocks:
            assert local(p, t, N - 1)[1] <= local(p, t)[1]
        return PAR * (bot - loss * top) - EPS, PAR * qhi * top + EPS

    # P2: at least one small prime blocks every shift.
    c_lo = sum(event((p, m))[0] for p in S)
    c_lo -= sum(event((p, m), (r, m))[1] for p, r in combinations(S, 2))
    # P1: first prime covers all, or exactly m-1 and another covers the missing one.
    p = S[0]
    sub = sum(event((p, m - 1), (r, 1))[0] - event((p, m), (r, 1))[1] for r in S[1:])
    sub -= sum(
        event((p, m - 1), (r, 1), (s, 1))[1] - event((p, m), (r, 1), (s, 1))[0]
        for r, s in combinations(S[1:], 2)
    )
    e_lo = event((p, m))[0] + m * sub
    e_hi = PAR * qhi * one + m * EPS
    c_hi = PAR * qhi * joint + m * EPS
    assert 0 < c_lo < c_hi < e_lo < e_hi
    # E minus C is success of combined correction when every individual call fails.
    return [
        (e_lo / umax, e_hi / umin),
        (c_lo / umax, c_hi / umin),
        ((e_lo - c_hi) / umax, (e_hi - c_lo) / umin),
    ]


if __name__ == "__main__":
    for m, one, joint in weights():
        for q in Q:
            print("q", q, "m", m)
            for name, (lo, hi) in zip(
                ["P1", "P2", "P1 minus P2"], enclose(m, q, one, joint)
            ):
                print(name, down(lo, 15), up(hi, 15))
