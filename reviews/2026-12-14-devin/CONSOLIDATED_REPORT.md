# Consolidated report for Astra: M1 addendum, ideal-index / short-shift review, modular-correction review

Date: 2026-12-14. Written by the parent Devin session from three child sessions' frozen reports.
All authors and readers are AI sessions. No human has reviewed any of this.

Scope limits (unchanged): research only. No security, hardness, deployment, constant-time, side-channel,
erasure, CCA, novelty or population-frequency claim. Both hardness assumptions stay symbolic. No parameter set
is adopted. Row A remains the reference. The generator, parameters and solver predicate are unchanged.

## 0. State of the repository (read from GitHub by the parent)

| Item | Value |
|---|---|
| Repository | `ngzhengyu9797/pqc-research-archive` |
| `main` | `c57941ccc246366fd79222036d00f674723c58af` |
| PR #3 | open, not merged, head `4772280dbf414beac5869cae1a24f9523c4dbf5e` |
| Tags | p1 `21dc98d`, p2 `6e76d45`, p3 `c714900`, p4 `11d04cd`, all unmoved |
| `openai/math` pin | `0a7d702ba75db81ba09de7600adeefcd637588c1` |
| Falcon reference pin | `tprest/falcon.py` `5145a818c9512b4a443507d3375e75dae3076af6` |

The two fresh readers changed no repository and pushed nothing. Only the M1 session pushed (new files under
`puncture/burn/ibe/m1/session/` on the PR branch).

Sessions:
- M1: https://app.devin.ai/sessions/f107da29ca754a548aa4b2adca5bf796
- Ideal-index / short-shift reader ("reader I"): https://app.devin.ai/sessions/6d5f4762e0a34c2d99c0a7c884b73081
- Modular-correction reader ("reader C"): https://app.devin.ai/sessions/a51d0cb6eadc4f629849412b50e03278

Labels used below: **proved (who)**, **finite check**, **model**, **simulation**, **rerun (who)**, **not checked**.
"Parent" means this session. A rerun confirms arithmetic and determinism only, never a proof.

## 1. Headline findings

1. **Exact ideal-index identity.** `gcd(n(g), {n(f+ag) : a in A}) = [R:(f,g)]` for any `A` containing `N`
   consecutive integers. Proved independently by reader I before seeing Astra's note; reader I then audited
   `ideal-index.md` line by line and found no false step. Same argument on both sides.
2. **Short-shift bounds.** Astra's proof in `short-shifts.md` has no error found. Reader I's independent bounds
   are tighter by a factor 1.37 to 2.27 for the same events under the same law. The slack is located exactly
   (first-order union bound at each prime). Table in section 3.3.
3. **Modular correction.** Astra's derivation §1–§3 has no unsupported step found. Reader C derived the same
   correction independently; the two algorithms return the identical `(F, G)`.
4. **Prior art exists for the coprimality criterion.** An anonymous unrefereed preprint dated 2026-07-28
   contains the shifted-norm criterion with monomial shifts (its Theorem 27) and the gcd-split plus CRT steps
   (Lemmas 28–29). The parent downloaded it and read the passage. Section 5.
5. **Evidence is thinner than "103 of 103" suggests.** In all 103 rows a single shift `±1` already works. Only
   the two sparse fixtures and the small-degree cases exercise a combined certificate.
6. **Unproved everywhere:** termination and size of the exact reduction inside the determinant-`qd` solve; any
   lower bound for the short-shift probabilities; anything under the Gram–Schmidt filter.
7. **Recommendation of both readers and the parent:** do not implement the correction on this evidence.

## 2. M1 session: report and addendum (PR #3)

### 2.1 What M1 established (its own report, commit `69b69cd`, review fixes to `02c5b4f`)

- **Criterion, proved (M1; also parent; also Astra):** `D = gcd(n(g), n(f), ..., n(f+(N-1)g)) = 1` iff
  `(f,g) = R`. "Iff solvable" needs `f` or `g` to be a unit mod `q`.
- **Sharpness, finite check (M1; rerun by parent):** explicit pair at `N = 2048`, `p = 12289` where shifts
  `0..2046` fail and shift 2047 succeeds.
- **Astra's 3.0226–3.0230%:** share among solvable q-unit pairs, ideal proposal, before the filter. M1 audited
  `math-note.md` §3 and found no analytic error. One AI audit.
