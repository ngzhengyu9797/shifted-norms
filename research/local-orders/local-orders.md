# Split prime squares in a scalar norm gcd

**Proposed proof for independent review.** This note distinguishes a square in an integer norm from a second-order zero at a prime ideal. It is an AI-assisted derivation. No novelty or security claim is intended.

## 1. Distribution and statement

Let $N=2048$, $R=\mathbb Z[X]/(X^N+1)$ and $q\in\{16760833,8380417\}$. Each coefficient of $f,g$ is independently sampled by rounding a centered real normal with standard deviation $1.17\sqrt{q/4096}$. Write $n$ for absolute norm, $D=\gcd(n(f),n(g))$, and $U$ for the event that both inputs are units modulo $q$ and $(f,g)=R$. Let $p$ range over primes congruent to one modulo 4096. Define

* $S$ when some such $p$ satisfies $p^2\mid D$.
* $B$ when some such $p$ satisfies $p^2\mid D$ and at least one place $P\mid p$ satisfies $\max(v_P(f),v_P(g))\ge2$.

The target is $\Pr(B\mid S\cap U)<0.003$. Thus, among pairs conditioned this way, at least 99.7% have only valuation-one contributions at **every** completely split prime whose square divides $D$. The assertion is silent about other primes and other events. No conditioning on the Gram–Schmidt test or implementation-specific sampling is included.

