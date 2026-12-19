# Second pass: audit of `research/prior-audit/shift-sets.md` at 6aa893b

Research only. No repository was changed. No novelty, security, deployment or parameter claim is made.

## 0. Scope

* **Read at 6aa893bb1cfba27f551c771a3040da18bec9e623:** `research/prior-audit/shift-sets.md`, `sanity.py`, `sanity.txt`, `check_shifts.py`, `check_shifts.txt`, `citation-draft.md`, `README.md` (same directory), `reviews/README.md`, and the file listing of `reviews/`.
* **Not read:** `termination.md`, `bounds.md`. The earlier review reports under `reviews/2026-12-14-devin/` were listed but not opened.
* **Executed without reading:** `experiments/bounds/intervals.py` and `experiments/correction/lift.py`, which `sanity.py` and `check_shifts.py` import.
* **Not audited:** the parts of `sanity.py` other than the N = 4 example (local enclosures, label counts, height cap, half-open intervals). They were rerun only. They appear to belong to the drafts I was told not to read.
* **Literature:** the anonymous manuscript cited in `citation-draft.md` (SHA-256 matches the draft), Appendix A read from extracted text. ePrint 2019/015 could not be downloaded (bot challenge).
* **First pass:** files unchanged; `SHA256SUMS` there still verifies and the ZIP hash is still `ea4dfde9…1430c`.

Notation: r_p in `shift-sets.md` is g_p in `FIRST_PASS.md`.

## 1. Verdict

**The theorem in `shift-sets.md` is correct and is the same statement as Theorem 1 of my first pass. I found no false claim, so there is no counterexample to give.**
Every step is confirmed, two with wording corrections that do not change the mathematics (§2, steps 5 and 15).
Both scripts reproduce their recorded outputs byte for byte (§4).
One sentence of `citation-draft.md` is not verified (§5).

## 2. Step-by-step audit of `shift-sets.md`

Status: **C** confirmed (proved in my first pass or here), **C\*** confirmed with a wording correction, **NV** not verified.

| # | Step | Status | Note |
|---|---|---|---|
| 1 | Equivalence of conditions 1, 2, 3 | C | Identical to first-pass Theorem 1 (a), (b), (c). |
| 2 | v_p(index) = Σ_{P∣p} [κ(P):F_p]·m_P | C | (f,g) = ∏ P^{m_P}; R is the maximal order; the ideal norm is multiplicative. |
| 3 | Every tested norm has at least this valuation | C | v_P(f+ag) ≥ m_P and v_P(g) ≥ m_P at every P. |
| 4 | If g attains every minimum over p, n(g) suffices | C | |
| 5 | Otherwise some P has v_P(g) > m_P; there f+ag attains the minimum for every a. "At each other place … the residue of the scaled g is nonzero." | C\* | The first half is right. The second half is only true at places with v_P(g) = m_P. A second place with v_P(g) > m_P has zero scaled residue, and excludes nothing. Read "each other place" as "each place where g attains the minimum". |
| 6 | Each such place excludes at most one class of F_p, even if κ(P) is larger | C | The bad residue is −f′/g′ ∈ κ(P); integers reduce into F_p, the same class at every P ∣ p. If −f′/g′ ∉ F_p nothing is excluded. |
| 7 | At most r_p − 1 classes excluded, so condition 3 leaves a good shift; the shift may depend on p; take the gcd | C | Needs n(g) ≠ 0 so the gcd is a positive integer; true since g ≠ 0. This is an equality of p-adic valuations, so multiplicities are included. |
| 8 | g = 0: use (f) directly; both zero excluded | C | G = n(f) = [R:(f)], for any A. |
| 9 | 1 ⇒ 2 | C | |
| 10 | 2 ⇒ 3, CRT construction | C | See §3.1. Checked on 524 constructed cases. |
| 11 | r_p = N/ord_{2N}(p) for odd p; one place at 2 | C | First pass: 4,676 cases; here N ≤ 4096, p < 20000. |
| 12 | Split odd p has p ≥ 2N+1 | C | p ≡ 1 (mod 2N). |
| 13 | k ≤ max(v_2(p−1), v_2(p+1)) + j, hence 2r_p ≤ p+1, hence r_p ≤ min(p,N) | C | See §3.2. |
| 14 | N consecutive integers suffice; fewer than N fixed shifts never do | C | N consecutive integers occupy min(p,N) ≥ r_p classes. A set of fewer than N integers has fewer than N = r_p classes at any split prime; Dirichlet gives one. |
| 15 | N = 4 example | C | See §3.3. All six numbers are right. |
| 16 | Monomial probes 0, 1, X, …, X^{N−2} | C\* | See §3.4. Correct, but "the same sufficiency proof" silently replaces counting classes by a per-place argument. |
| 17 | "Theorem 27 gives the primitive-pair monomial result" | C | Read in the manuscript: Theorem 27 states gcd(∣N(g)∣, {∣N(f+ag)∣ : a ∈ A_hit}) = 1 for primitive pairs, A_hit = {0,1,X,…,X^{n−2}}. It does not state the multiplicity version. |
| 18 | Opening sentence: "the report gives sufficiency for consecutive shifts and a necessary condition at split primes" | C | Consistent with `docs/ideal-index.md` as I read it at 9917e68; not re-read in this pass. |

