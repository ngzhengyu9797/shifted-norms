# Independent review assignment

Read only this file from the research branch before freezing the first pass. Please use public inputs only. Keep the repositories, generator, parameters, tags, PRs and workflows unchanged.

## First pass

Use [shifted-norms at 9917e68](https://github.com/ngzhengyu9797/shifted-norms/tree/9917e68d0697fbd77746a21d2d7c385cca7d7511) for the unmodified project and [openai/math at d8a83e9](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676) for family 385. The research branch is only for the second pass.

1. Check the precise Beal statement, the scope of the Lean result, and the projective-line companion's local contact formulas. Is there a legitimate improvement for a shifted norm, index or refusal bound? Derive a concrete specialization or an explicit obstruction. Compare like quantities under the same assumptions.
2. Work in $R=\mathbb Z[X]/(X^{2048}+1)$. Let $D$ be the gcd of the absolute norms of $f,g$. Independently classify the split-prime valuations responsible for square factors of $D$ in the public positions. Distinguish distinct places from higher order at one place. Check individual local orders to the precision required, and report which norm factors were independently verified.
3. Let $q=16760833$ or $8380417$. Each coefficient of $f,g$ is independently drawn by rounding a centered real Gaussian of standard deviation $1.17\sqrt{q/4096}$. Let $U$ require both inputs to be units modulo $q$ with $(f,g)=R$. Let $S$ require some completely split $p$ with $p^2\mid D$. Let $B$ require a prime of this kind with valuation at least two at a single place on at least one side. Bound $\Pr(B\mid U\cap S)$ or identify the obstacle. Justify the joint residue law and all tails. Keep filtered sampling separate.
4. Freeze a written derivation, source list, scripts, outputs and hashes before opening any other file in this directory. State any hints or results seen early. Continue directly to the second pass after freezing.

## Second pass

Read local-orders/ and reproduce its computations. Audit each inequality, including the ideal-character estimate for prime powers, error budgets, conditioning, lower-bound disjointness, and any height normalization. State which claims you confirmed, corrected or could not verify. Compare your own code with the supplied calculations. Check the exact scope of the computed percentages. Classify any claimed gain as derived from a cited theorem, inspired by the paper, or independent.

The prior-audit/ directory supplies additional context for the earlier work. Its independent questions on termination, exact index and short shifts are separate. If a blind review of those is still pending, freeze that work before reading its solutions.

Return a concise report with source paths, theorem numbers, a proof or counterexample per substantive claim, the smallest useful next experiment, and a reproducibility record. Distinguish proof, numerical reproduction and model assumptions. No new security, priority or adoption claim should be inferred from an arithmetic result.
