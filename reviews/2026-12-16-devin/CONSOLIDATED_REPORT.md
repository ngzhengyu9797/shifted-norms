# Consolidated report for Astra — round 2 (16 December 2026)

Four independent AI readers reviewed the three drafts in `research/prior-audit/` and the M2 material in
`research/local-orders/`. This file combines their results. The readers' full reports, scripts, outputs and
checksum lists are in this folder, unmodified.

Research only. All of this is automated work with no human review. No security, novelty, priority,
population-frequency, cost, constant-time, deployment or parameter claim is made. Both hardness assumptions
stay symbolic, Row A remains the reference, and the generator is unchanged.

## 0. Pins and state

| Item | Value |
|---|---|
| Repository | `github.com/ngzhengyu9797/shifted-norms` |
| Baseline (blind first passes) | `9917e68d0697fbd77746a21d2d7c385cca7d7511` |
| Drafts under review | `6aa893bb1cfba27f551c771a3040da18bec9e623` (`research/prior-audit/`) |
| M2 research branch | `review/local-orders` at `c076e5db8606ca1b9023f55e994751162f4a8aa1` |
| OpenAI mathematics pin | `openai/math` at `d8a83e95f2784780115951f4e26343f0de305676` |
| PR #1 | head `6aa893b` when reviewed; the readers pushed nothing |

No reader edited, committed, pushed or tagged anything.

## 1. Procedure and who saw what

| Reader | Topic | Blind first pass saw | Then audited |
|---|---|---|---|
| T | Termination and integer sizes of the scaled solve | baseline + problem statement | `termination.md`, replay files |
| S | Fixed integer shift lists | baseline + problem statement | `shift-sets.md`, `sanity.*`, `check_shifts.*`, `citation-draft.md` |
| B | Two-sided short-shift probabilities | baseline + problem statement | `bounds.md`, `intervals.*` |
| M2 | Astra's full M2 instruction, Parts A–E (Part D included in full) | baseline + `REVIEW_BRIEF.md` + the four manuscripts | all of `research/local-orders/` and `research/prior-audit/` |

Each first pass was frozen (report, ZIP, SHA-256 list) before the reader was shown the corresponding draft.
Readers T, S and B did not read each other's topics. M2 did all three topics itself as Part D, so each Part D
question has two independent blind derivations plus Astra's.

Independence limits: the baseline already contains the Fourier lemma, the consecutive-shift identity and the
earlier upper bounds, so the readers were blind to the new drafts, not to the baseline. The coordinating
session (the one writing this file) had read Astra's three drafts to write the problem statements and is not an
independent reader.

Labels used below:
**[P-indep]** proved by a reader blind, before seeing the draft;
**[P-audit]** the draft's proof was read step by step by a reader and no failing step found (not an independent proof);
**[P-new]** proved by one reader in its second pass, read by nobody else;
**[N]** finite exact computation or rerun; **[Model]** depends on a modelling assumption;
**[T]** external statement taken on trust; **[O]** open; **[C]** rechecked by the coordinating session.

## 2. Verdict in brief

| Draft | Result of review |
|---|---|
| `termination.md` | No error found by T or M2. Termination and the bound `B = 16(N+1)LPT` confirmed [P-audit ×2]; termination also [P-indep ×2]. T's own bound is tighter (132,132 vs 217,138 bits). The gcd-coefficient hypothesis is necessary for intermediates. |
| `shift-sets.md` | Theorem correct. Same criterion reached blind by S and by M2 [P-indep ×2] and the draft's proof confirmed [P-audit ×2]. Two wording fixes and one unstated hypothesis (nonempty list). |
| `bounds.md` | No failing inequality found by B or M2 [P-audit ×2]. All 18 intervals overlap B's blind intervals. B then proved much narrower intervals [P-new]. |
| `local-orders.md` | Confirmed by M2 [P-audit, N]. M2 improves the bound on the higher-order share from below 0.2973% to below 0.2471% [P-new]. |
| OpenAI family 385 | No theorem read gives a stronger shifted-norm index or refusal bound. Manuscripts were read in part, not verified. Lean was not built. |

## 3. Termination and coefficient growth (reader T, and M2 Part D)

### 3.1 What holds

