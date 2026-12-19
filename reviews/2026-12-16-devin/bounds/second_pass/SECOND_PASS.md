# SECOND PASS — audit of `research/prior-audit/bounds.md` and reconciliation

**16 December 2026.** Audited revision: `ngzhengyu9797/shifted-norms` at
`6aa893bb1cfba27f551c771a3040da18bec9e623` (detached, read only; `git status` empty before and
after). Read there: `research/prior-audit/bounds.md`, `intervals.py`, `intervals.txt`, `README.md`,
`sanity.py`/`sanity.txt`; `experiments/bounds/shifts_bound.py`, `prime_model.py` (imported by
`intervals.py`); in `reviews/`: `README.md`, and parts of
`2026-12-14-devin/ideal-index-second-pass/SECOND_PASS.md` (§§2–5), `aux_checks.py`, and the statements
of Lemmas B/U/G/T in `ideal-index-first-pass/FIRST_PASS.md`. **Not opened:** `termination.md`,
`shift-sets.md`, anything else. The frozen first-pass files are unchanged
(`first_pass_unchanged_*.txt`: every SHA-256 still verifies). Nothing was committed, pushed or tagged.
No security, novelty, deployment or parameter claim is made.

## 1. Verdict in brief

1. **Audit.** I found no failing inequality in `bounds.md`. Every step is confirmed (table in §2), with
   one harmless slack (mε where ε suffices in c_+). Their 18 intervals are valid enclosures as far as I
   can check by proof reading plus exact recomputation.
2. **Rerun.** `intervals.py` and `sanity.py` reproduce `intervals.txt` and `sanity.txt` byte for byte
   (Python 3.10.12; the README names 3.12).
3. **Reconciliation.** All 18 pairs of intervals overlap. Theirs is tighter at 32 of 36 endpoints; mine
   is tighter at 4: the lower endpoints of E and of E \ C at b = 4, both q.
4. **Best enclosure and a stronger result.** Using the larger Fourier budget (which I now confirm) in
   my own finite-event transfer lemma with all 42 split primes below 10^6, I prove enclosures that are
   strictly inside the intersection of both earlier sets at all 36 endpoints (§4, §5). They are proved
   by me in this pass and have **not** been independently reviewed.

### Best enclosures I can vouch for (conditional on U, ideal rounded-Gaussian law)

| q | b | Pr(E given U) | Pr(C given U) | Pr(E \ C given U) | additional certificates per million U-pairs |
|---:|---:|---|---|---|---|
| 16760833 | 1 | [6.385686402E-4, 6.402658133E-4] | [5.620646770E-4, 5.620649451E-4] | [7.650377010E-5, 7.820109875E-5] | [7.650377E+1, 7.820110E+1] |
| 16760833 | 2 | [1.671076317E-5, 1.678161581E-5] | [1.301672432E-5, 1.301672607E-5] | [3.694038851E-6, 3.764890616E-6] | [3.694038E+0, 3.764891E+0] |
| 16760833 | 4 | [1.333689605E-8, 1.343501604E-8] | [7.129264864E-9, 7.129265822E-9] | [6.207631182E-9, 6.305750694E-9] | [6.207631E-3, 6.305751E-3] |
| 8380417 | 1 | [6.385686402E-4, 6.402658133E-4] | [5.620646770E-4, 5.620649452E-4] | [7.650377006E-5, 7.820109875E-5] | [7.650377E+1, 7.820110E+1] |
| 8380417 | 2 | [1.671076317E-5, 1.678161581E-5] | [1.301672432E-5, 1.301672607E-5] | [3.694038851E-6, 3.764890616E-6] | [3.694038E+0, 3.764891E+0] |
| 8380417 | 4 | [1.333689605E-8, 1.343501604E-8] | [7.129264864E-9, 7.129265822E-9] | [6.207631182E-9, 6.305750694E-9] | [6.207631E-3, 6.305751E-3] |

Pr(U): q = 16760833: [7.498039772E-1, 7.498040273E-1]; q = 8380417: [7.496207631E-1, 7.496208131E-1].

All endpoints are outward rounded; 30-digit values are in `audit_results.json`. "Additional
certificates per million" is the expectation 10^6·Pr(E \ C | U), not a guaranteed count.

### All 18 intervals side by side (24-digit values in `audit_results.json`)

