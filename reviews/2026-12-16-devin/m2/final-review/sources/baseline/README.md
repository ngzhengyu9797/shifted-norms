# Shifted norms and the NTRU equation

**Research draft · 14 December 2026 · Open for independent review**

When a recursive solver rejects two polynomials, can their equation still have an integral solution? This repository studies that question in power-of-two cyclotomic rings. It connects an ideal-index formula, a way to combine several tests and an exact correction of a scaled solution.

The motivating equation is $fG-gF=q$ in $R=\mathbb Z[X]/(X^N+1)$ for $N\ge2$ a power of two. Here $n(h)$ denotes the absolute field norm. The original [offline first-message KEM project](https://github.com/ngzhengyu9797/pqc-research-archive) uses a scalar coprimality test during setup. This research repository studies the arithmetic in isolation.

[How the seven findings developed](docs/research-history.md) · [Worked example](#an-example-by-hand) · [Index proof](docs/ideal-index.md) · [Correction](docs/correction.md) · [Probability bounds](docs/short-shifts.md) · [Reproduction](REPRODUCING.md) · [Prior work](docs/sources.md)

## An example by hand

Take $i^2=-1$, $f=11+10i$ and $g=7-11i$. Compute the three norms.

| Element | Norm | Factorization |
|---|---:|---|
| $f$ | 221 | $13\cdot17$ |
| $g$ | 170 | $2\cdot5\cdot17$ |
| $f+g$ | 325 | $5^2\cdot13$ |

**Every pair shares a factor. The three numbers together have gcd one.** A combined certificate gives $F=-7i$ and $G=-6+i$. Direct substitution yields $fG-gF=1$.

Run the example with Python 3.12 and no extra packages.

```sh
python3 demo.py
```

[The example](demo.py) also checks the projection interval using integer arithmetic. The [degree-2048 tests](tests/test_correction.py) include two constructed pairs where separate attempts at shifts $0,1,-1$ fail but the combined correction works.

## Where the question came from

A degree-2048 setup trial recorded 113 solver refusals. A parity check ruled out a solution in 101 cases. In the remaining 12, changing one polynomial and then transforming the answer back gave exact solutions. Later experiments showed that two unsuccessful tests could together certify a solvable pair.

[Read the research history](docs/research-history.md) to follow the examples, the shift from coprimality to the full ideal index, and the experiments behind the probability bounds and timings.

## Research findings

### 1. Shifted-norm coprimality criterion

*Can shifted norms detect coprimality?*

- **Result:** [The combined gcd test](docs/math-note.md) uses $N$ consecutive shifts and $n(g)$.
- **Evidence and limits:** Multiple derivations. Sharpness is a worst-case statement.

### 2. Exact ideal-norm identity

*What does the full gcd measure?*

- **Result:** [The proposed identity](docs/ideal-index.md) gives the ideal index, including prime powers.
- **Evidence and limits:** A proof and [459,186 finite checks](experiments/ideals/ideal_norm.txt), including two zero-input conventions.

### 3. Modular correction algorithm

*Can a scaled solution be corrected?*

- **Result:** [A modular certificate](docs/correction.md) combines residues without factoring the scalar gcd.
- **Evidence and limits:** [103 selected cases](experiments/correction/stats.txt) reproduced, plus two constructed examples.

### 4. Automatic preservation of the reduction interval

*Does correction require reducing again?*

- **Result:** Centering the correction preserves the half-open projection interval under the stated hypotheses.
- **Evidence and limits:** [Coefficientwise proof](docs/correction.md) for odd gcd and an already reduced scaled pair.

### 5. Short-shift probability bounds

*How often can a short list miss?*

- **Result:** [A proposed upper bound](docs/short-shifts.md) for five individual shifts is $2.862\times10^{-5}$.
- **Evidence and limits:** Two numerical checks. The ideal distribution is conditioned on solvable pairs of units **before** the norm filter.

### 6. Tighter prime-tail bound

*Can the prime tail be bounded without ERH?*

- **Result:** [Elementary sieving](experiments/bounds/shifts_bound.txt) bounds the split contribution by $4.040\times10^{-7}$.
- **Evidence and limits:** A refinement of the earlier ideal-law calculation.

### 7. FLINT optimization

*Can an exact solve run faster?*

- **Result:** [FLINT tests](experiments/benchmarks/paired.txt) measured 6.64× and 7.91× on two inputs.
- **Evidence and limits:** An existing technique applied to a particular Python implementation. Timings cover the solve only.

These seven entries are related results. They do not constitute seven independent novelty claims.

## Central claim

For the nonzero ideal $I=(f,g)$ and any set $A$ of $N$ consecutive integers, the proposed formula is

$$
\gcd\bigl(n(g),\{n(f+ag):a\in A\}\bigr)=[R:I].
$$

The gcd can attain its minimum valuation at a different shift for each rational prime. This explains why the combined test can succeed even when every individual shifted pair fails. If either input is invertible modulo $q$, index one is equivalent to solvability of the equation. In general the condition is $q\in I$.

## Verify the results

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python verify.py --extended
```

Use [the reproduction guide](REPRODUCING.md) for the 103-input replay, dependencies, archived comparisons and expected outputs. The [review guide](CONTRIBUTING.md) lists concrete questions for mathematical readers.

## Scope and provenance

This project grew out of independent post-quantum research with AI-assisted derivations, code and checks. Literature priority and human proof review remain open. The existence of solvable pairs rejected by a scalar solver is [documented in earlier work](docs/sources.md).

The results use public synthetic inputs. Do not use them as private keys. These experiments establish no new KEM security level, no constant-time guarantee and no forward-secrecy guarantee. Admitting additional pairs would require reassessing the key distribution assumed by the original project.
