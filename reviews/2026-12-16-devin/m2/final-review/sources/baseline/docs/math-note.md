# How much does the scalar norm test discard?

Independent mathematical note for IB-BP P4, 14 December 2026. Proposed arguments for a fresh reader. No claim of priority, peer review, Lean verification, implementation certification or cryptographic hardness. None of these arguments assumes ERH.

> This note records the original estimates. See [the refined tail and short-list proof](short-shifts.md) for the tighter numbers.

## Questions and answers

* Are common rational prime divisors the right obstruction to the NTRU equation? A common **prime ideal** is the relevant obstruction for q-units. I give an exact test using only integer gcds and norms, with a finite stopping rule.
* What should the discarded fraction be? For an **ideal independent rounded-normal proposal, before the Gram–Schmidt filter**, I get between 3.0226% and 3.0230% among solvable pairs of q-units, at each of the two pilot primes. The estimates below are deliberately wider than the arithmetic output. This is a proposed analytic result, open to review.
* What is the practical limit? The joint norm filter, floating-point implementation and the per-key setup all need separate treatment. P4's 12/311 measures a different population. Retaining the published solver predicate keeps the admitted law fixed.

The project sources are the [corrected P4 §§1–2](https://github.com/ngzhengyu9797/pqc-research-archive/blob/6d3c93f/puncture/burn/ibe/PILOT4_N2048.md#L24-L88), [proposal and filters](https://github.com/ngzhengyu9797/pqc-research-archive/blob/6d3c93f/puncture/burn/ibe/extract/n2048.py#L108-L121) and [exact reduction](https://github.com/ngzhengyu9797/pqc-research-archive/blob/6d3c93f/puncture/burn/ibe/extract/n2048_p2.py). The P4 tag is 11d04cd. P4 retains the previous solver criterion.

## 1. An exact finite test

Let N = 2048, M = 2N = 4096, R = ℤ[X]/(X^N+1) = ℤ[ζ_M]. Write n(h) for the absolute determinant of multiplication by h on R. A prime p divides n(h) exactly when h vanishes at some prime ideal over p. This follows by reducing the multiplication map modulo p and testing invertibility in a finite ring.

Assume f and g are both units modulo q. The equation fG − gF = q has a solution exactly when (f,g) = R. Indeed a proper ideal containing f, g and q would contradict invertibility, and a Bézout identity for 1 suffices. This uses no assertion about unique factorization of elements.

**Claim.** For any N consecutive integers a, form

    D = gcd( n(g), all n(f + a g) over those a ).

Then D = 1 exactly when (f,g) = R. This formulation uses N+1 norm values including n(g). With a = 0 included, at most N−1 extra norms are needed. Stop as soon as the running gcd is 1. A proper divisor after fewer trials is inconclusive unless there is another obstruction.

**Proof.** A common prime ideal above p makes every norm in the gcd a multiple of p. Conversely fix p dividing n(g) and suppose f and g have no common prime ideal above p. In each residue field where g vanishes, f is nonzero. In every other residue field at most one a in the prime field can make f + a g vanish. If r is the number of prime ideals over p, at most r−1 residues are forbidden.

For p = 2, r = 1. For odd p the factors of X^N+1 all have degree d = ord_M(p) and r = N/d. When d = 1 we have p ≥ M+1. When d = 2^j ≥ 2, the identity

    v₂(p^(2^j)−1) = max(v₂(p−1),v₂(p+1)) + j

gives p ≡ ±1 mod 2^(12−j), hence p ≥ 2r−1. Here 1 ≤ j ≤ 10 since the exponent of the unit group modulo 4096 is 1024. Thus min(p,N) ≥ r. Our consecutive integers visit at least r residues. Some a avoids all forbidden residues for this p. The a can depend on p. Thus p cannot divide D. This proves the claim. In fact the prime divisors of D describe exactly the rational primes below common prime ideals.

**Constructive consequence.** If the running gcd reaches 1, an integer Bézout combination of these norms gives 1. For each h, multiplication by h times its adjugate applied to the coefficient vector of 1 gives det(h)·1. Absorb its sign, expand h = f + a g, and collect coefficients of f and g. This yields fU + gV = 1. Take G = qU, F = −qV and reduce against the original pair. This is a mathematical existence and classification procedure. Intermediate sizes, cost and timing need measurement. A reference implementation need only compute the later norms modulo the current gcd. The result does not change any deployed or proposed key law.

**Finite checks.** Run `python3 experiments/ideals/shear_test.py` with NumPy and the included files. It checks 625 degree-two pairs against direct Euclidean arithmetic in ℤ[i]. It also regenerates the 12 accepted-as-solvable P4 fixtures and two previously recorded independent sets of 42 and 49 solvable refusals. For all 103 the running gcd reaches 1 using a = 0, 1, −1 in that order. On four of the 91 extra cases, a = 1 already made the three-way gcd 1 even though gcd(n(g), n(f+g)) exceeded 1. This distinguishes the combined certificate from a single successful transformed solver call.

For every distinct prime of each original scalar gcd the script also evaluates f and g at all 2048 roots modulo that prime, independently of the integer norm computation. All 104 prime incidences have two nonempty, disjoint zero sets. One pair has gcd 503369729 = 12289 × 40961. In P4 alone, 12289 divides 10 of the 12 gcds, including one 12289². No new basis or setup run is claimed. These are selected fixtures, not 103 new independent trials. See the bundle README for selection and versions.

## 2. The local calculation

For independent uniformly random f and g in R/pR at one odd p, put y = p^(−d). There are r independent residue fields for either polynomial. The probability of a scalar norm collision is s_p = [1−(1−y)^r]². The probability of a common prime ideal is c_p = 1−(1−y²)^r. Their difference

    b_p = (1−y²)^r − 2(1−y)^r + (1−y)^(2r)

is the chance of a collision without a common prime ideal **at p**. In particular b_12289 ≈ 0.02355254 and b_40961 ≈ 0.00237729. These are local benchmarks. Other primes, parity and q-unit conditioning still matter. Adding b_p or multiplying independent local laws without justification would give no proof about a sampled pair.

## 3. A proposed pre-filter bound for actual mathematical rounded Gaussians

Use independent polynomials with independent coefficients round(Y), Y a continuous normal of standard deviation σ = 1.17√(q/4096), hence 52 < σ < 75 for either q. Rounding ties have zero probability. This ideal law precedes all rejection tests. It excludes floating point and the finite pseudorandom generator. Write T for both q-units and no common prime ideal at 2. The test at 2 is whether f(1) and g(1) are both even.

### 3.1. A low-dimensional Fourier estimate

Consider one polynomial. Select prime-ideal residue constraints at distinct odd rational primes p, allowing several distinct factors over each p, and optionally the even-parity constraint over 2. Let k_p be the total residue dimension over the prime field at p, including k_2 = 1 if used. Suppose W = ∏p^(k_p) ≤ 2^1024. Each prescribed value of the selected residues has probability within 2^−30000 **in absolute error** of 1/W.

Here is a proof. A nontrivial additive character of the output, pulled back to the coefficient vector, has frequency z/D modulo the integer lattice. D is the product of distinct active rational primes and z is an integral centered vector. The map onto the residue factors is surjective by CRT, so z is nonzero. View z as an element of R. Modulo p, the dot product with z annihilates the ideal of polynomials vanishing in the selected components. Multiplying z by X or X⁻¹ preserves that orthogonal subspace, since multiplication by X is an orthogonal signed permutation and the ideal is invariant. Thus multiplication by z has rank at most k_p modulo p. The same proof works for the parity functional at 2.

Smith normal form gives ∏p^(N−k_p) dividing det(z), over active p. Irreducibility over ℚ makes this determinant nonzero. Hadamard bounds its absolute value by ‖z‖₂^N because all columns are signed rotations. Consequently

    ‖z/D‖₂² ≥ W^(−2/N) ≥ 1/2.

For a centered scalar frequency |u| ≤ 1/2, Poisson summation of the normal density convolved with the unit interval gives the characteristic function as a sum over l ∈ ℤ of sinc(π(u+l)) exp(−2π²σ²(u+l)²), with sinc(t) = sin(t)/t. The two closest terms cost at most twice the leading Gaussian envelope and the rest cost less than one more copy. For example take u ≥ 0 and remove l = 0, −1. The remaining squared-distance differences from u² are at least l² for l ≥ 1 and |l|(|l|−1) for l ≤ −2. Thus the modulus is at most 3 exp(−2π²σ²u²). Independence across coefficients gives 3^N exp(−π²σ²) < 2^−30000. Fourier inversion averages at most W−1 such errors with factor 1/W. This argument requires neither independence across primes of the rounded proposal nor uniformity of a full 2048-coordinate transform.

### 3.2. Simultaneous collisions at up to four split primes

Let B = 10^9. Use all primes p ≤ B congruent to 1 modulo 4096, except q. For 1 ≤ m ≤ 4 choose a set S of m such primes. Put x_p = N/p, u_q = (1−1/q)^N, t = 3u_q²/4, A_p = {both norms divisible by p}. I compare Pr(T and all A_p for p in S) with t ∏s_p. The comparison is also needed for T alone.

For one polynomial require at least one zero at each p in S and no zero at q. Optionally impose even parity. Designate the **first** zero in a fixed root order at each p. With these designated zeros fixed, exclude all earlier zeros at their primes and every zero at q. The events with different first-zero lists are disjoint once the exclusions are imposed. Apply the two Bonferroni truncations through 15 and 16 extra zero constraints to these exclusions, then sum over the designated lists. For the uniform independent comparison the gap is at most

    (∏ x_p) (Σ x_p + N/q)^16 / 16!  < 10^−16 ∏ x_p.

Indeed the sum of uniform weights of the designated lists is ∏x_p, and the elementary symmetric sum of order 16 of the extra weights is at most the 16th power of their sum divided by 16!. Here Σx_p + N/q < 0.67. The same bounds apply to S empty. For each term log₂ W ≤ 21·30 < 1024. The number of terms in either truncation is below 2^10300 even using N^4 lists and all subsets of 5N roots. Thus the additive error from §3.1 is below 2^−19700, negligible even relative to ∏x_p ≥ 2^−76. Both laws lie between the corresponding truncations.

The one-polynomial uniform probabilities are u_q ∏[1−(1−1/p)^N], and half that with parity imposed. Independent f and g give the difference of their two squares, subtracting the case where both are even. The resulting error is below 10^−14 ∏x_p² per S. The same reasoning for one prescribed zero at p plus exclusions only at q costs below 10^−14/p² for the two-polynomial event with T. These slack constants allow the tiny additive errors above.

### 3.3. From local to global

Let A be T together with a scalar collision at any listed split prime. Let C be T together with a common prime ideal at any listed prime. Write e_j for the elementary symmetric sums of the s_p, and c = ΣN/p² over the list. Bonferroni gives

    t(e₁−e₂+e₃−e₄) − ε ≤ Pr(A) ≤ t(e₁−e₂+e₃) + ε,
    tc − c²/2 − ε ≤ Pr(C) ≤ tc + ε,
    t − ε ≤ Pr(T) ≤ t + ε,              ε = 10^−12.

For C sum over individual roots. The subtracted pair intersections can drop T and use §3.1 with at most two distinct roots, even over the same p. The sum of uniform pair terms is at most c²/2. To check accumulated errors, Σx_p² ≤ Σ_{k≥3} 1/(4k²) < 1/8 by the integral test. Thus Σ_{j=1}^4 e_j(x_p²) ≤ Σ_{j=1}^4 (1/8)^j/j! < 1. The number of root pairs is below 2^82. The stated ε covers each bound separately.

### 3.4. Unlisted primes

The following bounds concern the chance of any unlisted odd norm collision on T. In the first two ranges it is harmless to drop T. No prime distribution theorem is used.

1. For split primes B < p ≤ 2^128, §3.1 and the union over roots of each polynomial give the sum of N²/p² up to a negligible error. Dropping primality, the sum is at most N²/(4096² K) where K = floor((B−1)/4096) = 244140.
2. For nonsplit p ≤ 2^128 with d = 2,4,8, apply §3.1 to one degree-d factor at a time, using p^d ≤ 2^1024. The union over factor pairs costs r²p^(−2d) per p apart from negligible errors. With j = log₂ d, H = 2^(12−j), m = H−1, the two progressions ±1 mod H start at no less than m after removing 1. Summing the first term and the decreasing integral for each progression gives at most 2r²[m^(−2d)+m^(1−2d)/(H(2d−1))]. Sum this over the three d. The accumulated §3.1 errors in ranges 1 and 2 are below 2^−29000, using fewer than 2^128 primes and at most N² ordered pairs per prime.
3. For d ≥ 16 and p ≤ 2^128, condition on all but the first d coefficients. These d coefficients span a residue field basis. Each scalar residue probability is at most 1/p + 1/(σ√(2π)). To see this, integrate the count in a residue class over superlevel sets of the unimodal mass function. Each superlevel set is an interval and contains at most its length in integers divided by p plus one such point. For p ≥ 2^14 the bound is below 1/128, so both polynomials together cost at most 2^128·2^22·2^(−14·16) = 2^−74 after summing over primes and ordered factor pairs. For 64 ≤ p < 2^14 use 1/32, giving at most 2^(14+22−10·16) = 2^−124. For p < 64 the order condition forces d ≥ 64. Use 1/2, giving at most 2^(6+22−2·64) = 2^−100.
4. For p > 2^128 retain only f ≠ 0, guaranteed on T. Except with probability at most 2N exp(−1024²/(2·75²)) < 2^−120, all its coefficients have magnitude at most 1024. Thus n(f) ≤ ‖f‖₂^N < 2^(16N) and it has at most 256 distinct prime factors above the cutoff. Fix such f and a prime ideal over one of these primes. Leave 16 coefficients of g free at exponents jN/16 for j = 0,…,15. The corresponding root in the residue field has order 32. In any product of consecutive length-64 blocks of integers, evaluation is injective on the 16-tuples. A nonzero difference would give a polynomial in ℤ[Y]/(Y^16+1) with nonzero absolute norm at most (4·63)^16 < 2^128 divisible by p. For one coefficient, the sum over disjoint blocks of their maximum point masses is at most 1/64 + twice the maximum point mass. Indeed each superlevel set is an interval of integers and meets at most its cardinality divided by 64 plus two blocks. This gives 1/64 + 2/(σ√(2π)) < 1/32. Hence for a fixed prime ideal the chance is below 2^−80. Union over 256·N gives at most 2^−61.

The script charges the displayed progression sums for ranges 1 and 2 plus 2^−59 for everything else, including the exceptional f and all tiny errors. The total δ is less than 0.000001184.

### 3.5. Final arithmetic

The desired numerator is the probability of T and a scalar odd-prime collision minus the probability of T and a common odd prime ideal. For listed primes this is Pr(A)−Pr(C). Adding all unlisted primes changes this by at most δ in either direction. The denominator, the probability of a solvable q-unit pair, is between Pr(T)−Pr(C)−δ and Pr(T)−Pr(C). Divide positive lower endpoints by upper endpoints and conversely.

`python3 experiments/bounds/prime_model.py` sieves the progression by integer arithmetic, enclosing the powers by repeated squaring with denominator 2^144. The symmetric sums use directed integer bounds and the remaining arithmetic uses fractions. The progression contains 24,732 primes through the cutoff before removing q. See `prime_model.txt` for all endpoints.

| q | Joint probability per ideal proposal, q-units and solvable but missed | Missed among solvable q-unit pairs |
|---|---:|---:|
| 16,760,833 | [0.02266382224, 0.02266618944] | [0.03022632970, 0.03022953451] |
| 8,380,417 | [0.02265825152, 0.02266061873] | [0.03022628591, 0.03022949150] |

These are mathematical candidate enclosures under the stated law. The script checks numerical arithmetic, not the proof. In particular the residue concentration, simultaneous-event comparison and large-prime cutoffs need a fresh review.

## 4. What would improve the project

The two progression bounds already leave less than 0.00012 percentage point of uncertainty on a raw draw from unlisted primes. A better prime count alone has little room here. In contrast the implemented filter tests both the joint coefficient norm and the reciprocal spectral mass. It couples f and g and invalidates direct use of the product of their marginal probabilities. An interesting next lemma would bound the covariance between the norm-pass indicator and the first few CRT zero tests, starting with parity and p = 12289. The pre-filter analysis gives a control against which to test that work. A numerical pilot should keep exact denominators and predeclare the number of norm passes. Neither the probability of a scalar refusal nor a lower refusal rate provides a reduction for the admitted public-key law.

The pure algebraic gcd test already works for filtered inputs, since it is pointwise. It can be reviewed separately from every distributional estimate and used diagnostically without altering the generator.
