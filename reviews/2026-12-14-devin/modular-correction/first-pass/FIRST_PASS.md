# First pass: from one tower solve of determinant qd to the reduced solution of determinant q

2026-12-14. Independent first pass, written without seeing any other derivation of this question. One AI author, no
review. Research only: no parameter is adopted, nothing here is a security, frequency or deployment statement, and no
generator is changed. Nothing was pushed and no repository was modified.

Kinds of statement: **proved** (argument given here; mine, unreviewed), **premise** (given in the task, used as stated),
**finite check** (a run; says nothing beyond the inputs run), **heuristic**, **unverified**.

## 0. Exposure record

Opened before deriving anything: archive commit `c57941c`: `puncture/burn/ibe/extract/n2048_p2.py`; `n2048.py` in the
same directory (necessary: `n2048_p2.py` is a 20-line loader and the exact reduction it installs is defined in
`n2048.py`); the first 40 lines of `extract_bench.py` (imports only); `machine.txt`; `PILOT4_N2048.md` from its title to the
end of section 2 (section 1 was the permitted part; section 2, on setup v1, was printed by the same command and has no
bearing on this question); the list of file names under `puncture/burn/ibe/extract/` (first 50 names). `tprest/falcon.py`
at `5145a81`: `ntrugen.py`. The repository was fetched with `git fetch --depth 1 origin c57941c…`; no other commit, branch
or pull request was fetched or opened, and no path under `puncture/burn/ibe/m1/` was listed or read (the listing command
filtered `/m1/` out before printing).

Literature: **none opened.** What I knew from memory before deriving: the field-norm tower solver (Pornin and Prest,
PKC 2019) and its use in Falcon; the older resultant method of NTRUSign, which also needs coprime resultants; the
"coprime part" loop `m <- m / gcd(m, r)` from factor refinement. I do not recall a published statement of the conversion
in sections 2 to 4 and did not search for one; I make no novelty claim.

## 1. Setting

R = Z[x]/(x^N + 1), N = 2^κ ≥ 2, K its fraction field, n(·) the absolute norm, `*` the adjoint x → 1/x. For (f, g) ≠ 0 and
(F, G) ∈ R² put c(F, G) = (F f* + G g*)/(f f* + g g*) ∈ K (coefficient vector in the power basis). (F, G) is *reduced*
if every coefficient of c(F, G) lies in [−1/2, 1/2). Note c((F, G) + k(f, g)) = c(F, G) + k and c(t(F, G)) = t·c(F, G)
for k ∈ R, t ∈ Q.

d = gcd(n(f), n(g)) ≥ 1. The *tower solve of determinant qd* is the tower solver with its refusal removed: at the bottom,
u·n±(f) + v·n±(g) = d (n± the signed resultants), start from (−qv, qu), lift as usual, reduce exactly at every degree.
It returns reduced (F′, G′) with f G′ − g F′ = qd, for every (f, g) with n(f), n(g) not both 0.

**Premise C (shifted-norm criterion).** For any N consecutive integers A: gcd(n(g), {n(f + a g)}_{a∈A}) = 1 iff
(f, g) = R. If f or g is a unit mod q: f G − g F = q is solvable iff (f, g) = R.

## 2. Lemmas

**L1 (proved).** If (f, g) = R then {(F, G) : fG − gF = 0} = R·(f, g).
*Proof.* Let uf + vg = 1 and fG = gF, k = uF + vG. Then kf = uFf + vGf = uFf + vgF = F and kg = uFg + vGg = ufG + vgG = G. ∎

**L2 (proved; uniqueness of the reduced solution).** If (f, g) = R, fG − gF = e has at most one reduced solution, for any e ∈ Z.
*Proof.* Two solutions differ by t(f, g), t ∈ R (L1); their projections differ by t; both lie in [−1/2, 1/2)^N, so t = 0. ∎

**L3 (proved; unit test by norms).** For h ∈ R and an integer m ≥ 1: h is a unit of R/mR iff gcd(n(h), m) = 1; and
n(h) mod m is computed by the tower recursion carried out mod m.
*Proof.* n±(h) is the determinant of multiplication by h on the free Z-module R, so n±(h) = h·adj(h) with adj(h) ∈ R; if
gcd = 1, adj(h)·n±(h)^(−1) is an inverse mod m. Conversely a unit mod m has determinant a unit mod m. The recursion
h(x)h(−x) = N(h)(x²) is a polynomial identity, so it commutes with reduction mod m. ∎

