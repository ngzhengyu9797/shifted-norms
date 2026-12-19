"""N=2048, q=16760833: the first-pass inputs (repo fixture, uniform [-1024,1024], signs +-1024), checking every
termination.md step estimate and both global bounds exactly; output compared with lift.scaled."""
import json, random, sys, time
sys.dont_write_bytecode = True
from flint import fmpz_poly as P
import lift, audit_tower as T

N, q = 2048, 16760833
row = next(r for r in lift.fixtures() if r[0] == "norm_pass")
rng = random.Random(2048)
cases = [("repo fixture norm_pass seed=%s pos=%s" % (row[1], row[2]), row[3], row[4]),
         ("uniform [-1024,1024]", P([rng.randint(-1024, 1024) for _ in range(N)]), P([rng.randint(-1024, 1024) for _ in range(N)])),
         ("signs +-1024", P([rng.choice((-1024, 1024)) for _ in range(N)]), P([rng.choice((-1024, 1024)) for _ in range(N)]))]
for name, f, g in cases:
    t0 = time.process_time()
    A = T.run(N, q, f, g)
    r = T.report(A)
    r.update(case=name, M_bits=A.M.bit_length(), cpu_s=round(time.process_time() - t0, 1),
             per_kind_max_bits={"%s@%d" % k: v.bit_length() for k, v in sorted(A.kind.items(), key=lambda kv: (kv[0][0], kv[0][1])) if k[1] in (1, 2, 4, 1024, 2048)})
    print(json.dumps(r), flush=True)
