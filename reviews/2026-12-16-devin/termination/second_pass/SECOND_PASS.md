# SECOND_PASS — audit of `research/prior-audit/termination.md` against the frozen first pass

Audited: `github.com/ngzhengyu9797/shifted-norms` at `6aa893bb1cfba27f551c771a3040da18bec9e623`, files
`research/prior-audit/{termination.md, pinned_replay.py, pinned_replay.jsonl, verify_replays.py, verify_replays.txt, full_adjugates.txt, README.md}`
and, for context only, `reviews/README.md`, `reviews/2026-12-14-devin/CONSOLIDATED_REPORT.md` and
`reviews/2026-12-14-devin/modular-correction/second-pass/SECOND_PASS.md` (grep-level reading: they list termination and size of the determinant-`qd` solve as open).

Not opened: `shift-sets.md`, `bounds.md` (excluded when extracting the tree; never read), `citation-draft.md`, `intervals.*`, `sanity.*`, `check_shifts.*`.
`shift_data.json` was read only by `verify_replays.py`.

The first pass (`FIRST_PASS.md`, `first_pass.zip`, sha256 `a8150dfa…e5ae01a4`) is unchanged; `sha256sum -c` on its manifest still passes.
The repository checkout stayed detached at `9917e68` and clean; commit `6aa893b` was read with `git show` / `git archive` into a scratch directory. `lift.py` is identical at both commits.

Labels: **[P]** proved, **[N]** numerically checked (range stated), **[A]** assumption, **[–]** not verified.

## 0. Verdict

| Item in `termination.md` | Verdict |
|---|---|
| §1 termination, no zero denominator, `z > 0` | **Confirmed [P]**; same argument as my Theorem 1 / Lemma 1. Two wording remarks (§1 below). |
| "exactly `log₂ N` projection roundings" | **Confirmed [P]** as *rounding passes* (one vector rounding per `reduce` call). In coefficient terms that is `2N − 2` floor divisions (4094 at `N = 2048`). |
| §2 bound `B = 16(N+1) L P T` | **Confirmed [P]** under the stated base assumption. Every intermediate estimate is correct; none failed in any test. |
| Base assumption `|u|, |v| ≤ T` | **Correct as an assumption [A]**; it holds for the pinned code by the GMP specification of `mpz_gcdext`. It cannot be dropped for the intermediates (explicit counterexamples, §2.4), but it is not needed for the final output (§4). |
| 217,138 bits | **Confirmed [N, exact integer arithmetic]**: `B.bit_length() = 217138` for `M = 2²¹`. |
| §3 correction, sign convention, odd `d`, centred `k`, `d = 1` | **Confirmed [P]**; agrees with my Q3. §3 is silent on three points that my Q3 covers (§3 below); no contradiction. |
| Replays | `verify_replays.py` reproduces `verify_replays.txt` byte for byte; both optional full replays were rerun and match (§5). |

No error was found in `termination.md`. Both bounds are valid. Mine is tighter for every input: 132,133 versus 217,138 bits at the quoted parameters.

## 1. Section 1 (procedure and termination), step by step

| Statement | Check |
|---|---|
| Descent `h h̄ = h↓(X²)`; nonzero stays nonzero | [P] `K_n` is a field; same as my (E4). |
| Base: `u f₁ + v g₁ = d`, return `(−q v, q u)`; raise iff both zero | [P] matches `scaled`, lines 92–96. `f₁ = N(f)`, so `d = gcd(|N f|, |N g|)`. |
| Lift `F = F↓(X²) ḡ`, `G = G↓(X²) f̄` preserves the determinant | [P] `f G − g F = (f f̄) G↓ − (g ḡ) F↓`. |
| `D > 0` at every embedding; `D B = z`, `z` a positive integer; no zero denominator | [P] The text's justification is brief. Complete version: uncancelled, the recursion returns `z = N_{K_n/Q}(D) = Π_σ σ(D) > 0`; each cancellation divides by `c = gcd(content, z) ≥ 1` (nonzero because `z ≠ 0`), so `z` stays a positive integer and `D B = z` is preserved. The only division by a possibly-zero quantity in `adj` would need input `0`, unreachable since `D ≠ 0` and relative norms of nonzero elements are nonzero. |
| `b_i = ⌊t_i + 1/2⌋`; new projection `t − b ∈ [−1/2, 1/2)`; tie `+1/2 → −1/2` | [P] the code computes `(2x + z) // (2z)` with `2z ≥ 2`. |
| "No loop that must converge" | [P] there is no `while` in `adj`…`scaled`; recursion depth `log₂ N + 1`. |
| "exactly `log₂ N` projection roundings … eleven" | [P] counts `reduce` calls. Each call rounds `n` coefficients, total `2N − 2`. [N] both counts asserted on every input of §6. |
| "optional final residual check computes one more projection without rounding" | [P] this is `finish(..., verify=True)`. Note the *replay's* twelfth step is different: `pinned_replay.py` calls `reduce_exact` after undoing the shear, which does round. The README describes it correctly ("a twelfth after undoing the shear"). |