**L4 (proved; parity).** n(f) is even iff f(1) is even. Hence d is even iff f(1) and g(1) are both even, and then
(f, g) ⊂ P = (2, x + 1) ≠ R and fG − gF = q has no solution for odd q.
*Proof.* Mod 2, x^N + 1 = (x + 1)^N; in the basis (x + 1)^i of F₂[x]/(x + 1)^N multiplication by f is triangular with
diagonal f(1), so n±(f) ≡ f(1)^N mod 2. If both are even, fG − gF ∈ P for all F, G and odd q ∉ P. ∎

## 3. Exact division

**T1 (proved; one modulus).** Let m ≥ 1 and f G′ − g F′ ≡ 0 mod m. Let a ∈ Z with gcd(m, n(f + a g)) = 1, h = f + a g.
Then there is exactly one class k ∈ R/mR with F′ + kf ≡ 0 and G′ + kg ≡ 0 (mod m), namely

  k ≡ −(F′ + a G′)·h^(−1) (mod m).

*Proof.* h is a unit mod m (L3). Put U′ = F′ + aG′; then hG′ − gU′ = fG′ − gF′ ≡ 0. With kh ≡ −U′:
h(G′ + kg) = hG′ + g(kh) ≡ hG′ − gU′ ≡ 0, so G′ + kg ≡ 0; and F′ + kf = (U′ + kh) − a(G′ + kg) ≡ 0. Uniqueness: if k₁, k₂
both work then (k₁ − k₂)f ≡ (k₁ − k₂)g ≡ 0, so (k₁ − k₂)h ≡ 0 and k₁ ≡ k₂. ∎
T1 uses no hypothesis on q, on (f, g) or on parity, and only residues mod m.

Remark (proved). a = 0 is never usable for a prime of d, and neither is g in place of h: every prime p | d divides both
n(f) and n(g), so neither f nor g is a unit mod p. This is why a shift is needed at all.

**T2 (proved, using Premise C for (i) ⇒ (iii) only; conditions for exact division).** Let fG′ − gF′ = qd, q ≠ 0, d = gcd(n(f), n(g)).
Consider
 (i) (f, g) = R;
 (ii) there is k ∈ R with d | F′ + kf and d | G′ + kg (coefficientwise);
 (iii) *certificate*: pairwise coprime m₁, …, m_s with ∏ m_i = d and integers a_i with gcd(m_i, n(f + a_i g)) = 1;
 (iv) fG − gF = q is solvable.
Then (iii) ⇒ (i) ⇒ (ii) ⇒ (iv), and (i) ⇒ (iii) with all a_i in any prescribed set of N consecutive integers. If
gcd(n(f), q) = 1 or gcd(n(g), q) = 1 then (iv) ⇒ (i), so all four are equivalent. Under (i), k is unique mod d, d is odd,
and k is obtained by T1 on each m_i and the Chinese remainder theorem.
*Proof.* (iii) ⇒ (i): f + a_i g is a unit mod m_i, so (f, g) + m_iR = R for each i, hence (f, g) + dR = R; and
n(f), n(g) ∈ (f, g) (L3: n±(f) = f·adj(f)), so d ∈ (f, g) and (f, g) = R.
(i) ⇒ (ii): with uf + vg = 1 take k = −(uF′ + vG′): F′ + kf = v(gF′ − fG′) = −vqd and G′ + kg = u(fG′ − gF′) = uqd.
(ii) ⇒ (iv): (F, G) = ((F′, G′) + k(f, g))/d ∈ R² and fG − gF = (fG′ − gF′)/d = q.
(i) ⇒ (iii): for each prime p | d, p | n(g), so by Premise C some a_p in the given N consecutive integers has
p ∤ n(f + a_p g); take m_p = p^(v_p(d)).
(iv) ⇒ (i) with a unit mod q: Premise C (directly: q ∈ (f, g) and n(f) ∈ (f, g) are coprime).
Uniqueness mod d: if k₁, k₂ both satisfy (ii), t = k₁ − k₂ has tf, tg ∈ dR, so t = t(uf + vg) ∈ dR. d odd: L4.
The CRT statement: on each m_i the class of k is the one of T1 (uniqueness mod m_i applied to k mod m_i). ∎