## 3. The four points singled out

### 3.1 The 2 ⇒ 3 construction (confirmed)

The text: A occupies s < r_p classes; take places P_0, …, P_s over p; g ≡ 0 mod P_0 and g ≡ 1 at the other places over p; f ≡ 1 at every prime dividing (g) and f ≡ −a_i mod P_i.

Checks, each of which holds:
* **Enough places.** s + 1 ≤ r_p.
* **g ≠ 0.** A is nonempty, so s ≥ 1 and P_1 exists with g ≡ 1 there. This uses nonemptiness; the text does not say so.
* **Finitely many conditions on f.** g ≠ 0, so (g) has finitely many prime factors.
* **Compatibility.** The primes dividing (g) and P_1, …, P_s are pairwise distinct prime ideals, because g ≡ 1 at P_1, …, P_s. P_0 is among the primes dividing (g) and gets f ≡ 1.
* **(f,g) = R.** No prime contains both: a prime containing g has f ≡ 1.
* **p ∣ n(g).** P_0 ∣ (g).
* **p ∣ n(f+ag) for every a ∈ A.** a ≡ a_i (mod p) for some i, and g ≡ 1 mod P_i, so f + ag ≡ −a_i + a_i = 0 mod P_i.
* **p = 2 never occurs.** r_2 = 1 and s ≥ 1.

This is the first-pass Lemma 3 specialised to bad points (∞, a_1, …, a_s). The first pass allows an arbitrary bad point in P^1(κ(P)) at each place, which is what the probe-set version needs.

Numerical check (`audit_checks.py` (A)): the construction coded literally, 524 cases, N = 2, 4, 8, 16, p ∈ {3, …, 97}. Every pair had index 1 by my HNF code (PARI on a sample) and p ∣ G_A.

### 3.2 r_p ≤ min(p,N) and the 2-adic argument (confirmed)

Write 2N = 2^k and ord_{2N}(p) = 2^j.
* **j = 0 (split).** r_p = N and p ≥ 2N+1, so r_p ≤ (p−1)/2.
* **j ≥ 1.** 2^k ∣ p^{2^j} − 1. For odd p and j ≥ 1 the lifting formula is v_2(p^{2^j} − 1) = v_2(p−1) + v_2(p+1) + j − 1. One of v_2(p−1), v_2(p+1) equals 1, so the right side is max(v_2(p−1), v_2(p+1)) + j. This gives the stated inequality.
* **Conclusion.** r_p = 2^{k−1−j} ≤ 2^{max−1} ≤ (p+1)/2, since 2^{max} divides p−1 or p+1. So 2r_p ≤ p+1 ≤ 2p, and r_p ≤ N always.

The inequality 2r_p ≤ p+1 is sharp exactly at Mersenne primes with N large enough (3, 7, 31, 127 below 20000).
Checked for all odd p < 20000 and N = 2, …, 4096 (27,132 pairs): `audit_checks.py` (B).

### 3.3 The N = 4 example (confirmed)

f = X² − X − 1, g = X² + X − 1, A = {0, 3, 6, 9}. My tower norm, my determinant norm and PARI agree on every value (`out_audit_example.txt`):

| quantity | value |
|---|---|
| n(g) | 9 |
| n(f), n(f+3g), n(f+6g), n(f+9g) | 9, 1296, 15129, 69696 |
| n(f+g) | 64 |
| [R:(f,g)] by my HNF and by PARI | 1 |
| G_A | 9 |