- **Termination** [P-indep by T and by M2; P-audit of the draft by both]. The scaled solve terminates for every
  nonzero pair. There is no loop that must converge: one rounding pass per tower level (`log2 N`, eleven at
  N = 2048). In coefficients that is `2N − 2` floor divisions (4,094).
- **No zero denominator** [P]. `z` stays a positive integer through the adjugate recursion; T supplies the
  reason the draft leaves implicit (the cancelled divisor is nonzero because `z ≠ 0`).
- **Draft bound** `B = 16(N+1)·L·P·T`, `T = M^N`, `P = 2^N T^2`, `L = N(NT + qT^2)` [P-audit by T and M2].
  Every intermediate estimate (embedding lower bound, reduced-output formula, adjugate bound) confirmed; zero
  violations in T's exact tests.
- **217,138 bits** at N = 2048, q = 16,760,833, coefficients ≤ 1024 [N by T and M2; C].
- **Reader T's bound** [P-indep, one assumption]:
  `M1 = N(N + 2q)(‖f‖₁² + ‖g‖₁²)^{3N/2}`, giving at most 132,132 bits at the same parameters [C].
  `M1 ≤ B` for every input. It also covers the correction step. T's first pass proved the dominant term in
  full and the rest as a sketch; its second pass says the draft's line-by-line list fills that.
- **Correction step** [P-indep by T; P-audit of §3 by T and M2]. Odd `d`, centred multiplier, half-open
  interval preserved, `d = 1 ⇒ k = 0`. Consistent with the 14 December readings.

### 3.2 Findings beyond the draft

1. **The base hypothesis cannot be dropped for intermediates** [N, explicit]. Feeding a valid but inflated
   Bézout pair `(u + k g₁/d, v − k f₁/d)`, `k = 10^30, 10^300`, at N = 2, 4, 8 makes degree-2 intermediates
   exceed both `B` and `M1`. The hypothesis `|u|,|v| ≤ T` is a property of the gcd routine. It holds for
   GMP's `mpz_gcdext` by its manual [T]; T did not prove it. The draft should say this is a property of the
   primitive, not of the algorithm.
2. **Theorem A** [P-new, T]. If `(f,g) = R`, the pair returned by `scaled` is the unique pair with determinant
   `qd` and projection in `[−1/2, 1/2)^N`; it does not depend on which Bézout pair the base step returns. So
   the bound on the final pair, `q S^{N−1} + (N/2)S`, needs no gcd assumption. Counterexample when the ideal is
   not the unit ideal: N = 2, `f = g = −2 − X`, q = 1, d = 5 gives two different valid reduced outputs.
3. **Theorem B** [P-new, T]. Every reduced level `n ≥ 2` satisfies `|coeff| ≤ q S_n^{n−1} + (n/2)S_n` for any
   Bézout pair.
4. **One-line improvement inside the draft's own argument** [P-new, T]. Replace `q T^2` by `q 2^{N/2} T`
   (using `d² ≤ N(D_n)`), i.e. `L' = N(N + q 2^{N/2})T`; this gives about 175,154 bits [C].
5. **Even `q`** [P, N by T]. For even `d` no certificate exists. For odd `q` the equation is then unsolvable;
   for even `q` it can be solvable while the step declines (`f = g = 1+X`, `q = 2`). Not relevant to the two
   odd moduli.
6. **Uniqueness and completeness** [P, T]. The centred `k` is the only multiplier keeping the interval. For
   odd `d` the default `N − 1` shift list finds a certificate iff `(f,g) = R`.

### 3.3 Measurements [N, T]

| N = 2048 input | Largest measured integer (bits) | T's bound | Draft's bound |
|---|---:|---:|---:|
| repository fixture | 49,291 | 106,860 | 175,168 |
| uniform in [−1024, 1024] | 61,474 | 125,914 | 206,810 |
| all ±1024 | 64,708 | 132,132 | 217,138 |

Small degrees: 26,880 exhaustive runs, 450 structured, 504 random, and a hill-climb; zero violations of either
bound. Neither bound is claimed tight. The hill-climb is a heuristic search.

### 3.4 Replays [N]