**T2′ (proved; the direction of Premise C that the algorithm needs, re-derived).** If (f, g) = R and p is an odd prime with
p | n(g), any N consecutive integers contain a with p ∤ n(f + a g).
*Proof.* Let r be the number of primes 𝔭 of R above p. For 𝔭 ∋ g: f ∉ 𝔭, so f + ag ∉ 𝔭 for every a. For 𝔭 ∌ g: f + ag ∈ 𝔭
for at most one class of a mod p (two such a, a′ give (a − a′)g ∈ 𝔭, so p | a − a′). At least one 𝔭 contains g, so at most
r − 1 classes mod p are bad. N consecutive integers meet min(N, p) classes; r − 1 < N since r ≤ N, and r ≤ p: if
p ≡ 1 mod 2N then r = N ≤ (p − 1)/2; otherwise, with s = v₂(p² − 1), the order of p mod 2N = 2^(κ+1) is 2^(1+max(0, κ+1−s)),
so r = 2^(min(κ+1, s)−2) ≤ 2^(s−2) ≤ (p + 1)/2 because 2^(s−1) divides p − 1 or p + 1. ∎

## 4. The half-open interval and the role of odd d

**T3 (proved).** Assume (f, g) = R (so d is odd), (F′, G′) reduced with fG′ − gF′ = qd, and let k be the representative of
the class of T2 with all coefficients in {−(d−1)/2, …, (d−1)/2}. Then (F, G) = ((F′, G′) + k(f, g))/d is integral,
fG − gF = q, and c(F, G) ∈ [−1/2, 1/2)^N: it is **the** reduced solution (L2), with no further reduction step. No other
representative of the class gives a reduced result.
*Proof.* c(F, G) = (c′ + k)/d with c′ = c(F′, G′). Coefficientwise c′_i ∈ [−1/2, 1/2) and k_i ∈ [−(d−1)/2, (d−1)/2] give
c′_i + k_i ∈ [−d/2, d/2). For the last sentence: the admissible k_i are the integers of [−d/2 − c′_i, d/2 − c′_i), an
interval of length d, which contains exactly one member of each class mod d. ∎

So the half-open interval survives exactly, closed end included: a coefficient of c(F, G) equals −1/2 iff c′_i = −1/2 and
k_i = −(d−1)/2.

**Where oddness is used (proved).** T1, T2(i ⇒ ii) and the formula c = (c′ + k)/d hold verbatim for any integer multiplier
e ≥ 1 in place of d (a reduced solution of determinant qe, modulus e, any unit mod e). The lift is forced:
k_i is the member of its class in [−e/2 − c′_i, e/2 − c′_i). For odd e this is the centred residue whatever c′_i is, i.e.
it is determined by modular information alone. For even e and k_i ≡ e/2 (mod e) it is +e/2 if c′_i < 0 and −e/2 if
c′_i ≥ 0: the sign of an exact projection coefficient is needed, which no residue supplies. For the gcd d itself the even
case cannot occur together with solvability (L4), so the two roles of "d odd" are: (1) a necessary condition, testable as
"f(1), g(1) not both even"; (2) the reason the centred lift lands in the half-open interval.

**Unreduced input (proved).** If (F′, G′) is any solution of determinant qd, not necessarily reduced, any representative k
gives an integral solution of determinant q, and one exact reduction step then gives the same reduced (F, G) (L2).

**Size (proved, remark).** The component of (F′, G′) orthogonal to (f, g) is d times that of (F, G); its component along
(f, g) is bounded as for any reduced vector. So (F′, G′) is about d times longer than (F, G) when qd/‖(f, g)‖² dominates.
Nothing is claimed about intermediate sizes inside the tower.

## 5. Algorithm (explicit)

Input f, g ∈ R, odd q. Shift list A: N consecutive integers; the code uses −N/2+1, …, N/2 in the order
1, −1, 2, −2, …, N/2 with 0 dropped (0 is useless, Remark after T1).

1. Tower solve of determinant qd: reduced (F′, G′), and d from the bottom gcd. If d = 1 return (F′, G′).
2. If d is even: refuse ("both in (2, x+1)").
3. m ← d, M ← 1, k ← 0. For a in A while m > 1:
   r ← n(f + a g) mod m (tower mod m); m₁ ← largest divisor of m coprime to r (repeat m₁ ← m₁/gcd(m₁, r)); if m₁ = 1 continue;
   k_a ← −(F′ + aG′)(f + a g)^(−1) mod m₁ (inverse by the tower mod m₁: h^(−1) = h(−x)·N(h)^(−1)(x²));
   k ← CRT(k mod M, k_a mod m₁); M ← M m₁; m ← m/m₁; record (a, m₁).
4. If m > 1: refuse ("residual modulus m").
5. Centre k mod d; return ((F′, G′) + k(f, g))/d (the division is asserted exact) and the record [(a, m_a)].

