"""Exhaustive small-degree check: N=2 coeffs in [-3,3]; N=4 coeffs in [-1,1]; several q."""
import json, itertools
from collections import Counter
from flint import fmpz_poly as P
from run_small import one

out = {}
for N, r in ((2, 3), (4, 1)):
    for q in (1, 2, 17):
        stats = Counter(); stats["max_ratio_bits_vs_master"] = 0.0; stats["max_tries_over_n-1"] = 0.0
        cnt = 0
        for t in itertools.product(range(-r, r + 1), repeat=2 * N):
            one(P(list(t[:N])), P(list(t[N:])), N, q, stats, "exh", None); cnt += 1
        d = {k: v for k, v in stats.items() if not k.startswith("worst")}
        d["inputs"] = cnt
        out["N=%d r=%d q=%d" % (N, r, q)] = d
print(json.dumps(out, indent=1, sort_keys=True))