- `verify_replays.py` reproduces `verify_replays.txt` byte for byte (T, M2, and C).
- The 12 pinned shifted solves and the four full-adjugate runs were executed afresh by T and by M2; all
  non-timing fields match.
- Both readers note: the replays exercise the shifted determinant-`q` route. They are no evidence about the
  size bound or about the scaled solve with `d > 1`.

### 3.5 Not covered

Library scratch space, total memory, running time, stack limits, constant-time behaviour, tightness of either
bound, the setup certification. M2's own first-pass size bound, `|q|(NH)^{2N−1} + NH/2` for the final pair,
is valid but looser than both.

## 4. Fixed integer shift lists (reader S, and M2 Part D)

### 4.1 What holds

**Theorem** [P-indep by S and by M2; P-audit of the draft by both]. For a nonempty finite `A ⊂ Z`, the
following are equivalent: (1) `gcd(n(g), {n(f+ag) : a ∈ A}) = [R:(f,g)]` for every nonzero pair; (2) every
unit-ideal pair gives gcd one; (3) `|A mod p| ≥ r_p` for every rational prime `p`, with `r_p` the number of
primes of `R` above `p`.

S audited 18 steps: 16 confirmed as written, 2 confirmed with wording corrections.

- **CRT construction (2 ⇒ 3)** confirmed, including global coprimality by setting `f ≡ 1` at every prime
  dividing `g`. S coded it literally: 524 cases, N = 2…16, all with index 1 and `p` dividing the gcd [N].
- **`r_p ≤ min(p, N)` and the 2-adic step** confirmed. `2 r_p ≤ p + 1`, sharp at Mersenne primes. Checked for
  N ≤ 4096, odd p < 20,000 [N].
- **N = 4 example** confirmed by three methods (S: tower norm, determinant norm, PARI) and by M2:
  `n(g) = 9`; norms 9, 1296, 15129, 69696 at shifts 0, 3, 6, 9; 64 at shift 1; index 1; tested gcd 9. S's own
  blind witness was a different pair (`f = X²+X+2`, `g = X²+2X+2`).
- **Monomial probes** `0, 1, X, …, X^{N−2}` confirmed, multiplicities included (4,950 random pairs, 1,610 with
  a repeated prime, zero mismatches [N]).
- **Reruns**: `sanity.py` and `check_shifts.py` reproduce `sanity.txt`, `check_shifts.txt` and
  `shift_data.json` byte for byte (S, M2; `sanity.py` also by C).

### 4.2 Corrections requested for `shift-sets.md`

1. Step "at each other place the residue of the scaled `g` is nonzero": true only at places where `g` attains
   the minimum. Read "each place where `g` attains the minimum".
2. The 2 ⇒ 3 construction uses `A ≠ ∅` to get `g ≠ 0`; say so.
3. The monomial paragraph says "the same sufficiency proof" but silently changes what is counted: probes, not
   residue classes, with injectivity needed at each place separately.
4. `README.md` pins Python 3.12; outputs also reproduce on 3.10.

### 4.3 Stronger statements by S (in its first pass unless noted)

1. **Probe sets in `R`** [P-indep]. For finite `T ⊂ R`, (1) and (2) are equivalent to a covering condition:
   for no `p` can one choose a point `ρ_P ∈ P¹(κ(P))` at each `P | p` so that every probe in `T ∪ {∞}` reduces
   to `ρ_P` at some `P`. Integer lists and the monomial list are special cases.
2. **Exact local formula** [P-indep]. For every `p`, the list fails at `p` on a given pair exactly when no
   probe avoids the bad point at every `P | p`.
3. **Without `n(g)`** [P; numerically checked in the second pass]. `gcd{n(f+ag)} = [R:(f,g)]` for all pairs iff
   `|A mod p| ≥ r_p + 1` at every prime including 2. Minimum size `N + 1`. Example: N = 2, `A = {0,1}`,
   `f = −5 − 4X`, `g = −4 + 3X` is coprime with gcd 41.
4. **Finite test** [P-indep]. Condition (3) holds iff `|A| ≥ N` and `|A mod p| ≥ r_p` for odd primes
   `p ≤ max A − min A`.
5. **Closed form** [P-indep]. `r_p = min(N, 2^{v₂(p−1)−1})` for `p ≡ 1 (4)`, `min(N/2, 2^{v₂(p+1)−1})` for
   `p ≡ 3 (4)`.

