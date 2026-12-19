"""Check the closed form for g_p (number of primes above p) against
(a) N / ord_{2N}(p) and (b) the number of irreducible factors of X^N+1 mod p."""
import warnings; warnings.filterwarnings("ignore")
import ringlib as r, splitting as s
bad = 0; n1 = n2 = 0
for N in [2, 4, 8, 16, 32, 64, 128]:
    for p in r.primes_upto(5000)[1:]:
        n1 += 1
        if r.g_formula(p, N) != r.g_order(p, N):
            bad += 1; print("formula/order mismatch", N, p)
        assert r.g_order(p, N) < p and r.g_order(p, N) <= N
        if N <= 32 and p < 400:
            n2 += 1
            if len(s.factors_mod_p(N, p)) != r.g_order(p, N):
                bad += 1; print("factor-count mismatch", N, p)
print(f"closed form vs N/ord: {n1} (N,p) cases; vs factorisation: {n2} cases; mismatches: {bad}")
print("also asserted g_p < p and g_p <= N in all cases")
for N in [2, 4, 8, 16]:
    print(N, {p: r.g_order(p, N) for p in r.primes_upto(60)})