Wording remarks, not errors:
1. "Dividing numerator and denominator by a common positive integer" should say the divisor is positive *because* `z ≠ 0`; the text does not give the reason.
2. The first paragraph is about the P1/P2 archive code. The replay exercises the shifted determinant-`q` route (`alg.ntru_solve` raises `ValueError` when the scalar gcd is not 1), not `lift.scaled` with `d > 1`. The document says this itself; the replay is therefore no evidence about the `q d` solve with `d > 1`.

## 2. Section 2 (height bound), step by step

Notation of the draft: `M = max(2, ‖f‖₁, ‖g‖₁)`, `T = M^N`, `H = M^{N/n}` at degree `n`, `W = 2H²`, `P = 2^N T²`, `L = N(NT + qT²)`, `B = 16(N+1) L P T`.

### 2.1 Each estimate

| Estimate | Proof check | Exact test |
|---|---|---|
| `‖f_n‖₁, ‖g_n‖₁ ≤ H`, `d ≤ T` | [P] negacyclic product is submultiplicative in the 1-norm; `d ≤ max(|f₁|, |g₁|)`. | pass |
| Embedding lower bound `√D ≥ H^{1−n}` | [P] if `f_n ≠ 0`: `Π_σ |σ f_n| = |N(f_n)| ≥ 1` and each factor `≤ ‖f_n‖₁ ≤ H`, so each `≥ H^{1−n}`; `√D ≥ max(|σf_n|, |σg_n|)`. Same as my (E4). | implied by the next row |
| Reduced-output formula `F = f t − q d g*/D`, `G = g t + q d f*/D` | [P] verified: `f G − g F = q d (f f* + g g*)/D = q d` and `(F f* + G g*)/D = t`; a pair is determined by its determinant and projection. This is my Lemma 2 written in coordinates. | — |
| `|σF|, |σG| ≤ nH/2 + q d H^{n−1} ≤ NT + qT²` | [P] `|σ t| ≤ ‖t‖₁ ≤ n/2`; `|σ g*|/σ(D) ≤ 1/√σ(D) ≤ H^{n−1}`. Coefficients are bounded by the largest embedding. | pass (exact, per coefficient) |
| Reduced 1-norms `≤ L`; base `q|u|, q|v| ≤ qT ≤ L` | [P] given the base assumption. | pass |
| Lifted 1-norm `≤ L H`; `‖D‖₁ ≤ W`; `‖A‖₁ ≤ L W` | [P] | pass |
| Adjugate: numerator `≤ W^{n−1}`, `z ≤ W^n`, internal products `≤ W^n` | [P] induction "input 1-norm `≤ w` at degree `n` ⇒ numerator `≤ w^{n−1}`, scalar `≤ w^n`": degree 1 gives `(1, a)`; the relative norm has 1-norm `≤ w²`, induction at `n/2` gives `(w²)^{n/2−1}` and `(w²)^{n/2}`, and multiplying by `ā` costs one factor `w`. Cancellation only decreases. | pass |
| `W^n = 2^n T² ≤ P` | [P] | pass |
| Numerator `≤ L P`; `‖b‖₁ ≤ L P + n`; `‖b f‖₁ ≤ H(LP + n)` | [P] `|b_i| ≤ |x_i|/z + 1/2` and `z ≥ 1`. | pass |
| `2x + z`, `2z`, `b z`, determinant and adjugate checks, unfolded products `≤ B` | [P] `2LP + P`, `2P`, `LP + P/2`, `H L`, `W^n`; all below `2 L P T ≤ B`. | pass (`max ≤ B` exact) |
| Bit length `O(N log M + N + log q)` | [P] | — |

