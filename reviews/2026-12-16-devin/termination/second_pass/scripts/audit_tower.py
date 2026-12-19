"""Second pass: independent instrumented exact tower solve, checking every estimate of
termination.md (6aa893b) and the first-pass bound, with exact integer comparisons.
Reference output is compared with lift.scaled at 9917e68 (identical file at 6aa893b)."""
import math, sys
sys.dont_write_bytecode = True
from flint import fmpz_poly as P
from gmpy2 import gcdext as gmp_gcdext


def gmp_bez(a, b):
    d, u, v = map(int, gmp_gcdext(a, b))
    return d, u, v


class Audit:
    def __init__(self, N, q, f, g):
        self.N, self.q = N, q
        self.mx = 0                      # largest |integer| exposed (all kinds, incl. unfolded products)
        self.kind = {}                   # (kind, n) -> max |integer|
        self.fail = []                   # violated termination.md step estimates
        self.rounding_passes = 0
        self.coeff_roundings = 0
        self.M = max(2, l1(f, N), l1(g, N))
        self.T = self.M ** N
        self.P = 2 ** N * self.T ** 2
        self.L = N * (N * self.T + q * self.T ** 2)
        self.B = 16 * (N + 1) * self.L * self.P * self.T
        self.S1sq = l1(f, N) ** 2 + l1(g, N) ** 2
        self.mine_sq = (N * (N + 2 * q)) ** 2 * self.S1sq ** (3 * N)   # (first-pass bound)^2, exact

    def see(self, kind, n, xs):
        m = max((abs(int(x)) for x in xs), default=0)
        self.mx = max(self.mx, m)
        self.kind[kind, n] = max(self.kind.get((kind, n), 0), m)

    def claim(self, name, n, lhs, rhs):
        if not lhs <= rhs:
            self.fail.append((name, n, lhs.bit_length() if isinstance(lhs, int) else lhs,
                              rhs.bit_length() if isinstance(rhs, int) else rhs))


def co(a, n):
    c = [int(x) for x in a.coeffs()]
    assert len(c) <= n
    return c + [0] * (n - len(c))


def l1(a, n):
    return sum(abs(x) for x in co(a, n))


