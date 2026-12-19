"""Q4: non-integer probes T = {0, 1, X, ..., X^{N-2}} (together with n(g)).
(a) all pairwise differences of T have 2-power norm  => T injective mod every
    prime P over an odd p;
(b) residue images of T at every P | p for small odd p (combinatorial check);
(c) random pairs incl. common factors (multiplicities): G_T == [R:(f,g)];
(d) adversarial residue assignments at split / partially split primes;
(e) dropping n(g), or dropping one probe, fails: explicit coprime witnesses."""
import warnings, random, itertools
warnings.filterwarnings("ignore")
import ringlib as r, splitting as s, paricheck as P
from sympy import symbols, Poly
x = symbols('x')
rng = random.Random(4)


def T_of(N, k=None):
    k = N - 2 if k is None else k
    return [[0] * N] + [r.xpow(i, N) for i in range(0, k + 1)]


def is_pow2(n):
    return n > 0 and n & (n - 1) == 0

# (a)
for N in [2, 4, 8, 16, 32, 64]:
    T = T_of(N)
    ok = all(is_pow2(r.norm_tower([a - b for a, b in zip(t, u)]))
             for t, u in itertools.combinations(T, 2))
    print(f"(a) N={N}: |T|={len(T)}, all differences have 2-power norm: {ok}")

# (b)
for N in [4, 8, 16]:
    T = T_of(N)
    worst = None
    for p in r.primes_upto(200)[1:]:
        facs = s.factors_mod_p(N, p)
        for phi in facs:
            imgs = {tuple(s.reduce_mod_prime(t, N, p, phi).all_coeffs()) for t in T}
            if len(imgs) != len(T):
                worst = (p, phi)
    print(f"(b) N={N}: T injective mod every P over odd p<200: {worst is None}")

# (c)
for N, trials in [(2, 3000), (4, 3000), (8, 1500), (16, 300)]:
    T = T_of(N)
    bad = 0
    for i in range(trials):
        f = [rng.randint(-3, 3) for _ in range(N)]
        g = [rng.randint(-3, 3) for _ in range(N)]
        if i % 3 == 1:
            h = [rng.randint(-2, 2) for _ in range(N)]
            f, g = r.mul(f, h), r.mul(g, h)
        if i % 3 == 2:
            h = [rng.randint(-1, 1) for _ in range(N)]; h[0] += rng.choice([2, 3, 5])
            f, g = r.mul(f, r.mul(h, h)), r.mul(g, h)
        if not any(f) and not any(g):
            continue
        idx = r.ideal_index(f, g)
        if i % 50 == 0:
            assert P.pari_index(f, g) == idx
        if r.G_probe(f, g, T) != idx:
            bad += 1
    print(f"(c) N={N}: {trials} random pairs (2/3 with common factors), G_T != index: {bad}")


def build(N, p, facs, es, asg):
    fr, gr = [], []
    for a in asg:
        if a == 'inf':
            fr.append(1); gr.append(0)
        else:
            fr.append(-a); gr.append(1)
    f0 = s.crt_elem(N, p, facs, es, fr); g0 = s.crt_elem(N, p, facs, es, gr)
    return ([c + p * rng.randint(-1, 1) for c in f0], [c + p * rng.randint(-1, 1) for c in g0])


def texpr(t):
    return sum(c * x ** i for i, c in enumerate(t))

# (d)
for N in [2, 4, 8]:
    T = T_of(N)
    choices = ['inf'] + [texpr(t) for t in T]
    tested = bad = 0
    for p in [q for q in r.primes_upto(120)[1:]][:12] + [next(q for q in r.primes_upto(10**4) if q % (2*N) == 1)]:
        facs = s.factors_mod_p(N, p); es = s.idempotents(N, p, facs)
        for _ in range(40):
            asg = [rng.choice(choices) for _ in facs]
            f, g = build(N, p, facs, es, asg)
            if rng.random() < .5:
                h = [rng.randint(-2, 2) for _ in range(N)]
                if any(h): f, g = r.mul(f, h), r.mul(g, h)
            idx = r.ideal_index(f, g); tested += 1
            if r.G_probe(f, g, T) != idx: bad += 1
    print(f"(d) N={N}: {tested} adversarial pairs (bad points at images of T), G_T != index: {bad}")

# (e)
for N in [2, 4, 8]:
    p = next(q for q in r.primes_upto(10**4) if q % (2*N) == 1)
    facs = s.factors_mod_p(N, p); es = s.idempotents(N, p, facs)
    T = T_of(N)
    for label, asg, probes, use_g in [
            ("T without n(g)", [texpr(t) for t in T], T, False),
            ("T minus X^{N-2}, with n(g)", ['inf'] + [texpr(t) for t in T[:-1]], T[:-1], True)]:
        for _ in range(500):
            f, g = build(N, p, facs, es, asg)
            if r.ideal_index(f, g) == 1:
                break
        G = r.G_probe(f, g, probes) if use_g else r.G_probe_nog(f, g, probes)
        print(f"(e) N={N} p={p} {label}: f={f} g={g} index={r.ideal_index(f,g)} "
              f"(PARI {P.pari_index(f,g)}) G={G}")
