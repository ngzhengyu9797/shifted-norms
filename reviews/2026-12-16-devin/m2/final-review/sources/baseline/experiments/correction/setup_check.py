"""Check the constructed sparse inputs through the pinned setup v1. Public fixtures only."""

import json
import math

# The archive loader must run first.
# isort: off
import setup_v1 as s
import n2048
# isort: on
from lift import P, certificate, digest, finish, scaled, vec
from norm_fixture import find, norm

n, q = s.N, s.Q
assert n == 2048
f0, g0, E, L = find(q)
f, g = P(list(f0)), P(list(g0))


def to_list(z):
    return list(map(int, vec(z, n)))


fl, gl = map(to_list, [f, g])
b = n2048.ntrugen.gs_norm(fl, gl, q)
assert b <= q * 1.17**2 and s.eb.invertible(fl) and s.eb.invertible(gl)
print("q", q, "f,g", f0, g0, "GS/q", b / q, flush=True)
for shift, t in [(0, 12289 * 40961), (1, 12289), (-1, 40961)]:
    h = f + shift * g
    assert math.gcd(norm(to_list(h)[:2]), norm(g0)) == t
    try:
        n2048.ntrugen.ntru_solve(to_list(h), gl)
    except ValueError:
        print("shift", shift, "gcd", t, "P2 refused", flush=True)
    else:
        raise AssertionError("unexpected solver return")
F, G, d = scaled(f, g, n, q)
assert d == 12289 * 40961
for a in [1, -1]:
    assert certificate(f, g, n, d, [a])[0] is None
cert, j = certificate(f, g, n, d)
assert j == 2
U, V = finish(f, g, n, q, F, G, d, cert)
assert finish(f, g, n, q, F, G, d, certificate(f, g, n, d, [-1, 1])[0]) == (U, V)
print("equation, residual, both orders verified", digest(n, f, g, U, V), flush=True)
st, rec = s.classify((fl, gl, to_list(U), to_list(V)))
print(json.dumps(rec, default=str), flush=True)

assert rec["class"] == "certified"
