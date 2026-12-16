#!/usr/bin/env python3
"""First-pass library: determinant-qd tower solve and modular conversion to the reduced determinant-q solution.
Independent of the archive (no archive module is imported).  R = Z[x]/(x^n + 1), n a power of two; polynomials are
lists of Python ints, constant term first.  Exact integer arithmetic only (gmpy2 is used only as a big-integer
multiplier through Kronecker substitution; set QD_NO_GMP=1 to use Python ints)."""
import os
from math import gcd
try:
    if os.environ.get("QD_NO_GMP"): raise ImportError
    from gmpy2 import mpz
except ImportError:
    mpz = int

# ---------- exact arithmetic in Z[x]/(x^n + 1) ----------
def _pack(a, B):
    """sum a_i 2^(B i) for signed a_i with |a_i| < 2^(B-1); B a multiple of 8."""
    nb = B // 8; M = 1 << B
    raw = b"".join((x % M).to_bytes(nb, "little") for x in a)
    v = int.from_bytes(raw, "little")
    neg = 0
    for i, x in enumerate(a):
        if x < 0: neg |= 1 << (B * i)
    return v - (neg << B)
def _unpack(v, B, cnt):
    """inverse of _pack for cnt signed digits, each |digit| < 2^(B-1)."""
    nb = B // 8; half = 1 << (B - 1)
    off = int.from_bytes((b"\x00" * (nb - 1) + b"\x80") * cnt, "little")
    raw = (int(v) + off).to_bytes(nb * cnt + 1, "little")
    assert raw[-1] == 0
    return [int.from_bytes(raw[i * nb:(i + 1) * nb], "little") - half for i in range(cnt)]
def mul(a, b):
    """a b mod x^n + 1, exact."""
    n = len(a)
    if n <= 8:
        c = [0] * n
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if i + j < n: c[i + j] += x * y
                    else: c[i + j - n] -= x * y
        return c
    ba = max(abs(x) for x in a).bit_length(); bb = max(abs(x) for x in b).bit_length()
    B = ((ba + bb + n.bit_length() + 2) + 7) // 8 * 8
    p = _unpack(mpz(_pack(a, B)) * mpz(_pack(b, B)), B, 2 * n - 1) + [0]
    return [p[i] - p[i + n] for i in range(n)]
def add(a, b): return [x + y for x, y in zip(a, b)]
def sub(a, b): return [x - y for x, y in zip(a, b)]
def adjoint(a): return [a[0]] + [-x for x in a[:0:-1]]          # a(1/x): complex conjugation on every embedding
def conj(a): return [(-c if i & 1 else c) for i, c in enumerate(a)]   # a(-x)
def lift(a):
    r = [0] * (2 * len(a)); r[0::2] = a; return r
def field_norm(a):
    """a(x) a(-x) = N(a)(x^2): relative norm to degree n/2."""
    p = mul(a, conj(a)); assert not any(p[1::2]); return p[0::2]
def absnorm(a):
    """signed integer Res(a, x^n + 1) = product over embeddings; its absolute value is n(a)."""
    while len(a) > 1: a = field_norm(a)
    return a[0]
def shift(f, g, a): return [x + a * y for x, y in zip(f, g)]

# ---------- exact projection and reduction (half-up rounding) ----------
def adjdet(D):
    """(adj, det): D adj = det in Z[x]/(x^n + 1), det = signed absolute norm of D (no common factor removed)."""
    n = len(D)
    if n == 1: return [1], D[0]
    Dm = conj(D); a, det = adjdet(field_norm(D))
    return mul(Dm, lift(a)), det
def projection(f, g, F, G):
    """(num, det), det > 0: the coefficient vector of (F, G) on (f, g) is num / det, coefficientwise in the power basis."""
    A = add(mul(F, adjoint(f)), mul(G, adjoint(g))); D = add(mul(f, adjoint(f)), mul(g, adjoint(g)))
    adj, det = adjdet(D); assert det > 0
    return mul(A, adj), det
