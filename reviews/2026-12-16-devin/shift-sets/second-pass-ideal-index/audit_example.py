"""Audit of the N=4 example in shift-sets.md: f = X^2-X-1, g = X^2+X-1, A = {0,3,6,9}."""
import warnings; warnings.filterwarnings("ignore")
import ringlib as r, paricheck as P, splitting as s
N = 4
f, g = [-1, -1, 1, 0], [-1, 1, 1, 0]
A = [0, 3, 6, 9]
print("n(g) =", r.norm_tower(g), "(det:", r.norm_det(g), ", PARI:", P.pari_norm(g), ")")
for a in A + [1]:
    h = r.add(f, r.scal(a, g))
    print(f"n(f+{a}g) =", r.norm_tower(h), r.norm_det(h), P.pari_norm(h))
print("index own HNF =", r.ideal_index(f, g), " PARI =", P.pari_index(f, g))
print("G_A =", r.G_probe(f, g, A), " criterion good(A) =", r.is_good(A, N),
      " deficient =", r.deficient_primes(A, N), " r_3 =", r.g_order(3, N))
print("g - f =", r.add(g, r.scal(-1, f)), "(= 2X, not a unit: coprimality is not immediate)")
for phi in s.factors_mod_p(N, 3):
    print("  mod 3, P = (3,", phi.as_expr(), "):  f mod P =", s.reduce_mod_prime(f, N, 3, phi).as_expr(),
          "  g mod P =", s.reduce_mod_prime(g, N, 3, phi).as_expr())
print("split primes p = 1 mod 8 below 200 where A has < 4 classes:",
      [p for p in r.primes_upto(200) if p % 8 == 1 and r.residues_mod(A, p) < 4])
