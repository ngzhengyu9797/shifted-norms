"""Compare with pinned P2 and the P4 shear identity on the 12 public regression pairs.
No generator changes. Replaces integer polynomial multiplication in this process only.
"""

import json
from pathlib import Path

# The archive loader must run first.
# isort: off
import n2048_p2 as p2
import n2048 as base
# isort: on
import ntrugen as alg
from lift import P, digest, fixtures, mul, vec


def flint_mul(a, b):
    return list(map(int, vec(mul(P(a), P(b), len(a)), len(a))))


base._nmul = base.karamul = alg.karamul = flint_mul
assert alg.q == 16760833 and p2.VERIFY
for name, seed, i, f, g, n, q, d in fixtures():
    if name != "norm_pass":
        break
    gf = list(map(int, vec(g, n)))
    ff = list(map(int, vec(f, n)))
    for a in [1, -1]:
        p2.RESID.clear()
        try:
            Y, Z0 = alg.ntru_solve(list(map(int, vec(f + a * g, n))), gf)
            assert [j for j, t in p2.RESID] == list(p2.ALL_DEGREES)
            break
        except ValueError:
            assert a == 1
    U, V = base.reduce_exact(ff, gf, [x - a * y for x, y in zip(Y, Z0)], Z0)
    assert mul(f, P(V), n) - mul(g, P(U), n) == P([q])
    h = digest(n, f, g, P(U), P(V))
    rows = list(map(json.loads, Path("results.jsonl").read_text().splitlines()))
    (stored,) = [r for r in rows if r["seed"] == seed and r["position"] == i]
    assert h == stored["digest"]
    print(seed, i, a, h, "match", flush=True)
