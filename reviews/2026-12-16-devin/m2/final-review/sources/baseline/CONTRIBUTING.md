# How to review this draft

The most helpful feedback is a specific mathematical correction or a precise earlier reference. State the commit, file, formula or test, the hypotheses in force and the smallest example needed to reproduce a disagreement. Include only public synthetic inputs.

## Review questions

1. **Ideal index.** Derive the valuation of the shifted gcd at each rational prime, including the ramified prime. Check how the sharpness example enforces global coprimality. Compare with known fixed-divisor results.
2. **Correction.** Starting with determinant $qd$, derive the modular certificate and verify the exact division over composite moduli. Check ties at the lower endpoint and the need for odd $d$. Distinguish a short-list failure from a proof of impossibility.
3. **Probability.** State the sampling law and conditional denominator before calculating. Audit the choice of witnesses at different primes, residue-size budget, parity factor and the irregular-prime estimate. Keep the original filter separate.
4. **Computation.** Reproduce the numerical tables using independent code or a new synthetic input. If benchmarking, keep verification settings and input pairs fixed and report the CPU, operating system, versions and repetition counts.
5. **Priority.** Supply a stable link, precise result and an explanation of whether its hypotheses and conclusion coincide. A similar example, an exact identity and a method for solving the equation are different contributions.

Run `python verify.py --extended` with the [documented environment](REPRODUCING.md) for code edits. Preserve the original input selections and output records. Add a separately labelled result when changing a selection rule or proving a new claim.

Please disclose any prior exposure to expected answers and the role of automated assistance in a review. No human endorsement is implied by the checks included here.