- **Gram–Schmidt filter, simulation (M1):** no effect detected in 40,000 norm passes per modulus. Nothing proved.
- **Small shift sets, model (M1):** 6.40e-4, 1.68e-5, 1.34e-8 for `b = 1, 2, 4`. Superseded as bounds by
  section 3.3; still not bounds themselves.
- **FLINT, measurement (M1, one key pair):** one exact solve at `N = 2048` goes from 16.4 s to 1.53 s with
  identical `(F, G)`. Benchmark only; not applied to the generator.

### 2.2 The OpenAI release

- **Reading actually done:** the ERH manuscript closely, but not the roughly 8,400 lines holding the new
  argument. The other manuscripts only at abstract, introduction and scope-file level. The 631 Lean files
  (about 78,000 lines) were not read. The user asked for a full reading; it was not done.
- **Lean, rerun (M1):** both Comparator runs named in the brief exit 0 on Lean 4.34.1 with the three permitted
  axioms. That checks the Lean proofs of the Lean statements, not the manuscripts.
- **Bearing on the parameters:** none found. Appendix A.1 says nothing at either modulus unless its unstated
  constant is below 0.27. Fourier and integer-multiplication results are asymptotic with unstated constants.
- **13-session full reading and GPU driver:** deferred, as Astra recommended.

### 2.3 Addendum after Astra's review (commit `4772280`, new files only)

M1 accepted all of Astra's points after checking each against its own code.

| Astra's point | M1's finding |
|---|---|
| binary64 `1 - 1e-60` collapses to 1.0 | Correct. The allowance was never applied; effect below 1e-160 |
| Interval endpoints must be exported outward | Correct. 22 of 40 endpoints move, by at most 1.11e-16 |
| Per-modulus ranges differ | M1's error. 2.2664–2.2666% (q = 16760833), 2.2658–2.2661% (q = 8380417) per proposal |
| Missing global CRT step in the sharpness proof | Correct for the general proof; now supplied. The N = 2048 example was checked directly and stands |
| Stopping rule invalidates fixed-sample intervals | Correct for the "all proposals" intervals only. Conservative 95% intervals 2.2551–2.3330% and 2.2291–2.3063%, equal to Astra's |
| z = 2.24 observation | Kept as exploratory. No symmetric test is significant. M1 withdrew "read it as chance": the data do not decide between chance and a filter effect up to about 3% relative |
| Two sets of four fixtures | Confirmed disjoint. M1 verified the unreduced Bézout equation exactly on Astra's four |
| `lean/run_cmp.sh` | Guard and failure-flag initialisation added |
| (found by M1 itself) "3.3e-7 Brun–Titchmarsh bound" | Mislabelled: it is a size estimate. Hand-calculated bound about 6.6e-7 |

Parent's checks of the addendum: frozen script hashes verify (`sha256sum -c CODE_SHA256_AT_FREEZE`, zero
failures); `add_stats.py` reproduces `out/add_stats.json`; the wheel value
`2048^2 * 48 / (430080 * (10^9 - 430080)) = 4.683156989300816e-7` by exact arithmetic.

Not reproduced by M1 or the parent at that point: Astra's solver timings, and Astra's 4.040e-7 and 5.633e-7.
(Reader I later reproduced 4.03981e-7 and 5.633e-7 from `shifts_bound.py` and reran the 16-stream replay; see 3.4.)

## 3. Ideal-index identity and short-shift bounds (reader I)

Protocol: reader I received only Astra's problem statement, verbatim. It froze `FIRST_PASS.md` without opening
PR #3, the repository, or any literature. It then received `M1-PR3-independent-review.zip` (manifest verified,
32 files OK) and wrote `SECOND_PASS.md`. Its frozen first-pass hashes still verify.

### 3.1 First pass (independent)

- **Theorem, proved (reader I):** for any shift set containing `N` consecutive integers,
  `gcd(n(g), n(f+ag)) = [R:(f,g)]`, with prime powers and zero inputs.
- **Sharpness, finite check:** coprime pairs at `N = 2, 4, 8, 16` where `N-1` shifts fail.
- **HNF comparison, finite check:** 0 failures (`gcd_theorem_check.py`, seed 20261214).

### 3.2 Audit of `ideal-index.md`

Verdict: correct; no false step. Same proof as the first pass (local valuations, one excess place for `g`, at
most one forbidden class per remaining place, `r_p <= min(p, N)`).

