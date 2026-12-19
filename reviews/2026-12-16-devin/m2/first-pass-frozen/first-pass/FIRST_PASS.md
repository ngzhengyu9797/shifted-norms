# M2 independent first pass — frozen before Astra's answers

Research only; public inputs only. Baseline 9917e68; OpenAI/math d8a83e9; brief c076e5d. No repository source edits, commits, pushes, tags, PR actions, generator changes or parameter changes. This document is not a security, novelty, priority, deployment or parameter recommendation.

**Evidence labels:** **P** = a proof supplied here (ordinary mathematical reasoning, not machine formalization); **N** = numerical/exact arithmetic reproduction; **T** = external result or recorded history taken on trust; **O** = unresolved obligation. Derived bounds are for the ideal real-Gaussian rounding law, not a finite PRNG or a filtered sampler. See READING_LOG for precise limits of manuscript reading.

## 1. Main independent answers

1. **P/N:** all 104 recorded common-prime incidences in 103 public positions have only local orders one. The sole squared gcd is 151019521 = 12289², in seed 2026121822, position 29. It has two distinct simple places on each side, disjoint between sides. It is not a higher-order contact.
2. **P:** the Fourier estimate extends to every nonzero integral ideal I, including arbitrary prime powers. At norm W≤2^1024, every prescribed residue has absolute error <2^-30000 from 1/W under either ideal proposal law. This is not uniformity of the whole residue vector at a large rational prime.
3. **P/N:** a deliberately elementary conservative bound is Pr(B | U∩S) <0.009415 for either q (less than 0.9415%). Separate computed bounds are 0.009409128 and 0.009414649 in descending q order. No new spectral theorem is needed.
4. **P, conditional on T:** the two-layer projective-line theorem specializes to repeated valuation at one place. Distinct simple places cost zero. Its field-degree normalization gives only log(12289)/2048≈0.00459788 per double place. This is not a useful replacement for a local probabilistic bound at the public scale.
5. **P:** scaled exact recursion terminates for every nonzero pair, arbitrary-shift completeness has a precise residue-coverage criterion, and two-sided (loose) bounds for short-shift failure and for combined-only success can be proved before filtering. They are below; they do not improve the baseline's sharper upper bounds.

## 2. Family 385: scope and applications

### 2.1 Beal, Lean and arithmetic scope

Beal Theorem 1.1 says: for positive integer bases x,y,z and integer exponents i,j,k≥3, x^i+y^j=z^k implies a common prime divisor of all three bases. This is neither a theorem about arbitrary three norms nor a theorem about all number fields. Theorem 1.2 concerns a **primitive sum of 3-full integers**, with P(T)=product of primes p≥5 of exact order three:

M<2^65 P(T_iT_j)^(37500/5027), and M<2^42 P(T_1T_2T_3)^(17550000/4362877).

Theorem 1.3's extension is specifically to primitive 4-full sums in the Eisenstein integers, not the conductor-4096 field. **T:** these global theorems have not been proved here. **N:** independent C++ reproduces Lemma 2.1's finite step: |S|=23299, |T|=546773, 271433350 pairs, 167 sum hits, 258 difference hits, no primitive hits. This verifies that finite computation, not the global height bound that makes it sufficient.

`lean/docs/385.md` expressly distinguishes the Lean proof from the paper proof and excludes the other three papers' main results. Read declarations `OAI.NumberTheory.Beal.conjecture`, `BealConjecture.beal_conjecture`, and `OAI.NumberTheory.Beal.fermatLastTheorem`. The Comparator targets use sorry; the proof entry points do not. The 655-file Beal subtree has no textual sorry/explicit axiom/native_decide match, but its entire imported dependency closure and kernel compilation were not checked. **T:** formal acceptance remains the repository's claim. An internal `SpectralInequality` in Lean is not a formalization of every general metric/profile theorem in the companion manuscripts.

**P obstruction:** Norm is multiplicative, not additive: for f=g=1, n(f+g)=2^2048, while n(f)+n(g)=2. Even when n(f) has a square factor it need not be 3-full or a perfect power. The finite Beal bounds therefore supply no bound for D, the index, or refusal probability under the given hypotheses.

### 2.2 Powerful progressions

