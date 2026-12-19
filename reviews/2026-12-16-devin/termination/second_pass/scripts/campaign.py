"""Second pass campaign: both bounds and every termination.md step estimate, on exhaustive,
random, structured and hill-climbed adversarial inputs; Bezout-representative adversary;
Section 3 correction checks.  Usage: campaign.py [part ...]"""
import itertools, json, math, random, sys
sys.dont_write_bytecode = True
from collections import Counter
from flint import fmpz_poly as P, fmpz_mat
import lift
import audit_tower as T

QS = (1, 2, 3, 17, 12289, 16760833)
worst = {}


def note(tag, A):
    r = T.report(A)
    assert r["ok_mine"] and r["ok_B"] and not r["step_fail"], (tag, r)
    w = worst.setdefault(tag, dict(n=0, ratio_mine=0, ratio_B=0, max_bits=0))
    w["n"] += 1
    for k in ("ratio_mine", "ratio_B", "max_bits"):
        if r[k] > w[k]:
            w[k] = r[k]
            if k == "ratio_mine":
                w["argmax_mine"] = dict(N=A.N, q=A.q, max_bits=r["max_bits"], bound_mine_bits=r["bound_mine_bits"], bound_B_bits=r["bound_B_bits"])
    return r


def gmp_G(f1, g1):
    d, u, v = T.gmp_bez(f1, g1)
    assert u * u + v * v <= f1 * f1 + g1 * g1 and 2 * d * abs(u) <= max(2 * d, abs(g1)) and 2 * d * abs(v) <= max(2 * d, abs(f1))
    return d, u, v


def exhaustive():
    for N, rng_ in ((2, range(-3, 4)), (4, range(-1, 2))):
        vecs = [P(list(c)) for c in itertools.product(rng_, repeat=N)]
        for q in (1, 2, 17):
            for f in vecs:
                for g in vecs:
                    if f == 0 and g == 0:
                        continue
                    note("exhaustive N=%d" % N, T.run(N, q, f, g, gmp_G))


def structured(rng):
    for N in (2, 4, 8, 16, 32):
        for q in QS:
            X = P([0, 1])
            cases = [(P([1]), P([0])), (P([0]), P([1])), (P([0]), P([1024])), (P([1024]), P([1023])),
                     (P([1024] * N), P([1024] * N)), (P([1024] * N), P([-1024] * N)),
                     (P([1, 1]), P([1, 1])), (P([3]), P([3])), (P([1024]), P([0] * (N - 1) + [1024])),
                     (P([1024] + [0] * (N - 2) + [-1024]), P([1024, 1024])),
                     (P([rng.choice((-1024, 1024)) for _ in range(N)]), P([0])),
                     (P([2 * rng.randint(-512, 512) for _ in range(N)]), P([2 * rng.randint(-512, 512) for _ in range(N)]))]
            h = P([rng.randint(-1024, 1024) for _ in range(N)])
            cases += [(h, h), (h, P([0])), (h, T.fold(h * P([1, 1]), N))]
            for f, g in cases:
                f, g = T.fold(f, N), T.fold(g, N)
                if max(map(abs, map(int, list(f.coeffs()) + list(g.coeffs())) or [0])) > 2048:
                    continue
                note("structured", T.run(N, q, f, g, gmp_G))


def randoms(rng):
    for N in (2, 4, 8, 16, 32, 64):
        for q in QS:
            for beta in (1, 2, 7, 1024):
                for _ in range(4 if N < 64 else 1):
                    f = P([rng.randint(-beta, beta) for _ in range(N)])
                    g = P([rng.randint(-beta, beta) for _ in range(N)])
                    if f == 0 and g == 0:
                        continue
                    note("random N=%d" % N, T.run(N, q, f, g, gmp_G))


def climb(rng, N, beta, q, steps):
    def score(f, g):
        A = T.run(N, q, f, g, gmp_G, compare=False)
        return T.report(A)["ratio_mine"], A
    best = None
    for _ in range(3):
        f = [rng.randint(-beta, beta) for _ in range(N)]
        g = [rng.randint(-beta, beta) for _ in range(N)]
        if not any(f + g):
            f[0] = 1
        s, A = score(P(f), P(g))
        for _ in range(steps):
            f2, g2 = f[:], g[:]
            v = f2 if rng.random() < 0.5 else g2
            i = rng.randrange(N)
            v[i] = rng.choice([rng.randint(-beta, beta), -v[i], beta, -beta, 0])
            if not any(f2 + g2):
                continue
            s2, A2 = score(P(f2), P(g2))
            if s2 >= s:
                f, g, s, A = f2, g2, s2, A2
        A = T.run(N, q, P(f), P(g), gmp_G, compare=True)     # re-run with lift.py comparison
        r = note("adversarial N=%d beta=%d" % (N, beta), A)
        if best is None or r["ratio_mine"] > best[0]["ratio_mine"]:
            best = (r, f, g)
    return best


def adversarial(rng):
    out = []
    for N in (2, 4, 8):
        for beta in (1, 3, 1024):
            for q in (1, 16760833):
                r, f, g = climb(rng, N, beta, q, 150 if N < 8 else 60)
                out.append(dict(N=N, beta=beta, q=q, f=f, g=g, max_bits=r["max_bits"], bound_mine_bits=r["bound_mine_bits"],
                                bound_B_bits=r["bound_B_bits"], ratio_mine=r["ratio_mine"], ratio_B=r["ratio_B"]))
    for o in out:
        print("ADV", json.dumps(o))