**Correctness (proved).** m₁ and m/m₁ are coprime (every prime of m/m₁ divides r, none of m₁ does), so the m_a are pairwise
coprime with product d on success, and gcd(m_a, n(f + a g)) = 1: the record is a certificate (iii). T1 + CRT give the
class of T2, T3 gives reducedness. Only residues mod d of f, g, F′, G′ enter steps 3 to 5 until the final exact division;
d need not be factored.

**Completeness and the failure case (proved, with Premise C / T2′).** If step 4 refuses after the full list, every prime
p | m divides n(g) and n(f + a g) for all N consecutive a (a prime not dividing n(f + a g) is removed from m in full at
shift a; and p | n(f) covers a = 0). Then (f, g) ≠ R; if f or g is a unit mod q, fG − gF = q has **no** solution. So with
the full list, for inputs that are units mod q: the algorithm returns the reduced solution iff the equation is solvable,
and a refusal is a proof of unsolvability. With a shorter list (for example {1, −1}) a refusal proves nothing: the input
may be solvable (finite checks below). The full list is what turns "refused" into "impossible".

**Number of shifts (proved).** For a prime p | d with p > N the first r_p shifts in the list are distinct mod p and at most
r_p − 1 are bad, r_p ≤ N the number of primes above p; in general at most N shifts are ever needed.

**Outside the hypotheses (proved by example, finite).** If neither f nor g is a unit mod q, the equation can be solvable
with (f, g) ≠ R; the algorithm then refuses although a solution exists. N = 2, q = 17, f = −5 − 3x, g = −4 + x
(n(f) = 34, n(g) = 17 = d = q): solvable by Hermite normal form, (f, g) ≠ R.

## 6. Finite checks

Machine: 8-core Intel Xeon VM (`lscpu`: "Intel(R) Xeon(R) Processor"), Python 3.10.12, gmpy2 2.3.2 (GMP 6.3.0), numpy 2.2.6
(numpy is used only by `gen_inputs.py`). All arithmetic in `qdlib.py` is exact integer arithmetic. Commands, from this directory:

    python3 check_small.py                          # seed 20261214 -> check_small.json, check_small.log  (~40 s)
    python3 xcheck_archive.py n2048.py falcon.py/   # n2048.py = blob of archive c57941c (sha256 c899633b…e88fe), falcon.py at 5145a81
    python3 gen_inputs.py 16760833; python3 gen_inputs.py 8380417    # seed [2026121401, q] -> inputs_q*.json (minutes)
    python3 proto_2048.py 16760833; python3 proto_2048.py 8380417    # -> proto_2048_q*.json, solutions_q*.json (~1.5 min each)

**6.1 Small degree (`check_small.py`; finite check).** N = 2 exhaustive over coefficients in [−5, 5] for q ∈ {17, 15, 7,
8380417, 16760833}; N = 4, 8, 16 random (plain, common factor, conjugate factors) for several odd q including both target
moduli. 114,321 pairs in total. Ground truth is independent of the tower: integer row reduction with transform of the
N × 2N matrix of (G, F) → fG − gF gives the index of the image lattice ((f, g) = R iff index 1) and a particular solution.
Asserted on every pair, all passed:
- Premise C on three windows of N consecutive shifts; d even iff f(1), g(1) both even;
- units mod q ⇒ (solvable iff (f, g) = R);
- the algorithm succeeds iff (f, g) = R (62,807 conversions, 9,325 with d > 1; 51,514 refusals, 11,041 with d odd);
- on success: equation exact, residual in [−1/2, 1/2), output equal to the exact reduction of the Hermite-form solution,
  certificate verified with exact norms; 2,179 projection coefficients equal to −1/2 exactly occurred and were handled;
- k unique mod d by brute force over all d^N classes (3,200 cases, N = 2);
- same output when the lower degrees of the tower are not reduced; same output as the PILOT4 route (second tower solve
  on h = f + a g, F = U − aG, one reduction) whenever a certified shift had gcd(n(h), n(g)) = 1 (8,988 cases);
- 76 solvable inputs where a = 1 and a = −1 are both refused; the smallest: N = 4, f = x − 3x² − 3x³, g = 2 − 3x + x³,
  d = 17, certificate [(2, 17)]. Largest |a| needed: 3;
- dividing (F′, G′) by d without k was exact in 71 of the 9,325 cases (k ≡ 0), not otherwise;
- multiplier e = 2 (artificial, d = 1): of 35,364 cases, 6,469 need both +1 and −1 among the lifts of the odd
  coefficients of k, the choice following the sign of c′_i as stated in section 4;
- 1,449 pairs that are not units mod q are solvable with (f, g) ≠ R (refused, as section 5 says).