The proof uses the exceptional-prime estimates in [the earlier note, §4](../../docs/short-shifts.md#4-irregular-witnesses-and-the-denominator). They apply with shift zero to $U$, and to common ideals while the inputs are $q$-units. Use the earlier definitions of regularity, namely odd $p\ne q$ with residue degree $d_p\le8$ and $Q=p^{d_p}\le2^{110}$. Also use its lower bound $\Pr(U)>0.749$ for the auxiliary conditional results. The main ratio below does not need this last bound.

## 2. Residues modulo an ideal, including prime powers

Here is a useful extension of [the previous Fourier estimate](../../docs/math-note.md). Let $J$ be a nonzero integral ideal, $W=[R:J]\le2^{2048}$. Each prescribed residue of a single polynomial modulo $J$ has absolute probability error below $2^{-15000}$ from $1/W$.

A nontrivial character lifted to the coefficient lattice has a nonzero centered frequency vector $z/L$, with integral $z$ and positive common denominator $L$. It annihilates $J$. Write $z^*$ for the polynomial obtained from $z$ by $X\mapsto X^{-1}$. The constant coefficient of $z^*a$ is the ordinary coefficient dot product with $a$. For each $a\in J$ and every $j$, $X^{-j}a\in J$. Applying the annihilation to these rotations shows every coefficient of $z^*a$ is divisible by $L$. Thus

$$
z^*J\subseteq LR,\qquad
L^N\le [R:z^*J]=n(z)W\le\|z\|_2^N W .
$$

The middle equality uses injectivity of multiplication by a nonzero element and invariance of absolute norm under conjugation. The final inequality is Hadamard on signed rotation columns. Therefore $\|z/L\|_2^2\ge W^{-2/N}\ge1/4$. The argument needs no squarefree denominator.

At a centered scalar frequency $|t|\le1/2$, the characteristic function for a rounded normal of standard deviation $\sigma$ is bounded in modulus by $3e^{-2\pi^2\sigma^2 t^2}$. Poisson summation on the density convolved with the unit interval gives Gaussian terms times sinc factors of modulus at most one. For $t\ge0$ isolate indices 0 and $-1$. The excess squares for the other indices are at least $j^2$ for $j\ge1$ or $|j|(|j|-1)$ for $j\le-2$. Their envelopes sum to less than one leading term. Use symmetry for $t<0$. Multiplication across independent coefficients bounds each nontrivial character by $3^N e^{-2\pi^2 52^2/4}<2^{-15000}$. Fourier inversion proves the estimate.

For any two such ideals, one per input, independence and summation over events allow a relative error of $\delta=2^{-100}$ against uniform CRT counting. The available pointwise relative error per polynomial is below $2^{-12952}$. In particular this works for a mix of conditions mod $P$, mod $P^2$ and at parity, and for correlations between the two residues. The uniform calculations always precede conditioning. The cost of $P^j$ in the budget is $j\log_2 Q$.

## 3. A joint upper bound

On $U$ the places containing $f$ and $g$ over a fixed $p$ are disjoint. For a split prime, $v_p(n(f))=\sum_{P\mid p}v_P(f)$ and similarly for $g$. To witness $B$ at a regular split $p$, choose one of the two inputs, one place at which it vanishes modulo $P^2$, and on the opposite side either

* a single different place of valuation at least two, or
* two distinct other places, both of valuation at least one.

The first selected place costs $p^{-2}$ under uniform counting. Either choice for the other side also costs $p^{-2}$. At the unique prime above 2 retain the three allowed parity pairs, giving $\alpha=3/4$. Each input needs index at most $2p^2$. A union bound gives

$$
\Pr(B\cap U)\le
\alpha(1+\delta)\,2N\left(N-1+\binom{N-1}{2}\right) S_4+2^{-59}=b_+,
$$

where $S_j$ majorizes $\sum_{p\equiv1\bmod4096}p^{-j}$. The irregular contribution is bounded by any irregular scalar witness for shift zero. Including $q$ in the positive majorant after the comparison is harmless. In [square_bound.py](square_bound.py), list the 42 split primes through $10^6$. With $M=4096$ and $K=\lfloor(10^6-1)/M\rfloor$, add $1/(M^j(j-1)K^{j-1})$ by integrating over remaining integer indices. The joint upper bound is $0.000000285643319$ rounded up.

## 4. A joint lower bound

A single prime $p_0=12289$ suffices. Choose two places for $f$ and two others for $g$. Require each input to vanish at its two chosen places. Retain allowed parity. For this assignment the uniform mass is $\alpha/p_0^4$. To obtain exactly these two places on each side, each to order one, subtract the following failures by a union bound.

| Failure | Upper cost relative to the uniform assignment |
|---|---:|
| Additional zero at any other place on the same side | $2(N-2)/p_0$ |
| A second order at one of the four chosen places | $4/p_0$ |
| Any zero at $q$ | $2N/q$ |
| Any common regular ideal outside $p_0$ | $1/(8N)+A$ |

For the second row the conditional uniform cost is $1/p_0$ for extending one specified zero mod $P$ to mod $P^2$. The final row overcounts by also including $p_0$ in the positive numerical majorant. Its split sum uses $\sum N/p^2\le1/(8N)$ from $p=1+4096k,\ k\ge3$. For the nonsplit sum $A$, charge the ordered place pairs from [§3 of the earlier note](../../docs/short-shifts.md#3-count-labelled-blocks) at $t=1$. Explicitly, for each $d=2,4,8$ set $H=4096/d$ and sum

$$
2(N/d)^2\left((H-1)^{-2d}+\frac{(H-1)^{1-2d}}{H(2d-1)}\right).
$$

This uses the two possible progressions $\pm1\bmod H$ and gives $A<1.6\cdot10^{-7}$. All the comparisons for one subtracted event involve index at most $2p_0^3\,2^{110}$ per polynomial, within the budget. Each term is compared separately, with the adverse relative error in each direction.

After excluding extra zeros the $\binom N2\binom{N-2}2$ assignments are disjoint. No common ideal over $p_0$ remains. Remove irregular common places **once** from their union while retaining $q$-units. Put $\lambda=2N/p_0+2N/q+1/(8N)+A$. We obtain

$$
\Pr(S\cap U)\ge
\frac{\alpha\binom N2\binom{N-2}2}{p_0^4}
\big((1-\delta)-(1+\delta)\lambda\big)-2^{-59}=s_- .
$$

The lower construction may include pairs with a higher local valuation at another split prime. This causes no issue since only $S\cap U$ is being lower bounded.

| $q$ | $s_-$ rounded down | $b_+/s_-$ rounded up |
|---|---:|---:|
| 16,760,833 | 0.000096096847687 | 0.002972452540 |
| 8,380,417 | 0.000096061606857 | 0.002973543004 |

This proves the proposed inequality given the earlier tail input. The ratio is **conditional on a split square and $U$**, not a frequency among arbitrary proposals, accepted keys or the selected 103 test inputs.

## 5. Relation to the combined short-list test

For $m=3,5,9$ consecutive shifts centered at zero, consider one split prime dividing $n(g)$ and every $n(f+ag)$, with at least one of these vanishing components having order at least two. On $U$ choose a witness for each label, placing the higher order on a corresponding witness. The places are distinct by coprimality and the distinct shifts modulo $p$. At any one assignment the uniform mass is $p^{-(m+2)}$. Indeed the infinity condition constrains $g$ and, given $g$, the finite labels prescribe $f$ at disjoint places. One label uses a squared ideal. The largest index needed for either input is at most $2p^{m+1}$ even with parity, so $1+110(m+1)\le2048$ suffices.

Thus the conditional probability given $U$ is bounded by

$$
\frac{\alpha(1+\delta)(m+1)(N)_{m+1}S_{m+2}+2^{-59}}{0.749}.
$$

Here $(N)_j$ is the falling factorial. The irregular event is covered by shift zero since it belongs to the list. The resulting bounds are in [square_output.txt](square_output.txt). They apply to the specified subset of combined failures, with no requirement that every blocker have a higher order. They do not replace a bound for all combined failures.

## Review priorities

Check the ideal-character argument with nontrivial prime powers, the normalization at 2, the disjointness in the lower bound and the exceptional-prime charge. Re-evaluate the sums with an independent implementation. The observation that repeated local factors are scarce under this model gives no permission to discard prime powers from an exact algorithm.