| q | b | event | first pass (frozen) | proposed (`intervals.txt`) | tighter lower / upper | second-pass best |
|---:|---:|---|---|---|---|---|
| 16760833 | 1 | E | [5.866142E-4, 6.865413E-4] | [6.152742E-4, 6.577070E-4] | proposed / proposed | [6.385686E-4, 6.402659E-4] |
| 16760833 | 1 | C | [5.592807E-4, 5.623093E-4] | [5.620302E-4, 5.621040E-4] | proposed / proposed | [5.620646E-4, 5.620650E-4] |
| 16760833 | 1 | E \\ C | [2.456837E-5, 1.242321E-4] | [5.320477E-5, 9.564226E-5] | proposed / proposed | [7.650377E-5, 7.820110E-5] |
| 8380417 | 1 | E | [5.864709E-4, 6.866284E-4] | [6.152741E-4, 6.577071E-4] | proposed / proposed | [6.385686E-4, 6.402659E-4] |
| 8380417 | 1 | C | [5.591440E-4, 5.623559E-4] | [5.620302E-4, 5.621040E-4] | proposed / proposed | [5.620646E-4, 5.620650E-4] |
| 8380417 | 1 | E \\ C | [2.456169E-5, 1.242726E-4] | [5.320470E-5, 9.564233E-5] | proposed / proposed | [7.650377E-5, 7.820110E-5] |
| 16760833 | 2 | E | [1.446316E-5, 2.031839E-5] | [1.540828E-5, 1.784305E-5] | proposed / proposed | [1.671076E-5, 1.678162E-5] |
| 16760833 | 2 | C | [1.301026E-5, 1.301889E-5] | [1.301592E-5, 1.301753E-5] | proposed / proposed | [1.301672E-5, 1.301673E-5] |
| 16760833 | 2 | E \\ C | [1.450377E-6, 7.299500E-6] | [2.391560E-6, 4.826316E-6] | proposed / proposed | [3.694038E-6, 3.764891E-6] |
| 8380417 | 2 | E | [1.445962E-5, 2.032183E-5] | [1.540828E-5, 1.784305E-5] | proposed / proposed | [1.671076E-5, 1.678162E-5] |
| 8380417 | 2 | C | [1.300708E-5, 1.301995E-5] | [1.301592E-5, 1.301753E-5] | proposed / proposed | [1.301672E-5, 1.301673E-5] |
| 8380417 | 2 | E \\ C | [1.450022E-6, 7.301880E-6] | [2.391558E-6, 4.826318E-6] | proposed / proposed | [3.694038E-6, 3.764891E-6] |
| 16760833 | 4 | E | [9.761593E-9, 2.562269E-8] | [9.510128E-9, 1.632403E-8] | first / proposed | [1.333689E-8, 1.343502E-8] |
| 16760833 | 4 | C | [7.126939E-9, 7.130364E-9] | [7.128822E-9, 7.129721E-9] | proposed / proposed | [7.129264E-9, 7.129266E-9] |
| 16760833 | 4 | E \\ C | [2.634611E-9, 1.849232E-8] | [2.380843E-9, 9.194770E-9] | first / proposed | [6.207631E-9, 6.305751E-9] |
| 8380417 | 4 | E | [9.759208E-9, 2.562930E-8] | [9.510127E-9, 1.632404E-8] | first / proposed | [1.333689E-8, 1.343502E-8] |
| 8380417 | 4 | C | [7.125198E-9, 7.130946E-9] | [7.128821E-9, 7.129722E-9] | proposed / proposed | [7.129264E-9, 7.129266E-9] |
| 8380417 | 4 | E \\ C | [2.633967E-9, 1.849835E-8] | [2.380842E-9, 9.194772E-9] | first / proposed | [6.207631E-9, 6.305751E-9] |

## 2. Audit of `bounds.md`, inequality by inequality

Status words: **confirmed** = I re-derived the step and it holds; **confirmed (computation)** = an exact
or directed computation I ran agrees; **slack** = valid but looser than necessary.