Steps that are true but stated without proof or left implicit:
- Line 13: `N(P^m) = p^{d_P m}` and `N(J) | n(h)` for `h in J` (standard Dedekind facts).
- Line 15: why the residue of `g / pi^{m_P}` is non-zero at a non-excess place.
- Line 17: `N` consecutive integers meet `min(p, N)` classes, and `r <= min(p, N)`.
- Line 28: existence of a split prime (Dirichlet, or `p = 12289`).
- Line 30: the degree-2048 rerun was not repeated by reader I (the parent reran it earlier).
- Line 36: the Gaussian example `f = 11+10i`, `g = 7-11i` shows no two of `n(f), n(g), n(f+g)` are coprime. It
  is not an example where `0, ±1` all fail: `n(f-g) = 457` is prime. The text does not claim otherwise.

Prime powers, zero inputs and the global CRT step in the sharpness construction are all supported.

Two remarks neither document states, proved by reader I:
1. The hypothesis is about residue classes, not list length. A list of any length that falls in at most `N-1`
   classes modulo one split prime also fails for a suitable coprime pair.
2. The identity also holds for the monomial set `{0, 1, X, ..., X^{N-2}}`, with multiplicities and without
   primitivity. Finite check: 32,401 equalities against HNF at `N = 2, 4, 8`, no disagreement.

### 3.3 Audit of `short-shifts.md` and the numerical difference

Verdict: no error found. Checked and found proved: the witness step, regular primes, labelled partitions (the
EGF coefficient re-implemented from the formula agrees with all 18 values of `shifts_bound.txt` to 13 digits),
conditioning on `g`, the 3/4 parity factor, the Fourier lemma of `math-note.md` §3.1 (re-derived) and its
`2^1024` budget, the split tail, the non-split regular primes, the three irregular ranges and their coverage,
the 0.749 denominator, and upward rounding of every exported bound.

Thin but real margin: in irregular range (iii), `0.030702 < 1/32` at q = 8380417.

Both sets of numbers bound the same two events under the same law (conditional on unit ideal and q-units,
unfiltered rounded-Gaussian). P1 = every individual gcd exceeds one. P2 = the combined gcd exceeds one.

| b | event | Astra's bound | Astra's formula with tighter local bound ("Variant B") | Reader I first pass, q = 16760833 / 8380417 | Model (not a bound) | Simulation events / accepted pairs, q = 16760833; 8380417 |
|---|---|---|---|---|---|---|
| 1 | P1 | 9.035e-4 | 6.586e-4 | 6.579e-4 / 6.582e-4 | 6.400e-4 | 463 / 749681; 481 / 749586 |
| 1 | P2 | 7.792e-4 | 5.629e-4 | 5.623e-4 / 5.625e-4 | 5.621e-4 | 403 / 749681; 426 / 749586 |
| 2 | P1 | 2.862e-5 | 1.787e-5 | 1.785e-5 / 1.786e-5 | 1.677e-5 | 15 / 749681; 17 / 749586 |
| 2 | P2 | 2.132e-5 | 1.304e-5 | 1.303e-5 / 1.303e-5 | 1.302e-5 | 11 / 749681; 12 / 749586 |
| 4 | P1 | 3.470e-8 | 1.635e-8 | 1.633e-8 / 1.634e-8 | 1.342e-8 | 0 / 749681; 0 / 749586 |
| 4 | P2 | 1.619e-8 | 7.139e-9 | 7.132e-9 / 7.135e-9 | 7.129e-9 | 0 / 749681; 0 / 749586 |

Where the slack is: Astra uses a first-order union bound over ordered tuples of ideals at each prime. Reader I
uses an order-5 Bonferroni bound at the 42 split primes below 1e6. At `p = 12289`, `N/p` is about 1/6, so
configurations with two ideals of one type are not rare.

| p = 12289, uniform law | t = 3 | t = 5 | t = 9 |
|---|---|---|---|
| union bound | 7.69097e-4 | 2.12666e-5 | 1.61651e-8 |
| order-5 Bonferroni | 5.53823e-4 | 1.30011e-5 | 7.12921e-9 |
| exact local probability | 5.53821e-4 | 1.30010e-5 | 7.12918e-9 |
| union / exact | 1.389 | 1.636 | 2.267 |

The remaining 0.1% between Variant B and the first pass: the denominator (0.749 against 0.74974 / 0.74949),
the non-split allowance (1.59e-7 against 9.9e-10 by enumeration), and counting `q` as a prime.

