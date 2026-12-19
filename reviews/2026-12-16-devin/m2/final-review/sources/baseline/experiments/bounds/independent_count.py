"""Separate numerical check via ordinary coefficients, decimal rounding and SymPy primality.
Check small-prime assignment enumeration and the two reported conditional columns.
"""

from decimal import ROUND_CEILING, localcontext
from decimal import Decimal as D
from itertools import product
from math import factorial, gcd, prod
from pathlib import Path

from sympy import isprime

N = 2048


def conv(a, b):
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(10)]


def factors(P):
    r = [D(1)] + [D(0)] * 9
    u = [D(0)] * 10
    for p in P:
        a = [D(1)]
        for t in range(1, 10):
            y = D(prod(range(N - t, N + 1))) / p ** (t + 1)
            u[t] += y
            a.append(y / factorial(t))
        r = conv(r, a)
    return r, u


with localcontext() as c:
    c.prec = 64
    c.rounding = ROUND_CEILING
    P = [p for p in range(4097, 10**9 + 1, 4096) if isprime(p)]
    assert len(P) == 24732
    r, u = factors(P[:3])
    for m in range(1, 7):
        v = D(0)
        for a in product(P[:3], repeat=m):
            v += prod(
                D(prod(range(N - a.count(p), N + 1))) / p ** (a.count(p) + 1)
                for p in set(a)
            )
        assert abs(v - factorial(m) * r[m]) < D("1e-54")
    print("3-prime direct witness assignments through 6 shifts agree")
    K = 10**9 // 4096
    W = 15015
    wheel = (
        sum(
            D(1) / k**2 + D(1) / (W * k)
            for k in range(K + 1, K + W + 1)
            if gcd(4096 * k + 1, W) == 1
        )
        / 4
    )
    a = [D(0)] * 10
    r, u = factors(P)
    for m in range(1, 10):
        t = wheel if m == 1 else D(1) / (2 ** (m + 1) * m * K**m)
        for d in [2, 4, 8]:
            H = 4096 // d
            l = d * (m + 1)
            t += (
                2
                * (2048 // d) ** (m + 1)
                * (D(1) / (H - 1) ** l + D(1) / ((H - 1) ** (l - 1) * H * (l - 1)))
            )
        a[m] = t / factorial(m)
        u[m] += t
    # Multiply by exp(sum a[m] x^m), here a[0] = 0.
    b = [D(1)] + [D(0)] * 9
    f = b[:]
    for i in range(1, 10):
        f = conv(f, a)
        b = [x + y / factorial(i) for x, y in zip(b, f)]
    h = conv(r, b)
    rows = Path(__file__).with_name("shifts_bound.txt").read_text().splitlines()[-9:]
    for m in range(1, 10):

        def cond(x):
            return (D("0.75") * (1 + D(2) ** -100) * x + m * D(2) ** -59) / D(".749")

        lhs, rhs = cond(h[m] * factorial(m)), cond(u[m])
        a0, b0 = map(D, rows[m - 1].split()[-2:])
        assert 0 <= a0 - lhs < D("1e-14") and 0 <= b0 - rhs < D("1e-14")
        print(m, "conditional upper columns agree at 14 decimal places")
