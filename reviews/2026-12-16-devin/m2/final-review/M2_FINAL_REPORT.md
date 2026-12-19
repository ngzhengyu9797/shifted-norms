# M2 — Independent review of local orders, shifted norms and family 385

## Executive verdict

**The supplied elementary local-order, exact-index, termination and pre-filter probability claims withstand this review.** Their numerical outputs reproduce. No reviewed family-385 theorem supplies a stronger shifted-norm index or refusal-probability bound under the stated sampling assumptions. The projective-line connection is real, but a second-order contribution at one place is not the same as a square factor of an integer norm.

A second-pass refinement proved below improves the supplied bound:

| Ideal rounded-normal proposal | Supplied upper bound for \(\Pr(B\mid U\cap S)\) | Refined upper bound |
|---|---:|---:|
| \(q=16760833\) | 0.002972452540 | **0.002470331326** |
| \(q=8380417\) | 0.002973543004 | **0.002470935355** |

Thus the refined upper percentage is **0.2471% for either modulus**, conditional on exactly the events defined below, **before the Gram–Schmidt filter**. This is an improvement over the supplied numerical enclosure, not a novelty claim. It uses elementary truncated counting, not Beal or a spectral-height theorem.

All 224 nonzero local valuations in the 104 recorded pair/prime incidences are exactly one. The exceptional scalar gcd \(12289^2\) arises from two distinct simple places on each side, with disjoint sides. The 103 inputs are selected public fixtures, not a random sample for estimating these probabilities.

**Limits:** I did not rebuild Lean, certify its transitive dependency closure, verify the complete proofs of all four manuscripts, or rerun every exhaustive search in those manuscripts. I did read substantive theorem/proof/local/computational sections of all four, as documented in the reading log. No quantitative claim for the GS-filtered distribution is proved.

## 1. Scope, evidence and independence

Sources:

- [shifted-norms baseline 9917e68](https://github.com/ngzhengyu9797/shifted-norms/tree/9917e68d0697fbd77746a21d2d7c385cca7d7511).
- [Governing brief](https://github.com/ngzhengyu9797/shifted-norms/blob/c076e5db8606ca1b9023f55e994751162f4a8aa1/research/REVIEW_BRIEF.md), research pin **c076e5db8606ca1b9023f55e994751162f4a8aa1**.
- [OpenAI/math pin d8a83e9](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676).

**P** means an ordinary mathematical proof/check given here; **N** means an exact or numerical computation reproduced here; **T** means an external theorem, source statement or provenance assertion not independently certified; **O** means an unresolved obligation. P does not mean machine-formalized. N alone does not validate a probability model or an analytic inequality.

Only the brief was read from the research branch before the first-pass freeze. Parts A, B, D and E were included in that freeze. Neither `research/local-orders/`, `research/prior-audit/`, `reviews/` nor PR #1 was opened beforehand. The first-pass report and reproducibility ZIP were attached before the second pass. The baseline was read, so independence is from Astra's new answers, not from the baseline's published arguments.

Frozen report SHA-256:

`a79085ded7e25df76e7494a51ee6b590125e7b93359e3cee5a65337b34bf7e97`

Frozen ZIP SHA-256:

`519f8d541936fc604120a57a6ca525e9544e3c54a837542ea601137f5e13bc4b`

The frozen files remain unchanged. The appendix reproduces the first-pass text verbatim; this final evaluation governs where it refines or qualifies that historical text. Research work, downloads and disposable replays were outside the original checkout. No original repository source edits, commits, pushes, PRs, tags, workflow, generator or parameter changes were made. Both hardness assumptions remain symbolic; no security, deployment, priority or adoption conclusion is drawn.

### Probability space

\(R=\mathbb Z[X]/(X^{2048}+1)\), \(N=2048\). Each of the \(2N\) coefficients is independently rounded from a real centered normal of standard deviation \(1.17\sqrt{q/4096}\). This is **not** a statement that a NumPy/binary64 implementation has exactly that law.

\(D=\gcd(n(f),n(g))\). The event \(U\) means that both inputs are units modulo \(q\) and \((f,g)=R\). The event \(S\) means that some completely split prime \(p\equiv1\pmod{4096}\) satisfies \(p^2\mid D\). The event \(B\) means that at some **such square-producing split prime**, at least one individual place has order at least two on one side. It is not the event of a deep zero at any prime whatsoever.

## 2. Claim-by-claim disposition

| Claim | Verdict and evidence |
|---|---|
| Supplied local root classifications, 103 pairs / 104 incidences / 224 local orders | **Confirmed P/N.** Independent full norms, gcd factorization, all roots and Hensel lifts agree. |
| Character bound for every nonzero integral ideal, including prime powers, index at most \(2^{2048}\) | **Confirmed P.** The ideal-inclusion proof is valid; no squarefree denominator assumption is needed. |
| Uniform CRT comparisons of finitely specified joint events | **Confirmed P**, within the per-input index budget. Does not imply full-residue or cross-prime independence of samples. |
| Supplied \(b_+\), \(s_-\), and ratio below 0.003 | **Confirmed P/N** with audited exceptional-prime bounds. A sharper denominator is supplied in §5. |
| Supplied deep combined-blocker bounds for 3, 5 and 9 shifts | **Confirmed P/N.** These bound a subset of combined failures, not all failures. |
| Spectral first-layer optimization and elementary comparison in paper-comparison.md | **Confirmed P/N conditional on T** for the cited global spectral inequality. This particular test is weaker than the elementary estimate. |
| All family-385 results follow from the Lean proof | **Rejected as an interpretation.** The release explicitly excludes the other three papers' main results. |
| Exact scaled solve terminates, with one rounding per nontrivial tower degree | **Confirmed P/N.** All-zero inputs excluded; arbitrary unbounded external shift iterators are outside the claim. |
| Exposed integer coefficient bound and 217,138-bit example | **Confirmed P/N** for normalized scalar Bézout coefficients; not a runtime or internal-library-memory bound. |
| Shift-list iff residue-coverage criterion, including nonsplit primes and multiplicities | **Confirmed P/N.** The second CRT step in necessity is essential. |
| Two-sided short-shift and incremental combined-certificate enclosures | **Confirmed P/N**, for the stated ideal pre-filter law and exact scalar predicates. |
| Four additional plus-sign certificate successes; no selected pair needs both signs combined | **Confirmed N.** Full sign data regenerated byte for byte. |
| Twelve original-Karatsuba shifted solves and four full-adjugate solves | **Confirmed N by fresh execution**, not merely by comparing saved logs. All non-timing fields match. |
| Transfer of any reported percentage to the GS-filtered law | **Not established O.** An acceptance/correlation comparison is missing. |
| Exhaustive exclusion of every possible spectral metric/profile improvement | **Not established O.** Specific families were tested; no general impossibility theorem is claimed. |
| Previously published monomial hitting set and CRT shear combination | **Confirmed source/proof comparison P/T.** The cited PDF hash matches; authorship and priority were not established. |

## 3. Local arithmetic and the arbitrary-ideal comparison

### 3.1 Local orders, not aggregate norm exponents — P/N

At a split prime, \(R\otimes\mathbb Z_p\cong\prod_{P\mid p}\mathbb Z_p\), with components obtained by Hensel-lifting the simple roots of \(X^{2048}+1\). Thus

\[
v_p(n(h))=\sum_{P\mid p}v_P(h),\qquad
v_p(N(f,g))=\sum_{P\mid p}\min(v_P(f),v_P(g)).
\]

The scalar gcd instead has exponent \(\min(\sum_Pv_P(f),\sum_Pv_P(g))\). The minimum and sum cannot be interchanged.

For seed 2026121822, position 29, \(p=12289\), the four roots are 1437, 6851 on \(f\) and 1495, 7808 on \(g\). Their nonzero next digits are 1899, 6791 and 3726, 76 respectively. Each individual order is one. The sums on both sides equal two, but the ideal minimum is zero everywhere. Neither \(f+g\) nor \(f-g\) has a zero over this prime.

Independent replay recomputed **both entire integer norms**, their gcd, all prime factors of that gcd, and each of those factors' valuation in each norm. It did **not** factor the remaining huge norm cofactors. Supplied `root_check.py` by itself only checks the recorded gcd factors; the independent norm computation closes that limited omission for these fixtures. All roots were tested, and all vanishing roots were lifted until nonzero; for these records, modulus \(p^2\) suffices.

### 3.2 Proof of the character bound — P

For a nontrivial character of \(R/J\), choose a centered coefficient frequency \(z/L\), with integral nonzero polynomial \(z\) and common positive denominator \(L\). Let \(z^*=z(X^{-1})\). Annihilation of \(J\), applied to every signed rotation of each \(a\in J\), gives

\[
z^*J\subseteq LR.
\]

Indeed every coefficient of \(z^*a\) is one of those coefficient-pairings, up to sign. Since the cyclotomic polynomial is irreducible, multiplication by \(z\ne0\) is injective. Taking ideal indices and then Hadamard on its signed-rotation multiplication matrix yields

\[
L^N\le n(z)[R:J]\le\|z\|_2^N W,
\qquad \|z/L\|_2^2\ge W^{-2/N}.
\]

At \(W\le2^{2048}\), this is at least \(1/4\). This proof covers ramified parity ideals, arbitrary nonzero integral ideals and mixed prime powers; it does not extend the same constant to arbitrary bases/number fields without further work.

For a rounded Gaussian coefficient, Poisson summation gives Gaussian terms times sinc factors. For centered \(|t|\le1/2\), isolate the nearest two terms and bound the remaining decreasing Gaussian tails:

\[
|\phi(t)|\le3e^{-2\pi^2\sigma^2t^2}.
\]

Therefore any nontrivial coefficient-product character has modulus at most

\[
3^{2048}e^{-2\pi^2 52^2/4}<2^{-15000}.
\]

Fourier inversion **averages**, rather than sums without normalization, these errors. A prescribed residue differs from \(1/W\) by less than \(2^{-15000}\). Its relative error is below \(2^{-12952}\). Independence of the two inputs, followed by summing nonnegative event masses, gives relative error below \(2^{-12950}\) for events on such a quotient **per input**. Using \(\delta=2^{-100}\) in the supplied square calculation is amply conservative.

This does not give uniformity on \(R/pR\) for a large split prime: that quotient has index \(p^{2048}\), far outside the budget. Every accepted joint probability argument uses only a small selected set of places, or a truncated signed expansion whose individual terms fit the budget.

## 4. Audit of every analytic stage in local-orders.md

The list below covers §§1–5 of the supplied note. Its last section is a review checklist, not an additional inequality.

| Stage | Independent check |
|---|---|
| Distribution and conditioning | \(B\subseteq S\); only pre-filter ideal law; \(q\)-unit condition excludes zero inputs and all blockers at \(q\). |
| Ideal-norm/Hadamard inequalities | Established in §3.2 above, including prime powers. |
| Fourier exponent and relative comparison | \(\sigma>52\) for both moduli; absolute and relative exponents consistent. |
| Square witness numerator | On \(U\), opposite-side places are disjoint. One deep place on the chosen side and either one deep or two simple opposite places give exactly the overcount \(2N((N-1)+\binom{N-1}{2})p^{-4}\). |
| Parity factor | The unique place over 2 excludes only the pair of even residues. \(\alpha=3/4\) is charged in the **joint uniform comparison**, not multiplied into an already conditioned probability. |
| Split-prime sum | 42 primes through \(10^6\) independently enumerated. For \(K=\lfloor(10^6-1)/4096\rfloor\), the tail \(1/(4096^j(j-1)K^{j-1})\) is a decreasing-integral majorant after dropping primality. |
| Lower-bound assignment mass | Choose two roots on each side, disjoint. Mandatory zeros plus parity have mass \(\alpha/p_0^4\). |
| Additional zeros and deeper selected zeros | Costs \(2(N-2)/p_0\) and \(4/p_0\) sum to \(2N/p_0\). Extra order means a condition modulo \(P^2\), costing an additional factor \(1/p_0\); no derivative-root multiplicity is substituted. |
| \(q\)-unit and common-ideal losses | Costs \(2N/q\) and \(1/(8N)+A\), with \(A<1.6\cdot10^{-7}\), are valid overcounts. Independently calculated \(A=1.59237099090708\cdot10^{-7}\) approximately. |
| Joint ideal budgets | Each subtracted event uses at most the stated \(2p_0^3 2^{110}\), far below \(2^{2048}\). |
| Disjointness | Once all extra zeros are excluded, the two zero-root sets recover the assignment uniquely. Disjointness is not asserted for the mandatory-zero events alone. |
| Irregular loss | Removed **once from the union**, after requiring \(q\)-units; not once per assignment. The absolute \(2^{-59}\) reserve is justified below. |
| Ratio | Positive numerator upper divided by positive denominator lower, with adverse relative errors in each direction. No unconditional denominator is substituted. |
| Deep combined blocker | \(m+1\) distinct labels, one squared place, cost \(p^{-(m+2)}\); choices bounded by \((m+1)(N)_{m+1}\). Per-input index \(2p^{m+1}\) obeys \(1+110(m+1)\le2048\) for \(m=3,5,9\). Irregular blockers are covered by shift zero. |

The arithmetic reproduces byte for byte, including directed endpoints. The upper joint deep-square probability is \(2.85643319\cdot10^{-7}\), rounded upward. The supplied lower joint square probabilities are 0.000096096847687 and 0.000096061606857, rounded downward. Their ratio bounds appear in the executive table.

The supplied conditional bounds for a **deep split prime blocking an entire centered list**, given \(U\), are:

| \(m\) | Upper probability |
|---:|---:|
| 3 | 0.00000025144052569332 |
| 5 | 0.00000001039957576460 |
| 9 | 0.00000000001317165811 |

These are not estimates of the whole combined-failure event, and they do not justify ignoring prime powers in an exact certificate.

### Exceptional-prime coverage — P

The tail proof is shared by the local-order and prior-audit notes; I checked it independently rather than leaving it as an unexamined citation.

1. For \(p\le2^{128}\), \(d_p\le8\), \(Q=p^{d_p}>2^{110}\), at most \(2^{128}N^2\) place pairs each cost \((1/Q+2^{-15000})^2\), totaling less than \(2^{-69}\). A shift's target can depend on the fixed other input; the marginal bound is uniform in that target.
2. For \(d_p\ge16\), the first \(d_p\) coefficients span the residue field. A scalar residue class costs at most \(1/p+1/(\sigma\sqrt{2\pi})\). In the ranges \(p\ge2^{14}\), \(64\le p<2^{14}\), and odd \(p<64\), the bounds are respectively \(1/128,1/32,1/2\); the last range has \(d_p\ge64\). Summing both-input constraints and all place pairs gives at most \(2^{-74}+2^{-124}+2^{-100}\).
3. For \(p>2^{128}\), fix the nonzero \(g\). Except with probability below \(2^{-120}\), its coefficients are at most 1024 in magnitude. The normal-tail calculation remains valid with the half-unit rounding boundary. Hadamard gives \(n(g)<2^{16N}\), hence at most 256 such prime divisors. In a chosen place, evaluation of the 16 coefficients at exponents \(jN/16\) is injective on blocks of 64 values: a collision would have nonzero degree-16 cyclotomic norm at most \(252^{16}<2^{128}\) divisible by \(p\). The sum of block maxima is below \(1/32\) per coordinate, so the union costs at most \(256N2^{-80}=2^{-61}\), plus the exceptional draw.

Their sum is below \(2^{-59}\). Parity, \(q\), nonsplit primes, high-degree residue fields and arbitrarily large primes are all accounted for. There is no unproved interchange of an infinite product with the actual sampling law.

## 5. A genuinely stronger enclosure from a threshold-two denominator — P/N

This is a **second-pass extension**, not a frozen independent discovery. It adapts the supplied truncated-coverage method to the denominator of the square event.

At \(p_0=12289\), label a component \(F\) if \(f=0,g\ne0\), and \(G\) if \(g=0,f\ne0\). Each label has uniform mass

\[
x=(p_0-1)/p_0^2.
\]

Let \(H\) mean at least two occurrences of each label. Then \(U\cap H\subseteq U\cap S\), regardless of any higher orders. For counts \(c_F,c_G\), define

\[
T_J=\sum_{\substack{k,l\ge2\\k+l\le4+J}}
(-1)^{k+l-4}(k-1)(l-1)\binom{c_F}{k}\binom{c_G}{l}.
\]

**Pointwise truncation proof.** Order the components. Propose the first two occurrences of each label. For each proposal, forbid any other occurrence before its second proposed occurrence. Ordinary Bonferroni over these forbidden occurrences gives an upper bound at even truncation order and a lower bound at odd order. A marked \(k\)-subset for one label has \(k-1\) possible choices of its first proposed occurrence; its last marked element is the second proposed occurrence. Thus the coefficient is exactly \(k-1\), and similarly \(l-1\). Summing proposals proves

\[
T_9\le\mathbf1_H\le T_8,
\]

with \(T_8\ge0\). This is a proof, not an independence assumption about the Gaussian sample.

Under the uniform comparison law, for \(n\) components,

\[
t_J(n)=\sum_{j=0}^J(-1)^j\binom n{4+j}x^{4+j}
\sum_{k=2}^{2+j}\binom{4+j}k(k-1)(3+j-k).
\]

Put \(l=t_9(N)\), \(u=t_8(N)\). Exact rational computation verifies \(t_8(N-1)\le u\). It also independently verifies the enclosure against the closed form

\[
1-2[(1-x)^N+Nx(1-x)^{N-1}]
 +(1-2x)^N+2Nx(1-2x)^{N-1}
 +N(N-1)x^2(1-2x)^{N-2}.
\]

The exact comparison probability is approximately 0.00015421986938501776. The truncation gap is less than \(2.613\cdot10^{-15}\).

Retain allowed parity. Subtract \(q\)-unit failures and all common regular ideals. For a common ideal at \(p_0\), the forced \((0,0)\) component has neither label; the checked \(N-1\) upper bound gives the same loss estimate. For other primes, CRT factors the uniform **individual terms**. With

\[
\lambda_q=2N/q+1/(8N)+A,\qquad \epsilon=2^{-58},
\]

we obtain

\[
\Pr(U\cap S)\ge\Pr(U\cap H)
 \ge \tfrac34(l-\lambda_q u)-\epsilon.
\]

Each truncated term touches at most 13 components at \(p_0\); an extra common ideal costs at most 110 bits and parity one. The per-input index is far below \(2^{2048}\). The relative Fourier errors remain negligible even after the regular-prime union; the exceptional tail fits inside \(\epsilon\). The subtraction direction is safe: \(l\) is lower, \(u\) upper, and \(\lambda_q\ge0\).

| \(q\) | Refined joint denominator lower bound | Supplied \(b_+\) divided by that denominator |
|---|---:|---:|
| 16760833 | 0.000115629557891 | 0.002470331326 |
| 8380417 | 0.000115601291791 | 0.002470935355 |

All displayed bounds are directed outward by integer division of exact Fractions. `second-pass/scripts/refined_square_bound.py` also tests 9,610 small count/truncation combinations and the exact uniform closed form. Those tests support, but do not replace, the pointwise proof above.

This is stronger than the supplied 0.30% bound and the frozen first-pass 0.9415% bound for **the same event and law**. It is not a sharper estimate of the filtered generator and does not depend on the global mathematics release.

## 6. Family-385 relevance and paper-comparison.md

### 6.1 Exact scope and theorem references

The links below lead to the pinned manuscripts; theorem numbers are from their PDF editions.

| Manuscript | Relevant results read | Disposition for shifted norms |
|---|---|---|
| [Beal and primes of order three](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf) | Theorems 1.1–1.3; Lemma 2.1; Lemma 4.1; local rates in §5.1; height combinations in §7 | **T** globally; one finite step reproduced **N**. Perfect powers/fullness and additive equations are absent here. |
| [Powerful progressions](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf) | Theorems 1.1–1.2, 3.5, 15.3–15.4; Proposition 16.1; Lemma 16.3; §16 exact arithmetic | **T** globally. Norms of an arithmetic progression need not form an arithmetic progression; quadratic ideal searches do not directly solve this degree-2048 problem. |
| [Adelic comparison and tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf) | Theorem 1.3 and §2.1 proof; Theorem 13.7 polynomial-window increments; Theorem 15.5 Witt jets | **T** globally. Matrix specialization is weaker than Hadamard by \(\tfrac12\log2048=3.812309493\). Fresh-ring-variable capacities are not coefficient probabilities. |
| [Absolute spectral heights](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf) | Theorems 1.1, 2.1, 3.1, 3.3; Lemmas 2.2, 2.4; Corollary 3.5 | **P conditional on T** for the specialization. Local higher orders are relevant, but the checked first-layer test is dominated by an elementary inequality. |

**Explicit obstructions P:** \(n(1+1)=2^{2048}\ne n(1)+n(1)=2\); hence a ring equation cannot be passed through the norm as an additive equation. For \(f=2,g=1\), the three shifted norms are \(1,2^{2048},3^{2048}\), not an arithmetic progression. A square factor of a norm is neither a perfect-power representation nor fullness at every prime. The Eisenstein theorem's field is not \(\mathbb Q(\zeta_{4096})\).

The matrix inequality is valid only after checking integrality, rank and the Frobenius-norm normalization. For multiplication by nonzero \(h\), \(\|M_h\|_F=\sqrt N\|h\|_2\). Its small-scale limit gives \(\log n(h)/N\le\log\|h\|_2+\tfrac12\log N\), versus Hadamard's \(\log n(h)/N\le\log\|h\|_2\). Normalizing away \(\sqrt N\) without paying finite-place costs is invalid.

**Lean T/N:** source inspection confirms the documented top-level scope is Beal and its Fermat consequence. Comparator files have target placeholders, whereas the OAI solution modules contain the proofs. The 655-file Beal subtree (98,128 lines) has no textual match for sorry, explicit axioms, native_decide, extern or implemented_by in the searches run. This is **not** a kernel build or a dependency-closed axiom audit. The Lean spectral interface used internally is not a declaration that every companion-paper theorem is formalized.

### 6.2 Audit of the direct spectral test — P, conditional on T

Use \(P=[g:-f]\); locally divide out the common ideal minimum. The rational targets \([1:a]\) correspond to \(f+ag\), and infinity to \(g\). This is exactly the local normalization used in the index proof.

At an odd unramified place, \(t=p^m u\), \(u\) a unit. The first coefficient satisfies \(\partial t=mp^{m-1}u+p^m\partial u\), with \(\partial u\) integral. Thus the clipped second-layer parameter is zero when \(m=1\), and \(\log p\) when \(m=2\). Lemma 2.4 gives

\[
I_1(x)=\min(x/2,c-x/2),\qquad I_2(x)=\min(x,d,2c-x).
\]

For \([1,2)\), order one, standard metric and a flag charge \(S\ge0\), explicit piecewise integration gives

\[
2\max_{w\ge0}\left\{\int_1^2 I_1(uw)\,du/u^2-Sw\right\}
 =c\max(0,\sqrt2e^{-S}-1).
\]

The three derivative pieces and breakpoints agree with the supplied calculation. For a nonzero integer target, \(S=\log\sqrt{1+a^2}\ge\tfrac12\log2\), so only zero and infinity contribute. Product formula and the infinite-place inequality \(1+|x|^2\ge2|x|\) yield

\[
\sum_vn_v|\nu_v(x)|\le2h-\log2,\quad h\ge\tfrac12\log2.
\]

The order-one constant is one quarter of the two-layer constant, because the relevant archimedean terms are quadratic in the order; no prime-power contact occurs inside this interval. Direct substitution gives

\[
K_+(2)=-0.858899333395590\ldots,\quad
K_-(2)=-1.19869740698638\ldots.
\]

The minus sign needs a totally real point; it is **not** generally available merely because the ambient field is CM. The supplied dominance proof is nevertheless valid: even the smaller constant is greater than \(-1.2\), and for every allowed \(h\),

\[
(\sqrt2-1)(2h-\log2)<h-0.30<h+K_\varepsilon(2)/4.
\]

At the left endpoint the first inequality is strict and its left-hand slope \(2(\sqrt2-1)\) is below one. Thus the elementary bound is strictly stronger for precisely this tested quantity.

### 6.3 Other metrics, intervals and orders — P/N/O

The first-pass derivation of Corollary 3.5's two-layer specialization uses \(n_v=[K_v:\mathbb Q_p]/2048\). A split place has weight \(1/2048\), not one. A double order contributes \(\log(12289)/2048\approx0.00459788077748\). Every observed simple place contributes zero. The energy upper bound for the square fixture gives \(\log22716449-0.8588\approx16.07979985\), so this route does not isolate rare double places usefully. One must also retain, or separately control, any negative ramified-place contribution; it cannot silently be dropped.

**Additional hypothesis check P:** on \(U\cap S\), \(f/g\) is automatically nonrational. If \(f/g=a/b\in\mathbb Q\) in lowest terms, integer Bézout gives \(f=ah,g=bh\) with \(h\in R\); \((f,g)=R\) forces \(h\) to be a unit. Then \(D=\gcd(|a|^{2048},|b|^{2048})=1\), contradicting \(S\). Thus nonrationality is discharged for this target event, though it cannot be assumed for arbitrary inputs.

I tested intervals \(1<T\le3\), using the manuscript's actual fee and order-two formula: the fee grid is minimized at \(T=2\), and the double-order local contribution stays \(\log p\) for \(T\le3\). This gives no improvement. It is not a proof of global optimality.

I also ran an exploratory numerical model (**N, with my own modelling assumptions, not a proof**) of diagonal determinant-one metrics with the corresponding coordinate flag charges, comparing the order-one zero/infinity contact sum against a log-sum-exp elementary bound. On the tested grid the elementary bound stayed stronger by at least 0.13. A cruder linear version of the same test, also retained in the archive, is inconclusive and is **not evidence of an improvement**. Minimizing the energy alone while omitting target charges would be incorrect.

Different multislots/orders must include their contact losses: the paper's \(\kappa_{st}=p^{-\max(s,t)}\log p\), scalar-contact subtraction and field-degree weights all matter. There is no proof here excluding every non-diagonal metric, arbitrary rational marks or order profile. **O:** a proposed stronger route must exhibit all data and a like-for-like elementary comparator; none was established by this review.

## 7. Part D — audit of all four questions

### 7.1 Exact scaled solve: termination, growth and correction — P/N

The frozen proof already establishes termination by degree halving, a nonzero scalar gcd, determinant-preserving lifting and exactly one rational projection rounding per nontrivial degree. Positivity of \(ff^*+gg^*\) at every embedding proves invertibility; the adjugate recursion cannot encounter a zero denominator. At degree 2048 there are eleven roundings, not an iterative convergence hypothesis. A subsequent residual check is not a further rounding.

The supplied growth proof is sharper and cleanly separates exposed values from library internals. With top-level coefficient 1-norm

\[
M=\max(2,\|f\|_1,\|g\|_1),\quad T=M^N,\quad
P=2^NT^2,\quad L=N(NT+qT^2),
\]

its cap \(16(N+1)LPT\) is valid. At tower degree \(n=N/s\), input 1-norm \(H=M^s\) gives \(H^n=T\); a nonzero embedding has magnitude at least \(H^{1-n}\). Orthogonal decomposition bounds reduced outputs by \(NT+qT^2\) per embedding, hence coefficient 1-norm at most \(L\). On lifting, \(\|D\|_1\le2H^2=W\), \(\|A\|_1\le LW\), the adjugate numerator is at most \(W^{n-1}\) and its scalar denominator at most \(W^n\le P\). Rounding and subsequent products fit the stated cap. Content divisions only decrease these bounds.

This proves exposed bit lengths \(O(N\log M+N+\log q)\). The 1024-coefficient example permits \(M=2^{21}\) and gives 217,138 magnitude bits, reproduced exactly. Normalized scalar Bézout coefficients are an explicit hypothesis; arbitrarily inflated representatives would defeat the bound. The Gaussian has unbounded support, so this is not a universal fixed-size allocation or practical timing guarantee.

For \(Af+Bg=1\pmod d\), the correction \(k=AF'+BG'\pmod d\) satisfies \(kf=F'\), \(kg=G'\pmod d\). Subtract and divide by \(d\) to obtain determinant \(q\). Under \((f,g)=R\), \(d\) is odd because there is only one prime over 2. Centering each \(k_i\) between \(-(d-1)/2\) and \((d-1)/2\) maps the projection to \([-1/2,1/2)\), including the strict upper endpoint. No second reduction loop is needed.

### 7.2 Arbitrary integer shift lists — P/N

The supplied iff theorem matches the blind derivation: a nonempty fixed finite integer list \(A\) recovers the ideal index for every nonzero pair iff

\[
|A\bmod p|\ge r_p\quad\hbox{for every rational prime }p.
\]

For sufficiency, subtract local valuation minima. If \(g\) does not itself attain the total minimum, at least one place never cancels, leaving at most \(r_p-1\) forbidden prime-field shift classes. The surviving shift can depend on \(p\), exactly as the gcd permits. Residue degrees multiply local valuation exponents; no prime powers are discarded. Handle \(g=0\) separately by the principal ideal of \(f\).

For necessity, choose a place with \(g=0,f=1\), and one other place for each shift class with \(g=1,f=-a\). Choose \(g\) first; then set \(f=1\) at **all** prime ideals dividing \(g\). This second CRT step ensures global coprimality, not just coprimality over the selected rational prime.

The nonsplit counterexample in degree four reproduces: \(f=X^2-X-1\), \(g=X^2+X-1\), \(A=\{0,3,6,9\}\) gives norm list \(9,1296,15129,69696\), while shift one gives 64 and \(n(g)=9\). The tested gcd is 9 although the ideal is the unit ideal. A split-prime-only criterion is insufficient.

The monomial list \(0,1,X,\ldots,X^{N-2}\) also works by distinct residues at odd places and the single-place argument at 2. The primitive version is explicitly in the prior manuscript discussed in §8. The full-index extension uses the same local-minimum argument, not a claim of priority.

### 7.3 Two-sided short-list probabilities — P/N

For a centered list of \(m=3,5,9\) consecutive integers, let \(E\) mean all separate scalar norm tests fail, and \(C\) the combined norm gcd remains above one. On \(U\), \(C\subseteq E\). These refer to the exact scalar predicate, not extra abort conditions in an arbitrary implementation.

The supplied local coverage proof uses mutually exclusive labels at each place: infinity \((g=0,f\ne0)\), and each shift \((g\ne0,f=-ag)\). Their common uniform mass is \((Q-1)/Q^2\). I checked the first-occurrence Bonferroni proof, onto-map expectation, even/odd truncation directions and nonnegativity of the upper polynomial. Exact arithmetic verifies 756 local enclosures (42 primes, nine label sizes, \(N\) and \(N-1\)) and 19,600 positive count vectors.

I read every step of the supplied argument and re-derived the items below; I found no error. This is a careful reading with spot re-derivations, not a formal re-proof of every line. As a consistency check only, a float64 model that treats split primes up to \(10^9\) as independent gives values inside every supplied interval for \(m=3,5\) (for example 0.000640, 0.000562 and 0.0000779 at \(m=3\)); that model assumes independence and proves nothing.

The following analytic checks are essential and pass:

- Each signed term fits the per-input ideal budget; the worst global upper term costs at most 2029 bits, below 2048.
- Small-prime unsigned sums and fewer than \(2^{128m}\) regular assignments leave signed Fourier error below \(2^{-2000}\).
- The \(q\)-unit upper polynomial \(1-c+\binom c2\) is nonnegative; parity and \(q\) factors are charged before conditioning.
- \(U_-=(3/4)(1-\lambda)-\epsilon\), \(U_+=(3/4)v+\epsilon\) correctly bracket \(\Pr(U)\), where \(v=1-2N/q+\binom{2N}{2}/q^2\).
- For intersections, telescoping products of pointwise upper/lower polynomials gives the stated lower bound. A common zero at a coverage prime is checked with \(N-1\) free places, not assumed independent of that coverage.
- The global labelled-block product counts assignments, allowing overlaps only in an upper bound. The exponential tail is coefficientwise positive.
- The \(10^9\) sieve has 24,732 split primes; independent progression trial division agrees. Wheel and nonsplit tails are valid decreasing-integral overcounts.
- Every positive rational recurrence compression rounds upward; signed local sums are evaluated exactly before directed compression. The intersection lower expression is nonincreasing in upper endpoints and nondecreasing in lower endpoints, including its negative loss term.
- The lower construction's “missing one label at \(p_0\)” cases are disjoint across the missing label; intersections at other primes refer to that same label. Multiplication by \(m\) uses uniform bounds, not a symmetry assertion about Gaussian residues.

The regenerated conditional enclosures are:

| \(q\) | \(m\) | \(\Pr(E\mid U)\) | \(\Pr(C\mid U)\) |
|---:|---:|---|---|
| 16760833 | 3 | [0.000615274251944, 0.000657706956327] | [0.000562030280252, 0.000562103902075] |
| 8380417 | 3 | [0.000615274186412, 0.000657707025108] | [0.000562030221476, 0.000562103960859] |
| 16760833 | 5 | [0.000015408285747, 0.000017843040514] | [0.000013015927550, 0.000013017522543] |
| 8380417 | 5 | [0.000015408284089, 0.000017843042380] | [0.000013015926188, 0.000013017523904] |
| 16760833 | 9 | [0.000000009510128, 0.000000016324029] | [0.000000007128822, 0.000000007129721] |
| 8380417 | 9 | [0.000000009510127, 0.000000016324031] | [0.000000007128821, 0.000000007129722] |

These improve the frozen pass's intentionally loose bounds and the baseline upper bounds, using more accurate finite coverage counting. This improvement is independent of family 385.

### 7.4 Combined succeeds while every separate test fails — P/N

The event is \(E\setminus C\), not “two nonzero shifts are indispensable.” Subtract **joint** bounds first, then divide by the adverse denominator endpoint:

\[
(e_--c_+)/U_+\le\Pr(E\setminus C\mid U)
\le(e_+-c_-)/U_-.
\]

All numerators have the required positive ordering in exact arithmetic. The reproduced enclosures are:

| \(q\) | \(m\) | \(\Pr(E\setminus C\mid U)\) |
|---:|---:|---|
| 16760833 | 3 | [0.000053204772669, 0.000095642255676] |
| 8380417 | 3 | [0.000053204707136, 0.000095642324458] |
| 16760833 | 5 | [0.000002391560388, 0.000004826315830] |
| 8380417 | 5 | [0.000002391558730, 0.000004826317696] |
| 16760833 | 9 | [0.000000002380843, 0.000000009194770] |
| 8380417 | 9 | [0.000000002380842, 0.000000009194772] |

The denominator includes inputs already passing at zero. It is not the population after initial failure, after GS acceptance, or after setup checks.

## 8. Prior art and classification — no originality claim

| Topic | Source examined and relevance | Status |
|---|---|---|
| Ideal Gaussian residues and Fourier | Lyubashevsky–Peikert–Regev, [*On Ideal Lattices and Learning with Errors Over Rings*](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf), Lemmas 2.2, 2.3, 2.9 and §2.3.6: smoothing, ideal minimum and dual/inverse ideal relation. Rounded normals require the extra sinc calculation; they are not discrete Gaussians. | Established machinery; coefficient-basis specialization proved here. |
| Prime-power norm divisibility and cyclotomic multiplicities | Ideal factorization, \(v_p(n(h))=\sum f_Pv_P(h)\), Hensel lifting and the cyclotomic splitting/order formula are the underlying standard tools. Their specific use is proved here; no global theorem about squarefree norm values is imported. | Established local arithmetic; no originality assertion. |
| Fixed divisors and norm forms | [Bhargava, JNT 72 (1998)](https://doi.org/10.1006/jnth.1998.2220); [Prasad–Rajkumar–Reddy survey](https://arxiv.org/abs/1709.08026), Theorem 2.6. The original Bhargava full proof was not read. | Relevant established theory; exact equivalence to the integer-list iff theorem not established by this search. |
| Primitive algebraic tuples | [Ferraguti–Micheli](https://arxiv.org/abs/1409.6527), Theorem 9: limiting box density \(1/\zeta_K(m)\). | Published asymptotic theorem, not a finite Gaussian or filtered bound. |
| Multivariate norm-form/gcd densities | [Poonen, *Squarefree values of multivariable polynomials*](https://doi.org/10.1215/S0012-7094-03-11826-8): abstract and search material distinguish conditional squarefree densities from unconditional coprime-value densities. | Literature lead only; complete paper/proof not read and no result used here. |
| NTRU equation solvers | [Pornin–Prest](https://tprest.github.io/pdf/pub/ntru-gen.pdf), Algorithms 2/4/5 and corrected “Failure probability” paragraph; [Falcon v1.2](https://falcon-sign.info/falcon.pdf), §3.8.2, Algorithms 6–7. | Published field-norm descent/lift and projection methods. Existing norm-solvers' incomplete acceptance is explicitly documented. |
| Monomial probes and CRT shear | Anonymous [*Fast Re-Randomization and Galois-Derived Multi-Challenge Proofs for Module-LIP*](https://harylo.github.io/files/preprints/fast-rerandomization-and-galois-derived-multi-challenge-proofs.pdf), Appendix A, Theorem 27 and Lemmas 28–29. | The cited PDF was retrieved; hash `1f0a946c4219261be450e03c35ab1c4f1b765216c8e8f2af06ca60dea8024d89` matches. Monomial/CRT overlap is explicit; authorship, earliest availability and review status remain unestablished. |

Pornin–Prest gives the explicit degree-four counterexample \(f=X-2\), \(g=9X^3+X^2\), \(F=X\), \(G=X^2+2X+4\), with \(fG-gF=1\) but norm gcd 17. Its corrected paragraph supersedes older contradictory “if and only if solvable” language elsewhere in that copy. Rejection by the norm predicate is therefore not a new distinction inferred from this search.

The spectral local-order question is **paper-inspired**; the conditional height specialization is **theorem-derived subject to T**; the ideal-index/Fourier/counting/termination arguments are **independent elementary derivations or specializations of established techniques**. No publication-equivalence or novelty conclusion follows from not finding an exact match. The refined denominator in §5 is a stronger result within this comparison, not a claim of originality.

## 9. Remaining obligations and prioritized recommendation

1. **Priority 1 — certify the elementary analytic interface.** Have a human number theorist or an independent formal development check the arbitrary-ideal character inclusion, pointwise truncation identities and exceptional tails. These drive the actual finite-width bounds. Computational agreement alone is insufficient.
2. **Priority 2 — preserve local-order distinctions in research records.** Store the exact ideal/root, lifted root, first nonzero digit and scalar norm exponent separately. The smallest useful experiment is a predeclared unfiltered stream for each modulus, recording \(U,S,B\) and the GS-pass bit without discarding failed proposals. A small pilot validates classification; it cannot estimate a rare conditional rate precisely.
3. **Priority 3 — quantify the filter before transferring probabilities.** A filter \(H\) requires a lower bound on \(\Pr(H\mid U\cap S)\) or a justified covariance/comparison argument. The elementary inequality \(\Pr(B\mid U\cap S\cap H)\le\Pr(B\mid U\cap S)/\Pr(H\mid U\cap S)\) is useless without that denominator. Without such information only the trivial probability interval [0,1] is established for the filtered question.
4. **Priority 4 — pursue spectral alternatives only with full data.** Specify marks, metric, order profile, field weights, contact corrections, archimedean fees and exactly the elementary comparator. Do not optimize one term in isolation. No remaining proposal is ready to claim an improvement for refusal probability.

Uncompleted verification items are explicit: complete manuscript proofs, transitive Lean checking/build, EMW exhaustive search/certificates and all Beal computational subcases were not certified. No exhaustive classification of all metrics/profiles, no full factorization of individual norm cofactors, no binary64-to-ideal-law comparison and no GS-distribution comparison was obtained. Every Part A–E topic was investigated; these are the limits of the investigation rather than omitted topics.

## 10. Reproducibility record and reading log

All files in both supplied research directories were read as prose/code or parsed and checked as complete structured data. The upstream 27-file research SHA-256 manifest verifies. Fresh executions used CPython 3.10 and NumPy 2.2.6 rather than the supplied recommended CPython 3.12/NumPy 2.3.5; all compared substantive outputs agree. The root-output version banner is the only non-timing textual mismatch. Source code was not patched to obtain matches.

| Reproduction | Result |
|---|---|
| Independent first-pass complete norms and root/Hensel classifier | 103 pairs, 104 incidences, 224 orders; agrees with all supplied root records. |
| Supplied root checker and complete JSON | JSON byte-identical; output differs only in NumPy version banner. |
| Supplied square-bound script | Output byte-identical. |
| Supplied interval and sanity scripts | Outputs byte-identical; directed endpoints and exact local checks reproduced. |
| Supplied check_shifts and complete shift JSON | Both byte-identical. |
| Twelve pinned original-Karatsuba solves | Fresh run, original blob identities checked, all non-timing fields identical; four negative shifts and twelve checked reductions per successful solve. |
| Four full-adjugate solves | Fresh run, all equations, projections and digests agree; only timing fields differ. |
| Independent C++ Beal Lemma 2.1 enumeration | 271,433,350 pairs; 167 sum and 258 difference hits; no primitive hit. This does not certify the height reduction making it sufficient. |
| Independent small exact solver | 456 cases including one-zero inputs; determinant, half-open projection and coefficient bound checked. |
| Independent prime progression enumeration | 24,732 split primes through \(10^9\), including the same 42 through \(10^6\). |
| New denominator | Exact-rational directed output and closed-form/pointwise checks in `refined_square_bound.py`. |

`REPRODUCE.md` describes the archive layout and commands. Input snapshots and source hashes are included. Temporary caches and git object stores are not deliverables. Exploratory floating-point grids and the heuristic independent-prime model are retained but **are not proof evidence**; especially the latter can suffer cancellation and is not a claim of actual cross-prime independence. The accepted endpoints are generated using exact rational/integer directed arithmetic.

The frozen reading log follows the historical first-pass report in the appendix. Second-pass additions: read every supplied file; reread the projective-line first-layer, stability, slot-contact and interval-fee passages; read the anonymous manuscript's Appendix A proof and CRT construction; read Falcon Algorithms 6–7; checked all supplied numerical recurrences and generated logs. This is still a targeted mathematical review, not a line-by-line verification of every manuscript.

---

# Appendix A — Frozen independent first pass (verbatim)

The following historical text is included without rewriting its files. Its looser probability bounds and exploratory limitations are superseded by the final conclusions above, not silently changed.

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


---

# Appendix B — Frozen reading log (verbatim)

# Reading log and independence boundary (first pass)

Only `research/REVIEW_BRIEF.md` was opened from research commit c076e5db8606ca1b9023f55e994751162f4a8aa1. No research/local-orders, research/prior-audit, reviews, or PR #1 was opened. The baseline 9917e68 was deliberately read; it already states Fourier, tail, exact-index and short-shift arguments. Consequently this is blind to the new answers, not blind to the baseline. The coordinating messages changed Part D's scope twice; it is included in this freeze. No hints or results from the new research answers were supplied early.

## Manuscripts at d8a83e95f2784780115951f4e26343f0de305676

The PDF and complete flattened TeX of all four manuscripts are retained. **Downloaded is not read.** No claim to have verified the complete family or its foundational tensor geometry is made.

- **Beal**: read Theorems 1.1–1.3 and their stated scopes; §2's at-most-one-cube reduction and complete finite-enumeration proof, start of the Eisenstein factorization; §4.3's local-lift and first-coefficient calculation (Lemma 4.1); §5.1's isolated-rate computations; §7.1's Eisenstein height calculation and portions of the rational combination. Inspected the later result statements and structure, not every descent, small-prime case or appendix. Independently reimplemented and executed the complete 271,433,350-pair enumeration in Lemma 2.1. Did not reproduce every computation in the manuscript.
- **Powerful progressions (EMW)**: read Theorems 1.1–1.2; §2's construction of local lifts/tilt in part; §3.1–3.2's local data, graph metric and the statement of Theorem 3.5 (spectral inequality); Theorems 15.3–15.4 and the beginning of their cover construction; §16.1's finite ranges and the full two-lattice construction/proof; §16's implementation, integer-overflow bounds and replication/witness method. Did not read all intervening product-formula/calibration proofs or rerun the exhaustive 46/15-pair searches. These global results remain externally asserted inputs, not independently certified here.
- **Simultaneous adelic/tensor**: read Theorem 1.3, definitions and matrix specialization; §2.1's passage from the field-level theorem to the algebraic closure (compactness, weights, finite-prime limit); Theorem 13.7 and its initial reduction/leading-monomial proof; Theorem 15.5, hypotheses, all six rules and the Witt-digit/product explanation. Inspected the table of contents and intermediate theorem map. Did not audit all profile, ultrafilter, Bose-law, sensor or tensor-comparison dependencies. In particular its probability law is not the coefficient-sampling law.
- **Projective line**: read Theorem 1.1; §2's height/stability data, Theorem 2.1, joint-slot contact and pivot proof, isolated layers (Lemma 2.4), separation inequality and example; §3.4's Corollary 3.5, optimizing weights and proof of Theorem 1.1. Inspected metric/stability theorem statements and proof structure. Did not audit the later global tensor/volume proof of Theorem 2.1. Its global inequalities are used conditionally, while the elementary local specialization is derived explicitly.

## Lean scope

Read `lean/docs/385.md`, the Beal and FLT Comparator targets, `OAI/NumberTheory/Beal/Main.lean`, `GCD.lean`, `FermatLastTheorem.lean`, `Spectral.lean`, and `SpectralBound/Inequality.lean`. Searched the 655 Beal-subtree Lean files (98,128 lines) for sorry, explicit axioms and native_decide/extern/implemented_by; none found by those textual searches. This is not a dependency-closed audit and not a Lean kernel build. Comparator sorry placeholders are not the submitted proofs. No toolchain was built. The repository documents only Beal and its FLT consequence as the top-line formalized family results; the spectral interface used by the Lean proof is narrower/different from the other papers' top-line theorems.

## Baseline and literature

Read baseline README, docs/math-note.md, ideal-index.md, short-shifts.md, correction.md, sources.md; positions.json and fixture-generation/tower scripts; existing bounds output. Baseline finite checks and filtered selection history were not silently treated as new independent experiments.

Public literature searched for smoothing/ideal quotients, fixed divisors, coprime tuple densities and norm-based NTRU solvers. Downloaded LPR `ideal-lwe.pdf`, Ferraguti–Micheli arXiv:1409.6527, the fixed-divisor survey arXiv:1709.08026 and Pornin–Prest's author PDF. Read the specific passages cited in FIRST_PASS, not their entire papers. Search results give leads, not evidence of absence. No originality claim is made.
