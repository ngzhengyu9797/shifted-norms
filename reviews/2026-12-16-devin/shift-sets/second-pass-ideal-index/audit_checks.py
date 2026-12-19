"""Second-pass checks of shift-sets.md (own code from the first pass + PARI).
Run with SYMPY_GROUND_TYPES=python (python-flint, needed by check_shifts.py, breaks
sympy's modular factor sorting otherwise).
(A) 2=>3 construction exactly as written in shift-sets.md.
(B) r_p formula, the 2-adic inequality, 2 r_p <= p+1, r_p <= min(p,N).
(C) finite-test form of condition 3.
(D) variant without n(g): criterion |A mod p| >= r_p + 1 (exhaustive small boxes).
(E) monomial probes: multiplicities, and dropping n(g) / one probe."""
import warnings, itertools, random
warnings.filterwarnings("ignore")
from math import gcd
from functools import reduce
import ringlib as r, splitting as s, paricheck as P
rng = random.Random(20261216)


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k


# ---------- (A)
def prime_ideals_dividing(g, N):
    """[(q, phi)] for all prime ideals (q, phi) containing g; q odd or 2."""
    out = []
    for q in [int(q) for q in P.pari.factor(r.norm_tower(g))[0]]:
        if q == 2:
            out.append((2, None))
            continue
        for phi in s.factors_mod_p(N, q):
            if s.reduce_mod_prime(g, N, q, phi).is_zero:
                out.append((q, phi))
    return out


def crt_int(res_mod):
    """coefficientwise CRT of [(vec, modulus)] with pairwise coprime moduli."""
    M = 1; cur = None
    for vec, m in res_mod:
        if cur is None:
            cur, M = [c % m for c in vec], m
            continue
        t = pow(M, -1, m)
        cur = [(c + M * (((d - c) * t) % m)) % (M * m) for c, d in zip(cur, vec)]
        M *= m
    return cur, M


def construct(N, p, A):
    """shift-sets.md, 2 => 3, literally."""
    facs = s.factors_mod_p(N, p); es = s.idempotents(N, p, facs)
    classes = sorted({a % p for a in A}); sA = len(classes)
    assert sA < len(facs)
    # g: zero at P_0, one at all other places over p
    g = s.crt_elem(N, p, facs, es, [0] + [1] * (len(facs) - 1))
    assert any(g)
    # f: -a_i at P_i (1<=i<=s), one at every prime ideal dividing (g)
    # (P_0 divides (g); remaining places over p, if any, are unconstrained: take 1)
    f_p = s.crt_elem(N, p, facs, es, [1] + [-a for a in classes] + [1] * (len(facs) - 1 - sA))
    parts = [(f_p, p)]
    for q in sorted({q for q, _ in prime_ideals_dividing(g, N) if q != p}):
        parts.append(([1] + [0] * (N - 1), q))   # f = 1 mod qR  (so 1 at every prime over q)
    f, _ = crt_int(parts)
    return f, g


tot = 0
for N, plist, trials in [(2, [5, 13, 17, 29], 40), (4, [3, 5, 7, 11, 13, 17, 41], 40), (8, [3, 5, 7, 17, 31, 97], 12), (16, [3, 7, 31, 97], 3)]:
    for p in plist:
        rp = r.g_order(p, N)
        if rp < 2:
            continue
        for _ in range(trials):
            sA = rng.randint(1, min(rp - 1, p))
            cl = rng.sample(range(p), sA)
            A = sorted({c + p * rng.randint(-3, 3) for c in cl} | {rng.choice(cl) + p * rng.randint(-5, 5) for _ in range(3)})
            f, g = construct(N, p, A)
            idx = r.ideal_index(f, g); G = r.G_probe(f, g, A)
            assert idx == 1 and G % p == 0, (N, p, A, f, g, idx, G)
            if tot % 25 == 0:
                assert P.pari_index(f, g) == 1
            tot += 1
print(f"(A) shift-sets 2=>3 construction: {tot} cases over N=2,4,8,16; always (f,g)=R (own HNF, PARI spot checks) and p | G_A: OK")