EMW Theorems 1.1–1.2 assert no positive powerful progression of step one or two, and d>n^(1-3/sqrt(10))/52 for a powerful triple n-d,n,n+d. Theorem 15.4 reduces those two steps to ns³<2^112.15 or 2^127.35, with s the squarefree odd-exponent kernel. Proposition 16.1 uses the wider exact bounds 2^114 and 3·2^126 and claims 46 and 15 pairs. Its proof uses paired ideal lattices in quadratic orders, normalized norms, cone subdivision, exact root correction and primality witnesses. **T/O:** I read the finite-search method and arithmetic bounds but did not independently enumerate these huge ranges or verify their complete certificates.

**P obstruction:** n(f-ag),n(f),n(f+ag) are not in general an arithmetic progression. With f=2,g=1 they are 1,2^2048,3^2048 for a=1. A common square factor in two norms does not make all three norms powerful. The degree-two ideal-lattice search has no justified transfer to arbitrary degree-2048 Gaussian pairs. No numeric constant from EMW improves the stated problem under its actual assumptions.

### 2.3 Tensor comparison

Simultaneous-adelic Theorem 1.3 constructs a law on tensor functionals/place choices, not on polynomial coefficients. Its matrix specialization is

Σ_p log(r / Σ_j p^(-λ v_p(d_j))) ≤ λ log||T||_F,

for a rank-r integral matrix with nonzero Smith factors d_j. **P conditional on T:** apply it to multiplication by nonzero h in R, r=N. Here ||M_h||_F=√N||h||₂. As λ↓0 this yields log n(h)/N≤log||h||₂+(log N)/2. Ordinary Hadamard already gives log n(h)/N≤log||h||₂. At N=2048 the extra cost is 3.812309493, so this specialization is weaker, not a gain. Dividing the matrix by √N without paying finite-place costs would violate integrality. For [M_f M_g] on U the Smith index is already one.

Theorem 13.7 computes polynomial-window increments on **independent fresh full-ring variables in a rescaled limit system**, with β the least rescaled nonconstant coefficient valuation. Theorem 15.5 concerns Witt-jet readings with admissible intervals, finite unramified quotients, floor taps and a small-slab condition D_+(t-a)≤v for digit identification. These are not total-variation estimates for rounded Gaussians, and their independence is not independence of the actual residues. **O:** no bridge to the GS-filtered law has been supplied. Importing a sampling probability from these capacities would be unjustified.

### 2.4 Projective local contacts and normalization

**P (local calculation, using the stated lift framework):** at an odd unramified place let t=p^m u, u a unit. Compatible multiplicative lifts give ∂t=m p^(m-1)u+p^m∂u, and ∂u is integral. Thus c=m log p and

d=min(c,ν(∂t)) = (m-1)log p if p∤m, and m log p if p|m.

In particular m=1 gives d=0; m=2 gives d=log p. This is valuation at a place, not multiplicity of a root of h modulo p and not v_p(n(h)) by itself. Lemma 2.4 follows by eliminating the first pivot r=min(x/2,c-x/2): the second pivot is min(r,ν(∂t)-r). Their sum is I₂(x)=min(x,d,2c-x); the first alone is I₁(x)=min(x/2,c-x/2). For distinct frequency slots κ_st=p^-max(s,t)log p. Ignoring this contact when combining slots overstates the gain; §2's separation bound charges half the cross-contact after subtracting scalar contacts.

**T global, P specialization:** Theorem 1.1 / Corollary 3.5 uses n_v=[K_v:Q_p]/[K:Q]. For K=Q(ζ4096), each split place has n_v=1/2048. For nonrational x=f/g on U,

Σ_v n_v b₂(c_v,d_v)<2h₂(x)-0.8588 ≤ log E-0.8588,

E=Σ_i(f_i²+g_i²). The last inequality follows from no common ideal, the projective height formula, Parseval and Jensen. Keep negative ramified contributions at 2; dropping them to obtain a bound on only positive split terms needs a separate lower bound. The fixture E=22716449 gives RHS≤16.07979985. A double split place contributes 0.00459788078; every observed place contributes zero. Rational x and zero coordinates need separate treatment (the nonrational theorem does not apply).

Ordinary product formula/Hadamard already bounds log(n(f)n(g))/N≤log E; b₂(m log p,d)≤m log p, so replacing the left-hand quantity is not an improvement of that ordinary bound. A constant saving on a different left side is not a like-for-like gain.

