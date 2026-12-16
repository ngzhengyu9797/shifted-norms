# SECOND PASS — audit of the reviewer's derivations (M1-PR3-independent-review.zip)

Date: 2026-12-14. Author: the same fresh reader who froze `FIRST_PASS.md`. Research mathematics only.
No security, deployment, novelty or population-frequency claim is made anywhere below.

Frozen first pass: untouched. `sha256sum --check SHA256SUMS` in the frozen directory still reports all files OK
(re-run at the end of this pass); tarball `m1_first_pass_frozen.tar.gz` sha256
`66dd891abbfc13cbe2e6faca93b6470c174123fee177b7ed5c30b2b444f3d4a6`.

Labels used: **proved** (argument checked line by line by me in this pass), **finite check** (computation),
**model**, **simulation**, **not audited** / **not rerun** (stated plainly).

## 0. What was opened in this pass

* The review zip, sha256 `5cf34c696895ac546d700f824a1a740887d7f48e0624e6fd0a41c4a0543d3bb0`. Its `SHA256SUMS`
  was verified first: 32 files, all `OK`, exit 0 (`out_review_sha256_check.txt`).
  Read in the requested order: `review.md`, `ideal-index.md`, `short-shifts.md`, `math-note.md`, then the scripts (`SOURCES.md` says which
  were read line by line and which were only executed).
* The preprint of item 5 and two web pages (section 6 lists every source and every search query).
* **Not opened:** PR #3, the branch `devin/1797239955-m1-session`, any path under `puncture/burn/ibe/m1/`, or the
  repository itself. The lifted restriction was not used. Statements in `review.md` about "frozen A.4 of the M1
  report" are therefore audited only as mathematics stated inside the bundle, not against the PR text.
* No repository was changed, no PR opened, nothing pushed.

## 1. `ideal-index.md` — step-by-step audit

**Verdict: the proof of `D = gcd(n(g), {n(f+ag) : a ∈ A}) = [R:(f,g)]` is correct. I found no false step.**
It is the same proof as `FIRST_PASS.md` Theorem 1 (local valuations `m_P`, one "excess" place for `g`, at most
one forbidden class per remaining place, `r_p <= min(p, N)`), written more tersely. Line numbers refer to
`ideal-index.md`.

