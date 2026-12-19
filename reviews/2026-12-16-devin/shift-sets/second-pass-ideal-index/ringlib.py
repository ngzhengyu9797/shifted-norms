"""Exact arithmetic in R = Z[X]/(X^N+1), N a power of two.

Elements are tuples/lists of N Python ints (coefficient of X^0 first).
Everything here is written from scratch; PARI is used only as an
independent cross-check in other scripts.
"""
from math import gcd
from functools import reduce
import itertools


def mul(a, b):
    N = len(a)
    c = [0] * N
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                k = i + j
                if k < N:
                    c[k] += ai * bj
                else:
                    c[k - N] -= ai * bj
    return c


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scal(s, a):
    return [s * x for x in a]


def xpow(k, N):
    """X^k in R (k may be any integer)."""
    k %= 2 * N
    v = [0] * N
    if k < N:
        v[k] = 1
    else:
        v[k - N] = -1
    return v


def norm_tower(h):
    """Absolute norm via the tower Q(z_2N) > Q(z_N) > ... > Q.
    N_{K/K'}(h) = h(X) h(-X), an even polynomial, i.e. a polynomial in Y = X^2
    reduced mod Y^{N/2}+1.  For N = 1 the ring is Z (X = -1)."""
    h = list(h)
    while len(h) > 1:
        N = len(h)
        hm = [(-1) ** i * c for i, c in enumerate(h)]
        p = mul(h, hm)            # in Z[X]/(X^N+1); only even coefficients survive
        assert all(p[i] == 0 for i in range(1, N, 2))
        h = [p[i] for i in range(0, N, 2)]
    return abs(h[0])


def mult_matrix(h):
    N = len(h)
    rows = []
    for i in range(N):
        rows.append(mul(h, xpow(i, N)))
    return rows


def det_bareiss(M):
    M = [list(r) for r in M]
    n = len(M)
    sign, prev = 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def norm_det(h):
    """Absolute norm as |det| of the multiplication-by-h matrix."""
    return abs(det_bareiss(mult_matrix(h)))


def lattice_index(gens, N):
    """[Z^N : L] for the Z-lattice L spanned by the given integer vectors,
    via row echelon (Hermite-style) reduction with extended Euclid.
    Returns 0 if L has rank < N (index infinite)."""
    rows = [list(r) for r in gens if any(r)]
    det = 1
    for col in range(N):
        # Euclid on column col among remaining rows
        piv_rows = [r for r in rows if r[col] != 0]
        rest = [r for r in rows if r[col] == 0]
        while len(piv_rows) > 1:
            piv_rows.sort(key=lambda r: abs(r[col]))
            p = piv_rows[0]
            new = [p]
            for r in piv_rows[1:]:
                q = r[col] // p[col]
                r2 = [x - q * y for x, y in zip(r, p)]
                if r2[col] != 0:
                    new.append(r2)
                elif any(r2):
                    rest.append(r2)
            piv_rows = new
        if not piv_rows:
            return 0
        det *= abs(piv_rows[0][col])
        rows = rest
    return det


def ideal_index(f, g):
    """[R : (f, g)] from the 2N rotations X^i f, X^i g (as Z-module the ideal
    (f,g) is spanned by them)."""
    N = len(f)
    gens = [mul(f, xpow(i, N)) for i in range(N)] + [mul(g, xpow(i, N)) for i in range(N)]
    return lattice_index(gens, N)


def G_probe(f, g, probes, norm=norm_tower):
    """gcd(n(g), {n(f + t g) : t in probes}); probes are integers or ring elements."""
    N = len(f)
    vals = [norm(g)]
    for t in probes:
        if isinstance(t, int):
            h = add(f, scal(t, g))
        else:
            h = add(f, mul(t, g))
        vals.append(norm(h))
    return reduce(gcd, vals, 0)


def G_probe_nog(f, g, probes, norm=norm_tower):
    vals = []
    for t in probes:
        h = add(f, scal(t, g)) if isinstance(t, int) else add(f, mul(t, g))
        vals.append(norm(h))
    return reduce(gcd, vals, 0)


# ---------- primes ----------

def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def factor_int(n):
    n = abs(n)
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mult_order(p, m):
    k, x = 1, p % m
    while x != 1:
        x = x * p % m
        k += 1
    return k


def g_formula(p, N):
    """Number of primes of Z[zeta_2N] above p (closed form derived in FIRST_PASS.md)."""
    if p == 2:
        return 1
    if p % 4 == 1:
        j = factor_int(p - 1)[2]
        return min(N, 2 ** (j - 1))
    j = factor_int(p + 1)[2]
    return min(N // 2, 2 ** (j - 1)) if N >= 2 else 1


def g_order(p, N):
    return 1 if p == 2 else N // mult_order(p, 2 * N)


def residues_mod(A, p):
    return len({a % p for a in A})


def deficient_primes(A, N):
    """Primes p with |A mod p| < g_p.  Only primes dividing some difference
    of A can satisfy this when |A| >= N; if |A| < N, report that separately."""
    A = sorted(set(A))
    cand = set()
    for a, b in itertools.combinations(A, 2):
        cand |= set(factor_int(b - a))
    bad = sorted(p for p in cand if residues_mod(A, p) < g_order(p, N))
    return bad


def is_good(A, N):
    """Criterion of FIRST_PASS.md Theorem 1."""
    A = set(A)
    if len(A) < N:
        return False
    return not deficient_primes(A, N)