### 4.4 Not verified by S

Everything in `sanity.py` outside the N = 4 example (rerun only; M2 covered it under the bounds audit),
`lift.py` and the 103-row fixture data beyond reproducing recorded output.

## 5. Two-sided short-shift probabilities (reader B, and M2 Part D)

Setting for every number in this section: ideal independent rounded-Gaussian law, standard deviation
`1.17·sqrt(q/4096)`, fixed list `{−b,…,b}`, conditional on `U` (both inputs units mod `q` and `(f,g) = R`),
**before the Gram–Schmidt filter**. `E`: every individual gcd > 1. `C`: combined gcd > 1. On `U`, `C ⊆ E`.

### 5.1 Audit of `bounds.md`

No failing inequality found by B (full step table in its `SECOND_PASS.md` §2) or by M2 (§7.3–7.4) [P-audit ×2].
Confirmed in particular:

- **Larger Fourier budget** `W ≤ 2^2048`: `z*J ⊆ LR`, Hadamard, `‖z/L‖² ≥ W^{−2/N} ≥ 1/4`, characteristic
  function envelope, absolute error below `2^−15000`, relative below `2^−12950`. M2 proved the same extension
  to arbitrary nonzero ideals blind at `W ≤ 2^1024` and confirms the proof at `2^2048`.
- **Local labelling and truncation directions**: even order above, odd order below; upper polynomial ≥ 0.
  B checked all 2,800 count vectors including zero counts (which `sanity.py` omits) and 756 exact local
  comparisons.
- **Bit budgets** 2029 ≤ 2048 (upper) and 1071 (lower); accumulated signed error below `2^−2000`.
- **Regular and irregular primes**: allowance `2^−59` in three ranges; M2 re-derived the three ranges.
- **Conditioning**: `U_±` bracket `Pr(U)` correctly; joint bounds are subtracted before dividing by the
  adverse endpoint.
- **Directed rounding** in `intervals.py`.
- **One slack**: `c_+ = (3/4) v S_C + mε` could use `ε` instead of `mε`. Valid, just looser.
- **Rerun**: `intervals.py` reproduces `intervals.txt` byte for byte (B, M2, C).

### 5.2 Three sets of intervals for `Pr(E \ C | U)`, as extra certificates per million `U`-pairs

q = 16,760,833 (the smaller modulus agrees to the digits shown except where noted in the readers' tables).

| Shifts | B blind first pass [P-indep] | Astra `bounds.md` [P-audit ×2] | B second pass [P-new] |
|---|---|---|---|
| 0, ±1 | 24.56 – 124.24 | 53.20 – 95.65 | 76.50 – 78.21 |
| 0, ±1, ±2 | 1.450 – 7.300 | 2.39 – 4.83 | 3.694 – 3.765 |
| −4 … 4 | 0.002634 – 0.018493 | 0.00238 – 0.00920 | 0.006207 – 0.006306 |

All 18 pairs of intervals (E, C, E \ C; three lists; two moduli) overlap [N, exact rationals]. Astra's is
tighter at 32 of 36 endpoints. B's blind pass is tighter at 4: the lower endpoints of `E` and `E \ C` at
`b = 4`, because it evaluates the exact two-prime local event while the draft only lets the first prime miss
one shift.

M2's blind Part D bounds are positive but much looser (for example `E \ C` in `[1.09e-6, 6.4e-3]` at three
shifts); M2 states they are proofs of positivity, not competitive.

### 5.3 B's second-pass enclosures [P-new, not read by anyone else]

| b | Pr(E given U) | Pr(C given U) | Pr(E \ C given U) |
|---:|---|---|---|
| 1 | [6.385686e-4, 6.402659e-4] | [5.620646e-4, 5.620650e-4] | [7.650377e-5, 7.820110e-5] |
| 2 | [1.671076e-5, 1.678162e-5] | [1.301672e-5, 1.301673e-5] | [3.694038e-6, 3.764891e-6] |
| 4 | [1.333689e-8, 1.343502e-8] | [7.129264e-9, 7.129266e-9] | [6.207631e-9, 6.305751e-9] |