| Line | Step | Status | Comment |
|---|---|---|---|
| 11 | Zero inputs: `D = 0` for `f = g = 0`, index infinite | correct (convention) | Same convention as first pass. |
| 13 | Every norm is divisible by `p^{e_p}`, `e_p = Σ d_P m_P`, "the exponent of `p` in `[R:I]`" | correct; **stated without proof** | Uses `I = Π P^{m_P}`, `N(P^m) = p^{d_P m}` and `N(J) | n(h)` for `h ∈ J`. Standard Dedekind facts; valid at the ramified prime above 2 as well (`d = 1`). First pass states the same facts as (1). |
| 15 | If `v_P(g) = m_P` for all `P | p` then `n(g)` attains the exponent | correct | `v_p(n(g)) = Σ d_P v_P(g)`. Covers `f = 0`. |
| 15 | Otherwise at a place with `v_P(g) > m_P`, `f+ag` has valuation exactly `m_P` for every `a` | correct | `v_P(f) = m_P < v_P(ag)`; also for `a = 0` and `p | a`. |
| 15 | At any other place, after dividing by a uniformizer power, "a cancellation is impossible or excludes just one class `a mod p`" | correct; **one implicit point** | At these places `v_P(g) = m_P`, so the residue of `g/π^{m_P}` is non-zero and the bad `a` satisfy `a ≡ -f'/g'` in `R/P`; since `Z → R/P` factors through `F_p`, this is at most one class mod `p`. The text does not say why the `g`-residue is non-zero. |
| 15 | "at most `r-1` classes are forbidden" | correct | One place is the excess place. |
| 17 | "There are at least `r` classes in the list" | correct; **implicit** | Needs: `N` consecutive integers meet `min(p, N)` classes, and `r <= min(p, N)`. |
| 17–21 | `2`: unique prime; split `p > N`; otherwise `k <= v_2(p^{2^j}-1) = max(v_2(p-1), v_2(p+1)) + j`, so `2r <= p+1` | correct | Lifting-the-exponent for `j >= 1`: `v_2(p-1)+v_2(p+1)+j-1`, and `min(v_2(p∓1)) = 1`. Same inequality `r_p <= (p+1)/2` as first pass. |
| 22 | A permitted `a` attains all minima over `p`; minimum over the list prime by prime | correct | This is where **prime powers** are handled: the equality is of `p`-adic valuations, not of radicals. No gap. |
| 22 | `g = 0` | correct | `D = |n(f)| = [R:(f)]`. The case `f + ag = 0` for some `a ∈ A` needs no separate treatment (then `m_P = v_P(g)` everywhere). |
| 24 | If `f` or `g` is a unit mod `q`: `q ∈ I` iff `I = R` | correct | `(f, q) = R ⊂ I`. |
| 28 | Global CRT step for sharpness (below) | correct | |
| 30 | "I reran [the degree-2048 example] and got 12289 through shift 2046, then 1" | **not rerun by me** | Needs `crit.py` from the PR; only `check_tight.json` was read. |
| 34 | Individual-shift obstruction for any finite list | correct | Distinct split primes `p_a`, same CRT pattern. |
| 36 | Gaussian example `f = 11+10i`, `g = 7-11i` | correct (finite check `aux_checks.py` [3]) | Norms 221, 170, 325; gcds 17, 5, 13. Note it illustrates "no pair of the three norms `n(f), n(g), n(f+g)` is coprime"; it is **not** an example where the shifts `0, ±1` all fail: `n(f-g) = 457` is prime, so shift `-1` succeeds. The text does not claim otherwise. |
| 40–42 | Counts | reproduced | `ideal_norm.py` and `shear_test.py` reruns identical (section 5). |

**Prime powers.** Supported: the argument is valuation-exact at every `p`, including `p = 2` (totally ramified, `r = 1`,
so no class is ever forbidden). **Zero inputs.** Supported. **Global CRT step.** Supported, see next paragraph.

**Sharpness construction (line 28), checked in detail.** Take a split `p` (`p ≡ 1 mod 2N`; existence is Dirichlet,
or the explicit `p = 12289` at `N = 2048` — the text uses existence without saying so). `g`: any lift of
`(0, 1, …, 1)` over the primes above `p`; it is automatically non-zero. `f` is then chosen by CRT over finitely many
pairwise coprime prime ideals: `f ≡ -a` at a separate prime `P_a | p` (`g ≡ 1` there) for each of at most `N-1`
shifts, `f ≡ 1` at `P_0` and at every other prime ideal containing `g`. The prescriptions never collide because
no `P_a` contains `g`. Then every prime ideal containing `g` has `f ≡ 1`, so `(f, g) = R`; `P_0 ∋ g` and
`P_a ∋ f + ag` give `p | n(g)` and `p | n(f+ag)`. Adding `f ≡ g ≡ 1 mod q` (`q != p`) is compatible. This is
equivalent to the first-pass repair `f → f + p h` (first pass fixes both residues mod `p` first and then moves
`f` inside its class mod `p`; the reviewer fixes `g` globally first). Both are valid; neither is more general.

Two remarks that neither document states, both **proved** by the same construction:
1. The hypothesis "N consecutive integers" is about residue classes, not cardinality: a list of any length whose
   members fall in at most `N-1` classes modulo one split prime `p` (e.g. `{0, p, 2p, …}`) also fails for a suitable
   coprime pair.
2. The identity also holds for the monomial set `{0, 1, X, …, X^{N-2}}` of the preprint (section 6), with
   multiplicities and without primitivity: at a non-excess place the bad `a` are determined in `R/P`, and
   `0, 1, θ, …, θ^{N-2}` are distinct in every residue field. Finite check: `aux_checks.py` [2], 32 401 equalities
   against HNF at `N = 2, 4, 8`, no disagreement.

## 2. `short-shifts.md` — step-by-step audit