The exact fee K_+(2) evaluates numerically to -0.8588993334, consistent with the paper's conservative -0.8588. A grid over 1<T≤3 finds its smallest fee at T=2; this is not a proof of global optimality over arbitrary profiles. For a double order, b_T=log p for T≤3, whereas for larger orders changing T can change the left side. A determinant-one metric diag(t,t^-1) changes coordinate flag charges by ±log t. Minimizing the energy alone (to 2√(E_fE_g)) and omitting these charges is invalid. No genuinely stronger same-quantity bound from another metric/profile is proved here. Higher-order profiles require actual higher local orders, absent in the listed incidences.

## 3. Exact local classification and what was factored

For completely split p, Hensel gives N distinct roots r_P in Z_p and

v_p(n(h))=Σ_{P|p} v_p(h(r_P)).

For I=(f,g), v_p(NI)=Σ_P min(v_P(f),v_P(g)), whereas v_p(D)=min(Σ_P v_P(f),Σ_P v_P(g)). These operations cannot be interchanged.

`local_check.py` independently regenerates all 103 public pairs from positions.json. It computes both full integer norms by FLINT even/odd norm descent, factors their exact gcd, evaluates all roots modulo each gcd prime, then Hensel-lifts **each zero** until its first nonzero value. It independently checks each summed order against the integer norm. It also checks q-unit norms and a three-norm gcd of one, proving U pointwise. It does not factor the huge residual cofactors of either individual norm.

**N:** 104 prime incidences, grouped by vectors of local orders:

| f orders | g orders | incidences |
|---|---|---:|
| (1) | (1) | 90 |
| (1) | (1,1) | 7 |
| (1,1) | (1) | 5 |
| (1,1) | (1,1) | 1 |
| (1,1,1) | (1) | 1 |

All opposite-side root sets are disjoint. Every zero is nonzero modulo p² after lifting, so every order is exactly one; no p³ precision is needed for these inputs. All factors of all 103 gcds were independently verified, with the exact valuations of those factors in both individual norms. Other norm factors were not independently factored.

For the square fixture (seed 2026121822, position 29, q=16760833):

| side | root mod p | root mod p² | h(root) mod p² |
|---|---:|---:|---:|
| f | 1437 | 14858838 | 23336811 |
| f | 6851 | 94300348 | 83454599 |
| g | 7808 | 67105748 | 933964 |
| g | 1495 | 31707115 | 45788814 |

Here p=12289 and p²=151019521. These values prove the distinct-place mechanism, not a probability estimate. The populations were selected and filtered; treating 1/103 as Pr(S|U) or 0/103 as Pr(B|U∩S) is invalid.

## 4. Arbitrary-ideal Fourier lemma

**P:** identify coefficient space R with Z^N and use conjugation *=X↦X^-1. For an integral nonzero ideal I of index W, a character of R/I has a centered frequency u=z/D modulo Z^N. Nontrivial means z≠0. Triviality on I and invariance under multiplication by X imply z·I*⊂DR: the coefficient pairing is the constant coefficient of z h*, and all its signed rotations are also integral multiples of D. Hence N(z)W≥D^N by ideal norms. Hadamard gives |N(z)|≤||z||₂^N, so

||u||₂≥W^(-1/N).

This proof uses no squarefreeness, no splitting and no restriction to first powers. Equivalently the coefficient dual ideal is (I*)^-1; the trace/codifferent normalization is already absorbed in this signed coefficient pairing. It does not assert the same constant for an arbitrary number field/basis.

For C=round(Y), Y~N(0,σ²), Poisson summation of the normal convolved with the unit interval gives

φ(u)=Σ_l sinc(π(u+l)) exp(-2π²σ²(u+l)²).

For |u|≤1/2, its absolute value is at most 3exp(-2π²σ²u²): the nearest two terms and a decreasing Gaussian tail suffice (σ>52). Independence of the N coefficients and Fourier inversion yield

|Pr(h≡a mod I)-1/W| ≤ 3^N exp(-2π²σ² W^(-2/N)).

At W≤2^1024 this is ≤3^2048 exp(-π²·52²)<2^-30000. Products/intersections of coprime ideals give the exact CRT quotient; the error compares small specified joint events with uniform CRT. The full transform at p has W=p^2048, well beyond this range. Independence of rational primes is never assumed for the rounded law.

## 5. Explicit bound for B conditional on U∩S