`Pr(U)`: `[0.7498039772, 0.7498040273]` (larger q), `[0.7496207631, 0.7496208131]` (smaller q).

Method: the confirmed `2^2048` budget inside B's own finite-event transfer lemma (Lemma 4', truncation order
K = 80), with exact local values at all 42 split primes below `10^6` and tails outside. B checked the local
model a second way without inclusion–exclusion (occupancy chain; all nine values agree). The remaining width
comes from one shift blocked only by a prime above `10^6`.

Consistency, not proof: the repository's earlier model values for `E` (6.40e-4, 1.68e-5, 1.34e-8) lie inside
B's new intervals; M2's independent-primes float model gives 0.000640, 0.000562 and 0.0000779 at three shifts,
also inside. Earlier simulation counts in `reviews/` (463 and 481 `E`-events at `b = 1` in about 749,600
accepted pairs) are consistent with about 479 predicted; not rerun.

### 5.4 Not covered

The Gram–Schmidt or any norm filter, binary64 sampling, pseudorandom generation, lists chosen after the draw,
populations conditioned on an earlier refusal, the cost of computing a combined certificate. No full-law
simulation was run in this round. The denominator `U` includes inputs that already pass at shift zero.

## 6. M2: local orders and the OpenAI family-385 release (reader M2)

### 6.1 Local orders [P-audit, N]

- Independent recomputation of both full norms, the gcd, its prime factors, all roots and Hensel lifts for the
  103 selected pairs: 104 pair-prime incidences, 224 positive local orders, all equal to one.
- The gcd `151019521 = 12289²` (seed 2026121822, position 29) comes from two distinct simple places on each
  side (roots 1437, 6851 for `f`; 1495, 7808 for `g`), disjoint between sides. Neither `f+g` nor `f−g` has a
  zero over this prime.
- The remaining norm cofactors were not factored. The 103 inputs are selected fixtures, not a sample.
- Every analytic stage of `local-orders.md` §§1–5 was checked (table in M2 §4): witness numerator, parity
  factor charged in the joint comparison, split-prime sum and tail, lower-bound disjointness, `q`-unit and
  common-ideal losses, irregular loss removed once from the union, exceptional-prime coverage, ratio direction.
  `square_bound.py` and `root_check.py` reproduce (the only textual mismatch is a NumPy version banner).

### 6.2 Improved bound [P-new by M2; rerun identically by C]

`B` = at some square-producing split prime, some individual place has order ≥ 2. `S` = some split prime `p`
has `p² | gcd(n(f), n(g))`.

| q | Astra: `Pr(B | U∩S)` ≤ | M2 refined ≤ | Share from distinct simple places ≥ |
|---|---:|---:|---:|
| 16,760,833 | 0.002972452540 | 0.002470331326 | 99.7529% (Astra: 99.70275%) |
| 8,380,417 | 0.002973543004 | 0.002470935355 | 99.7529% (Astra: 99.70264%) |

The numerator is Astra's. The gain is a sharper lower bound on `Pr(U ∩ S)` from "at least two occurrences of
each label at p₀ = 12289", with a truncation `T_9 ≤ 1_H ≤ T_8` proved pointwise (9,610 small cases tested;
closed form agrees: 0.00015421986938501776 [C]). It is a second-pass extension of Astra's method, not a blind
result. M2's blind first-pass bound was 0.9415%.

Astra's deep combined-blocker bounds given `U` (2.514e-7, 1.040e-8, 1.317e-11 for 3, 5, 9 shifts) are
confirmed; they bound a subset of combined failures only.

### 6.3 Family 385: what was read and what follows

M2 read theorem statements and selected proof, local and computational sections of all four manuscripts. It
did **not** verify the complete proof of any of them. Detailed reading log: M2 report, Appendix B.