"pass" = exact integer comparison in `scripts/audit_tower.py` on every input of §6; zero violations.

### 2.2 The 217,138-bit figure

`M = 2048 · 1024 = 2²¹`, `T = 2^{43008}`. Exact evaluation: `B.bit_length() = 217138` (`log₂ B = 217137.9993`). Confirmed. For comparison my bound evaluates to `log₂ = 132131.9987`, i.e. at most 132,132 bits; the first pass quoted 132,133 after rounding up twice. Both statements are true.

### 2.3 Comparison of the two bounds

    proposed:  B  = 16 (N+1) · N (N T + q T²) · 2^N T² · T        ≈ q · 2^N · M^{5N}
    mine:      M₁ = N (N + 2q) · (‖f‖₁² + ‖g‖₁²)^{3N/2}           ≤ q · 2^{3N/2} · M^{3N}   (up to polynomial factors)

- **Both valid**, under the same base assumption, and both cover unfolded products. `M₁ ≤ B` for every input (`B / M₁ ≥ M^{2N} 2^{−N/2} > 1` since `M ≥ 2`).
- **Why mine is tighter: two factors of `T`.**
  1. The draft bounds `q d H^{n−1}` by `q T · T`. Using `d² ≤ N(f)² + N(g)² ≤ N(D_n) = Π_σ σ(D_n)` gives `d/√σ_j(D) ≤ Π_{i≠j} √σ_i(D) ≤ S_n^{n−1}`, i.e. `q T` instead of `q T²`.
  2. The draft bounds the multiplier by the numerator (`z ≥ 1`) and then multiplies by `H ≤ T`. Bounding `b` through `|σ t|` and `σ(D) ≥ S_n^{−2(n−1)}` keeps `b·f` below the numerator bound, so the last factor `T` disappears.
- **Where the draft is tighter:** its `2^N` (from `W = 2H²`) against my `2^{3N/2}` (from `S₁² ≤ 2M²`) when `‖f‖₁ = ‖g‖₁`; this is 1024 bits at `N = 2048`, against 86,016 bits gained from the two factors of `T`. My bound stated with the embedding quantity `S` has neither loss.
- **Scope:** mine also covers `certificate`/`finish`; the draft says its bound covers the scaled solve only.
- **Gaps.** Draft: none found beyond the explicit base assumption. Mine: the first-pass text gives Theorem 2 as a proof sketch for the dominant term rather than a line-by-line list, and its correction-step part was checked only on 459 + exhaustive small cases [N]. The line-by-line table of §2.1 fills that for the scaled solve since `M₁`'s derivation uses the same list of quantities.
- Neither bound is claimed tight. Measured maxima are about `2 log₂ N(D₂)` bits (the uncancelled scalar inside `adj` and the degree-2 numerator), i.e. roughly `T²`-sized.

### 2.4 The base assumption