| § | Step | Status | Notes |
|---|---|---|---|
| 2 | Budget W ≤ 2^2048; rank ≤ k_p of the multiplication matrix of z mod p; Smith form ⇒ ∏p^(N−k_p) divides det z ≠ 0; Hadamard ⇒ ‖z/D‖² ≥ W^(−2/N) ≥ 1/4 | confirmed | Same argument as my first-pass Lemma 1; only the final constant changes (2^(−2·2048/2048) = 1/4). The annihilator of the kernel ideal has dimension exactly k_p and is stable under signed rotations, also for the parity functional. A prime at which the character is trivial is simply not active. |
| 2 | Envelope 3·exp(−2π²σ²u²) for one rounded coefficient | confirmed | Poisson summation; excesses ≥ j² (j ≥ 1) and \|j\|(\|j\|−1) (j ≤ −2); the remaining ratios sum to < 1 because 2π²σ² > 2. |
| 2 | 3^N·exp(−π²σ²/2) < 2^−15000 | confirmed | Exact rational check in `audit.py`: π > 3.14 (Machin), ln 3 < 1.1, ln 2 < 0.7, σ > 52 ⇒ exponent < −15000 ln 2. Actual size about 2^−16005 at σ = 52. `intervals.py` line 24 asserts the same inequality. |
| 2 | Relative error 2^−12950 for joint events on selected components of f and g | confirmed | Per polynomial the relative error is ≤ 2^(2048−15000) = 2^−12952; for the product (1+ρ)²−1 < 2^−12950 (asserted exactly). Atoms may prescribe f-values depending on g (f = −ag): condition on g, then use independence. Signed sums are compared term by term against the *unsigned* uniform sum, which the note does. |
| 3 | Regular primes exceed 8; labels ∞ and a are disjoint at one place | confirmed | 2-adic order formula; d = 1 gives p ≥ 12289, d = 2, 4, 8 give p ≥ 2047, 1023, 511. |
| 3 | On U, "p blocks every shift of T" = "all labels of T and ∞ occur" | confirmed | A zero of g has f ≠ 0, a zero of f+ag has g ≠ 0, otherwise a common prime ideal. |
| 3 | Sign of the truncation B_J (even J above, odd J below the coverage indicator; upper polynomial ≥ 0) | confirmed + confirmed (computation) | The first-occurrence argument is correct: for a fixed tuple of proposed first occurrences, ordinary Bonferroni on the union of "an earlier occurrence exists" alternates; summing over tuples gives exactly the displayed marked-subset sum. `audit.py` checks all 2 800 count vectors in {0,…,6}^h, h ≤ 4 (including zero counts, which `sanity.py` omits), J = 0,…,9. |
| 3 | E B_J formula with onto-map counts; J = 8 (upper) and 9 (lower) in `local()` | confirmed + confirmed (computation) | Disjoint labels of mass x = (p−1)/p² each. 756 exact comparisons with the direct exclusion formula (N and N−1 places, t = 1..9, 42 primes), recomputed in `audit.py`. |
| 3 | B_0 ≤ (r)_{t+1} Q^−(t+1) for other regular primes | confirmed | |
| 4 | Bit budget 9·220 + 1 + 48 = 2029 ≤ 2048 for upper terms | confirmed | 20(t+10) ≤ 220t and 110(t+1) ≤ 220t for t ≥ 1; 2 q-roots cost ≤ 48 bits in one polynomial. |
| 4 | Bit budget 20(18+30)+110+1 = 1071 for lower terms | confirmed | At most three small blocks, Σt ≤ 2m = 18, so ≤ 48 places of < 20 bits. The subtracted events (one q-zero, 24 bits, or one common regular place, 110 bits) are imposed one at a time. The upper side J_+ uses 960 + 48 + 1 bits. |
| 4 | Accumulated signed error < 2^−2000 | confirmed | Unsigned mass ≤ exp(10/6) per small prime, < 2 for the q factor; the count 2^(128m) of assignments holds: per shift fewer than 2^98 split primes below 2^110 (fewer nonsplit), times N² ideal choices, i.e. < 2^120, times at most 21 147 < 2^15 set partitions. |
| 4 | Irregular allowance 2^−59 (three ranges) | confirmed | Identical to first-pass Lemma 2 with 2^−30000 replaced by 2^−15000 in range 1, which changes nothing (Q ≤ 2^1024, cost < 2^−219 per test). Needs g ≠ 0, supplied by the q-unit condition. |
| 4 | ε = 2^−58 per intersection | confirmed | 2^−59 + 2^−2000 < 2^−58. |
| 5 | U_+ = (3/4)v + ε with v = 1 − 2N/q + C(2N,2)/q² | confirmed | 1 − c + C(c,2) ≥ 1[c = 0] ≥ 0 pointwise; uniform expectation is exactly v. |
| 5 | U_− = (3/4)(1 − λ) − ε | confirmed | Union bound; each subtracted event carries the parity factor in the uniform calculation; Σ_split N/p² ≤ 1/(8N); r/Q² ≤ r²/Q² for d = 2, 4, 8. |
| 5 | J_+ = (3/4) v B + ε | confirmed | Nonnegative upper polynomials at distinct primes, all different from q. |
| 5 | J_− = (3/4)(A_0 − λB) − ε, telescoping, monotone rounding | confirmed | ∏V − ∏I = Σ_i (∏_{j<i} I_j)(V_i − I_i)(∏_{j>i} V_j) ≤ Σ_i (V_i − L_i)∏_{j≠i} V_j. The derivative signs are as stated, so rounding u up and l down is safe. A common place at a coverage prime carries no label, so the upper polynomial on N−1 places applies. |
| 5 | "The code checks u(N−1) ≤ u(N)" | confirmed (computation) | The script asserts it only for the combinations it calls; `audit.py` checks all 378 (p, t). |
| 6 | S_E counts set partitions of the shifts into blocks at distinct primes; S_C single block; q kept as overcount | confirmed | Same generating function as first-pass §9, with u_{p,t} at the 42 small primes. |
| 6 | c_+ = (3/4)vS_C + mε | confirmed, **slack** | One ε suffices (one irregular test at a = 0). Using mε is valid, just looser. |
| 6 | Tails: split wheel (t = 1), integral (t ≥ 2), nonsplit progressions | confirmed + confirmed (computation) | Formulas equal my first-pass ones; `check_tails.py`: identical rationals except split_tail(1), which differs only by rounding (< 2^−120). |
| 7 | c_− (Bonferroni over 42 primes, order 2) | confirmed | Lower endpoints for added terms, upper for subtracted. |
| 7 | e_−: p_0 covers all, or misses exactly a while another small prime covers a | confirmed | The m+1 cases are disjoint and inside E ∩ U. "Misses a" is a difference of nested coverage events because the ∞ label is present. Two-term Bonferroni over S∖{p_0} is in the right direction; label totals m+2 ≤ 2m. Multiplying by m uses only that the bounds, not the probabilities, are the same for every a. |
| 7 | Division by U_±, E ∖ C endpoints (e_− − c_+)/U_+ and (e_+ − c_−)/U_− | confirmed | Numerators positive (asserted). |
| code | Directed rounding in `intervals.py` | confirmed | `local`: lower floored, upper ceiled at 2^−160; weights and both recurrences rounded up; later steps exact `Fraction`; printing `down`/`up`. The table in `bounds.md` §1 is the outward hull over both q of `intervals.txt`. |