N=2048, M=4096. Let p₀=12289. Write c=1/(8N)+2^-22, an upper bound for regular odd common-ideal probability in the uniform comparison. Split primes start at p=1+Mk, k≥3; ΣN/p²≤1/(8N). For d=2,4,8 use H=M/d, h=H-1, r=N/d and the safe overcount

Σ_{d=2,4,8} 2r²[h^(-2d)+h^(1-2d)/(H(2d-1))]<1.593·10^-7<2^-22.

### Numerator

On U∩B at a split p, choose a place where f has order≥2, or interchange f,g. The other side has norm order≥2, hence either a place of order≥2 or two distinct zero places. A union over these witnesses costs at most

2N·(N+binom(N,2))/p⁴ = N²(N+1)/p⁴.

For p≤2^120 all per-polynomial ideal norms are ≤p²≤2^240; the Fourier error for every assignment is negligible even after all choices. Dropping primality,

Σ_split p^-4 ≤ M^-4 Σ_{k≥3}k^-4 ≤2/(81 M⁴).

Thus Pr(U∩B)≤N²(N+1)·2/(81 M⁴)+10^-12=7.538893775·10^-7 (outward). This deliberately overcounts roots, overlaps and q.

### Denominator and disjointness

At p₀ require f to have exactly two zero roots, g exactly two other zero roots, and no other zeros modulo p₀. For each unordered pair on f and unordered disjoint pair on g, the four mandatory zeros cost p₀^-4. After excluding all other roots these events are disjoint. Subtract, per assignment, the probabilities of an additional zero ((2N-4)/p₀), a nonunit at q (2N/q), both even (1/4), and a regular common ideal outside p₀ (≤c), using the joint Fourier lemma rather than conditional uniformity. The relevant per-polynomial index is at most p₀²p^d≤2^988 for d≤8,p≤2^120. This gives

Pr(U∩S) ≥ [binom(N,2)binom(N-2,2)/p₀⁴]·[1-(2N-4)/p₀-2N/q-1/4-c]-10^-12.

It equals at least 8.012319733·10^-5 and 8.007620956·10^-5 for the two q. Dividing produces the bound in §1. No multiplication by an unproved Pr(U|local event) is used.

### Exceptional ranges and tails

- For d≤8, p≤2^128 and Q=p^d above any cutoff Q₀≥2^90 (2^120 for B, 2^110 for §6.3, 2^90 for §6.4), use the marginal lemma with W=Q≤2^1024. A two-polynomial norm collision at a prescribed target costs at most r²(Q^-1+ε)². Dropping primality, the split total is at most N²/Q₀≤2^-68, and d=2,4,8 are smaller. Hence the total is <2^-67 per tested collision.
- For d≥16, p≤2^128, fixing other coefficients leaves a residue-field basis in the first d. Each prescribed coefficient residue costs at most b_p=1/p+1/(σ√(2π)). For p≥2^14 use b_p<1/128, giving ≤2^-74 over N² factor pairs and all p≤2^128. For 64≤p<2^14 use 1/32, giving ≤2^-124. For odd p<64, d≥64 and b_p<1/2, giving ≤2^-100.
- For p>2^128 fix a nonzero first polynomial, guaranteed on U. With exceptional probability <2^-120 all coefficients have absolute value≤1024 (rounding means a violation forces |Y|≥1024.5, so the weaker cutoff 1024 is safe). Hadamard bounds its norm by 2^(16N); it has at most 256 prime factors above the cutoff. For the other polynomial leave the 16 coefficients at exponents jN/16 free. On length-64 integer blocks their evaluation at any residue factor is injective: a nonzero difference has degree-16 cyclotomic norm ≤(4·63)^16<2^128, incompatible with divisibility by p. The sum of block maximum masses per coefficient is ≤1/64+2/(σ√(2π))<1/32, so each prescribed evaluation costs <2^-80. Union over ≤256N places gives <2^-61.

These estimates and all Fourier summations fit inside 10^-12 by a very large margin. The two polynomials remain independent before conditioning; conditional target residues are bounded uniformly after fixing the other polynomial.

### A model calculation, not the global conditional law

For independent uniform p-adic components put y=1/p. The raw probability of local coprimality and both norm orders≥2 is

s_p=(1-y²)^N-2(1-y)^N[1+Ny(1-y)]+(1-y)^(2N)[1+2Ny+N(N-1)y²].

The same event with no order≥2 anywhere has probability

t_p=(1-y)^(2N)[(1+2y)^N-2(1+y)^N-2Ny(1+y)^(N-1)+1+2Ny+N(N-1)y²].