- The draft's "conventional reduced extended gcd, `|u|, |v| ≤ T`" is an assumption about the primitive. For the pinned code (`gmpy2.gcdext` → `mpz_gcdext`) it follows from the GMP manual: normally `|s| < |b|/(2g)`, `|t| < |a|/(2g)`, exceptional cases have cofactors in `{0, ±1}`. So `|u|, |v| ≤ max(1, T/2)`. [A, documented]; [N] the sharper `u² + v² ≤ f₁² + g₁²` held in all ~27,000 base cases.
- "including a zero input by taking its coefficient zero": consistent with GMP (`s = 0` iff `g = |b|`).
- "Any implementation using a different representative can normalize it by a single integer division": correct [P]. For `g₁ ≠ 0` take `u' ≡ u (mod g₁/d)` centred, `v' = (d − u' f₁)/g₁`; then `|u'| ≤ |g₁|/(2d)`, `|v'| ≤ 1 + |f₁|/(2d)`.
- **The assumption cannot be removed for the intermediates [N, explicit].** Feeding the valid pair `(u + k g₁/d, v − k f₁/d)` with `k = 10³⁰` and `10³⁰⁰` at `N = 2, 4, 8` makes the lifted pair, `A`, the numerator and `b` at degree 2 grow with `k` (1016–1025 bits against `B` of 43–125 bits). Both `B` and `M₁` are exceeded; the failing steps are exactly "base ≤ L", "lifted ≤ LH", "‖A‖ ≤ LW", "numerator ≤ LP", "‖b‖", "‖bf‖" (`outputs/campaign.txt`, lines `BEZ`).
- Quantitative replacement [P]: with `ρ = √(u² + v²)` for whatever pair the primitive returns, my bound holds with `q` replaced by `q · max(1, ρ / S^N)`; only degree-1 and degree-2 quantities are affected.

## 3. Section 3 (correction and division) against my Q3

| Draft statement | Check |
|---|---|
| `k = A F' + B G' mod d`; `k f ≡ F'`, `k g ≡ G'`; subtract, divide by `d`, determinant `q` | [P] `k f ≡ F'(A f + B g) + B(f G' − g F') ≡ F'`. Same as mine. |
| "A formulation that adds the correction uses the negative representative" | [P]; [N] the adding form with `red(−k)` gave the identical pair in 18,840 exhaustive cases. For odd `d` the centred set is symmetric, so both are centred. |
| `(f, g) = R_N ⇒ d` odd, "only one prime over 2" | [P] `d` even ⇔ `f, g ∈ (1 + X)`. [N] `d` even ⇔ `f(1), g(1)` both even, exhaustive ranges. |
| Odd `d`, `k_i ∈ [−(d−1)/2, (d−1)/2]` ⇒ `(t_i − k_i)/d ∈ [−1/2, 1/2)`, upper endpoint strict; `d = 1 ⇒ k = 0` | [P] identical to mine. |
| Certificate search finite for the default `N − 1` shifts; external iterators excluded | [P] finiteness. The draft claims no more here. |

Points on which §3 is silent and my Q3 adds (no conflict):
1. **Uniqueness.** The centred `k` is the only multiplier that keeps `[−1/2, 1/2)` (the class mod `d` is forced, and `k + d m` shifts the projection by `−m`).
2. **Completeness of the default list.** For odd `d` the default list returns a certificate iff `(f, g) = R_N`; `N − 1` tries can be necessary. I did not compare this with `shift-sets.md` (not read, as instructed).
3. **Even `d`.** The draft only uses "unit ideal ⇒ odd `d`". My additions stand: for even `d` no certificate exists; for odd `q` the equation is then unsolvable; for **even `q`** it can be solvable while the step declines (`f = g = 1 + X`, `q = 2`, solution `F = 0`, `G = Σ(−1)^i X^i`; [N] `N = 2, 4, 8`). More generally the step succeeds iff `(f, g) = R_N`, which is stronger than `q ∈ (f, g)`. A fixed residue system cannot be centred for even `d` (residue `d/2` needs a sign chosen from the projection).

The draft's last sentence ("does not authorize changing the sampling law") is outside the mathematics; not assessed.

## 4. Stronger results

**Theorem A [P] (the base assumption is irrelevant to the output for unit ideals).** If `(f, g) = R_N`, the pair returned by `scaled` is the unique pair with `f G − g F = q d` whose projection lies in `[−1/2, 1/2)^N`. In particular it does not depend on which Bézout pair the degree-one step returns.
*Proof.* Two integral pairs with the same determinant differ by `c·(f, g)` with `c ∈ K_N` and `c f, c g ∈ R_N`. If `1 = a f + b g` then `c = a(cf) + b(cg) ∈ R_N`. So all solutions form one coset of `R_N·(f, g)`; the projection of `c·(f,g)` is `c`, and a coset contains exactly one pair with projection in the half-open cube. `reduce` at the top level returns such a pair. ∎
Consequences: for unit ideals the bound on the *final* pair, `|coeff| ≤ q S^{N−1} + (N/2) S`, needs no assumption on `gcdext`; and any two correct implementations of the tower agree on the output.
[N] exhaustive `N = 2` (coefficients in [−2,2]) and `N = 4` ([−1,1]), four alternative Bézout pairs each, plus 1,701 random unit-ideal cases with `d > 1` at `N = 4, 8` (including the Pornin–Prest degree-4 witness): output always identical.