**Verdict: I found no error. Every inequality checks, and the exported numbers are valid upper bounds for the
stated events, given the Fourier lemma of `math-note.md` §3.1 (which I re-derived, below). The bounds are loose
by a factor 1.37–2.27 for an identifiable reason (section 3).**

Events. `U` = first-pass `E`. `E_A` = first-pass P1 event, `C_A` = first-pass P2 event, same unfiltered law,
same conditioning. The reviewer's table is for any `m <= 9` consecutive integers; `m = 3, 5, 9` are `b = 1, 2, 4`.

| Topic | Reviewer's step | Status | Comment |
|---|---|---|---|
| Witness (§1) | failed shift ⇒ prime `p`, `P_0 ∋ g`, `P_a ∋ f+ag`, `P_0 != P_a`; `2` and `q` excluded | proved | Same as first-pass (3)–(4). |
| Regular primes | `d ∈ {1,2,4,8}`, `Q <= 2^110`; "such `p` exceed 8" | proved | `p ≡ ±1 mod 4096/d`, so `p >= 511`. Needed so that `a - b` (`|a-b| <= 8`) is a unit, which makes the `P_a` distinct. |
| Labelled partitions (§1, §3) | group shifts by chosen prime; block of `t` shifts ↔ at most `(r)_{t+1}` ordered ideal tuples; one `P_0` per block | proved | The EGF coefficient `m![x^m] Π(1 + Σ w_{p,t} x^t/t!)` is exactly the sum over maps shifts → primes of the product of block weights. Re-implemented from the formula in `reconcile.py` (Variant A): all 18 values agree with `shifts_bound.txt` to the 13 digits printed. |
| Conditioning on `g` (§2) | constrain `g` at the `P_0`'s; for each realised `g` constrain `f ≡ -ag` at the `P_a`'s; needs independence of `f, g` and a bound uniform in the prescribed value | proved | The target class of `f` depends on `g`, which is why a sup over classes is needed; the Fourier lemma gives exactly that. No conditional law given `U` is used: the bound is on `Pr(U ∩ E_A)` under the raw law. |
| Parity (`p = 2`) | keep only "not both in `P_2`": three parity pairs, factor `3/4` | proved | `P_2 ∋ h` iff `h(1)` even; adding `P_2` doubles each residue space (`W_g = 2ΠQ`, `W_f = 2ΠQ^t`); three of four pairs. Dropping the rest of `U` only enlarges the event. |
| Fourier budget | `W_g, W_f <= 2^991 <= 2^1024` | proved | `2·(2^110)^9`. Relative error `<= 2^-30000 · 2^991`; `(1+2^-29009)^2 <= 1+2^-100`. |
| Fourier lemma (`math-note.md` §3.1) | each residue class has probability within `2^-30000` of `1/W` when `W <= 2^1024` | proved (re-derived) | The constraint set is a coset of an ideal `J`, `N(J) = W`. Dual vectors `ξ ∉ Z^N` satisfy `‖ξ‖ >= W^{-1/N}` (first-pass Lemma A gives this by AM–GM; the reviewer gets it by Smith form + Hadamard — same inequality). Per coefficient the characteristic function of the rounded Gaussian at centred frequency `u` is `Σ_l sinc(π(u+l)) exp(-2π²σ²(u+l)²)`, modulus `<= 3 exp(-2π²σ²u²)`. Hence each non-trivial character is `<= 3^N exp(-π²σ²)`: `2^-76513` (q = 16760833), `2^-36634` (q = 8380417) — finite check `aux_checks.py` [1]. |
| Overcounting (§3) | union over assignments; pairs with several witnesses counted several times | proved, and **this is the slack** | A union (first-order) bound over ordered tuples of ideals. Safe, never an undercount. See section 3. |
| `C_A` | one prime serves all shifts: `Σ_p w_{p,m}` | proved | The constant assignments. The irregular allowance `m·2^-59` is more than needed (one shift suffices); harmless. |
| Split tail, `p > 10^9` | `(N/M)^{t+1}/(tK^t)`; wheel bound `4.03981e-7` at `t = 1` | proved; value reproduced | `p = 1+Mk > Mk`, integral test. Wheel: each retained class `k_0 mod 15015` costs `k_0^-2 + 1/(15015 k_0)`. |
| Non-split regular, `d = 2, 4, 8` | two progressions `±1 mod H`, first terms plus integral | proved | Rerun value `1.592370991e-7` at `t = 1`. Very conservative: exact enumeration below 10^6 plus a tail gives `9.9e-10` (`reconcile.py`). |
| Irregular (i) `p <= 2^128`, `d <= 8`, `Q > 2^110` | `(1/Q + 2^-30000)^2 · 2^128 N^2 < 2^-69` | proved | `Q <= 2^1024` is inside the Fourier budget. |
| Irregular (ii) `p <= 2^128`, `d >= 16` | point mass `b_p <= 1/p + 1/(σ sqrt(2π))`; `1, X, …, X^{d-1}` is an `F_p`-basis of the residue field; cost `b_p^{2d}`; totals `2^-74, 2^-124, 2^-100` | proved | Constants checked for both `q` (`aux_checks.py` [1]): `0.007599 < 1/128`, `0.02316 < 1/32`. For odd `p < 64`, `d >= 128 >= 64`. |
| Irregular (iii) `p > 2^128` | fix `g`; `<= 256` such primes divide `n(g)`; 16 free coefficients at exponents `jN/16`; injectivity on blocks of length 64; `256·N·2^-80 = 2^-61` | proved | Block injectivity: a non-zero difference in `Z[ζ_32]` with coefficients `<= 63` in absolute value has norm `<= 252^16 < 2^128`. "Sum of block maxima `<= 1/64 + 2/(σ sqrt(2π))`" holds for any unimodal mass function (I checked the alignment of the mode block): `0.030702 < 1/32` at q = 8380417 — the margin is thin but real. Exceptional event `2^-127` resp. `2^-263 < 2^-120`. |
| Coverage of irregular ranges | (i) ∪ (ii) ∪ (iii) ⊇ all non-regular odd primes | proved | No gap and no prime left unassigned. Sum `< 2^-59` per shift. |
| Denominator | `Pr(U) >= 3/4 - 2N/q - 1/(8N) - (non-split) - 2^-55 > 0.749` | proved | I get `0.749450` for q = 8380417 with the reviewer's terms (`aux_checks.py`), and `0.7494942 / 0.7497386` with exact enumeration (`reconcile.py`), equal to first-pass `L`. One denominator `0.749` is used for both `q`. |
| Rounding | all exported bounds | upward, verified | `shifts_bound.py` rounds every division up at `2^-144` and prints with `up()`. Text vs output: `9.035e-4 ← 9.0347833e-4`, `2.862e-5 ← 2.861925e-5`, `3.470e-8 ← 3.469618e-8`, `7.792e-4 ← 7.7913112e-4`, `2.132e-5 ← 2.131298e-5`, `1.619e-8 ← 1.618672e-8`, `4.03981e-7 ← 4.039809799e-7`, `5.633e-7 ← 5.632180790e-7`: all rounded up. `0.749` is a lower bound rounded down. The "M1 independent-residue estimate" column (`6.4e-4, 1.68e-5, 1.34e-8`) is rounded to nearest; it is a model column and labelled indicative. |