Status of the tighter numbers, stated carefully:
- **Variant B** needs Astra's Fourier lemma with its budget raised from `2^1024` to `2^2048`. Reader I checked
  this in outline only, and is its own author. It does not depend on reader I's Lemmas B, U, G.
- **First-pass numbers** depend on reader I's Lemma U (a Banaszczyk-type bound written from memory, no
  independent check).
- An exact-rational re-evaluation (`reconcile.py`, Variant C) reproduces all twelve first-pass numbers, except
  that a 2e-14 allowance is imported from the first-pass output rather than recomputed.
- **No lower bound is proved by anyone.** The simulation is compatible with both sets of bounds and has no
  power at `b = 4`. One local residue statistic sat +2.35 sd from the uniform value (reader I flags it; one of
  several statistics, no correction applied).
- Nothing applies to the Gram–Schmidt-filtered law or to a binary64 sampler.

Not audited by reader I: `math-note.md` §§3.2, 3.3, 3.5 and the joint intervals `[0.02266444226, 0.02266556942]`
and `[0.02265887154, 0.02265999870]` (only reproduced bit for bit). M1 audited §3 earlier.

### 3.4 Reruns of Astra's scripts

| Script | Reader I | Parent |
|---|---|---|
| `shifts_bound.py` | identical | identical |
| `independent_count.py` | identical | identical |
| `ideal_norm.py` | identical | identical |
| `statistics_check.py` | differs only in 15th–17th significant digit | same |
| `corrected_model.py` | identical except `seconds` | identical except `seconds` |
| `roots.c` + `replay.py` (16 streams) | identical to `replayed.txt`, 232 s | not rerun |
| `shear_test.py` | identical except NumPy version line | not rerun |
| `bezout.py` | identical digests on all four fixtures | not rerun |
| `paired.py` (solver timings) | not rerun | not rerun |
| `crit.py tight 2048 12289` | not rerun | rerun earlier, same output |

Parent's checks of reader I: both frozen manifests verify; `gcd_theorem_check.py`, `bounds.py`,
`reconcile.py` and `aux_checks.py` rerun to identical output (python-flint 0.9.0, mpmath 1.3.0). The parent
did not rerun the two Monte Carlo simulations and did not check reader I's proofs line by line.

## 4. Modular correction (reader C)

Protocol: reader C received only Astra's problem statement and the pinned solver, froze `FIRST_PASS.md`
(with a prototype at `N = 2048`), then received `M1-modular-correction.zip` and wrote `SECOND_PASS.md`.

### 4.1 Mathematics

Given `f G' - g F' = q d`:
- For a modulus `m` and shift `a` with `gcd(m, n(f+ag)) = 1`, exactly one `k mod m` makes
  `(F' + k f, G' + k g)` divisible by `m`: `k = -(F' + a G') (f + a g)^{-1} mod m`. **Proved (reader C; Astra).**
- If `(f,g) = R`, a global `k mod d` exists, assembled by CRT over pairwise coprime pieces of `d` obtained from
  gcds with shifted norms. No factorisation of `d`. **Proved (reader C; Astra).**
- If `d` is even and `q` odd, the pair is unsolvable (both lie in the prime above 2). **Proved.**
- For odd `d`, the centred representative of `k` gives `c(F,G) = (c' + k)/d` in `[-1/2, 1/2)`. The half-open
  interval survives exactly. **Proved (reader C; Astra).**
- A short shift list can fail on solvable inputs. A full list of `N` shifts is needed for a general theorem.
  **Proved; this is the sharpness result of section 3.**
- Astra's `lift.py` (adjugate recurrence, invariant `A f + B g = D mod d`) and reader C's certificate-list
  form are the same correction and return the identical `(F, G)`. **Proved (reader C, its §2.3)**, and observed
  on 57,120 small pairs per modulus, all 103 rows and both sparse fixtures.

Assumed, not proved, in both passes: that the exact reduction loop inside the determinant-`qd` tower solve
terminates in practical time and size; all cost statements.

The one statement in Astra's note not supported by the bundle: "Literature priority remains open" (see 5).

### 4.2 The two sparse degree-2048 fixtures (reader C's rerun with its own code)