* **"This proves coprimality" is valid.** g and f+g both lie in (f,g), so the index divides gcd(9, 64) = 1. (g − f = 2X is not a unit, so the shift-one norm really is needed for this short argument.)
* **Mechanism.** 3R = P·P′ with P = (3, X²+X−1), P′ = (3, X²−X−1), both of degree 2, so r_3 = 2. g ≡ 0 mod P; f ≡ 0 mod P′ while g is a unit there. The bad class at P′ is 0 mod 3, and all of A lies in it.
* **Split primes.** They are ≥ 17 > 9, so A has four classes at each.
* This is a different witness from my first-pass one (f = X²+X+2, g = X²+2X+2). Both give G = 9 with index 1.

### 3.4 The monomial-probe paragraph (confirmed, with one clarification)

* **Distinct residues at each odd place.** Confirmed. The image of X has order 2N in κ(P)^×, the exponents 0, …, N−2 are distinct modulo 2N, and 0 is not a power.
* **Why the proof carries over.** For an integer list, a place excludes one class mod p, and the count is of classes. For probes in R the residues of one probe differ from place to place, so the count must be of probes: each place where g attains the minimum excludes at most one probe, because the probes are injective at that place. At most r_p − 1 ≤ N − 1 of the N probes are excluded. The paragraph states the injectivity but not this change of what is counted. It is my first-pass condition (c′) (Theorem 5), specialised to a probe set injective at every odd place.
* **p = 2.** Confirmed: one place; either n(g) is exact, or every probe is.
* **Multiplicities.** Confirmed; step 7 is an equality of valuations. Rechecked on up to 4,950 random pairs (all-zero draws skipped), N ≤ 16, 1,610 of them with a repeated prime in the index, zero mismatches (`audit_checks.py` (E)).
* **Dropping n(g).** `shift-sets.md` keeps n(g) in every gcd and says nothing about omitting it, and Theorem 27 keeps ∣N(g)∣ too. So there is no conflict with my first-pass statement that n(g) is essential. That statement stands: without n(g), all r_p places can exclude a probe, and at a split prime N places exclude all N monomial probes (first-pass witnesses for N = 2, 4, 8). Dropping any one probe also fails.

## 4. Reruns

Commands and environment: `rerun/COMMANDS.md`. The tree was extracted with `git archive` into a scratch directory; the checkout was not written to.

| Script | Result | Time |
|---|---|---|
| `sanity.py` | stdout identical to `sanity.txt` (SHA-256 `0b32ae3c…5196`), exit 0, assertions on | 2.3 s |
| `check_shifts.py` | stdout identical to `check_shifts.txt` (SHA-256 `f70a1065…fe6e`), exit 0, assertions on; regenerated `shift_data.json` identical to the committed one (`66b30674…730c`) | 14.3 s |

Deviations from the pinned environment: CPython 3.10.12 instead of 3.12, numpy 2.2.6 instead of 2.3.5. python-flint 0.9.0, gmpy2 2.3.2 and sympy 1.14.0 match.

The README sentence on the 103 positions (four extra usable plus signs, none for minus; sparse gcds 503369729, 12289, 40961, 1) matches `check_shifts.txt`. I did not audit `lift.py` or the fixture data behind it.

## 5. `citation-draft.md` against my prior-art findings

| Claim in the draft | Status |
|---|---|
| Manuscript, Appendix A, Theorem 27: deterministic primitive-pair test with probes 0, 1, X, …, X^{N−2} | Confirmed from the text. The proof there is the same local argument (one covered probe per component, one component consumed by g, p = 2 by locality). |
| Lemmas 28–29: coprime-support split by gcds, then one CRT shear | Confirmed from the text. |
| SHA-256 of the consulted copy | Confirmed (`1f0a946c…4d89`). |
| "Authorship, earliest public availability and peer-review status have not been established" | Consistent with what I saw: no author field; the PDF metadata carries a creation date of 2026-07-28, which is not evidence of public availability. |
| Pornin–Prest "documents that a norm-based solver can reject solvable inputs" | **Not verified.** I could not fetch ePrint 2019/015. In the first pass I read the Falcon specification, where NTRUSolve requires gcd(N(f), N(g)) = 1; that this excludes pairs with (f,g) = R is my own example, not a quoted statement. The draft should cite the exact passage. |
| "The cited passage does not establish priority for those variants" | I agree it is not a priority statement in either direction. |