**Not audited.** `math-note.md` §§3.2, 3.3 and 3.5 (the first-zero Bonferroni comparison and the joint
"refused-fraction" intervals), hence the intervals `[0.02266444226, 0.02266556942]` and
`[0.02265887154, 0.02265999870]` of `short-shifts.md` §5: I only confirmed that the scripts reproduce them
bit for bit. `short-shifts.md` says the short-shift bounds do not depend on those sections; I agree.

## 3. The numerical difference

**Same events, same law.** The reviewer's `9.035e-4, 2.862e-5, 3.470e-8` bound `Pr(E_A | U)` = first-pass P1
("every individual gcd exceeds one"). The reviewer's `7.792e-4, 2.132e-5, 1.619e-8` bound `Pr(C_A | U)` =
first-pass P2 ("combined gcd exceeds one"). So the comparison is like for like:

| b | reviewer P1 / P2 | first pass P1 / P2 (q = 16760833) | first pass (q = 8380417) | ratio reviewer / first pass |
|---|---|---|---|---|
| 1 | 9.035e-4 / 7.792e-4 | 6.579e-4 / 5.623e-4 | 6.582e-4 / 5.625e-4 | 1.37 / 1.39 |
| 2 | 2.862e-5 / 2.132e-5 | 1.785e-5 / 1.303e-5 | 1.786e-5 / 1.303e-5 | 1.60 / 1.64 |
| 4 | 3.470e-8 / 1.619e-8 | 1.633e-8 / 7.132e-9 | 1.634e-8 / 7.135e-9 | 2.12 / 2.27 |