**The unit hypothesis is needed [N, explicit].** `N = 2`, `f = g = −2 − X`, `q = 1`, `d = 5`: GMP's pair gives `(F, G) = (2 − X, 0)`, the pair shifted by `k = 1` gives `(0, −2 + X)`. Both are valid reduced outputs.

**Theorem B [P] (reduced levels need no assumption).** For every level `n ≥ 2` and any Bézout pair, the reduced pair satisfies `|coeff| ≤ q S_n^{n−1} + (n/2) S_n` (first-pass Lemma 2; its proof never uses `u, v`). [N] confirmed in the adversarial-Bézout runs (`lemma2_reduced_levels_ok: true` in all nine).

**Sharper constant in the draft's own framework [P].** In the draft's 1-norm terms `√σ(D) ≤ √2·H`, so item 1 of §2.3 gives `d/√σ_j(D) ≤ (√2 H)^{n−1}` and `q d H^{n−1} ≤ qT²` can be replaced by `q 2^{N/2} T`. Then `L' = N(N + q 2^{N/2}) T` and `16(N+1) L' P T` is a valid bound, about 41,984 bits smaller at the quoted parameters (about 175,154 bits), with no other change to the draft's argument.

I could not remove the assumption for the *intermediate* integers; §2.4 shows that is impossible without constraining the primitive.

## 5. Replays

| Step | Result |
|---|---|
| `python3 -B verify_replays.py` on the recorded files (tree at `6aa893b`, Python 3.10.12) | output identical to `verify_replays.txt` (`diff` empty) |
| Optional: `experiments/ideals/bezout.py` (four full-adjugate runs) | rerun on a disposable copy; the four certificate lines equal `full_adjugates.txt` except timings |
| Optional: `pinned_replay.py` (12 shifted solves, archive `c57941c`, falcon.py `5145a81`, `P2_VERIFY=1`, `Q2048=16760833`) | rerun; all 12 rows equal the recorded ones except `cpu_s` (41.6–44.4 s each); blob checks, eleven degree checks plus one, and digests all passed |
| `verify_replays.py` on my regenerated files | exit 0, same two lines |

Environment differences: Python 3.10.12 and `numpy 2.2.6` instead of 3.12 / 2.3.5 (`outputs/pip_freeze.txt`); `pycryptodome` and `beartype` unpinned.
Not run: `intervals.py`, `sanity.py`, `check_shifts.py` (not part of the task; `check_shifts.py` would regenerate `shift_data.json`), the setup certification, and any archive script beyond the three modules imported by the replay.
What the replays show: reproducibility of 16 digests on selected public inputs. They do not test the size bound or the `d > 1` scaled solve.

## 6. Numerical tests of both bounds (own code, exact integer comparisons)

`scripts/audit_tower.py` is a fresh instrumented implementation; it records every integer including unfolded products, checks each estimate of §2.1, `max ≤ B` and `max ≤ M₁` exactly, the rounding counts, and equality with `lift.scaled`.

| Set | Range | Step violations | Largest measured/bound (bits): mine | proposed |
|---|---|---|---|---|
| Exhaustive | `N = 2`, coefficients [−3,3]; `N = 4`, [−1,1]; `q ∈ {1,2,17}`; 26,880 runs | 0 | 0.81 | 0.37 |
| Structured | 450 runs, `N ≤ 32`, six `q`: monomials, equal pairs, constant `±1024` vectors, `(h, h(1+X))`, all-even, zero `g` | 0 | 0.92 | 0.61 |
| Random | 504 runs, `N ≤ 64`, `β ∈ {1,2,7,1024}`, six `q` | 0 | 0.81 | 0.61 |
| Adversarial hill-climb | maximise measured/bound over inputs, `N ∈ {2,4,8}`, `β ∈ {1,3,1024}`, `q ∈ {1, 16760833}`, 3 restarts each | 0 | 0.92 | 0.60 |
| `N = 2048`, `q = 16760833` | the three first-pass inputs | 0 | see below | |

