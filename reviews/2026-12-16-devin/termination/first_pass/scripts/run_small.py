"""Q1-Q4 numerical checks at small degrees against the repo's lift.py and the bounds of FIRST_PASS.md."""
import math, sys, json, random
sys.dont_write_bytecode = True
from pathlib import Path
sys.path.insert(0, str(Path.home() / "repos/shifted-norms/experiments/correction"))
import lift                                  # repo code at 9917e68 (unmodified)
import mine
from bounds import master_int, log2_S, lse2
from flint import fmpz_poly as P, fmpz_mat

TOL = 1e-6   # float slack (bits) for the level-wise (embedding) comparisons


def rows(v, n):
    v = list(v) + [0] * (n - len(v)); out = []
    for _ in range(n):
        out.append(list(v)); v = [-v[-1]] + v[:-1]
    return out


def unit_ideal(f, g, n):
    H = fmpz_mat(rows(mine.coeffs(f, n), n) + rows(mine.coeffs(g, n), n)).hnf()
    return all(H[i, i] == 1 for i in range(n))


def bits(x):
    return math.log2(x) if x > 0 else -math.inf


def one(f, g, N, q, stats, cat=None, table=None, check_unit=True):
    mine.R = mine.Rec(); mine.LEVELS.clear()
    if not any(f.coeffs()) and not any(g.coeffs()):
        for impl in (lift.scaled, mine.solve):
            try:
                impl(f, g, N, q); raise AssertionError("no error on (0,0)")
            except ValueError:
                pass
        stats["zero_pair_raises"] += 1
        return
    F, G, d = lift.scaled(f, g, N, q)
    F2, G2, d2 = mine.solve(f, g, N, q)
    assert (F, G, d) == (F2, G2, d2), "reimplementation differs from lift.py"
    nf = abs(int(lift.normdown(f, 2)[0])) if N == 2 else None
    # --- Q1: rounding counts
    assert mine.R.reduce_calls == int(math.log2(N)) and mine.R.rounds == 2 * N - 2
    # --- Q2: master bound (exact integers, rigorous S1)
    M = master_int(N, q, f.coeffs(), g.coeffs())
    big = max(mine.R.mx.values())
    assert big <= M, ("MASTER VIOLATED", big, M)
    stats["max_ratio_bits_vs_master"] = max(stats["max_ratio_bits_vs_master"], bits(big) / math.log2(M))
    if table is not None:
        row = table.setdefault((N, cat), dict(count=0, max_bits_any=0, max_bits_final_FG=0, max_bits_z=0, master_bits_min=10**9, ratio_max=0.0))
        row["count"] += 1
        row["max_bits_any"] = max(row["max_bits_any"], big.bit_length())
        row["max_bits_final_FG"] = max(row["max_bits_final_FG"], mine.R.mx[("FG_red", N)].bit_length())
        row["max_bits_z"] = max(row["max_bits_z"], mine.R.mx[("z", N)].bit_length())
        row["master_bits_min"] = min(row["master_bits_min"], M.bit_length())
        row["ratio_max"] = round(max(row["ratio_max"], big.bit_length() / M.bit_length()), 4)
    # --- Q2: level-wise bounds with measured S_n (float)
    L = mine.LEVELS; mx = mine.R.mx
    LS = math.log2(math.sqrt(sum(abs(int(x)) for x in f.coeffs())**2 + sum(abs(int(x)) for x in g.coeffs())**2))
    SN = log2_S(f.coeffs(), g.coeffs(), N)
    u, v = L[1]["u"], L[1]["v"]
    f1, g1 = int(L[1]["f"][0]), int(L[1]["g"][0])
    # Assumption G (GMP-documented normalisation of gcdext), used only for level 1 and the level-2 lift
    assert d == math.gcd(f1, g1) > 0 and u * f1 + v * g1 == d
    assert 2 * d * abs(u) <= max(2 * d, abs(g1)) and 2 * d * abs(v) <= max(2 * d, abs(f1))
    assert u * u + v * v <= f1 * f1 + g1 * g1
    stats["gcdext_normalised"] += 1
    Eb = {1: bits(q * q * (u * u + v * v)) if (u or v) else -math.inf}
    n = 2
    worst = stats.setdefault("worst_slack_bits[%s]" % ("random" if cat.startswith("random") else "special"), {})
    def chk(kind, meas, bnd):
        if meas == -math.inf: return
        assert meas <= bnd + TOL, (kind, n, meas, bnd)
        worst[kind] = min(worst.get(kind, math.inf), bnd - meas)
    while n <= N:
        Sn = log2_S(L[n]["f"].coeffs(), L[n]["g"].coeffs(), n)
        assert Sn <= (N // n) * SN + TOL
        Eb[n] = lse2(2 * math.log2(n / 2) + 2 * Sn, 2 * math.log2(q) + 2 * (n - 1) * Sn)
        Ep = Eb[n // 2] + 2 * Sn
        Emeas = 2 * log2_S(L[n]["F"].coeffs(), L[n]["G"].coeffs(), n)
        chk("E_n (reduced, per embedding)", Emeas, Eb[n])
        chk("E'_n (lifted, per embedding)", 2 * log2_S(L[n]["Fl"].coeffs(), L[n]["Gl"].coeffs(), n), Ep)
        chk("f_n,g_n coeff", bits(mx[("f_n", n)]), Sn)
        chk("F_n,G_n reduced coeff", bits(mx[("FG_red", n)]), Eb[n] / 2)
        chk("F,G lifted coeff", bits(mx[("FG_lift", n)]), Ep / 2)
        chk("D coeff", bits(mx[("D", n)]), 2 * Sn)
        chk("A coeff", bits(mx[("A", n)]), Ep / 2 + Sn)
        chk("B=adj(D)/C coeff", bits(mx[("B", n)]), 2 * (n - 1) * Sn)
        chk("z denominator", bits(mx[("z", n)]), 2 * n * Sn)
        chk("numerator A*B", bits(mx[("num", n)]), Ep / 2 + (2 * n - 1) * Sn)
        chk("b multiplier", bits(mx[("b", n)]), math.log2(2 ** (Ep / 2 + (n - 1) * Sn) + 0.5) if Ep / 2 + (n - 1) * Sn < 1000 else Ep / 2 + (n - 1) * Sn + 1e-9)
        n *= 2
    chk("d", bits(mx[("d", 1)]), N * SN)
    for (kind, m), val in mx.items():
        if kind in ("adj_y", "adj_z", "adj_c", "norm"):
            chk("adj/norm internals (all sublevels)", bits(val), 2 * N * SN)
    stats["final_F_bits_max"] = max(stats.get("final_F_bits_max", 0), mx[("FG_red", N)].bit_length())
    # --- Q3: certificate / correction
    unit = unit_ideal(f, g, N) if check_unit else None
    c, t = lift.certificate(f, g, N, d)
    c2, t2 = mine.cert(f, g, N, d)
    assert (c is None) == (c2 is None) and t == t2 and (c is None or c == c2)
    if d % 2 == 0:
        assert c is None and unit is not True; stats["even_d_no_cert(and_not_unit)"] += 1
        return
    assert unit is None or (c is not None) == unit, "certificate success != unit ideal"
    if c is None:
        stats["odd_d_nonunit_no_cert"] += 1; return
    assert t <= N - 1
    stats["max_tries_over_n-1"] = max(stats["max_tries_over_n-1"], t / (N - 1) if N > 1 else 0)
    U, V = lift.finish(f, g, N, q, F, G, d, c)
    U2, V2, inside = mine.divide(f, g, N, q, F, G, d, c2)
    assert (U, V) == (U2, V2) and inside
    assert max(mine.R.mx.values()) <= M, "MASTER VIOLATED in correction"
    stats["correction_checked_vs_master"] += 1
    stats["odd_d_unit_corrected"] += 1
    if d > 1:  # perturb one coefficient of k by +-d: interval must fail (uniqueness)
        for s in (d, -d):
            _, _, ins = mine.divide(f, g, N, q, F, G, d, c2, k_override=lambda k: k + s)
            assert not ins
        stats["noncentered_rep_fails"] += 1


def inputs(seed):
    rng = random.Random(seed)
    for N in (2, 4, 8, 16, 32, 64):
        for q in (1, 2, 3, 12289, 16760833):
            yield "special", N, q, P([1]), P([])
            yield "special", N, q, P([]), P([0, 1])
            yield "special", N, q, P([1, 1]), P([1, 1])     # both in (1+X): d even
            yield "special", N, q, P([3]), P([0, 3])        # proper odd ideal
            yield "special", N, q, P([2, 1]), P([2, 1])     # f = g
            for beta in (1, 2, 7, 1024):
                for _ in range(6 if N <= 16 else 2):
                    f = P([rng.randint(-beta, beta) for _ in range(N)])
                    g = P([rng.randint(-beta, beta) for _ in range(N)])
                    yield "random b=%d" % beta, N, q, f, g
                f = P([rng.choice((-beta, beta)) for _ in range(N)])
                g = P([rng.choice((-beta, beta)) for _ in range(N)])
                yield "signs b=%d" % beta, N, q, f, g


if __name__ == "__main__":
    from collections import Counter
    stats = Counter(); stats["max_ratio_bits_vs_master"] = 0.0; stats["max_tries_over_n-1"] = 0.0
    count = 0
    table = {}
    for cat, N, q, f, g in inputs(20261216):
        one(f, g, N, q, stats, cat, table); count += 1
    stats = dict(stats)
    stats["inputs"] = count
    print("N | category | count | max bits any integer | max bits final F,G | max bits z (top) | master bound bits (min over inputs) | max ratio")
    for (N, cat), r in sorted(table.items()):
        print(N, "|", cat, "|", r["count"], "|", r["max_bits_any"], "|", r["max_bits_final_FG"], "|", r["max_bits_z"], "|", r["master_bits_min"], "|", r["ratio_max"])
    print(json.dumps(stats, indent=1, sort_keys=True, default=str))