def reduce_exact(f, g, F, G):
    num, det = projection(f, g, F, G); k = [(2 * a + det) // (2 * det) for a in num]
    return sub(F, mul(f, k)), sub(G, mul(g, k))
def in_interval(f, g, F, G):
    """(ok, max |residual| as float, number of coefficients equal to -1/2)."""
    num, det = projection(f, g, F, G)
    ok = all(-det <= 2 * x < det for x in num)
    m = max(abs(x) for x in num)
    return ok, float(m / det) if mpz is int else float(mpz(m) / mpz(det)), sum(1 for x in num if 2 * x == -det)

# ---------- tower solve of determinant q d (the tower solver with its refusal removed) ----------
def xgcd(b, n):
    x0, x1, y0, y1 = 1, 0, 0, 1
    while n != 0:
        t, b, n = b // n, n, b % n
        x0, x1 = x1, x0 - t * x1; y0, y1 = y1, y0 - t * y1
    return b, x0, y0
def tower_solve_qd(f, g, q, reduce_every=True):
    """(F, G, d) with f G - g F = q d exactly, d = gcd(n(f), n(g)) > 0, exact reduction at every degree >= 2.
    With d = 1 this is the ordinary tower solver.  Never refuses unless n(f) = n(g) = 0."""
    n = len(f)
    if n == 1:
        d, u, v = xgcd(f[0], g[0])
        if d < 0: d, u, v = -d, -u, -v
        if d == 0: raise ZeroDivisionError("n(f) = n(g) = 0")
        return [-q * v], [q * u], d
    Fp, Gp, d = tower_solve_qd(field_norm(f), field_norm(g), q, reduce_every)
    F = mul(lift(Fp), conj(g)); G = mul(lift(Gp), conj(f))
    if reduce_every or n == TOP[0]: F, G = reduce_exact(f, g, F, G)
    return F, G, d
TOP = [0]

# ---------- arithmetic in (Z/m)[x]/(x^n + 1) ----------
def mulm(a, b, m): return [x % m for x in mul(a, b)]
def normm(a, m):
    while len(a) > 1: a = [x % m for x in field_norm(a)]
    return a[0] % m
def invm(h, m):
    """inverse of h in (Z/m)[x]/(x^n + 1); requires gcd(n(h), m) = 1 (checked by the caller through normm)."""
    n = len(h); h = [x % m for x in h]
    if n == 1: return [pow(h[0], -1, m)]
    return mulm(conj(h), lift(invm([x % m for x in field_norm(h)], m)), m)
def coprime_part(m, r):
    """largest divisor of m coprime to r."""
    t = gcd(m, r)
    while t > 1:
        m //= t; t = gcd(m, r)
    return m
def shift_list(n):
    """the n consecutive integers -n/2+1 .. n/2 without 0 (a = 0 is never useful: every prime of d divides n(f)),
    ordered 1, -1, 2, -2, ..., n/2."""
    L = []
    for a in range(1, n // 2): L += [a, -a]
    return L + [n // 2]

class NotCoprime(ValueError):
    """the full shift list is exhausted: residual modulus m > 1 has every prime dividing n(g) and every n(f + a g)."""
def convert(f, g, Fq, Gq, d, shifts=None):
    """Given f Gq - g Fq = q d with d = gcd(n(f), n(g)): return (F, G, cert) with (F, G) = ((Fq, Gq) + k (f, g)) / d,
    k the centred representative (coefficients in [-(d-1)/2, (d-1)/2]) of the unique class mod d that makes the
    division exact.  cert = [(a, m_a)]: pairwise coprime m_a with product d and gcd(m_a, n(f + a g)) = 1.
    Only residues mod d are used.  Raises NotCoprime when the shift list leaves a residual modulus."""
    n = len(f)
    if d == 1: return Fq, Gq, []
    if d % 2 == 0: raise NotCoprime("d even: f and g both lie in the prime (2, x + 1)")
    shifts = shift_list(n) if shifts is None else shifts
    m = d; k = [0] * n; M = 1; cert = []
    for a in shifts:
        if m == 1: break
        h = shift(f, g, a); r = normm(h, m); m1 = coprime_part(m, r)
        if m1 == 1: continue
        U = [(x + a * y) % m1 for x, y in zip(Fq, Gq)]
        ka = [(-x) % m1 for x in mulm(U, invm(h, m1), m1)]           # k (f + a g) = -(Fq + a Gq) mod m1
        cM = pow(M, -1, m1)
        k = [x + M * (((y - x) * cM) % m1) for x, y in zip(k, ka)]   # CRT, moduli M and m1 coprime
        M *= m1; m //= m1; cert.append((a, m1))
    if m != 1: raise NotCoprime("residual modulus %d after %d shifts" % (m, len(shifts)))
    assert M == d
    half = (d - 1) // 2
    k = [x - d if x > half else x for x in k]
    F = add(Fq, mul(f, k)); G = add(Gq, mul(g, k))
    assert not any(x % d for x in F) and not any(x % d for x in G), "division by d not exact"
    return [x // d for x in F], [x // d for x in G], cert

def solve(f, g, q, shifts=None):
    """One tower solve of determinant q d, then the modular conversion.  Returns (F, G, d, cert)."""
    TOP[0] = len(f)
    Fq, Gq, d = tower_solve_qd(f, g, q)
    F, G, cert = convert(f, g, Fq, Gq, d, shifts)
    return F, G, d, cert
def check_equation(f, g, F, G, q):
    return sub(mul(f, G), mul(g, F)) == [q] + [0] * (len(f) - 1)