def bezout_adversary():
    """Any Bezout pair is admissible for the equation; show the base assumption cannot be dropped."""
    for N, f, g in ((2, P([3, 1]), P([1, 2])), (4, P([1, 1, 0, 1]), P([2, -1, 1, 0])), (8, P([1, 0, 1, 1, 0, 0, -1, 1]), P([1, 1, 1, 0, 0, 1, 0, -1]))):
        for k in (0, 10 ** 30, 10 ** 300):
            def bez(a, b, k=k):
                d, u, v = T.gmp_bez(a, b)
                return d, u + k * (b // d), v - k * (a // d)
            A = T.run(N, 12289, f, g, bez, compare=False)
            r = T.report(A)
            # gcdext-free bound (first-pass Lemma 2) on reduced pairs at n >= 2:  |coeff| <= q s^(n-1) + (n/2) s,  s <= S1^(N/n)
            ls = 0.5 * math.log2(A.S1sq)
            lemma2 = all(A.kind[("FG_red", n)].bit_length() - 1 <= math.log2(12289 * 2 ** ((N // n) * (n - 1) * ls) + n / 2 * 2 ** ((N // n) * ls)) + 1e-9
                         for n in (2 ** j for j in range(1, int(math.log2(N)) + 1)))
            same = (A.F, A.G) == lift.scaled(f, g, N, 12289)[:2]
            print("BEZ", json.dumps(dict(N=N, k_bits=k.bit_length(), u_bits=A.u.bit_length(), max_bits=r["max_bits"], final_bits=r["final_bits"],
                                         bound_mine_bits=r["bound_mine_bits"], bound_B_bits=r["bound_B_bits"], ok_mine=r["ok_mine"], ok_B=r["ok_B"],
                                         failed_steps=sorted({s[0] for s in r["step_fail"]}), lemma2_reduced_levels_ok=lemma2,
                                         final_equals_gmp_run=same)))


def unit_ideal(f, g, n):
    rows = []
    for a in (f, g):
        for i in range(n):
            rows.append(T.co(T.fold(a * P([0] * i + [1]), n), n))
    H = fmpz_mat(rows).hnf()
    return [[int(H[i, j]) for j in range(n)] for i in range(n)] == [[int(i == j) for j in range(n)] for i in range(n)]


def correction():
    c = Counter()
    for N, rng_ in ((2, range(-3, 4)), (4, range(-1, 2))):
        vecs = [P(list(x)) for x in itertools.product(rng_, repeat=N)]
        for q in (1, 2, 3):
            for f in vecs:
                for g in vecs:
                    if f == 0 and g == 0:
                        continue
                    F, G, d = lift.scaled(f, g, N, q)
                    ev = lambda a: sum(int(x) for x in a.coeffs())          # a(1); a in (1+X) iff a(1) even
                    assert (d % 2 == 0) == (ev(f) % 2 == 0 and ev(g) % 2 == 0)
                    unit = unit_ideal(f, g, N)
                    cert, _ = lift.certificate(f, g, N, d)
                    if d % 2 == 0:
                        assert cert is None and not unit; c["even d: declined, not unit"] += 1
                        if q % 2:
                            c["even d, odd q (proved unsolvable: q not in (1+X))"] += 1
                        continue
                    assert (cert is not None) == unit; 
                    if cert is None:
                        c["odd d, non-unit: declined"] += 1; continue
                    U, V = lift.finish(f, g, N, q, F, G, d, cert)
                    Acert, Bcert = cert
                    # 'adding' convention with the negated centred representative gives the same pair
                    k2 = lift.red(-(lift.mul(Acert, F, N) + lift.mul(Bcert, G, N)), d)
                    U2, V2 = F + lift.mul(k2, f, N), G + lift.mul(k2, g, N)
                    assert (U2 // d, V2 // d) == (U, V) and not lift.red(U2, d)
                    c["odd d, unit: corrected; adding-convention agrees"] += 1
    # even q: solvable although d even and the step declines
    for N in (2, 4, 8):
        f = g = T.fold(P([1, 1]), N)
        h = P([(-1) ** i for i in range(N)])                     # (1+X) h = 1 - X^N = 2
        assert T.fold(f * h, N) == P([2])
        F, G = P([0]), h
        assert T.fold(f * G - g * F, N) == P([2])
        F2, G2, d = lift.scaled(f, g, N, 2)
        assert d % 2 == 0 and lift.certificate(f, g, N, d)[0] is None
        c["even q=2, f=g=1+X: solvable, step declines (N=%d)" % N] += 1
    print("CORR", json.dumps(c, sort_keys=True, indent=1))


if __name__ == "__main__":
    rng = random.Random(20261216)
    parts = sys.argv[1:] or ["exhaustive", "structured", "random", "adversarial", "bezout", "correction"]
    for p in parts:
        {"exhaustive": exhaustive, "structured": lambda: structured(rng), "random": lambda: randoms(rng),
         "adversarial": lambda: adversarial(rng), "bezout": bezout_adversary, "correction": correction}[p]()
    for k, v in sorted(worst.items()):
        print("WORST", k, json.dumps(v))