Items I did **not** verify: Lemma U / B / G of the earlier first pass in `reviews/` (read, not checked;
neither `bounds.md` nor this pass relies on them); the simulation counts quoted in `reviews/`; all other
files of `research/prior-audit/`.

Remarks on `reviews/`. The "Variant B" and earlier upper bounds quoted there (b = 1, 2, 4: E ≤ 6.586e-4,
1.787e-5, 1.635e-8; C ≤ 5.629e-4, 1.304e-5, 7.139e-9) are all above my upper endpoints, so they are
consistent with this pass. The simulation counts quoted there (e.g. 463 and 481 E-events at b = 1 in
about 749 600 accepted pairs; my enclosure predicts about 479) are also consistent; I did not rerun them.

## 3. Reconciliation of the 18 intervals

All 18 overlap (asserted with exact rationals in `audit.py`).

* **Theirs tighter (32 endpoints).** Every upper endpoint, and every lower endpoint except the two
  below. I can confirm the steps that make them tighter: (i) signed Bonferroni truncations of order
  8/9 at each small prime instead of my union weights (upper side) — this needs the 2^2048 budget,
  confirmed in §2; (ii) 42 primes instead of 2 on the lower side; (iii) the second-order upper bound
  for the q-unit factor in Pr(U).
* **Mine tighter (4 endpoints).** Lower endpoints of E and E ∖ C at b = 4, both q
  (E: 9.7616e-9 against 9.5101e-9; E ∖ C: 2.6346e-9 against 2.3808e-9). Reason: my first pass
  evaluates the *exact* two-prime local event (any split of the nine shifts between 12289 and 40961),
  while their construction only allows the first prime to miss one shift.