**P/N:** obtain these by subtracting the cases where a side's total order is 0 or 1 from the per-place generating function (1-y)²[1+Σ_{k≥1}y^kz^k+Σ_{l≥1}y^lw^l]. **N:** at 12289, s_p≈0.0001545030565, s_p-t_p≈3.368955587·10^-7, ratio≈0.00218051064. Both closed forms agree with an exact rational enumeration of per-place orders at (N,p)=(4,3),(6,5),(7,2). This local Haar ratio is not Pr(B|U∩S) over all primes.

## 6. Part D — independent answers before prior-audit

### 6.1 Termination and coefficient growth

**P:** exclude only the all-zero pair. A nonzero element has nonzero relative norm, so recursion halves degree until a nonzero scalar pair. Euclid produces d>0 and an exact solution for target qd. Every lift preserves that determinant. For each non-scalar level the denominator A=ff*+gg* is positive under every complex embedding, hence invertible in K. Exact rational projection t=(Ff*+Gg*)/A and a single coefficientwise rounding subtract an integral multiple of (f,g). This is a finite algebraic computation, not an iterative process requiring a descent heuristic. The residual projection lies in [-1/2,1/2).

If the input at degree n has coefficient magnitude≤H, H≥1, each relative norm has coefficient magnitude≤nH². After j descents H_j≤(NH)^(2^j), a loose sufficient bound. Also d≤(NH)^N, since at least one original norm is nonzero and bounds the gcd. For any exactly reduced pair with target Q=qd at degree n,

max(||F||∞,||G||∞) ≤ |Q|(nH)^(n-1)+nH/2.

Indeed choose one nonzero h among f,g. Its integral nonzero norm and |h_σ|≤nH imply |h_σ|≥(nH)^-(n-1). Orthogonally split (F,G) into (-Q g*/A,Q f*/A)+t(f,g). The perpendicular part has embedding norm≤|Q|/sqrt(A_σ)≤|Q|(nH)^(n-1); inversion of the normalized Fourier transform bounds each coefficient by the maximum embedding magnitude. The remaining convolution costs≤nH/2. At the top, a sufficient bound is |q|(NH)^(2N-1)+NH/2. Intermediate lifted products and rational inverses have finite polynomial bit bounds as well: multiplication matrices for A have integer entries ≤2nH² and their determinants/adjugate minors are bounded by Hadamard. This is an existence/bit-growth bound, not a useful timing guarantee.

**N:** independent rational-polynomial implementation checks determinant, half-open projection interval and this coefficient bound for 456 small cases, including one-zero inputs. It does not rerun every degree-2048 scaled solution. This proof does not require any family-385 theorem.

### 6.2 Arbitrary integer shift lists

**P:** for a fixed finite nonempty A⊂Z, the universal identity

gcd(n(g), {n(f+ag):a∈A}) = N((f,g))

for all nonzero pairs holds **iff** |A mod p|≥r_p for every rational prime p, where r_p is the number of prime ideals over p. For pairs required to be q-units, p=q can be omitted. At 2, r₂=1.

Sufficiency: subtract local minima. Either g attains every minimum, or at least one place cannot cancel for any a. Every remaining place excludes at most one residue a mod p, so ≤r_p-1 residues are forbidden. Necessity: if |A mod p|≤r_p-1, choose one place with g=0,f=1 and a different place with g=1,f=-a for each residue of A. Choose a nonzero global g first; by CRT choose f=1 at its other prime divisors, giving global coprimality while p divides every tested norm. q-unit constraints are compatible if p≠q. A concrete failure in Z[i] is A={0,5}, f=-2+i,g=2+i: index one but the tested gcd is five.

For conductor 4096, r_p=N/ord_4096(p) at odd p, and r_p≤min(p,N) by the standard 2-adic order calculation. Every N consecutive shifts therefore work. Fewer than N distinct shifts cannot work universally (choose a sufficiently large split prime avoiding all differences). If |A|≥N, only primes dividing some nonzero difference need checking, besides the trivial ramified prime. No result on individual successful shifts follows: distinct split primes can obstruct different shifts.

### 6.3 Two-sided short-list bounds

Let m=3,5,9 and A be m consecutive integers fixed before sampling. E_A means every individual scalar test fails; C_A means the combined gcd fails. On U, C_A⊂E_A. Put c=1/(8N)+2^-22 and δ=10^-16. A valid denominator is u_q=3/4-2N/q-c-δ (>0.749).

