# FIRST PASS — two-sided shifted-norm bounds

**Frozen first-pass research, 16 December 2026.** No later derivation was sought or read.

Pinned source: `ngzhengyu9797/shifted-norms`, detached at
`9917e68d0697fbd77746a21d2d7c385cca7d7511`.
The repository working tree remained unchanged. All generated files are in a separate,
non-repository directory. No branch, PR, later commit, `research/`, `reviews/`, or
`review/local-orders` was opened. No commit, push, tag, or PR was made.

## 1. Statement and endpoints

Let the law and U, E, C be exactly those in the question. Write D = E \ C,
m = 2b+1, N = 2048, M = 4096. The following are **proved enclosures under the ideal
rounded-normal law**, with elementary analytic proofs below and exact/directed
arithmetic in `calculate.py`. They are deliberately not claimed optimal.
All displayed endpoints are rounded outwards; the 24-decimal enclosures and
intermediate quantities are in `results.json`.

| q | b | Pr(E given U) | Pr(C given U) | Pr(D given U) |
|---:|---:|---|---|---|
| 16760833 | 1 | [5.86614259047E-4, 6.86541245115E-4] | [5.59280713862E-4, 5.62309213167E-4] | [2.45683753285E-5, 1.24232031948E-4] |
| 16760833 | 2 | [1.44631601859E-5, 2.03183829730E-5] | [1.30102600866E-5, 1.30188834672E-5] | [1.45037722622E-6, 7.29949950585E-6] |
| 16760833 | 4 | [9.76159389944E-9, 2.56226808789E-8] | [7.12693988000E-9, 7.13036318676E-9] | [2.63461171463E-9, 1.84923176921E-8] |
| 8380417 | 1 | [5.86470920207E-4, 6.86628342610E-4] | [5.59144053957E-4, 5.62355801320E-4] | [2.45616963932E-5, 1.24272541290E-4] |
| 8380417 | 2 | [1.44596261214E-5, 2.03218267756E-5] | [1.30070810374E-5, 1.30199470630E-5] | [1.45002221096E-6, 7.30187971263E-6] |
| 8380417 | 4 | [9.75920847960E-9, 2.56292931864E-8] | [7.12519823628E-9, 7.13094555485E-9] | [2.63396776796E-9, 1.84983476316E-8] |

An additional combined certificate means a U-pair in D: none of the listed individual
scalar tests succeeds, but their combined gcd is 1. Thus the **expected additional
certificates per million U-pairs** lie in the following intervals. These are expectations,
not concentration bounds or guaranteed integer counts in a batch.

| q | b | Additional certificates per million U-pairs |
|---:|---:|---|
| 16760833 | 1 | [2.45683753285E+1, 1.24232031948E+2] |
| 16760833 | 2 | [1.45037722622E+0, 7.29949950585E+0] |
| 16760833 | 4 | [2.63461171463E-3, 1.84923176921E-2] |
| 8380417 | 1 | [2.45616963932E+1, 1.24272541290E+2] |
| 8380417 | 2 | [1.45002221096E+0, 7.30187971263E+0] |
| 8380417 | 4 | [2.63396776796E-3, 1.84983476316E-2] |

The conditioning probability is bounded on both sides:

| q | Pr(U) |
|---:|---|
| 16760833 | [0.749694426344593918138543, 0.750000000000000027755576] |
| 8380417 | [0.749450047111697706772030, 0.750000000000000027755576] |

**Status distinctions.**

- **Proved here:** the probability enclosures, residue comparison, all prime tails,
  finite-event transfer, conditioning inequalities, and directions of all bounds.
- **Checked by exact/directed computation:** all constants used by the proof; the
  progression sieve through 10^9; both q values; all six cases; and a separate
  nonnegative Markov recurrence for the complete local model at 12289 and 40961.
- **Model only unless transferred by the proved lemma:** the independent uniform
  CRT model. Independence across primes is not assumed for sampled rounded Gaussians.
- **Not checked:** filtered or floating-point generation, full Gaussian-law simulation,
  cryptographic claims, implementation certification, and any post-pinned material.

**Early exposure / independence disclosure.** Before deriving these bounds I read the
permitted `docs/short-shifts.md` and `docs/math-note.md`, including their earlier upper
bounds and independent-residue estimates. I also read `docs/sources.md` and
`experiments/bounds/shifts_bound.py`. Thus this is blind to the prohibited proposed
answers, not blind to the permitted earlier upper-bound argument. The Fourier,
large-prime, and witness ideas below reuse that argument, with their proofs checked
and supplied here. The finite-event lower-bound transfer, its use to retain U, the
local occupancy calculation and the multi-prime upper bound for D are derived here.
The new calculation imports no repository code and executes none of it.

## 2. Algebra and local notation

Put Φ(X)=X^2048+1. It is irreducible over Q: Φ(X+1) is Eisenstein at 2,
since all intermediate binomial coefficients of a power of 2 are even and its
constant coefficient is 2. Hence every nonzero h has a nonzero multiplication
determinant, whose absolute value is n(h).