## 4. A stronger result (proved in this pass; not independently reviewed)

Notation as in `FIRST_PASS.md`. Now S is the set of the 42 split primes below 10^6 and
ε' = 2^−15000.

**Lemma 1'.** (= `bounds.md` §2, confirmed above.) If W ≤ 2^2048, every prescribed residue vector of
one polynomial has probability within ε' of 1/W.

**Lemma 4'.** Categories H, B_a, Z at the roots of the primes of S and the three q-categories are as
in first-pass §6. Let h be a {0,1}-valued function of these indicators that uses only s ≤ 9 shift
labels. Let J be either empty, or a common place at one regular ideal outside S ∪ {q}, or a *witness
pattern* for k further shifts at regular primes outside S ∪ {q}: g = 0 at one chosen ideal per block
and f = −ag at one chosen ideal per shift. Let ρ be the uniform probability of J and β its bit cost
per polynomial (β = 0, 110, or at most 110k). If 24K + β + 1 ≤ 2048 then

    | Pr(P_2 ∧ h ∧ J) − (3/4)·H_0·ρ |  ≤  δ(s,K)·ρ + 2^−12000,
    δ(s,K) = 2(3^K+1) λ_s^K / K!,     λ_s = (s+1) Σ_{p∈S} N/p + 2N/q.

*Proof.* Word for word the proof of first-pass Lemma 4, with Lemma 1' in place of Lemma 1: an
intersection of j ≤ K categories expands into at most 2^j prescribed-residue terms with at most j
places (≤ 24 bits each) per polynomial, plus J, plus parity; the Möbius polynomial of degree K−1 is
exact when fewer than K categories are true; the remainder is at most (3^K+1)·C(T,K); the K-th
factorial moment of T under the reference law is at most λ_s^K/K!, times (3/4)ρ with P_2 and J.
The Fourier accumulation is 9ε'·[Σ_{j<K} 4^j C(L,j) + (3^K+1) 2^K C(L,K)] with L < 2^20 indicators;
`audit.py` asserts that this bracket times 9 is below 2^2500 for every K ≤ 80. ∎

Exact local values. With F_p(j) = (1 − 1/p² − j(p−1)/p²)^N and G_p(t) = F_p(1) + F_p(t) − F_p(t+1),

    e_S(s) = Σ_{t=0}^{s} (−1)^t C(s,t) ∏_{p∈S} G_p(t),     v_S = ∏ F_p(0),
    c_S = v_S − ∏_{p∈S} (F_p(0) − c_p),    c_p = Σ_{j=0}^{m+1} (−1)^j C(m+1,j) F_p(j),    d_S = e_S(m) − c_S

are the uniform probabilities of "no common root in S and: every one of s given shifts is blocked
inside S / one prime of S blocks all m shifts / the difference". The derivation is that of first-pass
§7 (full inclusion–exclusion, valid for any number of primes). They are evaluated with directed
interval arithmetic at denominator 2^192. z_q = (1−1/q)^(2N).

Write c_ext for an upper bound of Σ r/Q² over regular ideals outside S (finite sum over the sieve,
plus split and nonsplit tails; ≤ 6.67e-8), O_k for k!·[x^k] of the generating function of first-pass
§9 restricted to primes outside S (O_1 ≤ 1.3625e-4), and R_out for the single-block bound outside S.

**Theorem (second pass).** With K = 80 and δ = δ(m,80):

    lower:  J_X ≥ (3/4) z_q x_S (1 − c_ext) − δ(1 + c_ext) − 2^−58      (x = e, c, d; for d subtract R_out)
    upper:  J_C ≤ (3/4) z_q c_S + δ + R_out + 2^−200
            J_E ≤ (3/4) z_q e_S(m) + δ
                  + Σ_{k=1}^{m} C(m,k) [ (3/4) z_q e_S(m−k) + δ(m−k, K_k) ] O_k + m·2^−58,
                  K_k = ⌊(2047 − 110k)/24⌋
            J_D ≤ (upper for J_E) − (lower for J_C)
    Pr(U) ∈ [ (3/4) z_q v_S (1 − c_ext) − δ(9,80)(1 + c_ext) − 2^−58 ,  (3/4) z_q v_S + δ(9,80) + 2^−200 ].

