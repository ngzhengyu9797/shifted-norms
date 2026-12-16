# SECOND_PASS.md — audit of Astra's `M1-correction/` against the frozen first pass

Research only. No parameter adoption, no security or deployment claim, generator unchanged, no repository change, PR or push.
The frozen first pass (`qd_first_pass/`, list `SHA256SUMS.txt`) was not edited; `sha256sum -c` on it is all `OK`.
Nothing here is a population frequency: every N = 2048 input is either constructed or selected because it was refused.

## 0. Verdict in brief

* **Mathematics (derivation.md §1–§3):** every step checks. I found **no unsupported step in the proof chain**. Two things are
  assumed rather than proved, in both passes: that the exact reduction loop inside the determinant-`qd` tower solve
  terminates in practical time/size (its *output property* is asserted by the code, not derived), and all cost statements.
  The first statement in the note that is *not supported by the bundle* is in §5: "Literature priority remains open" — see §5
  below, where a text containing the same shifted-norm + gcd-split + CRT ingredients is pinned.
* **Algorithm:** Astra's and mine are two presentations of the same correction. They accept the same inputs (same default
  shift set, same stop condition) and return the **identical (F, G)**: proved in §2.3, and observed on 57,120 small pairs
  per modulus, on all 103 selected N = 2048 rows and on both sparse fixtures.
* **Arithmetic:** both sparse fixtures, the P3 twelve, the four prior-digest rows and the other 87 rows were rerun with my
  frozen code. All digests equal the bundle's. Setup v1 certifies both sparse fixtures (C0–C3) on my output.
* **Key distribution:** admitting the corrected pairs enlarges the acceptance event from "norm-coprime (after ±1 shift)" to
  "ideal-coprime"; §6 states the two laws. I do not recommend implementation; that needs the items listed in §6.3.

## 1. Provenance and what is mine versus Astra's

| item | pin |
|---|---|
| bundle | `M1-modular-correction-7c1a27e63aee48f7a486a18b7fec8974.zip`; `sha256sum -c SHA256SUMS` all `OK` (log `bundle_sha_check.txt`) |
| `lift.py` | sha256 `8fec24848884b6dd69de15f399bdb43334de4295d87caacc19f4e411c602ca18` |
| frozen `qdlib.py` | sha256 `2922009f702d6c6e3833bd07110f056f95e209a2ad7fc8fda0908c2b1b2bd9a8` (asserted by every script through `sp_common.py`) |
| archive | `ngzhengyu9797/pqc-research-archive` @ `c57941ccc246366fd79222036d00f674723c58af`, clean tree after all runs |
| `setup_v1.py` | sha256 `94cae46252651779faa18de76e51c4ed7ca43b910399c998707b4c1b2454eb25`; `tree_cert.py` `067b2906…`, `centre_cert.py` `87876227…` (full values in `sp_sparse_q*.json`) |
| Falcon | `tprest/falcon.py` @ `5145a818c9512b4a443507d3375e75dae3076af6` |
| versions | Python 3.10.12, gmpy2 2.3.2 (GMP 6.3.0), numpy 2.2.6, python-flint 0.9.0, mpmath 1.4.1, pycryptodome and beartype (Falcon imports only) |

Exposure in this pass: the bundle; at the pinned commit `extract/{n2048.py, n2048_p2.py, setup_v1.py, p4_refusals.py,
p4_refusals_summary.json}` and what they import. I did **not** open PR #3, the m1 branch, or `m1/session/FROZEN_DERIVATION.md`
(linked from derivation.md at commit `02c5b4f`); the prime-avoidance argument is restated inside derivation.md §2 and I audited
that restatement only.

| result | whose code |
|---|---|
| `sp_small.py` — qdlib vs `lift.py` on small degrees | mine, calling both |
| `sp_rows.py` — all 103 rows | **mine only** (frozen qdlib; no Astra, archive or FLINT code); compares to the bundle's digests as text |
| `sp_sparse.py` — sparse fixtures | mine for norms, gcds, solve, correction, equation, residual; then, separately labelled, `lift.py`, the pinned archive solver/projection, and pinned setup v1 |
| `sp_partition.py` | mine; reads records |
| `astra_rerun/` | **Astra's scripts rerun unchanged** (`search, example, norm_fixture, small, lift, report, crosscheck, setup_check`) |