# ---------- (B)
cnt = 0; tight = set()
for k in range(2, 14):                      # 2N = 2^k, N = 2..4096
    N = 2 ** (k - 1)
    for p in r.primes_upto(20000)[1:]:
        d = r.mult_order(p, 2 * N); rp = N // d
        if d == 1:
            assert p >= 2 * N + 1 and rp == N
        else:
            j = v2(d); assert d == 2 ** j and j >= 1
            # exact lifting formula for j >= 1 and the inequality used in shift-sets.md
            assert v2(p ** d - 1) == v2(p - 1) + v2(p + 1) + j - 1
            assert k <= max(v2(p - 1), v2(p + 1)) + j
        assert 2 * rp <= p + 1 and rp <= min(p, N)
        assert rp == min(N // 2, 2 ** (v2(p + 1) - 1)) if p % 4 == 3 else rp == min(N, 2 ** (v2(p - 1) - 1))
        if 2 * rp == p + 1:
            tight.add(p)
        cnt += 1
print(f"(B) r_p checks: {cnt} (N,p) pairs, N=2..4096, odd p<20000: lifting formula, k<=max(v2(p-1),v2(p+1))+j, 2r_p<=p+1, r_p<=min(p,N): OK")
print("    primes where 2 r_p = p+1 is attained for some N in range:", sorted(tight))

# ---------- (C)
def finite_test(A, N):
    A = sorted(set(A))
    if len(A) < N:
        return False
    D = A[-1] - A[0]
    return all(r.residues_mod(A, p) >= r.g_order(p, N) for p in r.primes_upto(max(D, 2))[1:])


def brute_test(A, N, bound=4000):
    A = sorted(set(A))
    return all(r.residues_mod(A, p) >= r.g_order(p, N) for p in r.primes_upto(bound))


c = 0
for N in [2, 4, 8]:
    for _ in range(3000):
        A = [rng.randint(-40, 40) for _ in range(rng.randint(1, N + 3))]
        assert finite_test(A, N) == brute_test(A, N) == r.is_good(A, N), (A, N)
        c += 1
print(f"(C) finite test (|A|>=N and odd primes p <= diam(A)) agrees with all primes < 4000 and with first-pass is_good: {c} random lists: OK")

# ---------- (D) no n(g)
def crit_nog(A, N):
    A = sorted(set(A)); D = A[-1] - A[0]
    if len(A) < N + 1:
        return False
    return all(r.residues_mod(A, p) >= r.g_order(p, N) + 1 for p in r.primes_upto(max(D, 2)))


def box(N, B):
    return [list(t) for t in itertools.product(range(-B, B + 1), repeat=N)]


for N, B, lists in [(2, 5, [list(c) for k in (2, 3, 4) for c in itertools.combinations(range(0, 7), k)]),
                    (4, 1, [list(c) for k in (4, 5, 6) for c in itertools.combinations(range(0, 8), k)][::3])]:
    vecs = box(N, B)
    nrm = {}
    data = []
    for f in vecs:
        for g in vecs:
            if any(f) or any(g):
                data.append((f, g, r.ideal_index(f, g)))
    viol_good = 0; bad_seen = 0; bad_total = 0; good_total = 0
    for A in lists:
        pred = crit_nog(A, N)
        fail = cop_fail = 0
        for f, g, idx in data:
            G = r.G_probe_nog(f, g, A)
            if G != idx:
                fail += 1
                cop_fail += idx == 1
        if pred:
            good_total += 1; viol_good += fail > 0
        else:
            bad_total += 1; bad_seen += fail > 0
    print(f"(D) N={N}, coeffs in [-{B},{B}] ({len(data)} pairs), {len(lists)} lists, gcd WITHOUT n(g): "
          f"predicted good {good_total}, of which violated {viol_good}; predicted bad {bad_total}, of which a failure appears in the box {bad_seen}")

# explicit: N consecutive integers are not enough without n(g); N+1 are
print("(D) N=2, A={0,1}: search for coprime witness without n(g):")
found = None
for f in box(2, 5):
    for g in box(2, 5):
        if (any(f) or any(g)) and r.ideal_index(f, g) == 1 and r.G_probe_nog(f, g, [0, 1]) != 1:
            found = (f, g, r.G_probe_nog(f, g, [0, 1])); break
    if found:
        break
print("    witness (f,g,gcd(n(f),n(f+g))) =", found, " G with n(g):", r.G_probe(found[0], found[1], [0, 1]))

# ---------- (E) monomial probes
def T_of(N):
    return [[0] * N] + [r.xpow(i, N) for i in range(N - 1)]


for N, trials in [(2, 2000), (4, 2000), (8, 800), (16, 150)]:
    T = T_of(N); bad = 0; mult = 0
    for i in range(trials):
        f = [rng.randint(-3, 3) for _ in range(N)]; g = [rng.randint(-3, 3) for _ in range(N)]
        if i % 2:
            h = [rng.randint(-1, 1) for _ in range(N)]; h[0] += rng.choice([2, 3, 5])
            f, g = r.mul(f, r.mul(h, h)), r.mul(g, h)
        if not any(f) and not any(g):
            continue
        idx = r.ideal_index(f, g)
        mult += any(e > 1 for e in dict(r.factor_int(idx)).values()) if idx > 1 else 0
        bad += r.G_probe(f, g, T) != idx
    print(f"(E) N={N}: monomial probes + n(g) vs own HNF index on {trials} random pairs ({mult} with a repeated prime factor in the index): mismatches {bad}")