**Neither side has an error; both are valid upper bounds for the same events. The reviewer's are looser.**

**Where the slack is (finite check `reconcile.py`, exact rational arithmetic, upward rounding).** The local
weight at one rational prime. The reviewer uses the first-order union bound over ordered tuples of distinct
ideals, `w_{p,t} = (r)_{t+1}/Q^{t+1}`. The first pass uses, at the 42 split primes below 10^6, the order-5
Bonferroni bound `β_p^{(5)}(t)` for the event "some prime above `p` has type ∞ and each of the `t` shifts has a
prime of its type". At `p = 12289`, `N/p ≈ 1/6`, so configurations with two or more ideals of one type are not
rare and the union bound counts them repeatedly:

| `p = 12289`, uniform law | `t = 3` | `t = 5` | `t = 9` |
|---|---|---|---|
| union bound `(r)_{t+1}/p^{t+1}` | 7.69097e-4 | 2.12666e-5 | 1.61651e-8 |
| order-5 Bonferroni | 5.53823e-4 | 1.30011e-5 | 7.12921e-9 |
| exact local probability | 5.53821e-4 | 1.30010e-5 | 7.12918e-9 |
| union / exact | 1.389 | 1.636 | 2.267 |

Changing only this one ingredient inside the reviewer's own formula (Variant B: same tails, same `m·2^-59`,
same `0.749`) gives `6.586e-4 / 5.629e-4`, `1.787e-5 / 1.304e-5`, `1.635e-8 / 7.139e-9`. The remaining 0.1 %
down to the first-pass numbers comes from the denominator (`0.749` versus `L = 0.74974` or `0.74949`), the
non-split allowance (`1.59e-7` versus enumeration `9.9e-10`) and counting `q` itself as a prime.

**Are the tighter first-pass numbers valid?** I re-examined the first-pass proof of Theorem 2 with this
question in mind and found no error. Two supports, kept separate:

1. *Arithmetic (finite check).* `reconcile.py` Variant C re-evaluates the first-pass formula in exact
   rational arithmetic with upward rounding and reproduces all twelve first-pass numbers to the four digits
   given. This removes most of the first-pass caveat about float64 sums, with one exception: the `2e-14`
   allowance for the uniformity-error, far and gap terms is imported from the first-pass output, not recomputed.
2. *Uniformity input (proved in this pass, modulo my own checking).* The first pass needs near-uniformity
   modulo ideals of norm up to `2^5401` and takes it from its Lemma U (a Banaszczyk-type bound written from
   memory, no independent check). The higher-order Bonferroni terms can instead be justified with the
   reviewer's elementary Fourier lemma, if its budget is raised from `2^1024` to `2^2048`: then
   `‖ξ‖² >= 1/4`, each character is `<= 3^N exp(-π²σ²/2)`, and the relative error is `<= 2^-14646` at
   q = 8380417 and `<= 2^-34586` at q = 16760833 (`aux_checks.py` [1]). In Variant B an indicator term involves at
   most `5(t_p+1)` ideals of norm `< 2^20` at a small split prime or `t_p+1` ideals of norm `<= 2^110` at any
   other regular prime, with `Σ(t_p+1) <= 18`; so `W <= 2·2^1980 <= 2^2048`. The signed Bonferroni sum then
   carries a total error far below the unused part of the `m·2^-59` allowance. So **the Variant B numbers are
   upper bounds that do not depend on first-pass Lemmas B, U, G at all**, and they agree with the first-pass
   numbers to 0.1 %.

