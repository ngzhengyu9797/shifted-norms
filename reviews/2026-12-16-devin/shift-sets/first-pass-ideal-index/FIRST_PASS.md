# First pass: which fixed shift lists recover the ideal index in Z[X]/(X^N+1)?

Blind first pass, frozen 2026-12-16. Devin session https://app.devin.ai/sessions/f12ff8a70a7f48448594bd107974b1bd.
This is research only. I changed no repository. I make no claim about security, novelty, deployment or parameters.

## 0. What I read and what I saw early

* Repository `ngzhengyu9797/shifted-norms` at `9917e68d0697fbd77746a21d2d7c385cca7d7511`, checked out detached. I read the top-level file listing, `requirements.txt`, and `docs/ideal-index.md`. I opened no other branch, PR or commit, and none of `research/`, `reviews/` or `review/local-orders`. `docs/ideal-index.md` links to a file in `pqc-research-archive`. I did not open that link. I did not open the repository's `experiments/` code; all code here is my own.
* **Hints I saw before deriving.** The task states the proposal that N consecutive shifts suffice and N-1 do not. `docs/ideal-index.md` contains a proof sketch: local residues, "at most r-1 classes are forbidden", "at least r classes in the list", and bounds on r. It also has a finite-difference remark about fixed divisors, a CRT sharpness construction, and the number **320** of coprime degree-4 pairs in the box [-2,2] missed by the list {0,1,-1}. My exhaustive count for that list and box is also 320. I saw their figure first.
* **Public literature.** See section 7.

## 1. Setting and notation

* K = Q(zeta), where zeta is a primitive 2N-th root of unity, and R = Z[X]/(X^N+1) = Z[zeta] = O_K. R is the maximal order. K is totally complex, so norms are positive.
* n(h) = |N_{K/Q}(h)| = [R : hR] for h != 0, and n(0) = 0.
* For f, g not both 0, I = (f,g) and [R:I] = N(I) = prod_P N(P)^{v_P(I)}, with v_P(I) = m_P := min(v_P f, v_P g).
* For a prime p, g_p is the number of primes P | p. f_P is the residue degree and k_P = R/P, a field with p^{f_P} elements.
* **Probes.** A probe is tau in R ∪ {∞}, with h_tau = f + tau·g and h_∞ = g. For a probe set T ⊂ R let G_T(f,g) = gcd(n(g), {n(f+tau g) : tau in T}). The question's G_A is G_T with T = A ⊂ Z. The probe ∞, meaning n(g), is always present.
* **Reduction.** tau in R reduces to an element of k_P, and ∞ reduces to ∞ in P^1(k_P). An integer a reduces into the prime field F_p ⊂ k_P. That image is a mod p, the same at every P | p.

## 2. Local lemma and exact valuation formula (proved)

**Lemma 1 (one bad point per prime).** Fix P, with m = m_P < ∞.
* Choose pi with v_P(pi) = 1. Put u = f/pi^m and w = g/pi^m in the DVR R_P. They are not both in P R_P.
* Define r_P = r_P(f,g) in P^1(k_P) as follows: r_P = ∞ if w̄ = 0, and r_P = -ū/w̄ otherwise.

Then v_P(h_tau) >= m for every probe tau, with equality iff tau̅ != r_P.

*Proof.*
* tau in R: f + tau g = pi^m (u + tau w), so v_P(f + tau g) = m + v_P(u + tau w). The valuation equals m iff ū + tau̅ w̄ != 0.
  * If w̄ = 0, then ū != 0 and this always holds, consistent with r_P = ∞ != tau̅.
  * If w̄ != 0, it fails iff tau̅ = -ū/w̄.
* tau = ∞: v_P(g) = m iff w̄ != 0 iff r_P != ∞. ∎

r_P does not depend on the choice of pi, because rescaling (u,w) does not move the point [-u:w].

**Proposition 2 (exact p-part).**
* For every finite T ⊂ R, [R:I] divides G_T.
* For each prime p, v_p(G_T) = v_p([R:I]) iff some probe tau in T ∪ {∞} satisfies tau̅ != r_P at every P | p. I call such a probe *good at p*.
* Hence G_T = [R:I] iff a good probe exists at every p.