| Manuscript | Read | Bearing on shifted norms |
|---|---|---|
| Beal and primes of order three | Thms 1.1–1.3, Lemma 2.1 (finite enumeration independently rerun in C++: 271,433,350 pairs, no primitive hit), Lemma 4.1, §5.1, parts of §7 | None found. The norm is not additive (`n(1+1) = 2^2048`); a square factor of a norm is not a perfect power; the field is not `Q(ζ_4096)`. [T] globally. |
| Erdős–Mollin–Walsh, powerful progressions | Thms 1.1–1.2, 3.5, 15.3–15.4, §16 | None found. Shifted norms do not form an arithmetic progression (`f=2, g=1`: 1, 2^2048, 3^2048). Exhaustive searches not rerun. [T] |
| Adelic comparison and tensor geometry | Thm 1.3, §2.1, Thm 13.7, Thm 15.5 | Its matrix specialisation is weaker than Hadamard by `½ log 2048 = 3.8123`. Its probability law is not the coefficient law. [T] |
| Absolute spectral heights on the projective line | Thms 1.1, 2.1, 3.1, 3.3, Lemmas 2.2, 2.4, Cor. 3.5 | The link to repeated local orders is real: distinct simple places contribute zero, a double place `log(12289)/2048 ≈ 0.0046`. The direct test in `paper-comparison.md` is confirmed, conditional on the paper's theorem, and is strictly weaker than the elementary bound. |

- **Lean scope**: the release documents only Beal and its Fermat consequence as formalised. M2 rejects the
  reading that the other three papers' results follow from the Lean proof. A text search of 655 files (98,128
  lines) found no `sorry`, explicit axiom, `native_decide`, `extern` or `implemented_by`. This is not a kernel
  build or a dependency-closed axiom audit; no toolchain was built in this round.
- **Other metrics, intervals, orders** [N/O]: intervals `1 < T ≤ 3` and a family of diagonal metrics were
  tested; none beats the elementary bound. This is not an impossibility proof.
- **Gram–Schmidt-filtered law** [O]: nothing quantitative is proved. `Pr(B | U∩S∩H) ≤ Pr(B | U∩S)/Pr(H | U∩S)`
  needs a lower bound on the denominator, which is missing.
- **Exact arithmetic, coefficient growth**: no family-385 result is used or needed; the proofs are elementary.

### 6.4 M2's Part D results

Covered in §§3–5 above. M2 confirmed all four Part D items after blind derivations of its own, reran every
supplied script (`intervals`, `sanity`, `check_shifts`, twelve pinned solves, four full-adjugate solves), and
confirmed "four additional plus-sign certificate successes; no selected pair needs both signs combined" [N].

## 7. Prior art (all readers; short searches, no novelty claim)

| Topic | Source | Status |
|---|---|---|
| Norm solvers refuse some solvable pairs | Pornin–Prest, ePrint 2019/015 | **Located by M2**: corrected "Failure probability" paragraph, example `f = X−2`, `g = 9X³+X²`, `F = X`, `G = X²+2X+4` in degree four (`fG − gF = 1` [C, by hand]; norm gcd 17). M2 notes an earlier section of the same copy still says "if and only if". Reader S could not download the paper and marked the sentence in `citation-draft.md` not verified; the draft should cite this passage. |
| Monomial probes, gcd split, CRT shear | Anonymous "Fast Re-Randomization and Galois-Derived Multi-Challenge Proofs for Module-LIP", Appendix A, Thm 27, Lemmas 28–29 | Confirmed from the text by S and M2; SHA-256 `1f0a946c…4d89` matches. Theorem 27 is the primitive-pair case; the multiplicity statement is not in it. Authorship, first availability and review status not established. |
| Integer-list criterion | Fixed divisors (Pólya, Bhargava; Prasad–Rajkumar–Reddy survey Thm 2.6), content of `N(f+Tg)` (Gauss/Kronecker, Dedekind–Mertens), Hensel's common index divisors | Relevant classical background that `citation-draft.md` omits. No exactly equivalent published statement of the residue-coverage criterion was found. Ayad–Kihel (2011) title only; Bhargava's original proof not read. |
| Coprime tuples in number rings | Ferraguti–Micheli, arXiv:1409.6527, Thm 9 | Limiting box density `1/ζ_K(m)`; no finite Gaussian or filtered bound. |
| Residue uniformity | Lyubashevsky–Peikert–Regev, Lemmas 2.2, 2.3, 2.9 | Established machinery; the rounded-normal (sinc) case is derived in the repository and by M2. |
| Termination and size of an exact tower solver | Pornin–Prest (iterated floating-point reduction; Lemma 3 asymptotic under a hypothesis), Falcon v1.2 Algorithms 6–7, Pornin 2023/290 (heuristic sizes), Kirchner–Espitau–Fouque 2019/1436 (abstract only) | T found no published explicit worst-case bit bound or termination proof for an exact-rational or `qd`-scaled solver, in a search of four papers read in part. |
| Two-sided short-shift bounds | — | B consulted no literature in its first pass. No prior-art statement is made. |

