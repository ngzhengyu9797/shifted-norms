"""Q1/Q2/Q3 constructive check of the criterion
    A good  <=>  |A mod p| >= g_p for every prime p.
For every A in a family:
  * if the criterion says BAD: build, by CRT at a deficient prime p, a pair
    (f,g) with (f,g) = R (index 1 by own HNF AND by PARI) and p | G_A;
  * if it says GOOD: at every prime dividing a difference of A, plus small
    split / partially split primes, enumerate (or sample) assignments of the
    local 'bad point' r_P in P^1(k_P) to the primes P | p, build f,g with
    those residues (optionally times common factors / extra P-powers to create
    multiplicities) and check G_A == [R:(f,g)] exactly.
"""
import warnings, random, itertools, sys, json
warnings.filterwarnings("ignore")
import ringlib as r, splitting as s, paricheck as P
from sympy import symbols
x = symbols('x')
rng = random.Random(20261216)
INF = 'inf'


def build_pair(N, p, assignment, facs, es, lift_noise=1):
    """assignment[i] in {INF} U F_p U (sympy poly residues): the point r_{P_i}.
    r = INF  -> f = 1, g = 0 mod P_i;  r = c -> g = 1, f = -c mod P_i."""
    fr, gr = [], []
    for a in assignment:
        if a == INF:
            fr.append(1); gr.append(0)
        else:
            fr.append(-a); gr.append(1)
    f0 = s.crt_elem(N, p, facs, es, fr)
    g0 = s.crt_elem(N, p, facs, es, gr)
    f = [c + p * rng.randint(-lift_noise, lift_noise) for c in f0]
    g = [c + p * rng.randint(-lift_noise, lift_noise) for c in g0]
    return f, g


def coprime_counterexample(A, N, p):
    facs = s.factors_mod_p(N, p)
    es = s.idempotents(N, p, facs)
    gp = len(facs)
    pts = sorted({a % p for a in A}) + [INF]
    assert len(pts) <= gp
    assignment = pts + [INF] * (gp - len(pts))
    for attempt in range(200):
        f, g = build_pair(N, p, assignment, facs, es, lift_noise=1 + attempt // 20)
        if r.ideal_index(f, g) == 1:
            G = r.G_probe(f, g, sorted(A))
            assert G % p == 0 and G != 1
            assert P.pari_index(f, g) == 1
            return f, g, G
    raise RuntimeError("no coprime lift found")


def relevant_primes(A, N):
    ps = set()
    for a, b in itertools.combinations(sorted(A), 2):
        ps |= set(r.factor_int(b - a))
    for p in r.primes_upto(60)[1:]:
        ps.add(p)
    ps.add(next(q for q in r.primes_upto(10 ** 5) if q % (2 * N) == 1))
    return sorted(q for q in ps if q != 2)


def check_good(A, N, max_assign=60):
    n = 0
    for p in relevant_primes(A, N):
        facs = s.factors_mod_p(N, p)
        es = s.idempotents(N, p, facs)
        gp = len(facs)
        deg = N // gp
        pts = [INF] + list(range(p))
        if (p + 1) ** gp <= max_assign:
            assigns = list(itertools.product(pts, repeat=gp))
        else:
            # adversarial sampling: mostly points from A mod p U {inf}
            Ap = sorted({a % p for a in A}) + [INF]
            assigns = [tuple(rng.choice(Ap) if rng.random() < .85 else rng.choice(pts)
                             for _ in range(gp)) for _ in range(max_assign)]
        if deg > 1:   # also bad points outside P^1(F_p): r = x mod P_i
            assigns.append(tuple(x for _ in range(gp)))
        for asg in assigns:
            f, g = build_pair(N, p, asg, facs, es)
            mode = rng.randrange(4)
            if mode == 1:      # common factor -> multiplicities in the index
                h = [rng.randint(-2, 2) for _ in range(N)]
                if any(h):
                    f, g = r.mul(f, h), r.mul(g, h)
            elif mode == 2:    # unequal valuations at some P | p
                pi = s.crt_elem(N, p, facs, es, [0] + [1] * (gp - 1))
                pi = [c + p * rng.randint(-1, 1) for c in pi]
                f = r.mul(f, r.mul(pi, pi))
                g = r.mul(g, pi)
            elif mode == 3:    # multiply both by p
                f, g = r.scal(p, f), r.scal(p, g)
            idx = r.ideal_index(f, g)
            G = r.G_probe(f, g, sorted(A))
            n += 1
            if G != idx:
                return False, (p, asg, f, g, G, idx), n
            if rng.random() < 0.05:
                assert P.pari_index(f, g) == idx
    return True, None, n


def family(N):
    if N == 2:
        return [(0, b) for b in range(1, 41)] + [(0, 1, 2), (0, 5, 10), (0, 13, 26), (0, 5, 13)]
    if N == 4:
        fam = [(0,) + c for c in itertools.combinations(range(1, 14), 3)]
        return fam + [(0, 1, 2), (0, 1, -1), (0, 3, 6, 9, 12), (0, 17, 34, 51, 52)]
    if N == 8:
        fam = [tuple(range(8)), tuple(range(7)), tuple(range(0, 24, 3)), tuple(range(0, 40, 5)),
               tuple(range(0, 16, 2)), (0, 1, 2, 3, 4, 5, 6, 17), (0, 1, 2, 3, 4, 5, 6, 7 + 17),
               (0, 1, 2, 3, 4, 5, 6, 10), tuple(range(0, 56, 7)), tuple(range(0, 72, 9))]
        for _ in range(60):
            fam.append(tuple(sorted({0} | set(rng.sample(range(1, 60), 7)))))
        return fam
    raise ValueError


if __name__ == "__main__":
    summary = {}
    for N in [2, 4, 8]:
        stats = dict(sets=0, pred_good=0, pred_bad=0, bad_with_coprime_witness=0,
                     good_tested_pairs=0, good_violations=0)
        examples = []
        for A in family(N):
            stats['sets'] += 1
            good = r.is_good(A, N)
            if good:
                stats['pred_good'] += 1
                ok, info, n = check_good(A, N, max_assign=60 if N < 8 else 25)
                stats['good_tested_pairs'] += n
                if not ok:
                    stats['good_violations'] += 1
                    print("VIOLATION", N, A, info)
            else:
                stats['pred_bad'] += 1
                defi = r.deficient_primes(A, N)
                if len(set(A)) < N and not defi:
                    p = next(q for q in r.primes_upto(10 ** 5)
                             if q % (2 * N) == 1 and r.residues_mod(A, q) == len(set(A)))
                else:
                    p = defi[0]
                f, g, G = coprime_counterexample(A, N, p)
                stats['bad_with_coprime_witness'] += 1
                if len(examples) < 6:
                    examples.append(dict(A=A, p=p, g_p=r.g_order(p, N), f=f, g=g, G=G, index=1))
        summary[N] = stats
        print("N =", N, stats)
        for e in examples:
            print("   witness:", e)
        sys.stdout.flush()
    json.dump(summary, open("out_adversarial.json", "w"), indent=1)