*Proof.* For h != 0, v_p(n(h)) = Σ_{P|p} f_P v_P(h). Also v_p([R:I]) = Σ f_P m_P.
* By Lemma 1, v_p(n(h_tau)) >= v_p([R:I]), with equality iff v_P(h_tau) = m_P for all P | p, i.e. iff tau is good at p.
* If h_tau = 0, then v_p = ∞ and tau is bad at every P, which is consistent.
* v_p of a gcd is the minimum over its arguments. ∎

**Multiplicities are part of the statement.** Proposition 2 is an equality of p-adic valuations, not only of supports. Whenever the good-probe condition holds, the full prime-power index is recovered.

**Lemma 3 (every local configuration is realised by a coprime pair).** Let p be a prime, P_1,…,P_s distinct primes over p, and rho_i in P^1(k_{P_i}) arbitrary. Then there are f, g in R with g != 0, (f,g) = R and r_{P_i}(f,g) = rho_i for all i.

*Proof.*
1. By CRT choose g != 0 with g ≡ 0 mod P_i when rho_i = ∞, and g ≡ 1 mod P_i otherwise. The solutions form a coset of a nonzero ideal, so a nonzero one exists.
2. Let Q_1,…,Q_t be the primes dividing gR other than the P_i.
3. By CRT choose f with f ≡ 1 (mod P_i) when rho_i = ∞, f ≡ -c_i (mod P_i) when rho_i = c_i in k_P (using any lift of c_i), and f ≡ 1 (mod Q_j).
4. At each P_i, f and g are not both in P_i. So m = 0, (u,w) = (f,g), and r_{P_i} = rho_i.
5. A maximal ideal containing f and g divides g, so it is some P_i or some Q_j. Both are excluded by construction, so (f,g) = R. ∎

## 3. Answer to Q1 and Q2 (proved)

**Theorem 1.** Let A ⊂ Z be finite and nonempty. The following are equivalent:
* (a) G_A(f,g) = [R:(f,g)] for all (f,g) != (0,0);
* (b) G_A(f,g) = 1 for all pairs with (f,g) = R;
* (c) **|A mod p| >= g_p for every rational prime p**, where |A mod p| is the number of residue classes mod p that A meets.

When (c) fails at p, there is a coprime pair with p | G_A. More precisely, G_A/[R:I] is divisible by exactly the primes p at which no probe is good. The exhaustive runs confirm that every prime appearing in G_A/[R:I] is deficient for A.

*Proof.* (a) ⇒ (b) is trivial.

(c) ⇒ (a). Fix p.
* Every probe in A ∪ {∞} reduces into P^1(F_p) ⊂ P^1(k_P), to the same point for every P | p.
* Such a probe is bad at some P | p iff its image lies in B_p := {r_P : P | p} ∩ P^1(F_p), and |B_p| <= g_p.
* The probe images form (A mod p) ∪ {∞}, which has |A mod p| + 1 >= g_p + 1 > |B_p| points.
* So some probe is good at p. Apply Proposition 2.

(b) ⇒ (c). Suppose |A mod p| < g_p.
* The set S = (A mod p) ∪ {∞} has at most g_p points.
* Assign the points of S to distinct primes P_1,…,P_{g_p} over p, repeating ∞ if there are spare primes. Lemma 3 gives a coprime pair with r_{P_i} = rho_i.
* Every probe's image lies in S, so each probe is bad at some P_i. Hence p | n(h_tau) for all probes, and p | G_A != 1 = [R:I]. ∎

**Answer to Q2:** the weaker requirement is equivalent. Every failure of (c) is already witnessed by a pair with (f,g) = R.

**Lemma 4 (g_p for all p: proved; checked numerically).** Write 2N = 2^k with k >= 2.
* p = 2 is totally ramified, since X^N+1 ≡ (X+1)^N and the shifted polynomial is Eisenstein. So g_2 = 1 and k_P = F_2.
* For odd p, g_p = N / ord_{2N}(p) (standard, e.g. Washington, *Cyclotomic Fields*, Thm 2.13). Using v_2(p^{2^i} - 1) from lifting the exponent:
  * if p ≡ 1 (mod 4) with s = v_2(p-1): g_p = min(N, 2^{s-1});
  * if p ≡ 3 (mod 4) with t = v_2(p+1): g_p = min(N/2, 2^{t-1}).

