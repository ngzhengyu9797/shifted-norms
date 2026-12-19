"""Does the scaled output depend on which Bezout pair the base case returns?  Prediction (proved in SECOND_PASS.md):
independent whenever (f,g) = R (the unit ideal), may differ otherwise.  Exhaustive N=2 in [-2,2], N=4 in [-1,1]."""
import itertools, json, sys
sys.dont_write_bytecode = True
from collections import Counter
from flint import fmpz_poly as P
import audit_tower as T
from campaign import unit_ideal

c = Counter()
example = None
for N, rng_ in ((2, range(-2, 3)), (4, range(-1, 2))):
    vecs = [P(list(x)) for x in itertools.product(rng_, repeat=N)]
    for f in vecs:
        for g in vecs:
            if f == 0 and g == 0:
                continue
            ref = T.run(N, 1, f, g, compare=True)
            unit = unit_ideal(f, g, N)
            for k in (1, -1, 7, 10 ** 30 + 1):
                def bez(a, b, k=k):
                    d, u, v = T.gmp_bez(a, b)
                    return d, u + k * (b // d), v - k * (a // d)
                A = T.run(N, 1, f, g, bez, compare=False)
                same = (A.F, A.G) == (ref.F, ref.G)
                c["N=%d unit=%s same_output=%s" % (N, unit, same)] += 1
                if unit:
                    assert same
                if not same and example is None:
                    example = dict(N=N, f=T.co(f, N), g=T.co(g, N), q=1, k=k, d=ref.d, F_gmp=T.co(ref.F, N), G_gmp=T.co(ref.G, N),
                                   F_alt=T.co(A.F, N), G_alt=T.co(A.G, N))
print(json.dumps(c, sort_keys=True, indent=1))
print("first differing example:", json.dumps(example))