Reducing the multiplication matrix modulo p shows that p divides n(h) iff h is
not a unit in R/pR, equivalently iff h belongs to some maximal ideal above p.
For odd p, Φ is squarefree and all its roots have order 4096. A Frobenius orbit
has length d=ord_4096(p), so R/pR is a product of r=N/d fields of order Q=p^d.
At 2 it has just one maximal ideal, given by X=1. A proper ideal of R is contained
in a maximal ideal; since R is integral and finite over Z, its contraction is a
rational prime. Consequently (f,g)=R iff there is no common prime ideal.
These observations also prove C⊂E and exclude witnesses at 2 or q on U.

For p odd, d is a power of 2, at most 1024. If d=2^j>1, the elementary
identity

    v_2(p^(2^j)-1) = v_2(p-1)+v_2(p+1)+j-1
                   = max(v_2(p-1),v_2(p+1))+j

follows by factoring each successive difference of squares (after the first,
the new factor is 2 modulo 4). It gives p≡±1 modulo 4096/d. In particular, for
d=2,4,8 the possible p start at least at 2047,1023,511 respectively. For d=1,
p=1+4096k. The first two candidates 4097=17·241 and 8193=3·2731 are composite;
12289 is prime by the exact sieve described below. All regular primes used in
this proof therefore exceed 8, the maximum difference between two shifts.

Call an odd prime **regular** if d∈{1,2,4,8} and Q≤2^110. All other odd
primes are **irregular**. This is only a partition for the proof.

## 3. Rounded-Gaussian residue lemma, including joint laws

Throughout, σ²=117²q/(100²·4096), so 52<σ<75 by exact rational comparison.
Let ε=2^-30000.

**Lemma 1 (one polynomial).** Select distinct prime-ideal factors at any finite
set of odd primes, and optionally the parity functional h(1) modulo 2.
Let k_p be the sum of the selected residue degrees, k_2=1 if parity is included,
and W=∏p^k_p. If W≤2^1024, each prescribed residue vector has probability
in [1/W−ε,1/W+ε].

**Proof.** The residue map is onto by CRT, including the quotient at 2. A
nontrivial additive character pulled back to coefficient space has frequency
z/D modulo Z^N, where D is the product of its active distinct primes and z is a
nonzero integral vector chosen with each coordinate z_i/D in [−1/2,1/2].
At an active prime p, z modulo p is, up to a nonzero scalar, the functional
annihilating the ideal of polynomials vanishing at the selected factors.
Its annihilator has dimension at most k_p. It is invariant under multiplication
by X and X^-1: multiplication by X is an orthogonal signed permutation and the
kernel ideal is invariant under both. Every signed rotation of z lies in that
annihilator, so the multiplication matrix of z has rank at most k_p modulo p.
This remains true for the parity quotient at 2.

Smith normal form implies p^(N−k_p) divides det(z). Multiplying over active
primes, D^N/W divides the nonzero integer det(z). Hadamard, since its columns
are signed rotations of z, gives |det(z)|≤||z||_2^N. Therefore

    ||z/D||_2² ≥ W^(-2/N) ≥ 1/2.

For one rounded coefficient, its mass function is the integer samples of the
normal density convolved with the indicator of [−1/2,1/2]. Poisson summation
(the function is smooth with rapidly decreasing derivatives) gives its
characteristic function at u as

    Σ_{l∈Z} sinc(π(u+l)) exp(−2π²σ²(u+l)²).

For 0≤u≤1/2, the terms l=0,−1 cost at most twice the leading Gaussian envelope.
For l≥1 the squared-distance excess over u² is at least l²; for l≤−2 it is
at least |l|(|l|−1). Since c=2π²σ²>2, the remaining ratios sum to less than
Σ_{l≥1}e^(−cl)+Σ_{l≥2}e^(−cl)<1. The same bound holds for negative u by symmetry.
Thus the modulus is at most 3 exp(−2π²σ²u²). Independence of coefficients
bounds every nontrivial pulled-back character by

    3^N exp(−π²σ²) < 2^-30000.

For completeness, π>25/8 follows from Machin's formula and alternating-series
bounds: π>16(1/5−1/(3·5³))−4/239>25/8. Also log 3<2 and log 2<7/10; the latter
follows by summing the first six positive terms of exp(7/10)>2. Hence
N log 3−π²σ² < 4096−(25/8)²·52² < −30000·(7/10) < −30000 log 2.
Fourier inversion averages the nontrivial-character errors with coefficient
1/W, proving the lemma. All displayed rational comparisons are asserted in
the script. ∎

**Joint-law consequence.** Suppose a term constrains some residues of g, and,
for every realized g, constrains residues of f to specified values, possibly
−ag at different factors. If each one-polynomial output size is at most
2^1024, conditioning on g and then using independence of f and g gives

    |Pr(term) − 1/(W_g W_f)| ≤ ε/W_g + ε/W_f + ε² ≤ 3ε.

