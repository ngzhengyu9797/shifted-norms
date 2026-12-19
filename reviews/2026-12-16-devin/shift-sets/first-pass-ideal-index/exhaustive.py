"""Exhaustive boxes: every pair (f,g) != (0,0) with coefficients in [-B,B].
For each pair compute idx = [R:(f,g)] (own HNF) and the norms n(g), n(f+ag)
for a in a window.  For every probe set A in a family check
  (i)  idx | G_A always,
  (ii) G_A == idx whenever the criterion says A is good,
  (iii) every prime dividing G_A/idx is a deficient prime of A
        (|A mod p| < g_p) -- the local statement behind the theorem.
Also counts failures among coprime pairs (Q2)."""
import itertools, sys, json, random
from math import gcd
from functools import reduce
import ringlib as r

def run(N, B, fam, window, pari_sample=0):
    rng = random.Random(1)
    coeffs = range(-B, B + 1)
    res = {A: dict(fail=0, fail_coprime=0) for A in fam}
    good = {A: r.is_good(A, N) for A in fam}
    viol = 0; pairs = 0; nonprime_def = 0
    for f in itertools.product(coeffs, repeat=N):
        for g in itertools.product(coeffs, repeat=N):
            if not any(f) and not any(g):
                continue
            pairs += 1
            f_, g_ = list(f), list(g)
            idx = r.ideal_index(f_, g_)
            ng = r.norm_tower(g_)
            nv = {a: r.norm_tower([fi + a * gi for fi, gi in zip(f_, g_)]) for a in window}
            if pari_sample and rng.random() < pari_sample:
                import paricheck as P
                assert P.pari_index(f_, g_) == idx
            for A in fam:
                G = reduce(gcd, [nv[a] for a in A], ng)
                if G % idx:
                    viol += 1
                if G != idx:
                    res[A]['fail'] += 1
                    if idx == 1:
                        res[A]['fail_coprime'] += 1
                    if good[A]:
                        viol += 1
                    for p in r.factor_int(G // idx):
                        if r.residues_mod(A, p) >= r.g_order(p, N):
                            nonprime_def += 1
    return pairs, viol, nonprime_def, res, good

if __name__ == "__main__":
    which = sys.argv[1]
    out = {}
    if which == "N2":
        fam = [(0,)] + [(0, b) for b in range(1, 21)] + [(0, 1, 2), (0, 5, 10), (0, 13, 26)]
        pairs, viol, nd, res, good = run(2, 6, fam, range(0, 27), pari_sample=0.002)
    elif which == "N4a":
        fam = [(0,) + c for c in itertools.combinations(range(1, 13), 3)] + \
              [(0, 1, 2), (0, 1, -1), (-1, 0, 1, 2), (0, 2, 4), (0, 1, 2, 3, 4)]
        pairs, viol, nd, res, good = run(4, 1, fam, range(-1, 13), pari_sample=0.01)
    elif which == "N4b":
        fam = [(0, 1, 2, 3), (-1, 0, 1, 2), (0, 1, -1), (0, 1, 2), (0, 2, 4, 6), (0, 3, 6, 9),
               (0, 1, 3, 7), (0, 5, 10, 15), (0, 1, 2, 18)]
        pairs, viol, nd, res, good = run(4, 2, fam, range(-1, 19), pari_sample=0.0005)
    print(f"{which}: pairs={pairs} violations_of_theorem={viol} "
          f"failure_primes_not_deficient={nd}")
    for A in res:
        if not good[A] or res[A]['fail']:
            print(f"  A={A} predicted={'good' if good[A] else 'BAD'} "
                  f"deficient={r.deficient_primes(A, 4 if which!='N2' else 2)} "
                  f"fail={res[A]['fail']} fail_coprime={res[A]['fail_coprime']}")
    ng = sum(good.values())
    print(f"  {ng} sets predicted good, all with fail=0" if all(res[A]['fail'] == 0 for A in res if good[A]) else "  GOOD SET FAILED")
