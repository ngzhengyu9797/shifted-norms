# What transfers from the Beal release?

The [December 14 edition](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/history.md) was [merged on December 15, 2026 UTC](https://github.com/openai/math/commit/d8a83e95f2784780115951f4e26343f0de305676). All links below use that pin. This is a targeted relevance check, with no claim of verifying the manuscripts or replaying their Lean builds.

## Beal's theorem and the scope of Lean

[Theorem 1.1 and the next height bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L103-L162) concern sums of perfect powers and primitive sums of three integers whose prime valuations satisfy lower bounds. The equation $fG-gF=q$ holds in a number ring. Norms multiply, but the norm of a difference does not in general equal the difference of the norms. Nor do the shifted norms satisfy the required powers or fullness assumptions. “Order three” here refers to a rational prime having valuation three in an integer. The multiplicative order of $p$ modulo 4096 is a different quantity.

OpenAI's [scope statement](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md) distinguishes the formal proof from the paper and excludes the main results of the three companion papers from its coverage. The [solution](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L31-L44) supplies a common prime. Its [gcd wrapper](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/GCD.lean#L33-L47) is the solution module specified by [Comparator](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/Beal.json). The challenge file is only the target statement.

## A genuine connection to a companion paper

The relevant object in [*Absolute spectral height inequalities on the projective line*](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L665-L711) is the point $P=[g:-f]$ over $E=\mathbb Q(\zeta_{4096})$. At a finite place use a primitive local representative, dividing by the common power of the uniformizer. A hit on the rational target $[1:a]$ means $f+ag$ vanishes after this normalization. A hit on $[0:1]$ means $g$ vanishes. The depth is the local valuation above the common minimum. This is the same distinction that makes the [ideal-index proof](../../docs/ideal-index.md) work.

The paper's [first two layers](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L316-L339) distinguish a simple zero at an unramified place from a higher-order zero. For order one at that place the second-layer parameter is zero. In particular, the isolated order-two expression $\min(x,d_v,2c_v-x)$ gives no positive gain there for any $x\ge0$. The example $12289^2$ in [the root check](README.md) consists entirely of such simple contributions. Splitting in this field does not turn the valuation of an integer norm into the valuation at one place.

## A direct one-interval test

Here is a limited comparison using the manuscript's formulas. It singles out a route that can be ruled out by elementary estimates. It leaves open other metrics, intervals, layer profiles and rational marks.

Assume $P$ nonrational, standard Euclidean metric, one mark on $[1,2)$ and order one. Write $h=h(P)$ with the paper's normalization. By the [unrestricted-weights statement](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1579-L1587) the height charge for a target of nonnegative height $S$ is $S$. Within $[1,2)$ a prime-power orbit contains at most one frequency. The [isolated first-layer formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1137-L1152) gives the optimized net gain for contact $c\ge0$, divided by the interval mass $1/2$,

$$
2\max_{w\ge0}\left(\int_1^2\min(uw/2,c-uw/2)\frac{du}{u^2}-Sw\right)
=c\max(0,\sqrt2 e^{-S}-1).
$$

For $c/2<w<c$ the derivative inside the maximum is $\log(c/w)-(\log 2)/2-S$. The two outside slopes are $(\log 2)/2-S$ and $-(\log 2)/2-S$. This gives the displayed result by substitution, with $w=0$ when $S\ge(\log2)/2$.

Every nonzero integer target costs $S=\log\sqrt{1+a^2}\ge(\log2)/2$. Consequently **only zero and infinity can contribute** from the integer list and infinity with this choice of data. They give at most $(\sqrt2-1)\sum_v n_v|\nu_v(f/g)|$.

Put $x=f/g$. The product formula and $1+|x|^2\ge2|x|$ at the infinite places imply

$$
\sum_v n_v|\nu_v(x)|\le 2h-\log 2,\qquad h\ge(\log2)/2 .
$$

The paper's right side for the normalized order-one comparison is $h+K_\varepsilon(2)/4$. This follows by scaling from the [single-interval calculation](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1687-L1762). The archimedean terms are quadratic in the order, and no scalar contacts occur. Here

$$
K_\varepsilon(2)=-\gamma-\log(2\pi)+2\log 2+
\varepsilon(2\log 2-3\log(3/2)).
$$

Even the smaller sign gives $K_\varepsilon(2)>-1.2$, by direct substitution. For instance $\gamma<0.578$, $\log(2\pi)<1.838$ and $\log(3/2)>0.4054$ suffice for the negative sign. Thus for $h\ge(\log 2)/2$,

$$
(\sqrt2-1)(2h-\log2)<h-0.30<h+K_\varepsilon(2)/4.
$$

The first strict inequality holds at the left endpoint and the left-hand slope is less than one. The elementary upper estimate is already stronger in this particular test. No general impossibility result is inferred.

## Recommendation

Prioritize the [prime-power residue proof](local-orders.md). It addresses multiplicities directly and is independent of the spectral theorem. For a further spectral experiment specify all target heights, possible contact losses and the archimedean terms. Compare it against a named elementary estimate for precisely the same event and law. A deterministic height inequality alone supplies no probability estimate after a norm filter.

Nothing in this comparison changes the hardness assumptions, setup implementation, erasure protocol or status of the offline first-message project.