This also applies with prescribed parities of both polynomials. Empty constraint
sets cause no difficulty and can be assigned W=1. Under the *reference* uniform
CRT law the probability is exactly 1/(W_gW_f). This statement, rather than an
assumption of uniform full transforms or cross-prime independence, is what will
be used. If an intersection is algebraically impossible it has probability 0
under both laws and needs no estimate.

## 4. Irregular primes: a uniform bound for a fixed shift

**Lemma 2.** For every fixed integer a, on g≠0 the probability of an irregular
prime dividing both n(g) and n(f+ag) is at most η=2^-59. The same bound applies
to the existence of an irregular common prime ideal. It needs no coprimality
assumption and is valid for nonzero prescribed f residues.

**Proof.** Use at most N² ordered pairs of prime ideals over any rational prime.
At an ideal P_0 require g=0; condition on g and require f=−ag at P_1. P_0 and
P_1 may coincide for this bound.

1. If p≤2^128, d≤8 and Q>2^110, each one-polynomial space has Q≤2^1024.
   Lemma 1 gives a cost at most (Q^-1+ε)²<2^-219. There are fewer than
   2^128 N²=2^150 tests, so the total is below 2^-69.
2. For d≥16, the first d coefficients, with all others fixed, form a basis
   of the residue field. For a single coefficient the probability of any
   residue modulo p is at most 1/p+1/(σ√(2π)). Indeed its mass function is
   unimodal; each superlevel set is an interval of integers, with at most its
   cardinality/p+1 members in one residue class. Integrating these counts
   gives 1/p+max mass, and max mass≤1/(σ√(2π))<1/130.
   Thus a prescribed field residue costs at most b_p^d, and the pair at most
   b_p^(2d). For p≥2^14 use b_p<1/128; for 64≤p<2^14 use b_p<1/32; for odd
   p<64 use b_p<1/2. In the last range d≥64: max(v_2(p−1),v_2(p+1))≤6,
   and the valuation identity in §2 forces this (also checked for every odd
   integer 3≤p<64). The three sums are bounded respectively by

       2^128 N² 2^(-14·16) = 2^-74,
       2^14 N² 2^(-10·16) = 2^-124,
       2^6 N² 2^(-2·64)  = 2^-100.

3. For p>2^128, first fix nonzero g. Except with probability below 2^-120,
   all its coefficients have absolute value at most 1024. Indeed

       Pr(max_i |g_i|>1024) ≤ 2N exp(−1024²/(2·75²)) < 2^-120.

   Rounding only improves this conservative bound (the true threshold is
   1024.5); the Gaussian tail inequality follows directly by Chernoff's
   bound applied to the Gaussian moment generating function. The last
   comparison uses log 2<7/10 and 1024²/(2·75²)>132·7/10.
   Hadamard then gives n(g)≤||g||_2^N<2^(16N), so n(g) has at most 256
   distinct prime factors above 2^128. There are at most N ideals over each.

   At any fixed such ideal, leave the 16 coefficients of f at exponents
   jN/16, 0≤j<16, free and fix the others. If α is the image of X then
   β=α^(N/16) has order 32. On a product of integer blocks of length 64,
   evaluation of these coefficients is injective. Otherwise their nonzero
   difference would be a polynomial in Z[Y]/(Y^16+1) with coefficients of
   magnitude at most 63, with a nonzero norm at most (4·63)^16<2^128
   divisible by p. This is impossible.

   For one coefficient, the sum over the disjoint length-64 blocks of their
   maximum masses is at most 1/64+2 max mass: every superlevel interval of
   cardinality L meets at most L/64+2 blocks. This is below
   1/64+2/130<1/32. For any prescribed target, injectivity and independence
   therefore give a probability below (1/32)^16=2^-80. The total is at most
   256 N 2^-80=2^-61, plus the exceptional g probability.

The sum of 2^-69, 2^-74, 2^-124, 2^-100, 2^-61 and 2^-120 is less than
η. For common ideals use a=0 and the same ideal on both sides. ∎

## 5. Elementary regular-prime tails and the conditioning probability

Write, for t≥1,

    w_{p,t} = (r)_{t+1}/Q^(t+1),

where (r)_{t+1} is the falling factorial. Let B=10^9, K_B=floor((B−1)/4096),
and let P be all primes p≤B with p≡1 modulo 4096, including q as a harmless
overcount. They are all regular. For t≥2 define

    T_t = (N/4096)^(t+1)/(t K_B^t).

It bounds Σ_{p>B,d=1} w_{p,t}: replace falling factorial by N^(t+1), p by
4096k, sum over all k>K_B, and use the decreasing integral
Σ_{k>K_B}k^(-t-1)≤∫_{K_B}^∞x^(-t-1)dx.
For t=1 use the more efficient elementary wheel W_0=15015=3·5·7·11·13:

    T_1 = (N/4096)² Σ_{K_B<k≤K_B+W_0, gcd(1+4096k,W_0)=1}
                              (k^-2 + (W_0 k)^-1).