*Proof.* Lower bounds and Pr(U): first-pass §8 with Lemma 4' (h also requires no Z in S and q-units;
remove outside regular common ideals with the relative bound, irregular ones with 2^−59). The upper
bound for Pr(U) is Lemma 4' for h = "no Z in S, q-units". Upper bound for C: first-pass (7).
Upper bound for E: on U ∩ E, either some shift needs an irregular witness (≤ m·2^−59), or let T be
the set of shifts not blocked by any prime of S. If T is empty, h_E holds. Otherwise every shift
outside T is blocked inside S and the shifts of T have a witness pattern at regular primes outside S;
take the union over T (C(m,k) sets of size k) and over patterns, apply Lemma 4' to each, and sum ρ
over patterns, which is at most O_k. The absolute Fourier errors, summed over fewer than 2^1300
patterns (count as in §2, row "accumulated signed error"), stay below 2^−10000 and are absorbed in
the slack between m·2^−58 and m·2^−59. ∎

Finally the script intersects these joint bounds with the (confirmed) joint bounds of `bounds.md`
and of the first pass, and propagates E = C ⊔ D. The new formulas alone already give every reported endpoint: the intersection and
propagation change no endpoint at all (asserted; `new_formulas_alone_conditional` in the JSON).

Where the remaining width comes from: the k = 1 term (one shift blocked only by a prime above 10^6).
It could be reduced further by enlarging S; I did not pursue this.

## 5. Independent numerical check of the new local model, and its power

`sanity2.py` recomputes e_S(m), c_S, d_S for the 42 primes with **no inclusion–exclusion**: a
nonnegative occupancy chain over the 2048 places of each prime, then a chain over the primes for the
size of the union of blocked shifts (hypergeometric update, valid because the blocked set of each prime
is exchangeable) with a flag for "some prime blocked everything". All nine enclosures (width < 2e-53)
intersect the `audit.py` enclosures (width < 1e-38). This resolves the full uniform 42-prime model,
so there is no sampling error; it checks the local combinatorics and arithmetic only, not the
transfer lemma, the tails or the Gaussian law. No full-law simulation was run in either pass.

Further consistency (not proofs): the new intervals lie inside both earlier interval sets at all 36
endpoints (asserted); the repository's independent-residue estimates 6.4e-4, 1.68e-5, 1.34e-8 for E
lie inside the new E intervals.

## 6. Errors or changes relative to my frozen first pass

No error found in the first-pass statements or numbers; its intervals contain the new ones. Its upper
bounds were loose because it used union weights at the small primes, and its lower bounds because it
used only two primes and Pr(U) ≤ 3/4.

## 7. What this does not cover

Unchanged from the first pass: only the ideal independent rounded-Gaussian law, fixed lists
{−b,…,b} with b = 1, 2, 4, the two stated q, conditional on U. Not covered: the Gram–Schmidt or any
norm filter, binary64 sampling, pseudorandom generation, setup certification, lists chosen after the
draw, populations conditioned on an earlier refusal, cost or feasibility of computing a combined
certificate. The proofs are written, not machine-checked, and §4 has had no reader other than me.
No security, novelty, deployment or parameter claim.

## 8. Commands

    git -C shifted-norms checkout --detach 6aa893bb1cfba27f551c771a3040da18bec9e623
    cd research/prior-audit; export PYTHONPATH="$PWD/../../experiments/bounds:$PWD/../../experiments/correction"
    python3 -B intervals.py > intervals_rerun.txt ; python3 -B sanity.py > sanity_rerun.txt   # outputs written outside the repository
    diff intervals_rerun.txt intervals.txt ; diff sanity_rerun.txt sanity.txt                 # both empty
    # in the bundle directory (inputs/ holds unmodified copies of the audited files):
    python3 -B audit.py > audit.log ; python3 -B sanity2.py > sanity2.log
    python3 -B check_tails.py > check_tails.log     # needs the frozen first-pass directory alongside
    python3 write_report.py ; sha256sum -c SHA256SUMS

Python 3.10.12, standard library only. `audit.py` takes about one minute.
