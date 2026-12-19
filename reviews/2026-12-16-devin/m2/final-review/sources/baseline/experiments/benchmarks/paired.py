"""Two public, fixed-input P2 checks with the published residual assertions enabled.
Use P2_VERIFY=1 and set Q2048, FALCON_PY, PYTHONPATH as in README.
Times only the solve on a fixed pair. This is neither a deployment nor an end-to-end benchmark.
"""

import math
import time
from hashlib import sha256

# The archive loader must run first.
# isort: off
import n2048_p2 as p2
import n2048 as n
# isort: on
import ntrugen as alg
import numpy as np
from flint import fmpz_poly as P

assert __debug__ and p2.VERIFY and alg.q == n.Qn
q = n.Qn
seed, j = {16760833: (2026121603, 57), 8380417: (2026121304, 101)}[q]
rng = np.random.default_rng(seed)
if q == 8380417:  # F1 first drew two FFT comparison vectors
    for _ in range(2):
        rng.integers(-100, 101, 2048)
for _ in range(j):
    f, g = (
        np.rint(rng.normal(0, 1.17 * math.sqrt(q / 4096), (2, 2048)))
        .astype(np.int64)
        .tolist()
    )
assert alg.gs_norm(f, g, q) <= 1.17**2 * q and n.eb.invertible(f) and n.eb.invertible(g)
ref = (n._nmul, n.karamul, alg.karamul)


def fm(a, b):
    size = len(a)
    t = (P(list(map(int, a))) * P(list(map(int, b)))).coeffs()
    t += [0] * (2 * size - len(t))
    return [int(t[i] - t[i + size]) for i in range(size)]


pairs = []
times = {}
for name in ["flint", "archive"] if q == 16760833 else ["archive", "flint"]:
    n._nmul, n.karamul, alg.karamul = (fm,) * 3 if name == "flint" else ref
    p2.RESID.clear()
    start = time.process_time()
    F, G = alg.ntru_solve(f, g)
    times[name] = time.process_time() - start
    assert [x[0] for x in p2.RESID] == list(p2.ALL_DEGREES)
    assert (P(f) * P(G) - P(g) * P(F)) % P([1] + [0] * 2047 + [1]) == P([q])
    pairs.append((F, G))
    print(
        q,
        seed,
        j,
        name,
        "CPU",
        round(times[name], 3),
        "s, 11 residual checks, exact equation",
        flush=True,
    )
assert pairs[0] == pairs[1]
print(
    "equal",
    sha256(np.array([f, g, F, G], dtype="<i8").tobytes()).hexdigest(),
    "ratio",
    round(times["archive"] / times["flint"], 2),
    flush=True,
)