Every split prime above B survives that wheel. In each retained progression,
Σ_{j≥0}(k+jW_0)^-2≤k^-2+∫_0^∞(k+W_0x)^-2dx. The implementation rounds each
summand upward to denominator 2^160, so its implemented T_1 is no smaller.
No theorem about prime distribution is used.

For nonsplit regular primes, put

    V_t = Σ_{d=2,4,8} 2 (N/d)^(t+1)
          [ (4096/d−1)^(-d(t+1))
            + (4096/d−1)^(1−d(t+1)) / ((4096/d)(d(t+1)−1)) ].

The two residue progressions ±1 modulo H=4096/d start no earlier than h=H−1.
The first term plus the decreasing integral on a progression bounds each sum
of p^(-d(t+1)). Replacing (r)_{t+1} by r^(t+1) proves this bound. It overcounts
composites and sometimes the wrong orders; that is safe. Restricting regular
primes by Q≤2^110 can only decrease the sums.

The total omitted regular weight at order t is at most s_t=T_t+V_t.
Directed computed upper values include

    T_1 ≤ 0.000000403980979872253326102523213793,
    V_1 ≤ 0.000000159237099090707940067602872542.

For common prime ideals the sum of their uniform probabilities is
Σ_regular r/Q², bounded by

    c_0 = 1/(8N) + V_1
        < 0.000061194393349090707940067602872542.

For the split part, k≥3 and
Σ N/p² ≤ (N/4096²)Σ_{k≥3} k^-2 ≤ (N/4096²)∫_2^∞x^-2dx =1/(8N).
For the nonsplit part, r≤r², and V_1 bounds the larger r² sum. The same c_0
bounds a subset of regular ideals, e.g. after removing S and q.

**Lemma 3 (conditioning).** Put

    u_- = 3/4 − 2N/q − c_0 − 2^-55,
    u_+ = 3/4 + 2^-55.

Then 0.749<u_-≤Pr(U)≤u_+<1.

**Proof.** The only forbidden parity pair is (0,0). Lemma 1 and independence
give allowed-parity probability within 2ε of 3/4. Each of the 2N single q-root
zero events costs at most 1/q+ε. At a regular common ideal the cost is at most
Q^-2+3ε. There are fewer than 2^128 N regular ideals, so their total Fourier
error is less than 3·2^139ε. After excluding q-nonunits, g≠0, and Lemma 2
bounds the irregular common-ideal loss by η. Union subtraction proves the
lower bound, since all these errors plus η are less than 2^-55. Dropping
all conditions but allowed parity proves the upper bound. The rational
script checks u_->0.749 at both q. ∎

This is not an unjustified division by 3/4 and does not replace conditioning
on U by conditioning just on parity or at a finite prime set.

## 6. A finite-event transfer lemma with a relative external-ideal bound

Set S={12289,40961}; both are primes, different from either q. At each root of
a prime p∈S consider these mutually exclusive **categories**:

    H: g=0, f≠0;
    B_a: g≠0, f=−ag, for each a∈A;
    Z: f=g=0.

There are m+2 categories per root. At each q-root use the three disjoint
categories g=0,f≠0; f=0,g≠0; f=g=0. Having no q-category is exactly being
units for both polynomials at that root. Since m≤9 and p>8, all the B_a are
distinct. The total number L of category indicators is

    L=2N(m+2)+3N < 2^16.

The reference law makes the root pairs uniform and independent at S and q;
parities are independent fair bits. This is an auxiliary finite probability
space, not a claim about the Gaussian draw.

Let h be any {0,1}-valued function of these L category indicators. Let H_0 be
its reference probability, and let J be either no condition, or a common-ideal
condition f=g=0 at one regular prime ideal outside S∪{q}, with residue size Q.
For no J put Q=1. Let P_2 mean allowed parity. Define K=38,

    λ = (m+1) Σ_{p∈S} N/p + 2N/q,
    R_K = 3^K+1,
    δ = 2 R_K λ^K/K!.

**Lemma 4.** In both cases,

    |Pr(P_2 and h and J) − (3/4) H_0 Q^-2|
          ≤ δ Q^-2 + 2^-28000.                     (1)

**Proof, including the finite truncation.** On an intersection of j≤K distinct
categories, any two different categories at the same root are incompatible,
and the probability is zero under both laws. Otherwise expand each nonzero
condition as 1 minus its zero condition. This gives at most 2^j signed terms.
Each term constrains g at some roots and f at some roots with values 0 or −ag;
it has at most j constraints per polynomial, plus at most one external factor
and parity. For either polynomial,

    log_2 W ≤ 24K+110+1 =1023 <1024,

because both q<2^24, S primes<2^16, and Q≤2^110. Lemma 1 applies in every
case. For a fixed parity pair the joint-law error is ≤3ε per expanded term;
summing the three allowed parity pairs gives ≤9·2^j ε per category
intersection. The external factor J merely contributes Q^-2 in the uniform
reference calculation.

