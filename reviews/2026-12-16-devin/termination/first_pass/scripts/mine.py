"""Independent instrumented re-implementation of adj/project/reduce/scaled/certificate/finish.

Same mathematical procedure as experiments/correction/lift.py @ 9917e68, written from scratch
(different primitives: even/odd norm formula, generic negacyclic fold), recording the absolute
value of every integer the procedure exposes, tagged by (kind, level).
"""
import math
from collections import defaultdict
from flint import fmpz_poly as P, fmpz as Z
from gmpy2 import gcdext


class Rec:
    def __init__(self):
        self.mx = defaultdict(int)  # (kind, n) -> max |x|
        self.rounds = 0             # coefficient roundings
        self.reduce_calls = 0

    def see(self, kind, n, xs):
        m = self.mx[(kind, n)]
        for x in xs:
            a = abs(int(x))
            if a > m:
                m = a
        self.mx[(kind, n)] = m


R = Rec()
LEVELS = {}


def coeffs(a, n):
    v = [int(x) for x in a.coeffs()]
    return v + [0] * (n - len(v))


def nmul(a, b, n, tag="mul"):
    raw = (a * b).coeffs()
    R.see("raw:" + tag, n, raw)
    v = [int(x) for x in raw]
    out = [0] * n
    for i, x in enumerate(v):            # generic fold: X^n = -1
        out[i % n] += -x if (i // n) & 1 else x
    R.see(tag, n, out)
    return P(out)


def conj(a, n):                          # a(1/X)
    v = coeffs(a, n)
    return P([v[0]] + [-x for x in reversed(v[1:])])


def sub_x(a):                            # a(-X)
    return P([(-x if i & 1 else x) for i, x in enumerate(coeffs(a, a.degree() + 1))])


def lift_up(a):                          # a(X^2)
    v = coeffs(a, a.degree() + 1)
    w = [0] * (2 * len(v))
    w[::2] = v
    return P(w)


def norm_down(a, n):                     # N_{n -> n/2}(a) = a_e^2 - Y a_o^2  in R_{n/2}
    v = coeffs(a, n)
    ae, ao = P(v[0::2]), P(v[1::2])
    m = n // 2
    e2 = nmul(ae, ae, m, "norm")
    o2 = nmul(ao, ao, m, "norm")
    o2y = coeffs(o2, m)
    yo2 = P([-o2y[-1]] + o2y[:-1])       # Y * o2 in R_m
    t = e2 - yo2
    R.see("norm", m, t.coeffs())
    return t


def adjugate(a, n):
    """Return (B, z): a*B = z, with the same gcd cancellation as lift.adj."""
    if n == 1:
        R.see("adj_z", 1, [a[0]])
        return P([1]), Z(int(a[0]))
    t = norm_down(a, n)
    x, z = adjugate(t, n // 2)
    y = nmul(sub_x(a), lift_up(x), n, "adj_y")
    c = math.gcd(int(y.content()), int(z))
    R.see("adj_c", n, [c])
    return P([int(v) // c for v in y.coeffs()]), Z(int(z) // c)


def projection(f, g, F, G, n):
    D = nmul(f, conj(f, n), n, "D") + nmul(g, conj(g, n), n, "D")
    R.see("D", n, D.coeffs())
    A = nmul(F, conj(f, n), n, "A") + nmul(G, conj(g, n), n, "A")
    R.see("A", n, A.coeffs())
    B, z = adjugate(D, n)
    R.see("B", n, B.coeffs()); R.see("z", n, [z])
    assert z > 0 and nmul(D, B, n, "check") == P([z])
    num = nmul(A, B, n, "num")
    return num, z


def babai(f, g, F, G, n):
    num, z = projection(f, g, F, G, n)
    zi = int(z)
    b = []
    for x in coeffs(num, n):
        R.see("2x+z", n, [2 * x + zi])
        b.append((2 * x + zi) // (2 * zi))
        R.rounds += 1
    R.reduce_calls += 1
    R.see("b", n, b)
    b = P(b)
    assert all(-zi <= 2 * (x - bb * zi) < zi for x, bb in zip(coeffs(num, n), coeffs(b, n)))
    F2 = F - nmul(f, b, n, "bf")
    G2 = G - nmul(g, b, n, "bf")
    return F2, G2


def solve(f, g, n, q):
    R.see("f_n", n, f.coeffs()); R.see("f_n", n, g.coeffs())
    if n == 1:
        d, u, v = map(int, gcdext(int(f[0]), int(g[0])))
        if d == 0:
            raise ValueError("both zero")
        R.see("d", 1, [d]); R.see("uv", 1, [u, v])
        F, G = P([-q * v]), P([q * u])
        R.see("FG_red", 1, [q * v, q * u])
        LEVELS[1] = dict(f=f, g=g, u=u, v=v, F=P([-q * v]), G=P([q * u]))
        return F, G, d
    F1, G1, d = solve(norm_down(f, n), norm_down(g, n), n // 2, q)
    F = nmul(lift_up(F1), sub_x(g), n, "lift")
    G = nmul(lift_up(G1), sub_x(f), n, "lift")
    R.see("FG_lift", n, F.coeffs()); R.see("FG_lift", n, G.coeffs())
    LEVELS[n] = dict(f=f, g=g, Fl=F, Gl=G)
    F, G = babai(f, g, F, G, n)
    LEVELS[n].update(F=F, G=G)
    R.see("FG_red", n, F.coeffs()); R.see("FG_red", n, G.coeffs())
    assert nmul(f, G, n, "check") - nmul(g, F, n, "check") == P([q * d])
    return F, G, d


def centered(a, d):
    h = d // 2
    return P([(int(x) + h) % d - h for x in a.coeffs()])


def mod_adjugate(a, n, d):
    if n == 1:
        return P([1]), int(a[0])
    t = centered(norm_down(a, n), d)
    x, z = mod_adjugate(t, n // 2, d)
    return centered(nmul(sub_x(a), lift_up(x), n, "cert_raw"), d), z


def cert(f, g, n, d, shifts=None):
    if d % 2 == 0:
        return None, 0
    if d == 1:
        return (P([]), P([])), 0
    if shifts is None:
        shifts = [a for a in range(-n // 2 + 1, n // 2 + 1) if a != 0]
        shifts.sort(key=lambda a: (abs(a), -a))   # 1,-1,2,-2,...  (same order as lift)
    D, A, B, tries = d, P([]), P([]), 0
    for a in shifts:
        tries += 1
        h = f + a * g
        R.see("cert", n, h.coeffs())
        j, t = mod_adjugate(centered(h, d), n, d)
        D, u, v = map(int, gcdext(D, int(t)))
        R.see("cert", n, [D, u, v, t])
        A1, B1 = u * A + v * j, u * B + (v * a) * j
        R.see("cert", n, A1.coeffs()); R.see("cert", n, B1.coeffs())
        A, B = centered(A1, d), centered(B1, d)
        if D == 1:
            assert not centered(nmul(A, f, n, "cert_raw") + nmul(B, g, n, "cert_raw") - P([1]), d)
            return (A, B), tries
    return None, tries


def divide(f, g, n, q, F, G, d, c, k_override=None):
    A, B = c
    k = centered(nmul(A, F, n, "corr") + nmul(B, G, n, "corr"), d)
    if k_override is not None:
        k = k_override(k)
    R.see("corr", n, k.coeffs())
    U, V = F - nmul(k, f, n, "corr"), G - nmul(k, g, n, "corr")
    R.see("corr", n, U.coeffs()); R.see("corr", n, V.coeffs())
    assert not centered(U, d) and not centered(V, d)
    U, V = P([int(x) // d for x in U.coeffs()]), P([int(x) // d for x in V.coeffs()])
    R.see("UV", n, U.coeffs()); R.see("UV", n, V.coeffs())
    assert nmul(f, V, n, "check") - nmul(g, U, n, "check") == P([q])
    num, z = projection(f, g, U, V, n)
    inside = all(-int(z) <= 2 * int(x) < int(z) for x in num.coeffs())
    return U, V, inside