*Derivation.* For p ≡ 1 mod 4, v_2(p^{2^i} - 1) = s + i, so ord_{2N}(p) = 2^{max(0,k-s)}. For p ≡ 3 mod 4, v_2(p^{2^i} - 1) = t + i for i >= 1 and v_2(p - 1) = 1 < k, so ord_{2N}(p) = 2^{max(1,k-t)}.

*Consequences.*
* g_p <= N, with equality iff p ≡ 1 (mod 2N). These are the completely split primes.
* g_p <= (p+1)/2 < p.
* g_p = 1 for odd p happens only when N = 2 and p ≡ 3 (mod 4). These are the only inert primes. For N >= 4 every odd prime has g_p >= 2, because (Z/2N)^× is not cyclic.

Checked: the closed form against N/ord on 4,676 (N,p) pairs (N <= 128, p < 5000), and against the factorisation of X^N+1 mod p on 385 pairs. There were 0 mismatches (`out_check_g.txt`).

*Note.* Condition (c) is automatic at p = 2, at inert primes, and at every p not dividing any difference a - a' once |A| >= N. So (c) is a finite check: it suffices to test the primes dividing Δ(A) = ∏_{a<a'}(a' - a), plus the requirement |A| >= N.

## 4. Answer to Q3 (proved)

1. **Minimum size N.**
   * Necessity: take a prime p ≡ 1 (mod 2N) larger than max A - min A. Infinitely many exist, by Dirichlet or by the elementary cyclotomic argument. Then |A mod p| = |A| must be at least g_p = N.
   * Sufficiency: N consecutive integers give |A mod p| = min(p, N) >= g_p, by Lemma 4.
   * Any superset of a good set is good.
   * Any N-1 integers fail at a split prime p > their diameter. This holds for every list of at most N-1 integers, not only consecutive ones.
2. **Not every set of size N is good.**
   * A size-N set is good iff, for every prime p dividing Δ(A), |A mod p| >= g_p.
   * In particular A must be injective modulo every p ≡ 1 (mod 2N). It must also meet at least g_p classes modulo each partially split p.
   * For N >= 4 it must not lie in a single class modulo any odd prime.
3. **Split-prime-only conditions are insufficient.** Take N = 4 and A = {0,3,6,9}.
   * The differences are 3, 6 and 9, so A is injective modulo every p ≡ 1 (mod 8), and in fact modulo every p >= 5.
   * But A ≡ {0} mod 3, while 3 ≡ 3 (mod 8) gives g_3 = 2.
   * Modulo 3, X^4+1 ≡ (X^2+X+2)(X^2+2X+2). For f = X^2+X+2 and g = X^2+2X+2, (f,g) ∋ g - f = X, a unit, so (f,g) = R. Yet G_A = 9 (example E4).
   * Similarly {0,5,10,15} fails at p = 5 with g_5 = 2, giving G_A = 25 on a coprime pair (E6).
4. **N = 2 (Gaussian integers).**
   * A is good iff |A| >= 2 and A is not inside one residue class modulo any prime p ≡ 1 (mod 4).
   * {0,9} and {0,3} are good, and so is any pair whose difference has only prime factors 2 or ≡ 3 (mod 4).
   * {0,5} is bad: f = 2+i, g = 2-i is coprime with G = gcd(5, 5, 160) = 5 (E1).
   * {0} is bad: G = 5 (E3).
5. **Multiplicity example.** E7/E8 use the same pair times (1+X)^2(3+3X), with index 648 = 2^3·3^4. The good list {0,1,2,3} returns exactly 648. The bad list {0,3,6,9} returns 5832 = 9·648.

## 5. Answer to Q4: probes in R (proved)

**Theorem 5.** For a finite T ⊂ R, (a) and (b) of Theorem 1 are again equivalent, and both are equivalent to:

(c') for no prime p is there a choice of rho_P in P^1(k_P), one for each P | p, such that every tau in T ∪ {∞} satisfies tau̅ = rho_P for some P | p.

Equivalently: for no p and no P_0 | p can T be covered by choosing one fibre of the reduction map T → k_P for each P != P_0, with P_0 absorbing ∞.

*Proof.* Same as Theorem 1. Proposition 2 gives sufficiency. Lemma 3, which realises arbitrary rho_P in P^1(k_P), not only in P^1(F_p), gives coprime counterexamples. ∎

The only difference from the integer case: an element of R has different, unrelated residues at the various P | p. Counting |A mod p| is therefore replaced by a covering condition over separate partitions.

**T = {0, 1, X, …, X^{N-2}} (N probes, plus n(g)) is good, and recovers [R:(f,g)] exactly, with multiplicities.**
* Every difference is a unit (X^i - 0, 1 - 0) or a unit times 1 - zeta^j with 0 < j < N-1. Since zeta^j is a primitive 2^s-th root of unity with s >= 1, 1 - zeta^j divides Φ_{2^s}(1) = 2. So all differences have 2-power norm.
* Hence at odd p, T is injective modulo every P | p. Each prime can then kill at most one of the N+1 points of T ∪ {∞}, and g_p <= N < N+1.
* At p = 2 there is one prime, and T ∪ {∞} has at least the three distinct images 0, 1 and ∞.
* Proposition 2 gives equality of every p-adic valuation, so multiplicities are recovered.

**The size bound N is the same for probe sets in R.** At a split p ≡ 1 (mod 2N), every k_P = F_p. N primes can kill N distinct points, so T ∪ {∞} needs at least N+1 points, i.e. |T| >= N.

**n(g) is essential.**
* T without n(g) fails at a split prime. This is witnessed for N = 2, 4, 8 (`out_probes_poly.txt` (e)).
* For integer lists without n(g), the same argument gives the condition |A mod p| >= g_p + 1. This step is a direct corollary of the same proof. I did not run a separate numerical check of it.

## 6. Numerical verification (Q5)

I wrote my own code, in `ringlib.py`:
* norm via the relative-norm tower h(X)h(-X), cross-checked against |det| of the multiplication matrix (Bareiss);
* index via integer row-echelon (HNF-style) reduction of the 2N rotations X^i f, X^i g.

Independent cross-check: PARI/GP 2.2.0 via cypari2, using `idealnorm(nf, idealadd(nf,f,g))` and `norm`. Sampled agreement was 100%, and the `assert`s never fired. Criterion (c) is implemented as `is_good` (primes dividing Δ(A), plus |A| >= N).

| Check | Range | Result |
|---|---|---|
| g_p closed form | N <= 128, p < 5000 (4,676 cases); factorisation for N <= 32, p < 400 (385) | 0 mismatches |
| Exhaustive N = 2 | all 28,560 pairs, coefficients in [-6,6]; 24 lists A | 15 lists predicted good: 0 failures. Every failure prime of a bad list is deficient. |
| Exhaustive N = 4 | all 6,560 pairs in [-1,1]; 225 lists (all {0}∪3-subsets of 1..12, plus 5 more) | 218 predicted good: 0 failures. Bad lists {0,3,6,9}, {0,3,6,12}, {0,3,9,12}, {0,6,9,12}: 128 failures each, all coprime pairs. |
| Exhaustive N = 4 | all 390,624 pairs in [-2,2]; 9 lists | Good lists {0,1,2,3}, {-1,0,1,2}, {0,2,4,6}, {0,1,3,7}: 0 failures. {0,1,-1}: 448 failures (320 coprime). {0,1,2}: 128. {0,3,6,9}: 8192 (6144 coprime). {0,5,10,15}: 1152 (640). {0,1,2,18}: 128. |
| Constructive / adversarial | N = 2: 44 lists; N = 4: 290 lists; N = 8: 70 lists | Every predicted-bad list (17, 8 and 56 lists) got a CRT-built coprime witness with index 1 (own HNF and PARI) and G_A != 1. Predicted-good lists (27, 282 and 14): 17,739, 255,492 and 5,684 adversarial pairs. These put the local bad points at the probe residues, at primes dividing Δ(A), all primes < 60 and the first split prime, including common factors, unequal valuations and p-multiples. 0 violations. |
| Random, higher N | N = 8: 20,000 pairs; N = 16: 2,000; N = 32: 200; 3/4 with forced common factors | N consecutive (two windows) and the even list {0,2,…,2N-2}: 0 failures. Bad lists rarely fail on random input (8/20,000 for {0,3,…} at N = 8; 0 elsewhere), as expected. The witnesses come from the constructive check. |
| Q4 probes {0,1,X,…,X^{N-2}} | difference norms N <= 64; injectivity mod P, p < 200, N <= 16; random N <= 16 (7,800 pairs); adversarial (1,560) | All differences have 2-power norm. Injective everywhere. 0 failures. Without n(g), or with one probe removed: coprime witnesses at p = 5 or 17 (N = 2, 4, 8). |

**Status of each part.**
* Proved: sections 2 to 5.
* Checked numerically: the finite ranges above.
* Modelled: nothing; there is no probabilistic model.
* Not checked numerically:
  * N >= 64 beyond the g_p and 2-power-norm checks;
  * condition (c') for arbitrary non-integer probe sets beyond the one family;
  * the no-n(g) integer variant.

## 7. Prior art (Q6, short search; not a priority claim)

The status of each source is stated in brackets.

* **Kronecker/Gauss content theorem** (Dedekind–Mertens; content multiplicative over Dedekind domains). The polynomial P(T) = N_{K/Q}(f + T g) ∈ Z[T] has content N((f,g)). So [R:I] is the gcd of the coefficients of P, which gives an alternative route to "[R:I] | G_A".
  * Theorem 1 is then a statement about when values of this particular degree-N polynomial at A, plus its leading coefficient, detect its content.
  * For a general primitive degree-N integer polynomial this would require roughly p > N (fixed-divisor obstruction). The norm structure caps the number of roots mod p in P^1(F_p) at g_p.
  * [Classical. Edwards, *Divisor Theory* (1990), ch. 1, title seen via Crossref. Corso–Glaz on Gaussian ideals and Dedekind–Mertens, title seen. Not re-read.]
* **Fixed divisors and integer-valued polynomials.**
  * Pólya, "Ueber ganzwertige ganze Funktionen", Rend. Circ. Mat. Palermo 1915.
  * Turk, "The fixed divisor of a polynomial", Amer. Math. Monthly 93 (1986).
  * Bhargava, "P-orderings and polynomial functions on arbitrary subsets of Dedekind rings", Crelle 490 (1997).
  * Bhargava, "The factorial function and generalizations", Monthly 107 (2000). P-orderings give exactly which finite subsets determine fixed divisors.
  * [Titles and DOIs verified via Crossref. Contents recalled from memory and not re-read.]
  * The finite-difference remark in the repo doc (Δ^N P = N!·lead) is the standard fact behind these results.
* **Common index divisors** (Hensel). A prime p divides [O_K : Z[θ]] for every θ iff some residue degree class has more primes than F_p has monic irreducibles of that degree. This is the same "too many primes above p versus too few residue classes" counting obstruction as condition (c).
  * Ayad–Kihel, "Common divisors of values of polynomials and common factors of indices in a number field", IJNT 2011, appears directly related.
  * [Hensel's criterion from memory. Ayad–Kihel title only; abstract and paper not accessible.]
* **NTRU solvers.**
  * Falcon specification (falcon-sign.info/falcon.pdf, read): NTRUSolve descends by field norms to Z. It rejects unless gcd(N(f), N(g)) = 1 (Alg. 6, lines 2–3, and the binary-GCD section). This is a strictly stronger condition than (f,g) = R; E1 is a coprime pair with gcd(n f, n g) = 5.
  * Pornin–Prest, "More efficient algorithms for the NTRU key generation using the field norm", PKC 2019, ePrint 2019/015 [title verified].
  * I found no source stating Theorem 1 for shift lists in this short search. That is not a novelty claim.
* **Splitting in cyclotomic fields and Kummer–Dedekind.** Washington, *Introduction to Cyclotomic Fields*, Thm 2.13; Neukirch, *Algebraic Number Theory*, I.8.3 [standard, from memory].

## 8. Files and commands

Files:
* `ringlib.py`: arithmetic, norms, HNF index, g_p, criterion.
* `splitting.py`: factorisation of X^N+1 mod p and CRT.
* `paricheck.py`: PARI cross-check.
* `check_g.py`, `examples.py`, `exhaustive.py`, `adversarial.py`, `random_highN.py`, `probes_poly.py`.
* Outputs `out_*.txt` and `out_adversarial.json`.
* `run_all.sh`: reproduces all outputs. The environment is Python 3.10.12, sympy 1.14.0 and cypari2 2.2.0 (`pip install sympy cypari2`). sympy is used only for F_p[x] factorisation and CRT when constructing inputs. Verification uses only my own norm and HNF code plus PARI.
* `SHA256SUMS`.
