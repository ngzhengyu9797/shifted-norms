"""Random search (N=4,8): unit ideal (f,g)=R with d>1 -- does the scaled output depend on the Bezout pair?"""
import json, random, sys
sys.dont_write_bytecode = True
from collections import Counter
from flint import fmpz_poly as P
import audit_tower as T
from campaign import unit_ideal
rng = random.Random(7); c = Counter(); ex = None
cases = [(4, P([-2, 1]), P([0, 0, 1, 9]))]
for N in (4, 8):
    for _ in range(4000):
        cases.append((N, P([rng.randint(-3, 3) for _ in range(N)]), P([rng.randint(-3, 3) for _ in range(N)])))
for N, f, g in cases:
    if f == 0 and g == 0: continue
    ref = T.run(N, 1, f, g, compare=False)
    if ref.d == 1 or not unit_ideal(f, g, N): continue
    for k in (1, -1, 7):
        def bez(a, b, k=k):
            d, u, v = T.gmp_bez(a, b)
            return d, u + k * (b // d), v - k * (a // d)
        A = T.run(N, 1, f, g, bez, compare=False)
        same = (A.F, A.G) == (ref.F, ref.G)
        c["N=%d unit, d>1, same_output=%s" % (N, same)] += 1
        if not same and ex is None:
            ex = dict(N=N, f=T.co(f, N), g=T.co(g, N), d=ref.d, k=k, F_gmp=T.co(ref.F, N), F_alt=T.co(A.F, N))
print(json.dumps(c, sort_keys=True, indent=1)); print("first differing example:", json.dumps(ex))