Differences from my first-pass list:
* **I had missed the anonymous manuscript.** It is the closest item to the monomial-probe statement, closer than anything I listed.
* **The draft omits the classical background** I listed: content of N(f + Tg) (Gauss/Kronecker, Dedekind–Mertens), fixed divisors (Pólya, Turk, Bhargava), and Hensel's common index divisors (same "more primes than residue classes" count). These bear on the integer-list criterion. Ayad–Kihel (2011) is still unread by me (title only).
* **Theorem 27 versus the monomial paragraph:** Theorem 27 is the primitive-pair case; the multiplicity statement is not in it. I state that as a difference in content only.

## 6. Errors found

None in the mathematics. Items to fix or tighten:
1. Step 5 wording ("each other place") as in §2.
2. 2 ⇒ 3 uses A ≠ ∅ to get g ≠ 0; say so.
3. The monomial paragraph should say that probes, not classes, are counted, and that injectivity is needed at each place separately.
4. The Pornin–Prest sentence needs a located passage.
5. `README.md` pins Python 3.12; the outputs also reproduce on 3.10.

## 7. Stronger statements I can prove

None contradicts `shift-sets.md`. Items 1, 2, 4 and 5 are in `FIRST_PASS.md`; item 3 was stated there as a corollary and is now also checked numerically.

1. **Probe sets in R (first-pass Theorem 5).** For finite T ⊂ R, conditions 1 and 2 are equivalent to: for no prime p can one choose a point ρ_P ∈ P^1(κ(P)) at each P ∣ p so that every probe in T ∪ {∞} reduces to ρ_P at some P. The integer criterion and the monomial list are special cases. The proof is the same local lemma plus a CRT construction with an arbitrary bad point at every place.
2. **Exact local formula.** For every p, v_p(G_T) = v_p(index) exactly when some probe in T ∪ {∞} avoids the bad point at every P ∣ p. So the set of primes where a given list fails on a given pair is determined.
3. **Without n(g).** For integer lists, gcd{n(f+ag) : a ∈ A} = [R:(f,g)] for all pairs with f + ag ≠ 0 for some a, if and only if |A mod p| ≥ r_p + 1 at every prime, including p = 2 (both parities needed). Proof: same as items 2–8 of §2 without the place consumed by g, and the CRT pair g ≡ 1, f ≡ −a_i at P_i. The minimum size is N + 1, and N + 1 consecutive integers suffice because r_p + 1 ≤ (p+3)/2 ≤ p for odd p. Checked exhaustively: N = 2, coefficients in [−5,5], 91 lists; N = 4, coefficients in [−1,1], 52 lists. No predicted-good list failed. All 39 predicted-bad lists failed in the N = 2 box; 10 of 29 did in the small N = 4 box. Example: N = 2, A = {0,1}, f = −5 − 4X, g = −4 + 3X is coprime with gcd(n(f), n(f+g)) = 41.
4. **Finite test.** Condition 3 holds if and only if |A| ≥ N and |A mod p| ≥ r_p for the odd primes p ≤ max A − min A (only primes dividing a difference matter). Checked against all primes below 4000 on 9,000 random lists.
5. **Closed form.** r_p = min(N, 2^{v_2(p−1)−1}) for p ≡ 1 (mod 4) and r_p = min(N/2, 2^{v_2(p+1)−1}) for p ≡ 3 (mod 4). Checked for N ≤ 4096, p < 20000.

## 8. What is proved, checked, not checked

* **Proved:** every step marked C or C\* in §2; §3; §7.
* **Checked numerically:** the finite ranges stated in §3, §4 and §7.
* **Not verified:** the Pornin–Prest sentence; everything in `sanity.py` outside the N = 4 example; `lift.py` and the 103-row fixture data beyond reproducing the recorded output; the earlier reports under `reviews/2026-12-14-devin/` (not opened).

## 9. Files

* `audit_example.py`, `out_audit_example.txt`: the N = 4 example.
* `audit_checks.py`, `out_audit_checks.txt`: checks (A)–(E).
* `ringlib.py`, `splitting.py`, `paricheck.py`: unchanged copies of the first-pass library.
* `rerun/`: recorded and rerun outputs of `sanity.py` and `check_shifts.py`, stderr timing, `COMMANDS.md`.
* `lit/`: `SOURCES.txt` and `manuscript_appendixA_excerpt.txt`, the extracted text of Theorem 27 and Lemmas 28–29 (PDF not redistributed).
* `SHA256SUMS`.
