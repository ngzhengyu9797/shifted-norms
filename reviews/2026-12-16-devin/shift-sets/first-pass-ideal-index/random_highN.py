"""Random pairs at N = 8, 16, 32 (own HNF index, PARI subsample) with
common factors to force multiplicities; integer probe sets from the criterion."""
import random
import ringlib as r, paricheck as P
rng = random.Random(77)
for N, trials, B in [(8, 20000, 3), (16, 2000, 2), (32, 200, 1)]:
    fam = [tuple(range(N)), tuple(range(-N // 2, N // 2)), tuple(range(0, 2 * N, 2)),
           tuple(range(0, 3 * N, 3)), tuple(range(N - 1))]
    goods = {A: r.is_good(A, N) for A in fam}
    fails = {A: 0 for A in fam}; npari = 0
    for i in range(trials):
        f = [rng.randint(-B, B) for _ in range(N)]
        g = [rng.randint(-B, B) for _ in range(N)]
        if i % 4 == 1:
            h = [rng.randint(-1, 1) for _ in range(N)]; h[0] += 2
            f, g = r.mul(f, h), r.mul(g, h)
        elif i % 4 == 2:
            c = rng.choice([2, 3, 6, 17])
            f, g = r.scal(c, f), r.scal(c, g)
        elif i % 4 == 3:
            f = r.mul(f, [1, 1] + [0] * (N - 2))   # extra power of the prime over 2
        if not any(f) and not any(g):
            continue
        idx = r.ideal_index(f, g)
        if i % max(1, trials // 100) == 0:
            assert P.pari_index(f, g) == idx; npari += 1
        for A in fam:
            G = r.G_probe(f, g, A)
            assert G % idx == 0
            if G != idx:
                fails[A] += 1
    print(f"N={N}: {trials} random pairs (coeffs in [-{B},{B}], 3/4 with forced common/extra factors), "
          f"{npari} PARI index cross-checks agree")
    for A in fam:
        print(f"   A={A[:4]}...len {len(A)}: criterion={'good' if goods[A] else 'BAD'}  G_A != index in {fails[A]} pairs")