| `N = 2048` input | measured max | `M₁` for that input | `B` for that input |
|---|---|---|---|
| repository fixture (`M` 17 bits) | 49,291 | 106,860 | 175,168 |
| uniform `[−1024, 1024]` | 61,474 | 125,914 | 206,810 |
| all `±1024` (`d` 22,528 bits) | 64,708 | 132,132 | 217,138 |

Observations [N]: the ratio closest to 1 for my bound (0.92) occurs at trivial inputs such as `f = 0, g = 1` with large `q` at `N = 2`, where the bound is 26 bits and the measured value 24 (`q` itself). In the random and adversarial sets at `N ≥ 8` nothing exceeded 0.61 of mine or 0.38 of the proposed bound. The hill-climb is a heuristic search, not a worst-case proof.

## 7. Status summary

- **Confirmed by proof:** all of `termination.md` §1, §2 (under its base assumption) and §3.
- **Corrections:** none required. Suggested clarifications: "roundings" = passes (`2N − 2` coefficient roundings); state why the cancelled divisor is nonzero; say the base bound is a property of the gcd primitive (true for GMP), not of the algorithm.
- **Not verified:** anything in `shift-sets.md` / `bounds.md`; tightness of either bound; library scratch, memory, running time; the setup certification.
- **New in this pass:** Theorem A (canonical output for unit ideals, independent of the Bézout pair), the non-unit counterexample, the adversarial-Bézout counterexamples to any assumption-free intermediate bound, and the one-line improvement `L' = N(N + q 2^{N/2})T`.
- No cost, constant-time, security, novelty or deployment claim is made. Nothing was changed in any repository.

## 8. Commands

    # read-only extraction of the audited commit (repository checkout stays at 9917e68)
    git -C ~/repos/shifted-norms archive 6aa893bb1cfba27f551c771a3040da18bec9e623 | tar -x -C ~/work/tree6aa \
        --exclude=research/prior-audit/shift-sets.md --exclude=research/prior-audit/bounds.md
    (cd ~/work/tree6aa/research/prior-audit && python3 -B verify_replays.py | diff -u verify_replays.txt -)

    python3 -m venv .venv && .venv/bin/pip install python-flint==0.9.0 gmpy2==2.3.2 numpy==2.2.6 sympy==1.14.0 mpmath==1.3.0 pycryptodome beartype
    export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=~/repos/shifted-norms/experiments/correction:scripts
    .venv/bin/python scripts/campaign.py                > outputs/campaign.txt
    .venv/bin/python scripts/run2048_audit.py           > outputs/run2048_audit.txt
    .venv/bin/python scripts/bezout_dependence.py       > outputs/bezout_dependence.txt
    .venv/bin/python scripts/bezout_dependence_unit.py  > outputs/bezout_dependence_unit.txt

    # optional full replays, on a disposable copy of the tree (cp -r ~/work/tree6aa ~/work/replaycopy)
    cd ~/work/replaycopy/research/prior-audit
    export PYTHONPATH="$PWD/../../experiments/bounds:$PWD/../../experiments/correction"
    (cd ../.. && python -B experiments/ideals/bezout.py > rerun_full_adjugates.txt)
    export ARCHIVE=~/work/archive FALCON_PY=~/work/falconpy      # c57941c and 5145a81, detached
    export PYTHONPATH="$PYTHONPATH:$ARCHIVE/puncture/burn/ibe/extract:$FALCON_PY" KEYDIR2048="$(mktemp -d)" P2_VERIFY=1 OPENBLAS_NUM_THREADS=1 Q2048=16760833
    python -B pinned_replay.py > rerun_pinned_replay.jsonl && python -B verify_replays.py

Sources: the files listed at the top; GMP manual, "Number Theoretic Functions" (`mpz_gcdext`); first-pass sources unchanged.