Here is a truncation argument for an **arbitrary event h**, so no unsupported
Bonferroni sign is being presumed. For a category set I define the Boolean
Möbius coefficient

    c_I = Σ_{J⊆I} (−1)^(|I|−|J|) h(1_J),    |c_I|≤2^|I|.

Extend h to impossible indicator configurations by the same Boolean rule,
which keeps it {0,1}-valued. If T is the number of true categories, define

    P_{K−1}(x) = Σ_{|I|<K} c_I ∏_{i∈I} x_i.

For T<K this is exactly h(x), by finite inclusion-exclusion/Möbius inversion.
For T≥K,

    |h−P_{K−1}| ≤ 1 + Σ_{j<K} 2^j binom(T,j)
                ≤ (3^K+1) binom(T,K).

The last inequality uses
binom(T,j)≤binom(T,K)binom(K,j), valid because
binom(T,j)binom(T−j,K−j)=binom(T,K)binom(K,j).

Under the reference law, T is a sum of independent root-activation indicators,
with mean at most λ: at p∈S its activation probability is
(m+1)(p−1)/p²+1/p²≤(m+1)/p; at q it is 2/q−1/q²≤2/q.
Therefore E binom(T,K)≤λ^K/K!, by expanding the elementary symmetric sum and
allowing repeated choices in the Kth power. With P_2 and J included this
moment is at most (3/4)Q^-2λ^K/K!.

Compare expectations of the degree-(K−1) polynomial term by term using the
intersection error. Apply the displayed remainder bound under both laws,
and compare the Kth factorial moment using the K-intersection error. The
result is bounded by δQ^-2 plus

    9ε [ Σ_{j<K} 4^j binom(L,j)
           + (3^K+1)2^K binom(L,K) ].

Replacing L by 2^16 makes the bracket with factor 9 less than 2^2000, checked
by integer arithmetic (a very loose bound). Its error is below 2^-28000.
This proves (1), with both directions supplied by an absolute error bound. ∎

The **Q^-2 multiplying δ** is important. An absolute truncation error per
external prime ideal would be unusable when summed over all regular ideals.
No such summation of an unscaled error is hidden here: only the Fourier
error is unscaled, and there are fewer than 2^139 ideals to sum it over.

## 7. Exact two-prime local probabilities

At p∈S, a root pair has category probabilities

    Pr(H)=Pr(B_a)=α_p=(p−1)/p²,    Pr(Z)=β_p=1/p².

They are independent across its N roots in the reference law. Put

    F_p(j) = (1−β_p−jα_p)^N,
    v_p = F_p(0),
    G_p(t) = F_p(1)+F_p(t)−F_p(t+1),
    c_p = Σ_{j=0}^{m+1} (−1)^j binom(m+1,j) F_p(j).

Here v_p is the probability of no common root at p. On no Z, p blocks shift a
exactly when H occurs somewhere and B_a occurs somewhere.

G_p(t) is the probability of no Z and none of t specified shifts being
blocked: either H is absent, or all their t B-labels are absent, using the
ordinary two-event union formula. Thus G_p(0)=v_p. By *full*, finite
inclusion-exclusion over uncovered shifts,

    e_S = Σ_{t=0}^m (−1)^t binom(m,t) ∏_{p∈S} G_p(t).

The number c_p is the probability of no Z and all m+1 categories H,B_a being
present, by full inclusion-exclusion over missing categories. Hence

    c_S = ∏_{p∈S}v_p − ∏_{p∈S}(v_p−c_p),
    d_S = e_S−c_S.

These are exact, not truncated, and include no-Z at both primes. They describe
respectively E_S, C_S and E_S\C_S, where witnesses are restricted to S.
There is no uncontrolled cancellation: the code uses integer powers with
common denominators p^(2N), then exact rational operations. The q-unit factor
under the reference law is

    z_q = (1−1/q)^(2N).

For X=E,C,D let H_X=z_q·(e_S,c_S,d_S)_X. Use in Lemma 4 the Boolean event h_X
that also requires no Z at S and no q-category. Its reference probability is
exactly H_X.

## 8. Keep global coprimality in the lower bounds

Apply Lemma 4 first with no external condition. For each regular common ideal
outside S∪{q}, apply it again with that external J. By the union bound and §5,

    Pr(P_2 and h_X and some outside regular common ideal)
        ≤ ((3/4)H_X+δ)c_0 + 2^139·2^-28000.

For irregular common ideals, h_X ensures g≠0, so Lemma 2 costs at most η.
Subtracting these bad events from the finite event gives the lower bound

    L_X = (3/4)H_X(1−c_0) − δ(1+c_0) − 2^-58       (2)

for Pr(U and h_X). The last term safely covers η and the two Fourier errors:
η+2^-28000+2^139·2^-28000 < 2^-58.