Define

W_t=(N/M)^(t+1)[3^-(t+1)+3^-t/t] + Σ_{d=2,4,8}2(N/d)^(t+1)[h^(-d(t+1))+h^(1-d(t+1))/(H(d(t+1)-1))],

where H=M/d,h=H-1. This overcounts the sum of (r_p)_{t+1}/(p^d)^(t+1). Witness assignments group labelled shifts by rational prime; different shifts at a regular prime require distinct places, all different from a zero of g. Conditioning on g imposes prescribed residues of f. Parity costs 3/4. With regular Q≤2^110, per-polynomial ideal norm≤2^991. Consequently joint upper bounds are

J_E≤(3/4)m![x^m]exp(Σ_{t=1}^m W_t x^t/t!)+δ,  J_C≤(3/4)W_m+δ.

The exponential intentionally permits repeated uses of a prime and is much looser than the baseline finite Euler product. It is only an upper bound.

For a lower bound take p₀=12289, choose one root where g=0,f≠0 and one distinct root for each a∈A where g≠0,f=-ag; everywhere else exclude g=0 and all f+ag=0. These assignments are disjoint: the unique g-zero and each unique h_a-zero recover the assignment. With (N)_k a falling factorial, write

L_{p,t,m}=(1-1/p)^N(1-m/p)^(N-t-1).

The exact local uniform probability for a chosen set of t labelled shifts to have their unique zeros, and the other m-t to have none, is (N)_{t+1}p^-(t+1)L_{p,t,m}. For t=m this witnesses C_A. Imposing parity and q-units by joint Bonferroni and subtracting outside common ideals gives the raw lower bound

J_C≥(N)_{m+1}p₀^-(m+1)[(3/4)(1-1/q)^(2N)L_{p₀,m,m}-c]-δ=:L_C.

The same is a lower bound for E_A. Conditional lower bounds may use denominator≤1; upper bounds divide by u_q.

For clarity about the joint comparison: expand excluded root-events in Bonferroni orders 31/32. Under the corresponding uniform finite marginals their total conditional weight is <3, so the gap is at most 3^32/32!<7.043·10^-21 times the mandatory-zero weight. For each term the necessary residues of f and g separately have norm≤2^1024 (the worst q terms use 32·24 bits plus ≤142 bits of selected split constraints). The arbitrary-ideal lemma compares these finite marginals; summing over free residue values and assignments still leaves error negligible against δ. Exclusions are grouped by root, so their dependence at a shared root is retained. Outside common ideals of degrees 1,2,4,8 use the same joint lemma; larger degrees and very large primes use the absolute tails of §5. No full-coordinate uniformity is invoked.

### 6.4 Combined certificate succeeds when all separate tests fail

For m≥2 this is E_A\C_A on U. It cannot be bounded below by subtracting separate lower bounds, or above by subtracting unrelated upper bounds.

**P construction:** assign one shift to p₀=12289 and the other m-1 shifts to p₁=40961. At each prime enforce the exact unique-root pattern just described for that subset, with no zeros for the unassigned shifts. Each separate test fails, but neither selected prime divides the combined gcd. Subtract any common ideal at other primes, and any remaining combined-failure witness. Let V=(N)_2p₀^-2·(N)_m p₁^-m. Then

Pr(U∩(E_A\C_A)) ≥ V[(3/4)(1-1/q)^(2N)L_{p₀,1,m}L_{p₁,m-1,m}-c-W_m]-δ.

The positive term keeps all exclusions and is compared by the truncated expansion of §6.3. The two subtracted terms are upper bounds, so they drop every exclusion and keep only the mandatory zeros (uniform weight exactly V) together with the outside event. For outside combined witnesses use Q≤2^90 in that joint comparison, keeping the per-polynomial norm below 2^1024. Every witness with Q>2^90, and every irregular common ideal, is a norm collision covered by the absolute tails of §5. All rational primes are covered. Distinct assignments at each selected prime remain disjoint. δ covers at most nine exceptional shift events and truncation/Fourier errors. Upper bound (J_E-L_C)/u_q follows from E\C and the same joint probabilities.

Conservative common-to-both-q endpoints (deliberately rounded out):