What remains unverified on my side: first-pass Lemmas B/U/G themselves still have no independent check
(only needed for the last 0.1 %), and Variant B's proof is written here in outline, by the author of the first pass.

**Simulation (not a proof).** First-pass exact-norm counts were 463 and 481 P1 events at `b = 1` in 749 681 and
749 586 accepted pairs; first-pass bound × accepted is 493, the reviewer's is 677. The counts are compatible with
both bounds and cannot separate anything at `b = 4`.

**Errors found in my own first pass:** none in the statements, proofs or numbers. Corrections of emphasis only:
(a) the first-pass summary called the decimal values "a finite check" because of float64 sums; Variant C now
reproduces them exactly, apart from the imported `2e-14`; (b) the first pass did not point out that its
Theorem 1 hypothesis is about residue classes rather than list length (remark 1 in section 1).

## 4. Summary table with separated columns

Conditional on `U`, unfiltered law. "Reviewer" and "Variant B" hold for both `q`.

| b | event | reviewer bound (proved, loose) | Variant B bound (proved here in outline; exact evaluation) | first-pass bound, q = 16760833 / 8380417 (proved given first-pass Lemma U) | model (not a bound) | simulation events / accepted, q = 16760833; 8380417 |
|---|---|---|---|---|---|---|
| 1 | P1 | 9.035e-4 | 6.586e-4 | 6.579e-4 / 6.582e-4 | 6.400e-4 | 463 / 749681; 481 / 749586 |
| 1 | P2 | 7.792e-4 | 5.629e-4 | 5.623e-4 / 5.625e-4 | 5.621e-4 | 403 / 749681; 426 / 749586 |
| 2 | P1 | 2.862e-5 | 1.787e-5 | 1.785e-5 / 1.786e-5 | 1.677e-5 | 15 / 749681; 17 / 749586 |
| 2 | P2 | 2.132e-5 | 1.304e-5 | 1.303e-5 / 1.303e-5 | 1.302e-5 | 11 / 749681; 12 / 749586 |
| 4 | P1 | 3.470e-8 | 1.635e-8 | 1.633e-8 / 1.634e-8 | 1.342e-8 | 0 / 749681; 0 / 749586 |
| 4 | P2 | 1.619e-8 | 7.139e-9 | 7.132e-9 / 7.135e-9 | 7.129e-9 | 0 / 749681; 0 / 749586 |

No lower bound is proved by anyone. Nothing here applies to the Gram–Schmidt-filtered law or to a binary64 sampler.

## 5. Reruns of the reviewer's scripts

Environment of the reruns: Python 3.10.12, NumPy 2.2.6, SciPy 1.15.3, mpmath 1.3.0, python-flint 0.9.0,
gmpy2 2.3.2, SymPy 1.14.0, cc = gcc 11.4.0, Linux x86_64, 8 cores. The bundle's README names Python 3.12.14,
NumPy 2.3.5, SciPy 1.17.0. Reruns were made in a working copy; the extracted bundle was not modified.
Details: `out_compare_reruns.txt`, raw outputs in `rerun_outputs/`.

| Script | Rerun | Result |
|---|---|---|
| `shifts_bound.py` | yes | **identical** to `shifts_bound.txt` |
| `independent_count.py` | yes, against both the bundled and the regenerated `shifts_bound.txt` | **identical** to `independent_count.txt` both times |
| `ideal_norm.py` | yes | **identical** to `ideal_norm.txt` |
| `statistics_check.py` | yes | **different** in 6 of 24 lines, only in the 15th–17th significant digit of floating-point values (different SciPy/NumPy); every count and every value to 13 digits agrees |
| `corrected_model.py` | yes (includes its Git-blob check of `model.py`) | **identical** to `fixed.json` except the `seconds` field |
| `roots.c` + `replay.py` (16-stream replay) | yes, 232 s | **identical** to `replayed.txt` (16 lines) after sorting and dropping the elapsed-seconds field |
| `shear_test.py` | yes | **identical** except the first line, which prints the NumPy version |
| `bezout.py` | yes | **identical** (all four fixtures, same digests) apart from timings |
| `paired.py` (solver timings, `paired.txt`) | **not rerun** | needs checkouts of the archive and of `tprest/falcon.py`; timings would not be comparable anyway |
| `crit.py tight 2048 12289` (`check_tight.json`) | **not rerun** | lives in the PR, which I did not open |

