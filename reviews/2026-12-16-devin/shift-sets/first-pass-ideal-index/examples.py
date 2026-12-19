"""Explicit small examples quoted in FIRST_PASS.md (own code + PARI)."""
import ringlib as r, paricheck as P

def show(label, N, f, g, A):
    idx, pidx = r.ideal_index(f, g), P.pari_index(f, g)
    vals = [r.norm_tower(g)] + [r.norm_tower(r.add(f, r.scal(a, g))) for a in A]
    G = r.G_probe(f, g, A)
    print(f"{label}: N={N} f={f} g={g} A={list(A)} good(A)={r.is_good(A, N)} "
          f"deficient={r.deficient_primes(A, N)}\n   n(g), n(f+ag) = {vals}\n   G_A={G} index(own HNF)={idx} index(PARI)={pidx}")

# N=2 (Gaussian integers, X=i): A={0,5} has |A mod 5|=1 < g_5=2
show("E1", 2, [2, 1], [2, -1], (0, 5))
# N=2: {0,9} is good (9=3^2, 3 inert); N-1 = 1 shift {0} fails at p=5
show("E2", 2, [2, 1], [2, -1], (0, 9))
show("E3", 2, [2, 1], [2, -1], (0,))
# N=4: A={0,3,6,9} is injective mod every p = 1 mod 8 but all-zero mod 3, g_3 = 2
# X^4+1 = (X^2+X+2)(X^2+2X+2) mod 3
show("E4", 4, [2, 1, 1, 0], [2, 2, 1, 0], (0, 3, 6, 9))
show("E5", 4, [2, 1, 1, 0], [2, 2, 1, 0], (0, 1, 2, 3))
# N=4: A={0,5,10,15}: 5 = 5 mod 8, g_5 = 2, X^4+1 = (X^2+2)(X^2+3) mod 5
show("E6", 4, [2, 0, 1, 0], [3, 0, 1, 0], (0, 5, 10, 15))
# multiplicity: same pair times (1+X)^3 * 3 -> index 2^3 * 3^4
h = r.mul(r.mul([1, 1, 0, 0], [1, 1, 0, 0]), [3, 3, 0, 0])
show("E7", 4, r.mul([2, 1, 1, 0], h), r.mul([2, 2, 1, 0], h), (0, 1, 2, 3))
show("E8", 4, r.mul([2, 1, 1, 0], h), r.mul([2, 2, 1, 0], h), (0, 3, 6, 9))