| m | Pr(C_A|U) | Pr(E_A|U) | Pr(E_A\C_A|U) |
|---:|---|---|---|
| 3 | [0.00029624, 0.001545] | [0.00029624, 0.006779] | [1.0869e-6, 0.006383] |
| 5 | [5.8772e-6, 3.432e-5] | [5.8772e-6, 0.0009282] | [1.7649e-9, 0.0009203] |
| 9 | [2.3036e-9, 2.207e-8] | [2.3036e-9, 7.092e-5] | [4.484e-15, 7.092e-5] |

These are proofs of positivity plus loose enclosures, not competitive upper bounds. Baseline docs/short-shifts.md already has far tighter upper bounds for E_A (9.035e-4, 2.862e-5, 3.470e-8). This first pass intentionally avoids reading the new tighter work. The independent exact-rational script outputs both moduli separately.

## 7. Prior art, classification and recommendations

- **Established technique / P specialization:** dual-ideal norm bounds, Poisson summation, Fourier inversion and CRT. LPR Lemma 2.9 gives the familiar ideal-lattice minimum bound; §2.3.6 explains the dual/inverse-ideal relation. Lemmas 2.2–2.3 give smoothing results. The rounded normal is not the discrete Gaussian and its sinc factor must be derived; this report does so. No new general smoothing theorem is asserted.
- **Established technique / P specialization:** local norm valuation Σf_P v_P(h), Hensel roots, ideal norms and prime avoidance. The index/list criterion is an elementary specialization of these tools, not a consequence of family 385.
- **Prior-art lead / T:** Bhargava's fixed-divisor theory (survey Theorem 2.6) covers general factorial/fixed-divisor issues. A finite-difference reduction of a norm polynomial is not evidence of new priority. I have not established an exactly equivalent published statement of this particular residue-coverage iff criterion.
- **T, scope mismatch proved:** Ferraguti–Micheli Theorem 9 is a limiting box density 1/ζ_K(m). It supplies neither finite-width Gaussian error constants nor conditional GS-filtered probabilities.
- **Published prior result / P checked example:** Pornin–Prest's corrected failure-probability paragraph explicitly states that norm solvers can refuse solvable pairs and gives f=X-2,g=9X³+X²,F=X,G=X²+2X+4 in degree four, with norm factors 17 and 17·386. Its earlier §2.9 retains wording contradicted by that later correction; use the explicit correction, not the stale sentence. No claim that this distinction originates here is justified.
- **Inspired, not derived:** asking about repeated local orders because of the projective paper. The arbitrary-ideal Fourier extension, conditional probability bound and Part D arguments do not use its global theorem. The spectral specialization is genuinely theorem-derived **conditional on that theorem**, with no improved refusal/index bound established.

**Highest priority:** independently certify the arbitrary-ideal Fourier proof and a sharper denominator, then retain per-place p² checks in every arithmetic diagnostic. **Next:** compare exact two-prime witness counting with the sharper supplied calculations, after this freeze. **Smallest useful new experiment:** predeclare an unfiltered draw count for each q, record U, S and B separately and record the GS-pass bit without filtering the stream first. Verify every B witness at p³ when p² vanishes, and publish exact denominators. This is a measurement proposal, not a generator change; the rarity means a tiny pilot is only a pipeline check.

**O:** no quantitative transfer to the GS-filtered distribution is proved. For a filter H, the tautology Pr(B|U∩S∩H)≤Pr(B|U∩S)/Pr(H|U∩S) needs a positive lower bound on the latter denominator and may be useless. Deterministic filters can amplify rare events arbitrarily. A pointwise height bound does not control this covariance.

## 8. Reproducibility and freeze

`local_check.py`: independent NumPy public-stream replay, FLINT norms, exact roots/Hensel evaluation and small-factor primality checks. `probability_bounds.py`: Fraction arithmetic, no prime-distribution hypothesis. `height_and_haar.py`: 70-digit mpmath exploratory/identity values, not directed proof arithmetic. `scaled_small.py`: exact rational ring arithmetic. `beal_finite.cpp`: independent finite enumeration compiled with g++ -O3 -std=c++17. Outputs and dependency versions are retained. All input digests, norm digests and per-root residues are in outputs/local_orders.json.

Every substantive result above is labelled P, N, T or O, sometimes jointly. The repository source snapshots are immutable inputs; no researcher repository was edited. FIRST_PASS and its scripts/outputs/reading log/source hashes are frozen together before any other research-branch file is opened. Later corrections must appear in the final report, never by rewriting this document.