A rerun shows the scripts are deterministic and do what the notes say; it is not independent evidence for the
mathematics. The independent evidence is `reconcile.py` Variant A (written from the formulas) and the first-pass
HNF checks.

## 6. Prior art (descriptive only; no novelty claim either way)

**The preprint.** Downloaded from the given URL: 679 080 bytes, 37 pages, anonymous, PDF creation date
2026-07-28, sha256 `1f0a946c4219261be450e03c35ab1c4f1b765216c8e8f2af06ca60dea8024d89`. The prefix `1f0a946c`
matches the hash I was given; **the fragment `975b` does not occur anywhere in this hash**, so either the
fragment was mistyped or the sibling reader saw a different file. Read: abstract, §2.4, §3.1–3.3, Appendix A.1–A.3
(pp. 5–7, 18–21); the rest only by keyword search (`index`, `sharp`, `fewer`, `optimal`, `multiplicit`,
`consecutive`).

Theorem 27 there: for every *primitive* pair (`fO_L + gO_L = O_L`) in the power-of-two cyclotomic ring of degree `n`,
`gcd(|N(g)|, {|N(f+ag)| : a ∈ {0, 1, X, …, X^{n-2}}}) = 1`.

* **(a) Coprimality criterion.** Theorem 27 is the unit-ideal case of the same kind of statement, proved by the
  same mechanism (components of `O_L/p`, a label `∞` for `g_j = 0`, at most one candidate covered per remaining
  component, `r_p - 1 < n`, a separate local argument at 2). The candidate set differs: `0` and monomials, not
  integers. That matters in the proof: monomials are distinct in every residue field for every odd `p`, so the
  preprint needs no bound on `r_p` relative to `p`; integer shifts collide modulo small `p`, and the integer
  version needs the extra inequality `r_p <= (p+1)/2` (lifting the exponent), which the preprint's passage does not
  contain. Neither statement formally implies the other. The preprint proves one direction for primitive pairs; the
  converse (collective gcd 1 ⇒ primitive) is immediate from its Lemma 5-type reasoning but is not stated in the
  passage.
* **(b) Exact index identity with multiplicities.** Not in the passage. Theorem 27 assumes primitivity and argues
  modulo `p` only (determinant of multiplication on `O_L/p`), with no valuations and no statement for proper ideals.
  The identity `= [R:(f,g)]` for non-primitive pairs, with prime powers, is a different (stronger-in-scope)
  statement. I observe (remark 2, section 1) that the valuation argument gives it for the monomial set too.
* **(c) N-consecutive-integer sharpness.** Not in the passage, and the keyword search found no sharpness or
  minimality statement for the hitting set anywhere in the file. The set has `n` elements, the same count as `N`
  consecutive integers; no claim is made there that `n - 1` candidates can fail.
* **Lemmas 28–29** are algorithmic and concern a different question: given collective gcd 1, split `|N(g)|` into
  pairwise coprime factors without factoring (Lemma 28) and combine the candidates by CRT into a single `h` with
  `gcd(|N(f+hg)|, |N(g)|) = 1` (Lemma 29). I checked both proofs; they are correct. They only use
  `gcd(d_1, …, d_n) = 1` and `h ≡ a_i mod m_i`, so they apply verbatim to integer shifts and then give an
  *integer* `h`. This is the constructive form of the reviewer's remark (`ideal-index.md` line 34) that a combined
  gcd of 1 yields an input-dependent single good shift although no fixed finite list does. Finite check:
  `aux_checks.py` [4], 3 262 primitive pairs at `N = 4, 8`, integer `h` found and verified in every case.

