"""Finite arithmetic for the proposed pre-filter lemma. Standard Python 3.9+.
All probability enclosures use integers or fractions. Output uses directed rounding.
Read math-note.md for proof, assumptions, scope, and conservative error terms.
"""

from fractions import Fraction as F
from math import factorial, isqrt

N, M, B, Z = 2048, 4096, 10**9, 1 << 144
K = (B - 1) // M


def sieve():
    # Candidate 1+Mk. Strike a composite via any prime factor up to sqrt(B).
    flags = bytearray([1]) * (K + 1)
    flags[0] = 0
    h = isqrt(B)
    small = bytearray([1]) * (h + 1)
    for p in range(2, h + 1):
        if not small[p]:
            continue
        for j in range(p * p, h + 1, p):
            small[j] = 0
        if p == 2:
            continue
        k = -pow(M, -1, p) % p
        if 1 + M * k == p:
            k += p
        for j in range(k, K + 1, p):
            flags[j] = 0
    return [1 + M * k for k in range(1, K + 1) if flags[k]]


def ceildiv(x, y):
    return -(-x // y)


def unit(p):
    # Z times (1-1/p)^N.
    lo, hi = Z * (p - 1) // p, ceildiv(Z * (p - 1), p)
    for _ in range(11):
        lo, hi = lo * lo // Z, ceildiv(hi * hi, Z)
    return lo, hi


def step(e, a):
    for j in range(4, 0, -1):
        e[j] += a * e[j - 1]


def down(x, n=11):
    d = (x * 10**n).__floor__()
    return (
        ("-" if d < 0 else "")
        + str(abs(d) // 10**n)
        + "."
        + str(abs(d) % 10**n).zfill(n)
    )


def up(x, n=11):
    d = -(-x * 10**n).__floor__()
    return down(F(d, 10**n), n)


def show(name, lo, hi):
    assert lo <= hi
    print(name, "[", down(lo), ",", up(hi), "]")


def tails():
    # Split primes above B through 2^128, then nonsplit orders 2,4,8.
    sp = F(N * N, M * M * K)
    ns = F(0)
    for j in range(1, 4):
        H, d = 2 ** (12 - j), 2**j
        m = H - 1
        ns += (
            2
            * (N // d) ** 2
            * (F(1, m ** (2 * d)) + F(1, H * (2 * d - 1) * m ** (2 * d - 1)))
        )
    # Includes all other primes, summation of tiny Fourier errors and
    # the chance an f coefficient has magnitude >1024.
    return sp, ns, F(1, 2**59)


def calc(primes, q):
    assert q in primes
    el, eu = [1, 0, 0, 0, 0], [1, 0, 0, 0, 0]
    cl = cu = 0
    for p in primes:
        if p == q:
            continue
        l, u = unit(p)
        step(el, (Z - u) ** 2 // Z)
        step(eu, ceildiv((Z - l) ** 2, Z))
        cl += Z * N // (p * p)
        cu += ceildiv(Z * N, p * p)
    el = [F(v, Z**j) for j, v in enumerate(el)]
    eu = [F(v, Z**j) for j, v in enumerate(eu)]
    cl, cu = F(cl, Z), F(cu, Z)
    l, u = unit(q)
    tl, tu = F(3 * l * l, 4 * Z * Z), F(3 * u * u, 4 * Z * Z)
    # T = both q-units, no shared ideal at 2. Uniform comparison error
    # budget per union below includes the truncated CRT/Bonferroni moments.
    err = F(1, 10**12)
    assert eu[1] < F(1, 20)
    al = tl * (el[1] - eu[2] + el[3] - eu[4]) - err
    au = tu * (eu[1] - el[2] + eu[3]) + err
    # Common prime ideals: pair intersections can drop the T condition.
    common_lo = tl * cl - cu**2 / 2 - err
    common_hi = tu * cu + err
    tail = sum(tails())
    sol_l, sol_u = tl - err - common_hi - tail, tu + err - common_lo
    false_l, false_u = al - common_hi - tail, au + tail - common_lo
    print("q", q)
    show("T and at least one split norm collision through B", al, au)
    show("T and common split prime ideal through B", common_lo, common_hi)
    show("both q-units and solvable, per raw ideal draw", sol_l, sol_u)
    show(
        "both q-units, solvable and scalar gcd >1, per raw ideal draw", false_l, false_u
    )
    show(
        "fraction missed among solvable q-unit pairs", false_l / sol_u, false_u / sol_l
    )
    assert F(22, 1000) < false_l <= false_u < F(24, 1000)
    return false_l / sol_u, false_u / sol_l


def check():
    assert N == 2**11 and M == 2 * N
    assert 52**2 * 2 * N * 100**2 < 117**2 * 8380417
    assert 75**2 * 2 * N * 100**2 > 117**2 * 16760833
    assert F(4 * N, 12289) + F(N, 8380417) < F(67, 100)
    assert F(67, 100) ** 16 / factorial(16) < F(1, 10**16)
    # Using pi > 3.14, ln(2) < 0.7, ln(3) < 1.1, and 2^(-2*630/2048)>1/2.
    assert F(314, 100) ** 2 * 52**2 - N * F(11, 10) > 30000 * F(7, 10)
    assert 2 * sum(F(1, 20) ** r / factorial(r) for r in range(1, 5)) < 1
    # Test the fixed point enclosures against exact fractions.
    for p in [12289, 40961, 8380417, 16760833]:
        l, h = unit(p)
        assert l * p**N <= Z * (p - 1) ** N <= h * p**N
    # Independent trial division on a prefix of the progression.
    assert [p for p in P if p <= 1000000] == [
        p
        for p in range(M + 1, 1000001, M)
        if all(p % i for i in range(2, isqrt(p) + 1))
    ]


if __name__ == "__main__":
    P = sieve()
    check()
    print("B", B, "K", K, "split primes", len(P), "smallest", P[:6])
    print(
        "Tail allowances, upper (absolute probabilities)", [up(x, 15) for x in tails()]
    )
    print("Uniform single-prime diagnostic, before parity, no q-unit conditioning")
    for p in [12289, 40961, 61441, 114689, 147457]:
        assert p in P
        l, h = unit(p)
        c, d = unit(p * p)
        show(
            str(p),
            F((Z - h) ** 2, Z * Z) - 1 + F(c, Z),
            F((Z - l) ** 2, Z * Z) - 1 + F(d, Z),
        )
    for q in [16760833, 8380417]:
        calc(P, q)