In particular J_E=Pr(U∩E)≥L_E and J_C=Pr(U∩C)≥L_C. For D, h_D can still
have a prime outside S blocking *every* shift, so an additional correction is
required. Let R_out be the upper bound from §9 for this outside-prime event
on U. Then

    J_D=Pr(U∩D) ≥ L_D−R_out.                       (3)

This subtraction is the only extra loss for C outside S. It does not subtract
the probability of any outside scalar collision, which would be far too large.

Notice why simply subtracting Pr(U^c) from a small local event would fail,
especially for m=9. The relative external-ideal estimate in (1) supplies the
small *event-weighted* coprimality loss instead.

## 9. Regular witnesses; upper bounds for E, C, and D

On U, a regular prime p witnessing failure at shift a has an ideal P_0 with
g=0 and a different ideal P_a with f+ag=0. If one p witnesses t distinct
shifts, choose one P_0 for the whole block. Their P_a are all distinct from
P_0 and from each other: otherwise subtracting two equations gives
(a−a')g=0; since 0<|a−a'|≤8<p this would give a common ideal of f and g.
Thus a block of t labelled shifts costs at most (r)_{t+1} ordered ideal choices.

For any assignment of blocks to distinct regular primes, impose g at each
P_0 first, then f at each P_a. For each allowed parity pair the sizes are

    W_g = 2∏Q_p,       W_f = 2∏Q_p^(t_p),
    max(W_g,W_f) ≤ 2^991.

Lemma 1 and the joint law imply, after summing the three parity pairs, a bound

    (3/4)(1+2^-100) ∏ Q_p^(-t_p−1).

Indeed each relative one-polynomial error is at most 2^(991−30000), and
(1+2^-29009)²<1+2^-100. This bound applies to the original unconditional
Gaussian draw; the remaining conditions of U were only dropped to obtain
an upper bound. Summing assignments by a union bound is safe even though
some pairs have many witnesses.

Let F=1+2^-100 and use formal exponential generating functions through degree m:

    A(x) = ∏_{p∈P} (1+Σ_{t=1}^m w_{p,t} x^t/t!),
    W(x) = Σ_{t=1}^m s_t x^t/t!,
    B(x) = exp(W(x)).

The true omitted-prime product is coefficientwise bounded by B(x), since all
coefficients are nonnegative and 1+v≤exp(v) coefficientwise. This can also
be proved first for finite products and then by monotone limits; the tail sums
s_t are finite. Counting labels yields

    J_E ≤ U_E^w := (3/4)F m![x^m]A(x)B(x) + mη.    (4)

If an irregular prime is needed, it witnesses some one shift; a union over
m shifts and Lemma 2 supplies mη.

For C, one prime must block all shifts. Thus

    J_C ≤ U_C^w := (3/4)F(Σ_{p∈P}w_{p,m}+s_m)+η.  (5)

For the irregular part it suffices to use the fixed shift a=0. Likewise

    R_out := (3/4)F(Σ_{p∈P\S}w_{p,m}+s_m)+η       (6)

bounds C caused by a prime outside S on U, as used in (3).

A better upper bound on C retains the exact S model. On U, C either is
witnessed in S or outside S; in the first case h_C holds. Lemma 4 gives

    J_C ≤ U_C^loc := (3/4)H_C+δ+2^-200+R_out.       (7)

Here 2^-200 safely enlarges 2^-28000. We use U_C=min(U_C^w,U_C^loc).

**Multi-prime upper bound for the additional certificates.** On U∩D, a
regular witness assignment cannot consist of a single block, because a
single prime blocking every shift would imply C. Remove just the one-block
terms from the positive assignment expansion, not an arbitrary upper bound
from another upper bound. With A_1(x)=Σ_{p∈P}Σ_t w_{p,t}x^t/t!, a valid
coefficient majorant for assignments with at least two distinct primes is

    (A−1−A_1) + (B−1−W) + (A−1)(B−1).             (8)

The first term has multiple listed primes; the second has multiple omitted
primes (the exponential allows extra repetitions and is still an upper
bound after removing its linear-in-W term); the third has primes from both.
Let V_m be m! times its x^m coefficient. Then

    J_D ≤ U_D^multi := (3/4)F V_m + mη.             (9)

Also J_D=J_E−J_C≤U_E^w−L_C. We set

    U_D = min(U_D^multi, U_E^w−L_C),
    U_E = min(U_E^w, U_C+U_D),

using the disjoint identity E=C ⊔ D. Formula (8) is not a use of
U_E^w−U_C^w as a probability bound; such a subtraction of two unrelated
upper bounds would in general be invalid.

## 10. Final inequalities and arithmetic implementation

All the lower numerators in this calculation are positive, as asserted by
exact rational comparisons. Using Lemma 3 and (2)–(9), the final enclosures are

    L_E/u_+ ≤ Pr(E|U) ≤ U_E/u_-,
    L_C/u_+ ≤ Pr(C|U) ≤ U_C/u_-,
    (L_D−R_out)/u_+ ≤ Pr(D|U) ≤ U_D/u_-.

The directions follow from positive numerators and 0<u_-≤Pr(U)≤u_+.
No conditional uniformity or independence statement is used here.

### Directed coefficient arithmetic

The finite primes are enumerated by an independently written Eratosthenes
sieve on k with p=1+4096k≤10^9. First sieve all integers through sqrt(10^9).
For each odd prime ℓ in that list, cross out k≡−4096^-1 modulo ℓ, except when
1+4096k=ℓ itself. Every composite candidate has a prime divisor no larger
than sqrt(10^9), so this is a proof-complete primality enumeration, not a
probable-prime test. It yields 24,732 primes; `split_primes.txt` records all
of them. Both q are present; the first two are S.

Let Z_*=2^160. Each finite w_{p,t} is rounded upward to an integer
wbar_{p,t}=ceil(Z_* w_{p,t}). Maintain integers e_0=Z_* and e_j=0 initially.
For each p, in descending m update

    e_m += ceil( Σ_{t=1}^m binom(m,t)e_{m−t} wbar_{p,t}/Z_* ).

Descending order uses the previous-prime coefficients. Every operation is
monotone and upward; induction gives e_m/Z_*≥m![x^m]A(x).
Let sbar_t=ceil(Z_*s_t). For the exponential use b_0=Z_* and

    b_m = ceil( Σ_{t=1}^m binom(m−1,t−1)b_{m−t}sbar_t/Z_* ).

This is the derivative identity B'=W'B, and again induction proves the upper
bound. Formula (4) uses Σ_t binom(m,t)e_t b_{m−t}/Z_*².

To evaluate (8), keep a_m=Σ_{p∈P}wbar_{p,m}. The differences
(e_m−a_m)/Z_* and (b_m−sbar_m)/Z_* are valid upper bounds for the respective
multi-block coefficients, because in each positive recurrence the single-
block term is added *exactly as that same integer*. Removing it leaves a
sum of upward-rounded nonnegative multi-block terms. This invariant is why
the subtraction remains valid despite directed rounding. Add the cross term
Σ_{t=1}^{m−1}binom(m,t)e_t b_{m−t}/Z_*².

All remaining operations, including the local powers, z_q, λ, δ, c_0,
conditioning, and divisions, use Python integers and `fractions.Fraction`.
No floating-point value participates in an endpoint. `results.json` prints
lower values by integer floor and upper values by integer ceiling; the
scientific-format table in §1 rounds those outward again with Decimal.
The script contains assertions for the small-prime order range, Gaussian
constants, injectivity constant, Fourier accumulation, all denominator
positivity checks, and all six final lower/upper orderings.

For reference, the largest finite-event error occurs for m=9:

    δ(q=16760833) < 2.978191e-14,
    δ(q=8380417)  < 2.990982e-14.

For m=3 it is below 2.29e-29 and for m=5 below 1.1170e-22. These displayed
bounds are rounded upward. All truncation errors are included in the endpoints,
not just printed as numerical diagnostics.

## 11. Independent numerical sanity check and its power

The main exact local computation uses signed inclusion-exclusion. A second
algorithm uses only **nonnegative Markov transitions**, with outward-rounded
integers at denominator 2^160, and checks the entire finite model at S rather
than sampling rare events.

Conditional on no Z at a root, each of H,B_a has probability 1/(p+1), since
α_p/(1−β_p)=1/(p+1). Track (h,k), where h∈{0,1} says whether H has appeared
and k∈{0,…,m} is the number of different B-labels seen. From (h,k), the
probability of a new B-label is (m−k)/(p+1), the probability of newly seeing
H is (1−h)/(p+1), and the remaining probability stays put. Iterate N=2048
steps. For the effective blocked-label count, all h=0 states contribute to
count 0, while h=1 states contribute their k.

At the two primes, conditional on blocked-set sizes i,j, exchangeability
makes the probability their union covers all m labels equal to

    binom(i,m−j)/binom(m,j)  if i+j≥m, and 0 otherwise.

Terms with i=m or j=m belong to C_S; the remaining covering terms belong to
D_S. Summing these nonnegative products, then multiplying by v_12289 v_40961,
produces a directed enclosure for e_S,c_S,d_S. Each contains the independent
exact rational inclusion-exclusion value. All nine interval widths are less
than 10^-40 (the largest is below 3.2·10^-45).

Approximate local values, **only as an orientation to that finite uniform model**:

| m | e_S | c_S | d_S |
|---:|---:|---:|---:|
| 3 | 5.8679354140487e-4 | 5.5945164248014e-4 | 2.7341898924735e-5 |
| 5 | 1.4467580449167e-5 | 1.3014236311305e-5 | 1.4533441378615e-6 |
| 9 | 9.7646169879199e-9 | 7.1291577596484e-9 | 2.6354592282716e-9 |

These do not include parity, q-units, or other primes. They are not substituted
for conditional Gaussian-law probabilities. Their connection to the law is
only through the proved transfer and tail bounds above.

**Power / limits of this check.** There is no Monte Carlo standard error or
rare-event detection threshold: the full two-prime state distribution is
enclosed, so even its 10^-9 probabilities are resolved to absolute error
below 10^-40. This checks the local combinatorics and cancellation-sensitive
arithmetic by a different algorithm. It is not a full-law simulation, not an
independent human review, and does not experimentally validate the analytic
Fourier or global-tail lemmas. Both algorithms were written in this pass and
share N, S, m, and standard-library rational/integer arithmetic.

## 12. What was reused, what was verified, and sources consulted

Only these pinned repository files were opened as source content:

1. [`docs/short-shifts.md`](https://github.com/ngzhengyu9797/shifted-norms/blob/9917e68d0697fbd77746a21d2d7c385cca7d7511/docs/short-shifts.md):
   regular witness grouping, parity handling, regular/irregular split, and
   wheel tail. Their proofs were checked and are reproduced above. The upper
   event counting is reused, then refined for C and D. No numerical output
   from that file is treated as a theorem or used as an endpoint input.
2. [`docs/math-note.md`](https://github.com/ngzhengyu9797/shifted-norms/blob/9917e68d0697fbd77746a21d2d7c385cca7d7511/docs/math-note.md):
   §3.1's Fourier/determinant idea and §3.4's point-mass and large-prime-block
   ideas are relied on after rederivation in §§3–4 here. The first-zero
   Bonferroni comparison in its §§3.2–3.3 and its earlier conditional scalar
   intervals are **not relied on or certified by this pass**. Its N-shift
   stopping theorem and example fixtures are also unnecessary to this proof.
3. [`experiments/bounds/shifts_bound.py`](https://github.com/ngzhengyu9797/shifted-norms/blob/9917e68d0697fbd77746a21d2d7c385cca7d7511/experiments/bounds/shifts_bound.py):
   read to inspect the earlier coefficient calculation. Its positive
   recurrences and tail formulas agree with the checked derivations above.
   It was not run or imported; new code computes all present endpoints at
   denominator 2^160 instead of relying on its output.
4. [`docs/sources.md`](https://github.com/ngzhengyu9797/shifted-norms/blob/9917e68d0697fbd77746a21d2d7c385cca7d7511/docs/sources.md):
   consulted for the stated context and source leads. No linked outside
   repository, archive, paper, ERH manuscript, or proposed answer was opened.

No external literature was needed or consulted in this pass. The standard
facts used (CRT, finite-field Frobenius factorization, Smith normal form,
Hadamard, Fourier inversion, Poisson summation for Schwartz functions, and
Gaussian Chernoff) have their applicable hypotheses and deductions supplied
above. This is not a literature survey or a priority assessment.

The repository's permitted upper bounds were an early hint; the local lower
bounds were not present there. The separate 24,732-prime sieve and independent
local DP check are reproducibility checks, not claims of independent authorship
of the reused ideas. Nothing from the prohibited locations entered the pass.

## 13. Scope and non-claims

These results cover only fixed, prechosen A={−b,…,b}, b=1,2,4, the two stated
q, and independently rounded centered *real* Gaussian coefficients with the
exact σ in the question. They concern the ideal proposal law conditioned on U.
The endpoints bound probability/expectation, not the runtime, cost, feasibility,
or quality of a combined certificate implementation.

They do **not** cover Gram–Schmidt or any joint-norm rejection filter; binary64
sampling or a pseudorandom generator; finite seeds; setup certification;
post-selection of A; a population conditioned on already failing another test;
or actual accepted-key distributions. No claim about security, novelty,
deployment, parameter adequacy, forward secrecy, hardness, or reductions is
made. No simulation of the full ideal Gaussian law was performed. These are
human-readable mathematical proofs and exact executable arithmetic, not a
formal proof-assistant certification.

The enclosures are intentionally conservative. In particular the two-prime
lower bounds do not try to capture every way different rational primes can
cover the shift list. The gap between lower and upper endpoints is a bound
width, not evidence of sampler variability.

## 14. Reproduction, commands, and freeze

Environment observed: Linux, Python 3.10.12. No third-party Python packages
are required. The relevant operations are recorded in `COMMANDS.md`.
To recompute from this bundle in an ordinary directory:

```text
python3 calculate.py > run.log 2>&1
python3 write_report.py
sha256sum -c SHA256SUMS
```

The last command checks the frozen originals; if a platform renders outputs
differently, compare before replacing the originals. `calculate.py` writes
`results.json`, `split_primes.txt`, and its stdout; `write_report.py` combines
the results with `proof.md` to write this document. Assertions fail closed.
The scripts do not read the repository, network, PRs, or other branches.

The frozen ZIP includes this Markdown, both scripts, proof text, all numerical
outputs, the finite prime list, the command record, and `SHA256SUMS`. The
manifest hashes every payload file except itself. The ZIP is the first-pass
artifact to compare against any proposed derivation supplied later. Work stops
after delivering it; no later derivation has been searched for.