Not independently reproduced: the *full-adjugate construction* behind `prior_bezout.txt` (its code is not in the bundle; I
compare with its four recorded digests only), and all timing figures (machine dependent; my `report.py` rerun gives different
medians, as expected).

## 2. Comparison with derivation.md and lift.py

### 2.1 Statement-by-statement verdict

"=" same statement as the frozen first pass; "~" equivalent reformulation; "+" not in my first pass.

| # | Astra's statement (derivation.md) | verdict | relation to FIRST_PASS |
|---|---|---|---|
| S1 | §1: with the base-case refusal removed and scalars `(-qv, qu)`, the lifts and reductions give `f G_d - g F_d = q d` | **proved** (norm multiplicativity per level; subtracting multiples of `(f, g)` keeps the determinant) | = |
| S2 | §1: `d` even ⇒ the prime over 2 contains `f` and `g` ⇒ no solution for odd `q` | **proved** (`n(f)` even ⇔ `f(1)` even ⇔ `f ∈ (2, X+1)`) | = |
| S3 | §2: `j_a` with `h_a j_a = n(h_a) mod d` from the tower adjugate recurrence mod `d`, no division in `Z/d` | **proved**; rechecked numerically with my arithmetic (`A f + B g = 1 mod d`) on both sparse fixtures | + (I invert `h_a` modulo a coprime part instead; see 2.2) |
| S4 | §2: if `gcd(d, n(h_{a_1}), …, n(h_{a_s})) = 1` then `A = Σ b_i j_{a_i}`, `B = Σ a_i b_i j_{a_i}` satisfy `A f + B g = 1 mod d` | **proved**. The running-sum form in `lift.py` keeps the invariant `A f + B g ≡ D (mod d)` at each `gcdext` step; norms mod `d` suffice | ~ (my certificate is a list `(a_i, m_i)`, `Π m_i = d`) |
| S5 | §2: a short list may fail on a solvable input | **finite check** (153 of 20,000 degree-8 trials need more than `0, ±1`; same count in my `sp_small.log`) | = (my 76 inputs at N ≤ 16) |
| S6 | §2: shifts covering N consecutive integers including 0 decide `(f, g) = R` | **proved as restated in §2**: one prime over `p` contains `g` and forbids nothing; each other prime forbids at most one class mod `p`; `r ≤ min(p, N)` via `v_2(p^{2^j} - 1) = max(v_2(p-1), v_2(p+1)) + j` (correct for `j ≥ 1`, giving `2r ≤ p + 1`). I did not read the M1 text it cites | I took this criterion as given and proved only the direction used; Astra's restatement is complete in both directions |
| S7 | §2: a unit mod `q` among `f, g` makes `(f, g) = R` equivalent to solvability; without it a proper ideal can still solve | **proved** (`q ∈ (f, g)` and `(f, q) = R`) ; second half **finite check** in mine (1,449 examples) | = |
| S8 | §3: `k = A F_d + B G_d mod d` gives `k f ≡ F_d`, `k g ≡ G_d`; division by `d` is exact; determinant `q` | **proved** (uses `f G_d ≡ g F_d mod d`) | ~ : my `k` is `-k` (2.3) |
| S9 | §3: `k` does not depend on the certificate | **proved** | = (uniqueness of the class mod `d`) |
| S10 | §3: centred `k`, odd `d`, reduced scaled pair ⇒ `t = (t_d - k)/d ∈ [-1/2, 1/2)` with no second reduction | **proved** | = |
| S11 | §3: reduced solution unique when `(f, g) = R` | **proved** | = |
| S12 | §4: the two sparse rows: `d = 12289·40961`, the two individual gcds, three P2 refusals, either order equal, C0–C3 | **reproduced with my code** (§3) | + (other inputs than my first-pass fixtures) |
| S13 | §5 bullet 1: 12 + 42 + 49 rows all yield exact reduced solutions; 94 need `+1` only, 9 need `-1` as well | **reproduced** (§4); "needing both trials does not imply both residues were essential" is correct: in all 103 rows my certificate has one modulus | + |
| S14 | §5 bullet 2: 12 match the P4 route, 4 match the full-adjugate record, 87 have no output comparison | **12: reproduced. 4: digest equality reproduced, construction not rerun. 87: accurate description of Astra's evidence**; my rerun adds an output comparison for all 103 (§4) | + |
| S15 | §5 bullet 3: 55,122 small tests against HNF | Astra's `small.py` rerun byte-identical to `small.txt`; **not re-derived by me** beyond my own 114,321 (first pass) and `sp_small.py` | independent populations, same conclusion |
| S16 | §5 bullets 4–5: timings; certificate could be computed before the lift | **heuristic / not reproduced**. The reordering is sound (the certificate uses only `f, g, d`) | I made no timing statement |
| S17 | §5 bullet 6: admitting the pairs changes the key law in the Decision-NTRU assumption; no security proof changed | **agreed**; made precise in §6 | not addressed in first pass |
| S18 | §5 bullet 6: "Literature priority remains open" | **not supported / superseded by §5 below** | I had opened no literature |

