"""Prime ideals above p in R = Z[X]/(X^N+1) and CRT construction of inputs
with prescribed residues.  For odd p, pR = P_1 ... P_g with P_i = (p, phi_i(X)),
where X^N+1 = phi_1 ... phi_g mod p (Kummer-Dedekind; R = Z[X]/(X^N+1) is the
maximal order).  sympy is used only for polynomial arithmetic over F_p."""
from sympy import Poly, symbols, factor_list, GF
x = symbols('x')


def factors_mod_p(N, p):
    _, fl = factor_list(x ** N + 1, modulus=p)
    out = []
    for fac, e in fl:
        assert e == 1, "ramified (p=2?)"
        out.append(Poly(fac, x, modulus=p).monic())
    return out


def idempotents(N, p, facs):
    Phi = Poly(x ** N + 1, x, modulus=p)
    es = []
    for phi in facs:
        co = Poly(Phi.as_expr(), x, modulus=p).exquo(phi)
        inv = co.rem(phi).invert(phi)
        es.append((co * inv).rem(Phi))
    return es


def to_vec(P, N, p):
    """Poly over F_p -> coefficient list in [0, p), length N, X^0 first."""
    c = [int(v) % p for v in reversed(P.all_coeffs())]
    c += [0] * (N - len(c))
    return c[:N]


def crt_elem(N, p, facs, es, residues):
    """Element of R (coeffs in [0,p)) congruent to residues[i] (sympy expr or
    int, read as polynomial mod phi_i) modulo P_i."""
    Phi = Poly(x ** N + 1, x, modulus=p)
    tot = Poly(0, x, modulus=p)
    for e, r in zip(es, residues):
        tot = tot + e * Poly(r, x, modulus=p)
    return to_vec(tot.rem(Phi), N, p)


def reduce_mod_prime(h, N, p, phi):
    """Residue of h in k_P = F_p[x]/(phi) as a Poly."""
    H = Poly(sum(c * x ** i for i, c in enumerate(h)), x, modulus=p)
    return H.rem(phi)
