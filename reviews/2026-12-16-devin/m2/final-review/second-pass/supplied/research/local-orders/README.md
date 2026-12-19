# What a square in a norm gcd actually records

**Draft for independent review, 16 December 2026.** These observations grew out of reading the OpenAI manuscripts on Beal's conjecture and spectral heights. The finite check and the proposed counting argument below use elementary local arithmetic. Neither uses Beal's conjecture as an assumption.

## One recorded example

The original public experiment contains a pair at seed 2026121822, position 29, with $N=2048$, $q=16760833$ and

$$
d=\gcd(n(f),n(g))=151019521=12289^2.
$$

Here $n$ is the absolute norm in $\mathbb Z[X]/(X^{2048}+1)$. For $p=12289$, every root of $X^{2048}+1$ mod $p$ is simple, and each defines a separate prime ideal. Lift each root $r$ once to a root $r'$ mod $p^2$. For an input polynomial $h$ that vanishes at $r$, a nonzero digit $h(r')/p\bmod p$ proves valuation exactly one at that ideal.

| Polynomial | Root mod $p$ | Lift mod $p^2$ | First digit after dividing by $p$ |
|---|---:|---:|---:|
| $f$ | 1437 | 14858838 | 1899 |
| $f$ | 6851 | 94300348 | 6791 |
| $g$ | 1495 | 31707115 | 3726 |
| $g$ | 7808 | 67105748 | 76 |

Each side has two distinct places of valuation one. There is no common place, and neither side has valuation two at any of these places. Neither $f+g$ nor $f-g$ vanishes anywhere over this prime. This example separates three questions that can be easy to conflate.

* Does a rational prime divide both norms?
* Does its square divide both norms?
* Does a particular prime ideal occur to order two in one of the polynomials?

For the example the answers are yes, yes and no. A norm aggregates contributions from different places before the integer gcd is taken.

## All selected inputs

[root_check.py](root_check.py) reconstructs the [103 public positions](../../experiments/positions.json) and factors their recorded scalar gcds. For each factor it locates every vanishing residue component on both sides and lifts the corresponding roots. It checks the exponent supplied by the fixture at the listed primes. It does not independently search for omitted rational factors. See [root_output.txt](root_output.txt) and [root_log.json](root_log.json).

| Number of vanishing components of $(f,g)$ above one prime | Pair and prime incidences |
|---|---:|
| (1,1) | 90 |
| (1,2) | 7 |
| (2,1) | 5 |
| (2,2) | 1 |
| (3,1) | 1 |

All 224 nonzero local valuations in the 104 incidences were one. One pair contributes two rational primes. The inputs are selected and support no population inference.

## How far does the observation extend?

The [proposed bound](local-orders.md) treats the ideal rounded-normal law before filtering. It asks a narrow conditional question. Among solvable pairs of $q$-units for which **at least one completely split prime has its square dividing $d$**, how often does any such prime have a local valuation at least two on either side? The proposed upper bound is under 0.30% for both moduli. It depends on the Fourier estimate and exceptional ranges detailed in the note. It has no independent human review.

The [paper comparison](paper-comparison.md) derives a test of the most direct spectral-height approach and explains why the arithmetic of prime powers remains interesting even when that test adds no strength.

## Reproduction

From this directory with assertions enabled, use CPython 3.12 and NumPy 2.3.5 for the public positions. The second computation uses only the standard library.

    python3 -B root_check.py | diff -u root_output.txt -
    python3 -B square_bound.py | diff -u square_output.txt -

The first command rewrites root_log.json and should reproduce it byte for byte. The second evaluates [the inequalities](square_bound.py) using fractions with directed decimal output. A matching calculation checks the arithmetic alone. The [review brief](../REVIEW_BRIEF.md) asks for an independent derivation.