**First unsupported step.** None in §1–§3. In reading order the first item that is not established inside the note is the
implicit premise of S10 that the scaled tower *returns* a reduced pair: existence and uniqueness are trivial (round `t_d`), but
termination of the archive's iterative exact reduction on determinant-`qd` inputs, and the size of intermediates, are observed
only (103 + 2 runs here, plus small degrees). The same gap is stated in FIRST_PASS. After that, S16 and S18.

### 2.2 Differences in hypotheses and algorithm

| point | frozen first pass (`qdlib.convert`) | Astra (`lift.certificate` / `finish`) | consequence |
|---|---|---|---|
| sign | `(F, G) = ((F_d, G_d) + k (f, g))/d` | `(F_d, G_d) - k (f, g)` | `k_Astra = -k_mine`; both centred sets are symmetric for odd `d` |
| how `k` is found | per shift, split off the part `m_a` of the remaining modulus coprime to `n(h_a)`, `k ≡ -(F_d + a G_d) h_a^{-1} mod m_a`, CRT | one global `(A, B)` with `A f + B g ≡ 1 mod d` from adjugates and integer `gcdext`; `k = A F_d + B G_d` | Astra needs no inverse in `Z/m` and no modulus splitting; mine needs no adjugate of a non-invertible `h_a`. Neither factors `d` |
| certificate object | `[(a_i, m_i)]`, pairwise coprime, product `d` | `(A, B)` and a try count | Astra's is independent of `(F_d, G_d)` and can be computed before the lift (S16) |
| default shifts | `±1, ±2, …, ±(N/2 - 1), N/2` (0 implicit) | identical order and set | same |
| stop / refuse | refuse when a modulus `> 1` remains | refuse when the running gcd `D > 1` remains | identical: the remaining modulus is 1 iff `gcd(d, norms tried) = 1` |
| even `d` | refuse | `certificate` returns `None` | same |
| zero pair | excluded | excluded | same |
| hypothesis on `q` | exact division needs none; units mod `q` only for "refusal ⇒ unsolvable" | same | same |
| extra in Astra | — | explicit two-sided restatement of the shifted-norm criterion | mine used it as given |
| extra in mine | necessity: an even multiplier cannot be lifted from residues; example with neither input a unit mod `q` | not stated | no conflict |

### 2.3 Do both produce the identical (F, G)? Yes.

*Proof (under the standing hypothesis that `f` or `g` is a unit mod `q`).* Each output solves `f G - g F = q` (S8) and has
projection coefficients in `[-1/2, 1/2)` (S10). Solvability gives `(f, g) = R` (S7), and then the reduced solution is unique
(S11). So the outputs are equal whatever scaled pair, certificate, shift order or sign convention was used. ∎