def fold(p, n):
    r = [0] * n
    for i, x in enumerate(p.coeffs()):
        r[i % n] += int(x) if (i // n) % 2 == 0 else -int(x)
    return P(r)


def mul(A, a, b, n, kind="prod"):
    p = a * b
    A.see("raw:" + kind, n, p.coeffs())
    r = fold(p, n)
    A.see(kind, n, r.coeffs())
    return r


def bar(a, n):
    return P([x if i % 2 == 0 else -x for i, x in enumerate(co(a, n))])


def star(a, n):
    c = co(a, n)
    return P([c[0]] + [-c[n - i] for i in range(1, n)])


def up(a, n):          # a in R_{n/2} -> a(X^2) in R_n
    c = co(a, n // 2)
    r = [0] * n
    r[::2] = c
    return P(r)


def normdown(A, a, n, kind):
    t = co(mul(A, a, bar(a, n), n, kind), n)
    assert not any(t[1::2])
    return P(t[::2])


def adj(A, a, n, top):
    """returns (B, z) with a B = z; checks W-induction of termination.md with W = ||top input||_1."""
    if n == 1:
        A.see("adj", 1, [a[0]])
        return P([1]), int(a[0])
    t = normdown(A, a, n, "adj")
    x, z = adj(A, t, n // 2, top)
    y = mul(A, bar(a, n), up(x, n), n, "adj")
    c = math.gcd(*[abs(v) for v in co(y, n)], abs(z))
    assert c >= 1 and all(v % c == 0 for v in co(y, n)) and z % c == 0
    A.see("adj", n, co(y, n) + [z, c])
    return P([v // c for v in co(y, n)]), z // c


def scaled(A, f, g, n, bez=gmp_bez):
    N, q = A.N, A.q
    H = A.M ** (N // n)
    A.see("fg", n, co(f, n) + co(g, n))
    A.claim("||f_n||_1,||g_n||_1 <= H", n, max(l1(f, n), l1(g, n)), H)
    if n == 1:
        f1, g1 = int(f[0]), int(g[0])
        d, u, v = bez(f1, g1)
        if not d:
            raise ValueError("both zero")
        assert u * f1 + v * g1 == d > 0
        A.see("bezout", 1, [d, u, v])
        A.claim("d <= T", 1, d, A.T)
        A.claim("|u|,|v| <= T (assumed)", 1, max(abs(u), abs(v)), A.T)
        A.u, A.v = u, v
        F, G = P([-q * v]), P([q * u])
        A.see("FG_red", 1, [q * v, q * u])
        A.claim("base 1-norm <= L", 1, max(q * abs(u), q * abs(v)), A.L)
        return F, G, d
    F2, G2, d = scaled(A, normdown(A, f, n, "desc"), normdown(A, g, n, "desc"), n // 2, bez)
    F = mul(A, up(F2, n), bar(g, n), n, "lift")
    G = mul(A, up(G2, n), bar(f, n), n, "lift")
    A.claim("lifted 1-norm <= L H", n, max(l1(F, n), l1(G, n)), A.L * H)
    fs, gs = star(f, n), star(g, n)
    D = mul(A, f, fs, n, "D") + mul(A, g, gs, n, "D")
    W = 2 * H * H
    A.claim("||D||_1 <= W", n, l1(D, n), W)
    Anum = mul(A, F, fs, n, "A") + mul(A, G, gs, n, "A")
    A.see("A", n, co(Anum, n))
    A.claim("||A||_1 <= L W", n, l1(Anum, n), A.L * W)
    Badj, z = adj(A, D, n, W)
    A.claim("z > 0", n, 1, z)
    A.claim("||adj numerator||_1 <= W^(n-1)", n, l1(Badj, n), W ** (n - 1))
    A.claim("z <= W^n", n, z, W ** n)
    A.claim("W^n <= P", n, W ** n, A.P)
    chk = mul(A, D, Badj, n, "adjcheck")
    assert co(chk, n) == [z] + [0] * (n - 1)
    num = mul(A, Anum, Badj, n, "num")
    A.claim("||num||_1 <= L P", n, l1(num, n), A.L * A.P)
    xs = co(num, n)
    A.see("round", n, [2 * x + z for x in xs] + [2 * z])
    b = [(2 * x + z) // (2 * z) for x in xs]
    A.rounding_passes += 1
    A.coeff_roundings += n
    bz = [bi * z for bi in b]
    A.see("round", n, bz)
    r = [x - y for x, y in zip(xs, bz)]
    assert all(-z <= 2 * v < z for v in r)
    A.claim("||b||_1 <= L P + n", n, sum(map(abs, b)), A.L * A.P + n)
    bP = P(b)
    bf, bg = mul(A, f, bP, n, "bf"), mul(A, g, bP, n, "bf")
    A.claim("||b f||_1 <= H(LP+n)", n, max(l1(bf, n), l1(bg, n)), H * (A.L * A.P + n))
    F, G = F - bf, G - bg
    A.see("FG_red", n, co(F, n) + co(G, n))
    # reduced-output formula bound, per coefficient: |F_i| <= nH/2 + q d H^(n-1)  (exact, doubled)
    A.claim("2|F_i| <= nH + 2qdH^(n-1)", n, 2 * max(map(abs, co(F, n) + co(G, n))), n * H + 2 * q * d * H ** (n - 1))
    A.claim("reduced 1-norm <= L", n, max(l1(F, n), l1(G, n)), A.L)
    det = mul(A, f, G, n, "det") - mul(A, g, F, n, "det")
    assert co(det, n) == [q * d] + [0] * (n - 1)
    return F, G, d


def run(N, q, f, g, bez=gmp_bez, compare=True):
    A = Audit(N, q, f, g)
    F, G, d = scaled(A, f, g, N, bez)
    assert A.rounding_passes == int(math.log2(N)) and A.coeff_roundings == 2 * N - 2
    if compare:
        import lift
        assert (F, G, d) == lift.scaled(f, g, N, q), "differs from lift.scaled"
    A.F, A.G, A.d = F, G, d
    return A


def bits_bound_mine(A):        # log2 of first-pass bound N(N+2q) S1^(3N)
    return math.log2(A.N * (A.N + 2 * A.q)) + 1.5 * A.N * math.log2(A.S1sq)


def report(A):
    mb = A.mx.bit_length()
    return dict(N=A.N, q=A.q, d_bits=A.d.bit_length(), max_bits=mb,
                final_bits=max(abs(int(x)) for x in list(A.F.coeffs()) + list(A.G.coeffs()) + [0]).bit_length(),
                bound_mine_bits=math.floor(bits_bound_mine(A)) + 1, bound_B_bits=A.B.bit_length(),
                ok_mine=A.mx ** 2 <= A.mine_sq, ok_B=A.mx <= A.B, step_fail=A.fail,
                ratio_mine=round(mb / bits_bound_mine(A), 4), ratio_B=round(mb / math.log2(A.B), 4))
