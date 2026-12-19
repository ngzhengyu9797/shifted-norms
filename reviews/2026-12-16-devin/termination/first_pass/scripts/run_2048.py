"""Q2/Q4 at N = 2048, q = 16760833: measured bit lengths vs the proved bounds (one repo fixture + two |coeff|<=1024 inputs)."""
import json, math, random, sys, time
from collections import Counter
from flint import fmpz_poly as P
import lift, mine
from run_small import one
from bounds import log2_master, master_int

N, q = 2048, 16760833
row = next(r for r in lift.fixtures() if r[0] == "norm_pass")
rng = random.Random(2048)
cases = [("repo fixture norm_pass seed=%s pos=%s" % (row[1], row[2]), row[3], row[4]),
         ("uniform [-1024,1024]", P([rng.randint(-1024, 1024) for _ in range(N)]), P([rng.randint(-1024, 1024) for _ in range(N)])),
         ("signs +-1024", P([rng.choice((-1024, 1024)) for _ in range(N)]), P([rng.choice((-1024, 1024)) for _ in range(N)]))]
print("generic bound for |coeff|<=1024: log2 master <= %.1f bits" % log2_master(N, q, 1024))
for name, f, g in cases:
    stats = Counter(); stats["max_ratio_bits_vs_master"] = 0.0; stats["max_tries_over_n-1"] = 0.0
    table = {}
    t0 = time.process_time()
    one(f, g, N, q, stats, "random-" + name, table, check_unit=False)
    t1 = time.process_time()
    r = table[(N, "random-" + name)]
    per = {}
    for (kind, n), v in sorted(mine.R.mx.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        per.setdefault(kind, {})[n] = v.bit_length()
    S1 = 0.5 * math.log2(sum(abs(int(x)) for x in f.coeffs()) ** 2 + sum(abs(int(x)) for x in g.coeffs()) ** 2)
    print("case:", name, "| log2 S1 = %.3f" % S1)
    print("level n | f_n,g_n meas/bound | reduced F,G meas/bound | lifted F,G meas/bound | z meas/bound | numerator meas/bound   (bits; bound = a-priori, from input 1-norms only)")
    n = 1
    while n <= N:
        ls = (N // n) * S1
        red_b = math.log2(q) + ls if n == 1 else max(math.log2(q) + (n - 1) * ls, math.log2(n / 2) + ls) + 1
        cells = ["%d/%d" % (per["f_n"][n], math.ceil(ls)), "%d/%d" % (per["FG_red"][n], math.ceil(red_b))]
        if n >= 2:
            lift_b = math.log2(q) + 3 * ls if n == 2 else math.log2(q + n / 4) + (n - 1) * ls
            cells += ["%d/%d" % (per["FG_lift"][n], math.ceil(lift_b)), "%d/%d" % (per["z"][n], math.ceil(2 * n * ls)),
                      "%d/%d" % (per["num"][n], math.ceil(lift_b + (2 * n - 1) * ls))]
        print(n, "|", " | ".join(cells))
        n *= 2
    print(json.dumps(dict(case=name, max_abs_coeff_input=max(abs(int(x)) for x in f.coeffs() + g.coeffs()),
                          d=None, cpu_s=round(t1 - t0, 1), master_bits_this_input=master_int(N, q, f.coeffs(), g.coeffs()).bit_length(),
                          max_bits_any=r["max_bits_any"], max_bits_final_FG=r["max_bits_final_FG"], max_bits_z_top=r["max_bits_z"],
                          stats={k: v for k, v in stats.items()},
                          bits_by_kind_and_level={k: per[k] for k in sorted(per)}), default=str))
    print()
    sys.stdout.flush()