Without a unit mod `q` the uniqueness step can fail (a difference `c (f, g)` with `c ∉ R` is possible when `(f, g) ≠ R`). Then
equality still follows if both towers return the same scaled pair, because the class of the multiplier mod `d` is forced (S9).
Equality of the scaled pairs is **observed** (every converted small case, both sparse fixtures), not proved from the code.

*Checks* (`sp_small.py`, log `sp_small.log`, for each of q = 1, 12289, 16760833): degree 2 full alphabet 28,560 pairs, degree 4
6,560, degree 8 20,000 random, degree 16 2,000 random. Classification agrees on all; on every converted pair the outputs are
equal; on all converted `d > 1` pairs (1,216 / 128 / 2,095 / 57) `k_Astra = -k_mine` coefficientwise.
At N = 2048: equal on both sparse fixtures (direct comparison) and on all 103 rows (digest comparison).

## 3. The two sparse degree-2048 fixtures (my rerun)

`run_sparse.sh` → `sp_sparse_q16760833.{json,log}`, `sp_sparse_q8380417.{json,log}`; both end `ALL ASSERTIONS PASSED`.

| check | q = 16760833, f = -1656 + 1931X, g = 3111 + 1160X | q = 8380417, f = 2346 + 343X, g = -1781 + 756X | code |
|---|---|---|---|
| `d = gcd(n(f), n(g))` | 503369729 = 12289·40961 | 503369729 | mine (exact norms, also `c^2048 + b^2048`) |
| `gcd(n(g), n(f+g))`, `gcd(n(g), n(f-g))` | 12289, 40961 | 12289, 40961 | mine |
| other orientation `gcd(n(f), n(f±g))` | 12289, 40961 | 12289, 40961 | mine |
| combined `gcd(n(g), n(f+g), n(f-g))` | 1 | 1 | mine |
| single-shift conversions `[1]`, `[-1]` | refused, residual 12289; refused, residual 40961 | same | mine |
| pinned archive `ntru_solve` on `f, f+g, f-g` with `g` | all three refused | all three refused | archive |
| `f G_d - g F_d = q d` | exact | exact | mine |
| certificate | `[(1, 40961), (-1, 12289)]`; order `[-1, 1]` gives the same output | same | mine |
| `f G - g F = q` | exact | exact | mine; again with archive `karamul` |
| residual in `[-1/2, 1/2)` | yes; extremes 0.49973, -0.49980; no coefficient at -1/2 | yes; 0.49950, -0.49976; none | mine (exact integers); again with archive `n2048.projection` |
| max abs coefficient of F, G | 3271, 2100 | 1840, 1560 | mine |
| equals an ordinary `d = 1` solve on shift `a = 2` plus one reduction | yes | yes | mine |
| `lift.py` output identical; `A f + B g = 1 mod d`; `k` signs | yes | yes | lift.py, checked with my arithmetic |
| digest equals bundled `setup_<q>.txt` | `c98982a5…691b3` yes | `aee292a7…31c42` yes | — |
| GS test / q | 1.043804 | 1.117470 | archive |
| setup v1 on my (F, G) | certified; C0–C3 true; C3 log2 -29.6126; width relerr log2 -46.03 | certified; C0–C3 true; -29.4179; -45.24 | archive `setup_v1` |

Astra's own `norm_fixture.py` and `setup_check.py` reruns are byte-identical to `norm_fixture.txt` / `setup_<q>.txt`.

Limits: "refused individually" means exactly the calls on `f, f+g, f-g` (and the other orientation above). Shift `a = 2` works
on its own for both fixtures, as derivation.md §4 warns. The fixtures are sparse, constructed, and not keys; they say nothing
about how often the proposal law produces such a pair.

## 4. The 103 selected rows: P3 twelve, the four prior digests, the other 87

`sp_rows.py` (frozen qdlib only, 6 processes) → `sp_rows.jsonl`, `sp_rows.log`; `sp_partition.py` → `sp_partition.txt`.
For every row: exact norms and gcds, `d` odd and equal to the bundle's, units mod `q`, determinant-`qd` solve, conversion,
exact equation, exact half-open residual, digest equal to bundled `results.jsonl`, and equality of (F, G) with my own ordinary
`d = 1` tower solve on one individually usable shift followed by one exact reduction.