**6.2 Agreement with the archive's code (`xcheck_archive.py`; finite check).** With `adjdet`, `projection`, `reduce_exact`
taken textually from `n2048.py` (multiplication = falcon.py `karamul`, as `n2048_p2.py` sets) and falcon.py's
`field_norm`/`lift`/`galois_conjugate`/`xgcd`, the tower with the refusal removed returns exactly `qdlib`'s (F′, G′, d) on
128 inputs, N = 2 … 64, both q (37 with d > 1). **Not done:** the archive's own solver was not run at N = 2048;
`qdlib` uses its own multiplication (Kronecker substitution on big integers) and its own unnormalised `adjdet`.

**6.3 N = 2048 (`proto_2048.py`; finite check).** Inputs are *constructed*: rounded Gaussians of width
1.17·sqrt(q/(2N)) selected on root patterns modulo the split primes 12289 and 40961 (`gen_inputs.py`). They are not keys of
any generator and not a sample of any proposal law; the Gram–Schmidt norm test was not applied. All ten have f and g
units mod q. "Refused" = the gcd of exact absolute norms is > 1.

| q | input | gcd(n(f), n(g)) | f+g / f−g refused (gcd) | result | certificate | max abs residual | solve qd / convert / 2nd-solve route (s) |
|---|---|---|---|---|---|---|---|
| 16760833 | pm1 | 12289 | yes (12289) / yes (12289) | converted | [(2, 12289)] | 0.49973 | 8.2 / 0.03 / 14.1 |
| 16760833 | deep (±1, ±2 all bad) | 12289 | yes / yes | converted | [(3, 12289)] | 0.49950 | 8.1 / 0.04 / 14.7 |
| 16760833 | crt | 503369729 = 12289·40961 | yes (12289) / yes (40961) | converted | [(1, 40961), (−1, 12289)] | 0.49994 | 8.1 / 0.04 / 13.5 |
| 16760833 | common root | 12289 | yes / yes | refused: residual 12289 after 2047 shifts | – | – | 8.0 / 13.7 / – |
| 16760833 | even | 24578 | yes (2) / yes (2) | refused: d even | – | – | 8.8 / 0 / – |
| 8380417 | pm1 | 12289 | yes / yes | converted | [(2, 12289)] | 0.49956 | 7.9 / 0.04 / 13.2 |
| 8380417 | deep | 12289 | yes / yes | converted | [(3, 12289)] | 0.49994 | 7.8 / 0.04 / 13.1 |
| 8380417 | crt | 503369729 | yes (12289) / yes (40961) | converted | [(1, 40961), (−1, 12289)] | 0.49949 | 7.3 / 0.04 / 12.6 |
| 8380417 | common root | 12289 | yes / yes | refused: residual 12289 after 2047 shifts | – | – | 7.4 / 9.9 / – |
| 8380417 | even | 24578 | yes (2) / yes (2) | refused: d even | – | – | 7.3 / 0 / – |

For each converted input the program asserts: fG′ − gF′ = qd exactly; (F′, G′) reduced; fG − gF = q exactly;
−det ≤ 2·num < det for every projection coefficient of (F, G) (recomputed from scratch); (F, G) unchanged by one more
exact reduction; certificate verified with exact integer norms; and (F, G) equal to the output of an independent route
(ordinary tower solve, d = 1, on h = f + a g for the smallest usable a, F = U − aG, one exact reduction against (f, g)).
For the two refused inputs an independent witness of (f, g) ≠ R is computed (a common root z mod 12289 by exact
evaluation; parity). In no converted case was (F′, G′) divisible by d as it stood. The "crt" inputs need two different
shifts for the two primes of d, so the remainder step is exercised. The times are single runs of this Python code and
are not a performance claim.

## 7. What is not proved, and limits

- Premise C is used as given; only the direction T2′ is re-proved here. My proofs are unreviewed.
- Nothing is proved about running time, about the bit sizes inside a tower solve of determinant qd, or about how many
  shifts are needed beyond the bound N.
- The N = 2048 runs use my own exact arithmetic, cross-checked against the archive's reduction code only up to N = 64.
- Inputs are constructed. No statement is made about how often d > 1, how often a = ±1 fail, or about any admitted key
  law; no security statement of any kind follows from this note.
- If neither f nor g is a unit mod q, or q is even, the equivalence "solvable iff converted" is false or untested
  (section 5, last paragraph); T1, T3 and the certificate direction (iii) ⇒ (i) ⇒ (ii) do not depend on q.
- Literature was not searched (section 0).