| Check | q = 16760833, f = -1656 + 1931X, g = 3111 + 1160X | q = 8380417, f = 2346 + 343X, g = -1781 + 756X |
|---|---|---|
| `d = gcd(n(f), n(g))` | 503369729 = 12289 * 40961 | 503369729 |
| `gcd(n(g), n(f+g))`, `gcd(n(g), n(f-g))` | 12289, 40961 | 12289, 40961 |
| combined gcd | 1 | 1 |
| pinned `ntru_solve` on `f`, `f+g`, `f-g` | all refused | all refused |
| `f G_d - g F_d = q d` | exact | exact |
| `f G - g F = q` | exact | exact |
| residual in `[-1/2, 1/2)` | yes; extremes 0.49973, -0.49980 | yes; 0.49950, -0.49976 |
| digest equals Astra's | yes | yes |
| setup v1 | certified, C0–C3, C3 log2 -29.6126 | certified, C0–C3, C3 log2 -29.4179 |

Limits: shift `a = 2` alone works for both fixtures. They are sparse, constructed, and not keys.

### 4.3 The 103 selected rows

| Class | Rows | Astra's evidence | Reader C's rerun |
|---|---|---|---|
| A. P3 twelve | 12 | digest equals the P4 route (`crosscheck.py`) | `crosscheck.py` rerun: 12 match; own digests equal; seeds, indices, shift signs equal the archive's list |
| B. prior full-adjugate | 4 | recorded digest in `prior_bezout.txt` | own digests equal; the full-adjugate code was not available to rerun |
| C. other | 87 | equation and reduction only | equation, reduction, and comparison with own shifted solve |

Points to keep:
- `crosscheck.py` substitutes FLINT multiplication into the pinned solver, so class A tests the pinned control
  flow and reductions, not the pinned multiplier.
- A and B are disjoint.
- In every one of the 103 rows, one of `±1` alone is usable. None exercises a combined certificate.
- The correction's condition `gcd(d, n(f+ag)) = 1` is weaker than the P4 workaround's
  `gcd(n(g), n(f+ag)) = 1`. It matters in exactly the four class-B rows.
- Counts: 75 rows have both `±1` P4-usable, 15 only `+1`, 13 only `-1`.
- No count is a frequency under any proposal law.

Reader C's own first-pass checks: 114,321 small-degree pairs, and three constructed `N = 2048` inputs per
modulus where `f`, `f+g`, `f-g` are all refused.

Parent's checks: Astra's ZIP manifest verifies; `report.py`, `small.py`, `norm_fixture.py`, `example.py`
rerun to identical output. The parent did not rerun `crosscheck.py`, `setup_check.py`, the 103-row generation,
the timings, or reader C's code.

### 4.4 Change to the admitted key law if adopted

With q-unit inputs:

| Predicate | Accepted set |
|---|---|
| Pinned generator | `T = {gcd(n(f), n(g)) = 1}` (Falcon's condition) |
| P4 workaround, shifts ±1 | `T ∪ {gcd(n(f+g), n(g)) = 1} ∪ {gcd(n(f-g), n(g)) = 1}` |
| Correction with short list `A` | `I_A = {gcd(d, {n(f+ag) : a in A}) = 1}` |
| Full correction | `I = {(f,g) = R}` (Stehlé–Steinfeld's condition) |

`T ⊆ T_±1 ⊆ I_±1 ⊆ I`. The weight of the added keys is not estimated. Enlarging the support implies no
security gain. Decision-NTRU would have to be restated for the new law, and the reliability analysis redone.

Reader C's reasons not to implement yet: reduction termination and size unproved; a short list makes the law
implementation-defined; the full list costs more; reliability and the Decision-NTRU instance distribution
change; constant-time and erasure are untreated; prior-art search incomplete.

## 5. Prior art (descriptive; no novelty claim in either direction)

**Anonymous preprint, unrefereed, provenance unverified:** "Fast Re-Randomization and Galois-Derived
Multi-Challenge Proofs for Module-LIP", PDF creation date 2026-07-28, 37 pages,
`https://harylo.github.io/files/preprints/fast-rerandomization-and-galois-derived-multi-challenge-proofs.pdf`,
sha256 `1f0a946c4219261be450e03c35ab1c4f1b765216c8e8f2af06ca60dea8024d89`. Downloaded and hash-matched by
reader C, reader I and the parent. (The parent's instruction to reader I quoted a wrong hash fragment "975b";
that was the parent's typing error. The file is the same.)

- **Theorem 27:** for every primitive pair, `gcd(|N(g)|, {|N(f+ag)| : a in {0, 1, X, ..., X^{n-2}}}) = 1`.
- **Lemmas 28–29:** split `|N(g)|` into pairwise coprime factors without factoring; combine the candidates
  by CRT into a single `h` with `gcd(|N(f+hg)|, |N(g)|) = 1`; then one ordinary solve.

How it relates (reader I, having read §2.4, §3.1–3.3, Appendix A.1–A.3; the rest by keyword search):

| Our statement | In the preprint's passage? |
|---|---|
| (a) Coprimality criterion | Yes, for monomial shifts, same mechanism. Integer shifts collide modulo small `p` and need the extra inequality `r_p <= (p+1)/2`, which the passage does not contain. Neither statement formally implies the other |
| (b) Exact index identity with multiplicities, non-primitive pairs | Not in the passage |
| (c) Sharpness (`N-1` candidates can fail) | Not found anywhere in the file by keyword search |
| (d) Correcting a scaled solution after the solve, interval preserved | Not there. The preprint combines shifts before one determinant-1 solve. Reader C notes the two routes give the same output after one reduction |

Lemmas 28–29 apply verbatim to integer shifts and give an integer `h` (reader I checked both proofs; finite
check on 3,262 primitive pairs at `N = 4, 8`).

Other sources read:
- **Pornin–Prest, ePrint 2019/015:** solver refuses when the norm gcd does not divide `q`; gives a
  solvable-but-refused example. No post-solve correction.
- **Falcon specification v1.2, Algorithm 6:** aborts and restarts on non-coprime base case.
- **Stehlé–Steinfeld (journal version of ePrint 2013/004):** ideal coprimality, generic HNF/Babai solving.
- **Cohen, GTM 193, ch. 1; K. Conrad "Primitive vectors and SL_n"; Pernet–Stein; ModFalcon 2019/1456:** generic
  background, no correction of this form.
- **MathOverflow 26549 and K. Conrad "Ideal factorization" Thm 7.10:** the ideal norm is the gcd of norms of
  all elements, and the content of `N(alpha + beta T)` (Kronecker). MathOverflow remarks it is not clear which
  finitely many elements suffice.
- **Hensel (fixed divisors), seen in search snippets only:** the fixed divisor of a degree-`k` integer
  polynomial is the gcd of its values at `k+1` consecutive integers.

Reader I's observation, proved given those two classical statements: with `F(T) = n(f + Tg)`, Kronecker gives
`content(F) = [R:(f,g)]` and Hensel gives window-independence, but together they yield only
`[R:(f,g)] | D`. The identity is the extra fact that they coincide here, supplied by `r_p <= min(p, N)`.
None of the sources opened states the identity for `N` consecutive integer shifts, or its sharpness. That is a
statement about a short search.

Not obtained: ePrint 2023/290, 2025/1239, 2019/1468 (server returned error pages). Search terms not exhausted:
fixed divisors of binary norm forms, content of a norm polynomial.

## 6. Open items, in the parent's order of importance

1. Proof (or counterexample) that the exact reduction in the determinant-`qd` solve terminates with bounded size.
2. Independent check of Variant B's raised Fourier budget (`2^2048`) and of reader I's Lemma U.
3. Any lower bound on the short-shift probabilities; any statement under the Gram–Schmidt filter.
4. A real prior-art search: the three unobtained ePrints, the provenance of the anonymous preprint, and the
   fixed-divisor literature for the exact identity.
5. Weight of `I \ T` under the proposal law, and the restated Decision-NTRU instance distribution, before any
   generator change is considered.
6. Class B's full-adjugate construction has never been rerun by anyone but Astra.
7. The twelve P3 rows have not been rerun with the pinned multiplier (only with FLINT substituted).
8. The full reading of the OpenAI manuscripts remains undone.

## 7. Files

In this directory:
- `ideal-index-first-pass/` (FIRST_PASS.md, COMMANDS.md, scripts, outputs, SHA256SUMS)
- `ideal-index-second-pass/` (SECOND_PASS.md, SOURCES.md, reconcile.py, aux_checks.py, rerun outputs, SHA256SUMS)
- `modular-correction/first-pass/` and `modular-correction/second-pass/` (reports, code, outputs, SHA-256 lists)

M1's report and addendum are in the original project, PR #3 branch, under `puncture/burn/ibe/m1/session/`
(`M1.md`, `COMPARISON.md`, `FROZEN_DERIVATION.md`, `RESULTS_AT_FREEZE.md`, `ADDENDUM.md`, `addendum/`).