| class | rows | Astra's comparison | my rerun |
|---|---|---|---|
| A. P3 twelve (`norm_pass`, q = 16760833) | 12 | digest = P4 route through the pinned P2 solver, verification on (`crosscheck.py`) | (i) `crosscheck.py` rerun at the pin: 12 `match`, output identical to `crosscheck.txt`; (ii) my digests equal; (iii) seeds, proposal indices, shift signs and gcds equal the archive's `p4_refusals_summary.json` "solvable" list |
| B. prior full-adjugate | 4 (`filtered_16760833` 45566, 55671; `filtered_8380417` 22170, 32140) | digest = earlier full-adjugate record `prior_bezout.txt` | my digests equal the four recorded digests; additionally equal to my `d = 1` solve on `(f, f+g)` (all four have `gcd(n(f), n(f+g)) = 1`). The full-adjugate code itself was not available to rerun |
| C. other selected | 87 | equation and reduction only | equation, reduction, and my shift-route output comparison |

Distinctions to keep:

* Class A is the only class compared against the *pinned archive solver*. Caveat: `crosscheck.py` replaces the solver's integer
  polynomial multiplication with FLINT in-process, so it tests the pinned control flow and reductions, not the pinned multiplier.
* Class B's evidence on Astra's side is a recorded digest, not a rerunnable computation. A and B are disjoint (`report.py`, and
  asserted again in `sp_partition.py`).
* Class C had no output comparison in the bundle. My comparison for C (and A, B) is against my own solver on a shifted pair;
  it is independent of the correction step but shares my tower and reduction code with it. By uniqueness of the reduced
  solution (S11), equation + interval already determine (F, G), so for all 103 rows the digest is fixed by checks that do not
  depend on how the solution was found.
* All 103 rows were selected because the unshifted solve refuses and the pair is solvable. In every one, one of `±1` alone is
  usable (certificate length 1), so none of them exercises a genuinely combined certificate; only the sparse fixtures (and the
  small-degree cases) do. The 94 / 9 split in the note counts trials, not essential residues.
