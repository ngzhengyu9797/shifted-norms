# Commands, seeds, versions

Environment: Ubuntu Linux x86_64, 8 cores; Python 3.10.12 (GCC 11.4.0);
numpy 2.2.6, mpmath 1.4.1, gmpy2 2.3.2 (installed, not used), python-flint 0.9.0.
Install: `pip install numpy mpmath python-flint`

| # | command | seed | output file |
|---|---------|------|-------------|
| 1 | `python3 gcd_theorem_check.py` | 20261214 (Python `random.Random`) | `out_gcd_theorem_check.txt` |
| 2 | `python3 bounds.py` | none (deterministic) | `out_bounds.txt` |
| 3 | `OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 python3 sim_local_ntt.py 8380417 2000000 20261214` | 20261214 (`numpy.random.default_rng(seed)`) | `out_sim_local_q8380417.txt` |
| 4 | `OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 python3 sim_local_ntt.py 16760833 2000000 20261214` | 20261214 | `out_sim_local_q16760833.txt` |
| 5 | `python3 sim_exact_norm.py 8380417 1000000 20261214 4` | 20261214; worker w uses `default_rng(SeedSequence([20261214, w]))`, w = 0..3, 250000 pairs each | `out_sim_exact_q8380417.txt` |
| 6 | `python3 sim_exact_norm.py 16760833 1000000 20261214 4` | same | `out_sim_exact_q16760833.txt` |

Sampling in 3–6: `numpy.rint(rng.normal(0.0, sigma, ...))`, `sigma = 1.17*sqrt(q/4096)`; `f` is drawn before `g`.
Runs 3–6 were executed concurrently on the same machine; wall times in the outputs reflect that.
Checksums: `SHA256SUMS` (`sha256sum -c SHA256SUMS`).