**Further search for the exact index identity.** Five queries (listed in `SOURCES.md`). Sources opened in full or
in part:

1. MathOverflow question 26549, answer by KCd: states that the norm of `(α, β)` is the gcd of the coefficients
   of `N_{K(T)/Q(T)}(α + βT)` (Kronecker's content method), and that it is the gcd of the norms of *all* elements
   of the ideal, remarking that "it's not clear which finitely many elements are practically enough".
2. K. Conrad, "Ideal factorization" (sha256 `1f6fa016…6480c1`), Theorem 7.10: `N(a)` is the gcd of `N(α)` over all
   `α ∈ a`, with the Gaussian example `(1+2i, 1-2i)`.
3. Search-result snippets only (pages not opened): "A Survey on Fixed Divisors" (Hensel: the fixed divisor of a
   degree-`k` integer polynomial is the gcd of its values at `k+1` consecutive integers); Flanders 1960 (abstract);
   Pornin–Prest ePrint 2019/015 (remark that their solver succeeds iff `gcd(N(f), N(g)) | q`, with a degree-4
   counterexample to "iff solvable"); math.stackexchange 1266109.

How these relate, as mathematics (**proved**, given the two quoted classical statements): with
`F(T) = n(f + Tg) ∈ Z[T]`, degree `<= N`, leading coefficient `n(g)`, Kronecker's statement gives
`content(F) = [R:(f,g)]`, and Hensel's gives that `gcd(n(g), F(a) : a ∈ A)` is the same for every window `A` of `N`
consecutive integers and equals `gcd(n(g), F(a) : a ∈ Z)`. In general a fixed divisor can exceed the content, so
these two statements alone give only `[R:(f,g)] | D`; the identity is the additional fact that here they coincide,
which is what the splitting inequality `r_p <= min(p, N)` supplies. **None of the sources I opened states the
identity for `N` consecutive integer shifts, or its sharpness.** That is a statement about what I opened in a short
search, not a claim that it is absent from the literature; the reviewer's own note lists the right search terms
(fixed divisors of binary norm forms, content of a norm polynomial) and I did not exhaust them.

## 7. What I could not do or did not do

* Did not audit `math-note.md` §§3.2, 3.3, 3.5 or the joint intervals derived from them.
* Did not rerun `paired.py` or `crit.py`; did not open the PR, so the reviewer's statement that "frozen A.4"
  lacks the global CRT step is not checked against the PR text.
* First-pass Lemmas B, U, G remain without independent verification; Variant B makes the main numbers independent
  of them to within 0.1 %, but Variant B is my own outline.
* `reconcile.py` Variant C imports the `2e-14` allowance from the first-pass output.
* No lower bounds; no statement about the filtered law.

## 8. Files, commands, hashes

All in this directory; `SHA256SUMS` covers every file except itself. Commands (run from this directory unless
noted; no random seeds except `aux_checks.py`, seed `20261214`):

    sha256sum --check SHA256SUMS                                # in ../review/M1-follow-up -> out_review_sha256_check.txt
    python3 reconcile.py  > out_reconcile.txt                   # standard library only, about 9 s
    python3 aux_checks.py > out_aux_checks.txt                  # python-flint 0.9.0
    bash rerun_reviewer_scripts.sh                              # inside a working copy of the bundle (../rerun)
    bash compare_reruns.sh > out_compare_reruns.txt

| File | Content |
|---|---|
| `SECOND_PASS.md` | this report |
| `SOURCES.md` | every source opened and every search query |
| `reconcile.py`, `out_reconcile.txt` | Variants A, B, C; local values at 12289; denominators |
| `aux_checks.py`, `out_aux_checks.txt` | Fourier budget, monomial-set identity vs HNF, Gaussian example, integer single shear |
| `rerun_reviewer_scripts.sh`, `compare_reruns.sh`, `out_compare_reruns.txt`, `rerun_outputs/` | reruns and comparisons |
| `out_review_sha256_check.txt` | verification of the bundle's manifest |