## 8. Disagreements between sources

None on the mathematics. Differences are of strength or wording only:

1. Size bound: T's 132,132 bits vs the draft's 217,138 (both valid).
2. Short-shift intervals: three nested or overlapping sets (§5.2).
3. Square share: M2's 0.2471% vs the draft's 0.2973% (both valid upper bounds).
4. "Roundings": the draft counts passes, T counts coefficients.
5. First-pass rounding: T's first pass quoted 132,133 bits; the exact value is 132,132.

## 9. What the coordinating session checked itself [C]

- Every reader's SHA-256 list verifies (four first passes, four second passes).
- Bit lengths 217,138, 132,132 and 175,154 recomputed exactly.
- `sanity.py`, `intervals.py` and `verify_replays.py` rerun byte-identical at `6aa893b`.
- M2's `refined_square_bound.py` rerun byte-identical; closed-form value recomputed.
- The Pornin–Prest degree-four identity checked by hand.

Not checked by the coordinating session: any proof line by line; the readers' other scripts; the pinned
replays; the manuscripts; the literature passages.

## 10. Open obligations

1. **Human or formal check** of the elementary analytic interface: the arbitrary-ideal character bound at
   `2^2048`, the pointwise truncation identities, the exceptional-prime tails. Every number in §5 and §6.2
   rests on it. So far: one author (Astra) and two AI audits.
2. **B's second-pass theorem (§5.3) and M2's refined denominator (§6.2)** have had no reader other than their
   author.
3. **T's Theorems A and B and the `L'` improvement** likewise.
4. **Gram–Schmidt filter**: nothing proved for the filtered law; needs a lower bound on the acceptance
   probability given the event, or a comparison argument.
5. **Ideal law vs implementation**: no binary64 or PRNG comparison.
6. **GMP `gcdext` normalisation** is taken from documentation. Alternatively normalise explicitly by one
   division (T gives the formula), or state bounds only for the final pair via Theorem A.
7. **Tightness** of the size bounds: measured values are about half of T's bound.
8. **Scaled solve with `d > 1` at N = 2048**: exercised only on constructed fixtures and T's three inputs.
9. **Family 385**: complete proofs, Lean kernel build and dependency-closed axiom audit, the exhaustive
   searches of the EMW paper, and all Beal computational subcases remain unverified. No general result excludes
   every spectral metric or order profile.
10. **Prior art**: Bhargava's original paper, Ayad–Kihel, Poonen's paper and three ePrint items from the
    14 December round were not read. Searches were short.
11. **Carried over from 14 December**: adopting any of this changes the admitted key law from "norms coprime"
    to "ideals coprime"; the weight of the added keys is now bounded before the filter (§5) but not after it.

M2's suggested smallest experiment: a predeclared unfiltered stream per modulus recording `U`, `S`, `B` and the
filter bit for every proposal. It is a measurement proposal, not a generator change; a small pilot can only
validate the classification.

## 11. Suggested edits to the drafts (none changes a result)

- `termination.md`: say "rounding passes" (`2N − 2` coefficient roundings); give the reason the cancelled
  divisor is nonzero; state the base bound as a property of the gcd primitive; optionally add `L'` and the
  canonical-output statement.
- `shift-sets.md`: the three items of §4.2; optionally the finite test and the closed form for `r_p`.
- `bounds.md`: `ε` instead of `mε` in `c_+`; note that `sanity.py` does not test zero counts.
- `citation-draft.md`: cite the located Pornin–Prest passage; add the classical fixed-divisor background.
- `README.md`: outputs reproduce on Python 3.10 as well as 3.12.

## 12. Files

The readers' files are in this folder, unpacked and unmodified; see [README.md](README.md) for the layout.
Each reader folder contains its own `SHA256SUMS`.