* The certificate condition for a shift is `gcd(d, n(f + a g)) = 1`, weaker than the P4 workaround's `gcd(n(g), n(f + a g)) = 1`.
  It matters in exactly the four class-B rows: there `gcd(n(g), n(f+g)) > 1`, so the P4 route must use `a = -1`, while the
  correction certifies with `a = +1` on the first try. Counts: 75 rows have both `±1` P4-usable, 15 only `+1`, 13 only `-1`
  (9 of these need Astra's second try, 4 are class B). Every row has at least one P4-usable shift among `±1`.
* No count in this section is a frequency under any proposal law.

Exact numbers (certificate lengths, shift used, `d` histogram) are in `sp_partition.txt`.

## 5. Prior art (no novelty claim in either direction)

Read in full text where a PDF is pinned (sha256 in `lit/SOURCES.txt`; PDFs are not redistributed in the attachment). Before this pass I had
opened no literature. Searches used: generalized NTRU equation solver; NTRU equation field norms not coprime; saturation of a
sublattice; primitive vector completion Dedekind; Stehlé–Steinfeld NTRUSign key generation.

| source | what it states (location) | relation to the correction |
|---|---|---|
| Pornin, Prest, "More Efficient Algorithms for the NTRU Key Generation using the Field Norm", PKC 2019, ePrint 2019/015 (author PDF) | Algorithms 2, 4, 5 abort when `gcd` of the resultants/norms does not divide `q`. §"Failure probability": the earlier claim of optimality was wrong; the algorithms succeed iff `gcd(N(f), N(g)) | q`, "However, (2) might admit such a solution even if" not; example in `Z[x]/(x^4+1)`, `(x-2, 9x^3+x^2)`, norms 17 and 17·386 (credited to Postlethwaite). §5.1: rejecting solvable pairs shrinks the key space, "no significant impact … as long as rejections are relatively infrequent". §1 mentions a generalized NTRU equation for `k` inputs. Algorithm 2 scales rational Bézout data by `q/δ` | **Exact match** for the refusal phenomenon and for the scaled-Bézout base case. **No** correction of a determinant-`qδ` output is given; the text treats the case as a tolerable rejection. Note the paragraph after its Algorithm 2 still says the algorithms "fail if and only if there is no solution", which the later corrected paragraph withdraws |
| Falcon specification v1.2 (2020), Algorithm 6 `NTRUSolve` | base case: abort and return ⊥ if `gcd(f, g) ≠ 1`; key generation restarts | matches the pinned `ntrugen.py` (`if d != 1: raise ValueError`); no recovery |
| Stehlé, Steinfeld, "Making NTRUEncrypt and NTRUSign as Secure as Standard Worst-Case Problems over Ideal Lattices", ePrint 2013/004 (journal-version PDF from the author page) | NTRUSign key generation: step 4 "If ⟨f, g⟩ ≠ R, restart"; step 5 compute `f G_1 - g F_1 = 1` "e.g., using a Hermite Normal Form algorithm", scale by `q`, Babai-reduce. Acceptance probability related to `1/ζ_K(2)` | **Exact match for the acceptance event** "ideal-coprime" that the correction would implement (§6). Method is generic HNF, not a tower solve; no modular correction |
| Anonymous, "Fast Re-Randomization and Galois-Derived Multi-Challenge Proofs for Module-LIP", preprint PDF dated 2026-07-28, found at `harylo.github.io/files/preprints/` (unrefereed; I could not establish authorship or publication status) | Problem statement: Pornin–Prest needs norm-coprime inputs, "norm coprimality is strictly stronger than ideal primitivity", resampling changes the column law. Alg. 8: probe shears `f + X^i g`, solve the first norm-coprime one, undo the shear (same triangular identity as the archive's P4 workaround, monomial instead of ±1). Thm 27: for primitive `(f, g)`, `gcd(|N(g)|, {|N(f + a g)| : a ∈ {0, 1, X, …, X^{n-2}}}) = 1`. Lemma 28: coprime-support split of `N(g)` without factoring. Lemma 29: CRT-combine the shears into one `h` with `gcd(N(f + h g), N(g)) = 1`, then **one ordinary** tower solve on `(f + h g, g)` and `F = F' - h G'` | **Closest text found.** Same ingredients as the shifted-norm combined certificate plus my first-pass modulus splitting (my `coprime_part` loop is its Lemma 28 in iterated-gcd form) and CRT. **Distinctions:** (a) hitting set is `n` monomials, where distinctness in each residue field is immediate; the archive uses `N` consecutive integers and needs `r ≤ min(p, N)`; (b) CRT is applied to the *shear* before solving, giving a determinant-1 solve on an input with coefficients up to `|N(g)|`, whereas the correction applies CRT to a *multiplier* after a determinant-`qd` solve on the original small `(f, g)`; (c) right-hand side 1, not `q`; (d) nothing about the half-open interval or a reduced canonical output; (e) its distributional statement (keep the primitive-column law, abort only on budget exhaustion) is the same concern as §6 |
| Cohen, *Advanced Topics in Computational Number Theory*, GTM 193, §1.3 | Alg. 1.3.2 (Extended Euclid in Dedekind domains): `a + b = 1` for coprime ideals via HNF of `(A | B)`, error if not coprime. Prop. 1.3.4 / 1.3.5 and Alg. 1.3.16 (`ad - bc = 1` for ideals); pseudo-bases, Thm 1.2.19 (`M ≅ R^{n-1} ⊕ I`) | Generic ideal arithmetic that decides `(f, g) = R` and produces a Bézout pair, hence `(F, G)`, at `Z`-HNF cost in dimension `N`. It is the ground truth used in both passes' small-degree checks; not a tower method, no scaled-solution correction |
| Conrad, "Primitive vectors and SL_n" (expository) | over a Dedekind domain a vector generating the unit ideal is the first row of a matrix in `SL_n(A)` (Thm 2, CRT proof); false for general commutative rings | For `n = 2` this is the tautology `(f, g) = R ⇔ ∃ fG - gF = 1`. Supports calling the ideal condition "primitive"; warns against quoting `Z`-lattice completion results for other rings |
| Pernet, Stein, "Fast computation of Hermite normal forms of random integer matrices" (2009), §8 | saturation of `M ⊂ Z^n` is `Z^n ∩ QM`; computed from one Hermite form and one solve | Vocabulary match: the rotations of `(f, g)` and `(F_d, G_d)` span a rank-`2N` lattice of determinant `(qd)^N`, of index `d^N` in the one spanned with `(F, G)`; over `Z` the rank-`N` part spanned by `(f, g)` is saturated by one generic Hermite form. No module structure, no use of a rank-one generator |
| Chuengsatiansup, Prest, Stehlé, Wallet, Xagawa, "ModFalcon", ePrint 2019/1456 | module-NTRU trapdoors of rank > 2 | background only; my text search of the PDF found no treatment of non-coprime norms; read in part |

Not obtained as primary text (eprint.iacr.org served error pages to this machine): Pornin 2023/290, the 2025/1239 follow-up, and
2019/1468. I make **no statement** about their content. They are the obvious next places to look for a treatment of the
non-coprime case in a production key generator.

Summary of matches and distinctions:

* The *problem* (tower solver refuses solvable inputs) is stated in Pornin–Prest 2019/015 itself.
* The *target acceptance event* (`(f, g) = R`) is Stehlé–Steinfeld's key generation.
* The *certificate* (shifted norms with collective gcd one, split without factoring, CRT) appears, with monomial shears, in the
  2026 anonymous preprint; the archive's ±1 workaround is its bounded-retry algorithm with a two-element shear list.
* I found **no text** that corrects a single determinant-`qd` tower output by a centred multiplier modulo `d` and notes that the
  half-open interval is preserved. That is an absence in a short search, not evidence of novelty; the step is elementary once
  `A f + B g ≡ 1 (mod d)` is available, and equivalent in output to the preprint's route followed by one reduction.

## 6. Change to the admitted key distribution (to settle before any implementation)

Notation: `P` the proposal law on `(f, g)`; `E_0` the events the generator already imposes before the solve (norm/GS test,
`f`, `g` units mod `q`); `E_set` the event that setup v1 certifies the resulting `(f, g, F, G)`.

| | accepted set of `(f, g)` (before `E_set`) |
|---|---|
| pinned generator | `T = { gcd(n(f), n(g)) = 1 }` |
| pinned + P4 workaround, shifts `±1` | `T_{±1} = T ∪ { gcd(n(f+g), n(g)) = 1 } ∪ { gcd(n(f-g), n(g)) = 1 }` |
| with the correction, full shift list | `I = { (f, g) = R }` (given units mod `q`: exactly the solvable pairs) |
| with the correction, shift list `A` | `I_A = { gcd(d, {n(f + a g)}_{a ∈ A}) = 1 }`, `T ⊆ I_{±1} ⊆ I_A ⊆ I` |

Facts (proved): `T ⊆ T_{±1} ⊆ I_{±1} ⊆ I`. The sparse fixtures lie in `I_{±1} \ T_{±1}`; the 103 rows lie in `T_{±1} \ T`.
For every accepted `(f, g)` the secret `(F, G)` is the same function of `(f, g)` under all four rules (unique reduced solution),
and the public key `h = g/f mod q` does not involve `(F, G)`.

Consequences:

1. **Law.** The key law changes from `P(· | E_0 ∩ T ∩ E_set)` to `P(· | E_0 ∩ I ∩ E_set)`. It is the old law mixed with the law
   on `(I \ T) ∩ E_0 ∩ E_set`, with weight `P(I \ T | E_0 ∩ I ∩ E_set)`. That weight is **not estimated here** and cannot be
   read off 103 selected rows or two constructed inputs. The laws coincide on `T`; the total-variation distance between them
   equals that weight.
2. **Conditioning event.** `T` is a condition on the integers `n(f)`, `n(g)`; it excludes every pair for which some rational
   prime has a prime ideal over it dividing `f` and a (possibly different) one dividing `g`. `I` excludes only a common prime
   ideal. `I` is the condition of Stehlé–Steinfeld's key generation; `T` is the condition of Falcon-style generators.
   `I` is invariant under every shear `(f, g) ↦ (f + a g, g)` and under swapping `f, g`. `T` is invariant under swapping but not
   under shears; `T_{±1}` as implemented (shears of `f` by `g` only) is invariant under neither in general.
3. **Symbolic assumption affected.** The Decision-NTRU-type premise is a statement about the law of `h` induced by the key
   law, so its *instance distribution* changes from the `T`-conditioned to the `I`-conditioned one. Any reliability or
   norm-bound statement proved or measured under the `T`-law must be restated under the `I`-law; `E_set` is evaluated on
   different mass. Nothing here shows either law is preferable for hardness; an enlarged support is not a security argument,
   and a public `h` reveals membership in neither set in any way I examined. **I infer no security improvement.**
4. **Truncated shift lists.** With a short list the accepted set is `I_A`, an implementation-defined set strictly between
   `T` and `I` in general (153 of 20,000 degree-8 trials separate `I_{0,±1}` from `I`). A specification would have to fix `A`,
   and only the full list makes the accepted set the intrinsic one.

### 6.3 Recommendation

Do not implement in the generator on this evidence. The arithmetic is correct and reproducible, but before a decision the
project needs: (a) an explicit choice between the `T`-law and the `I`-law in the symbolic assumptions, with the reliability
analysis restated for the chosen law; (b) a decision on the shift list (full, or a named truncation with its own accepted set);
(c) a bound or at least measurement policy for the determinant-`qd` solve (termination and size of the exact reduction, worst
`d`), which neither pass proves; (d) the constant-time and erasure questions the note itself leaves open; (e) reading of the
three sources I could not obtain. As a research artefact the correction can be kept as is: it changes no generator output.

## 7. Reproduction

```
# environment
pip install gmpy2 python-flint mpmath numpy pycryptodome beartype
git -C ~/repos/ro rev-parse HEAD          # c57941ccc246366fd79222036d00f674723c58af
git -C ~/repos/falcon.py rev-parse HEAD   # 5145a818c9512b4a443507d3375e75dae3076af6
(cd ~/repos/qd_first_pass && sha256sum -c SHA256SUMS.txt)
(cd ~/repos/astra_bundle/M1-correction && sha256sum -c SHA256SUMS)

cd ~/repos/qd_second_pass
python3 sp_small.py  > sp_small.log        # seeds are fixed in the script
python3 sp_rows.py 6 > sp_rows.log         # about 12 minutes on 6 cores
./run_sparse.sh                            # sp_sparse_q*.{json,log}; uses the pinned archive and Falcon via PYTHONPATH
python3 sp_partition.py                    # sp_partition.txt
(cd astra_rerun && ./run.sh && ./run2.sh)  # Astra's scripts, unchanged copies, pinned environment
```

Paths in `sp_common.py` point at `~/repos/qd_first_pass`, `~/repos/astra_bundle/M1-correction`, `~/repos/ro`,
`~/repos/falcon.py`. No random input is drawn at N = 2048: rows are regenerated from `positions.json` with the bundle's seeds.

## 8. What I could not prove or did not do

* Termination and size bounds of the exact reduction inside the determinant-`qd` solve (both passes).
* That the two tower implementations return the same scaled pair for all inputs (observed; follows from uniqueness whenever both terminate reduced).
* The full-adjugate construction behind `prior_bezout.txt` was not rerun.
* `crosscheck.py` runs the pinned solver with FLINT multiplication substituted; I did not rerun the twelve with the pinned multiplier.
* M1's own text of the prime-avoidance proof was not read; only the restatement in derivation.md §2.
* Three ePrint papers were not obtained; the 2026 preprint's provenance is unverified.
* No frequency, no security statement, no novelty statement.
