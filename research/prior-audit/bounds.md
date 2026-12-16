# A lower bound on the benefit of combining shifts

**Proposed mathematical argument, open for independent review.** The numerical work uses directed integer and rational arithmetic. No empirical rates enter. The distribution and the exceptional-prime estimates come from the earlier [short-shifts note](https://github.com/ngzhengyu9797/shifted-norms/blob/9917e68d0697fbd77746a21d2d7c385cca7d7511/docs/short-shifts.md) and [math note](https://github.com/ngzhengyu9797/shifted-norms/blob/9917e68d0697fbd77746a21d2d7c385cca7d7511/docs/math-note.md). This derivation uses its own truncations. It does not rely on the other reader's Lemma U.

## 1. Question and result

In $R=\mathbb Z[X]/(X^{2048}+1)$ let $n(h)$ denote absolute norm. Use $N=2048$ and either $q=16760833$ or $8380417$. Independently round $2N$ independent real centered normals of standard deviation $\sigma=1.17\sqrt{q/4096}$ to form $f,g$. Let $U$ mean both are units modulo $q$ and $(f,g)=R$. Put $A=\{-b,\ldots,b\}$, $m=2b+1$ with $b=1,2,4$. Define

* $E$ (P1) when every $a\in A$ has $\gcd(n(g),n(f+ag))>1$.
* $C$ (P2) when the gcd of $n(g)$ and **all** the $n(f+ag)$ exceeds one.

Then $C\subset E$. On $E\setminus C$ no individual shifted norm pair passes the ordinary scalar predicate, but the list certifies the pair. This is the incremental probability over trying all separate shears from that list. Some such cases may need only one nonzero shift together with the original $d=\gcd(n(f),n(g))$. This does not measure the stricter event that two nonzero shifts are indispensable.

The following enclosures of $\Pr(E\setminus C\mid U)$ cover both moduli, rounded outwards. See intervals.txt for separate endpoints for all three events.

| List | Lower | Upper | Additional certificates per million $U$ pairs |
|---|---:|---:|---:|
| $0,\pm1$ | 0.0000532047 | 0.0000956424 | 53.20 to 95.65 |
| $0,\pm1,\pm2$ | 0.0000023915 | 0.0000048264 | 2.39 to 4.83 |
| $-4,\ldots,4$ | 0.0000000023808 | 0.0000000091948 | 0.00238 to 0.00920 |

The denominator includes the pairs that already pass at shift zero. There is no Gram–Schmidt filter, binary64 generation or setup certification in this probability space. The result estimates no security or deployment benefit.

## 2. A larger Fourier budget

For a single polynomial select components of the residue fields over odd primes, optionally adjoining the unique parity component. Let $k_p$ be their total degree over $\mathbb F_p$ for each $p$, with $k_2=1$ when used. For $W=\prod p^{k_p}\le 2^{2048}$ every assignment has absolute error below $2^{-15000}$ relative to the reference value $1/W$ in the sense $|\Pr(x)-1/W|<2^{-15000}$.

Indeed a nontrivial character pulled back to the coefficients has a nonzero centered frequency $z/D$, $D$ the product of active primes. Surjectivity follows by CRT. For each active $p$, the vector $z$ mod $p$ annihilates the kernel ideal of the selected components under the dot product, by isolating that primary character. This orthogonal space has dimension $k_p$ and contains every signed cyclic rotation of $z$, since the transpose of multiplication by $X$ preserves the kernel. Hence the multiplication matrix of $z$ has rank at most $k_p$ over $\mathbb F_p$. Its determinant is nonzero by irreducibility over the rationals. Smith form gives divisibility by $\prod_{p\mid D}p^{N-k_p}$. Hadamard on the rotation columns now gives

$$\|z/D\|_2^2\ge W^{-2/N}\ge 1/4.$$

Poisson summation of the normal density convolved with the unit interval bounds each rounded coefficient's characteristic function at $|u|\le1/2$ by $3\exp(-2\pi^2\sigma^2u^2)$. The sinc factors have magnitude at most one. For $u\ge0$ remove the terms at 0 and $-1$ and bound the remaining squared-distance excesses by $j^2$ for $j\ge1$ and $|j|(|j|-1)$ for $j\le-2$. Their total costs less than one leading envelope. Use symmetry for negative $u$. Independence gives $3^N\exp(-2\pi^2 52^2/4)<2^{-15000}$. Fourier inversion averages these errors. This uses the weaker exponent appropriate to the increased budget.

Thus each joint event measurable on such selected components of each of $f,g$ differs from its uniform CRT probability by at most $2^{-12950}$ times that uniform probability. This follows pointwise by multiplying the two probability estimates, then summing. This comparison applies term by term, before conditioning on $U$. It does not imply independence of the complete residue vectors.

## 3. Local witnesses and a controlled truncation

For odd $p\ne q$ write $d_p=\operatorname{ord}_{4096}(p)$, $Q=p^{d_p}$ and $r=N/d_p$. Call $p$ regular when $d_p\le8$ and $Q\le2^{110}$. All regular primes exceed eight by the 2-adic order formula. For any $t$ specified distinct shifts assign $h=t+1$ labels to the $r$ places above $p$.

* The infinity label requires $g=0,f\ne0$ in the residue field.
* A shift label $a$ requires $g\ne0,f=-ag$.

They are disjoint at a single place. Under the uniform comparison law each has mass $x=(Q-1)/Q^2$. Let $H_p(T)$ be the event that all labels for $T$ and infinity occur. On $U$ this is exactly the event that $p$ blocks every shift in $T$, since common zeros are excluded. For a set of shifts with different blocking primes, group each assigned shift by its chosen blocker. One infinity place per group suffices.

For counts $c_i$ of the $h$ labels put

$$
B_J=\sum_{\substack{k_i\ge1\\ \sum_i(k_i-1)\le J}}
(-1)^{\sum_i(k_i-1)}\prod_i {c_i\choose k_i}.
$$

For even $J$ this bounds the indicator of coverage from above, for odd $J$ from below. To see the sign, order the places and sum over a proposed first occurrence for each label. Enforce that no earlier occurrence of that label appeared, by ordinary Bonferroni through order $J$ on the earlier occurrences across all labels. Each marked subset in the display is counted exactly once, with its last marked occurrence per label as the proposed first. This also proves the upper polynomial is pointwise nonnegative.

Under uniform independent CRT places,

$$
\mathbb E B_J=\sum_{j=0}^J(-1)^j {r\choose h+j}
\left[\sum_{i=0}^h(-1)^i{h\choose i}(h-i)^{h+j}\right]x^{h+j}.
$$

The square brackets count onto maps to $h$ labels. For the 42 split primes $S$ below $10^6$ use $B_8$ and $B_9$, denoting their expectations rounded up and down by $u_{p,t}$ and $l_{p,t}$. For the other regular primes use $B_0$ above, whose expectation is at most $(r)_{t+1}Q^{-(t+1)}$, with falling factorial notation. Only the small primes need lower estimates. The direct exclusion formula $\sum_i(-1)^i{h\choose i}(1-ix)^r$ separately verifies the local uniform enclosures for $r=N$ and $N-1$ in sanity.py.

## 4. Error accounting

For a regular assignment of the $m$ shifts, each small block of $t$ shifts touches at most $t+10$ places per term, each costing fewer than 20 bits. Other blocks cost at most $110(t+1)$ bits. Either bound is at most $220t$. Parity costs one bit. For $q$-units use either the union bound on failures or the upper Bonferroni approximation for no failure through two zero events among the $2N$ root values, costing at most 48 further bits. The maximum for a single polynomial is $9\cdot220+1+48=2029$.

Under the uniform comparison the sum of unsigned expectations at a small prime is at most $(1+hx)^r\le\exp(10/6)$ by dropping the coverage requirement entirely. A $B_0$ factor elsewhere costs at most one. The unsigned $q$ factor costs less than two. Parity keeps three of four pairs. There are fewer than $2^{128m}$ regular assignments. Hence the accumulated signed comparison error is less than $2^{-2000}$ even after summing all regular assignments. For lower estimates below, each intersection uses at most three small primes and at most $2m$ shift labels in total. A single common-ideal exclusion can be adjoined at a cost of at most 110 bits, giving at most $20(18+30)+110+1=1071$ bits. There are fewer than $2^{140}$ choices of common regular place. The same error reserve suffices for the finitely many signed products in each intersection.

**Exceptional witnesses.** Allow $2^{-59}$ for an irregular witness at one specified shift on $U$, or for an irregular common ideal while both inputs are units at $q$. Here are the estimates underlying that allowance.

1. For $p\le2^{128}, d_p\le8, Q>2^{110}$, fix $g$ before imposing the $f$ value. One place per polynomial costs at most $(1/Q+2^{-15000})^2$. There are fewer than $2^{128}N^2$ choices, costing less than $2^{-69}$ in all.
2. For $p\le2^{128}, d_p\ge16$, the first $d_p$ coefficients span a residue field basis. The scalar probability of any class mod $p$ is bounded by $1/p+1/(\sigma\sqrt{2\pi})$ by summing over the interval superlevel sets of the rounded mass function. After fixing $g$ the target for $f$ may depend on $g$. Apply the scalar bound to $2d_p$ coefficients in all. For $p\ge2^{14}$, $64\le p<2^{14}$ and odd $p<64$ the scalar bounds are $1/128,1/32,1/2$. In the last range $d_p\ge64$ by the order formula. Union over primes and place pairs gives at most $2^{-74}+2^{-124}+2^{-100}$.
3. For $p>2^{128}$ fix $g\ne0$, guaranteed by the $q$-unit condition. Except with probability below $2^{-120}$ all its coefficients have absolute value at most 1024 by the Gaussian tail and $\sigma<75$. Then $n(g)\le\|g\|_2^N<2^{16N}$ has at most 256 prime factors that large. In each possible place leave the 16 coefficients of $f$ at exponents $jN/16$ free. Evaluation there is injective on any product of blocks of 64 consecutive values. A collision would give a nonzero element of $\mathbb Z[Y]/(Y^{16}+1)$ with norm at most $(4\cdot63)^{16}<2^{128}$ divisible by $p$. On each coordinate the sum over disjoint blocks of maximum point masses is at most $1/64+2/(\sigma\sqrt{2\pi})<1/32$, by counting blocks intersecting each superlevel interval. Thus the total is at most $256N\,2^{-80}=2^{-61}$ plus the exceptional draw.

Use $\epsilon=2^{-58}$ per intersection, denominator estimate or single-shift union allowance. This includes the signed comparison errors.

## 5. Controlling the conditioning event

Write $\alpha=3/4$, $v=1-2N/q+\binom{2N}{2}/q^2$, and

$$
\lambda=2N/q+1/(8N)+\mathrm{nonsplit}(1).
$$

The q-unit factor $v$ is the second-order upper bound for no coordinate zero among $2N$ components. Its pointwise polynomial $1-c+\binom c2$ for the count $c$ of zeros is nonnegative. For a lower bound on the probability of $U$ keep permitted parity and remove the union of $q$ failures, all common regular prime ideals and the irregular allowance. Split common ideals cost at most $\sum N/p^2\le1/(8N)$ by summing $p=1+4096k$ for integers $k\ge3$ and bounding $\sum_{k\ge3}k^{-2}\le1/2$. For the other regular primes the cost $r/Q^2$ is at most $r^2/Q^2$, summed in nonsplit(1) below. All comparisons involving parity charge the parity factor in the *uniform* calculation. Hence

$$
U_-=\alpha(1-\lambda)-\epsilon\le\Pr(U)\le\alpha v+\epsilon=U_+.
$$

For up to three distinct small primes let $J$ be the joint probability of $U$ and the corresponding coverage events $H_p(T_p)$ with $\sum|T_p|\le2m$. Put $B=\prod u_i$ and $A_0=B-\sum_i(u_i-l_i)\prod_{j\ne i}u_j$. Then the enclosure used is

$$
\alpha(A_0-\lambda B)-\epsilon\le J\le\alpha vB+\epsilon.
$$

For the lower estimate first keep parity and coverage only. With $I_i$ the indicator and $L_i\le I_i\le V_i$ the pointwise lower and upper truncations, telescoping gives

$$
\prod I_i\ \ge\ \prod V_i-\sum_i (V_i-L_i)\prod_{j\ne i}V_j .
$$

Each $V_i$ is nonnegative. Compare the expectations termwise with the uniform product. Rounding the uniform upper expectations upward and lower ones downward in this formula is safe. Its derivative in an upper expectation $u_i$ is $-\sum_{j\ne i}(u_j-l_j)\prod_{k\ne i,j}u_k\le0$. Its derivative in a lower expectation is nonnegative. Now subtract intersections with disallowed events. A $q$ zero, or a common place at another regular prime, is disjoint in coordinates from the coverage constraints, so the uniform upper cost is its mass times $B$. A common place at a coverage prime forces the pair $(0,0)$ there. It has none of the labels. Apply the upper polynomial on the other $N-1$ places. The code checks that its rounded upper expectation is bounded by the one for $N$ places. This gives the same upper cost. Irregular common places are charged absolutely after $q$-unit failures have been removed. For the upper estimate simply keep parity, the nonnegative $q$ upper polynomial and the upper coverage polynomials.

## 6. Global upper bounds

Write $w_{p,t}$ for the upper expectations from §3. Use the regular-prime sums

$$
S_E=m![z^m]\prod_p(1+\sum_{t=1}^m w_{p,t}z^t/t!),\qquad S_C=\sum_p w_{p,m}.
$$

The coefficient counts assignments of the labelled shifts to blockers, once per assignment. Different assignments can overlap. For $C$ only one prime needs to be chosen. Including $q$ in the nonnegative numerical majorant after comparison only increases these estimates. The joint uppers are

$$
e_+=\alpha v S_E+m\epsilon,\qquad c_+=\alpha v S_C+m\epsilon.
$$

Compute all split factors through $10^9$ using a sieve in the progression $1+4096k$. For the remaining primes majorize the product by the exponential of the sum of its nonconstant terms, coefficientwise. For the single-block sum add those same weight bounds. The following bounds are implemented in shifts_bound.py.

* With $M=4096$ and $K=\lfloor(10^9-1)/M\rfloor$, the split tail is bounded by $(N/M)^{t+1}/(tK^t)$ by an integral. For $t=1$ group the surviving $k$ by residue modulo $W_0=3\cdot5\cdot7\cdot11\cdot13$. Exclude $\gcd(1+Mk,W_0)>1$. From each first $k>K$ charge $(N/M)^2(1/k^2+1/(W_0 k))$.
* For each $d=2,4,8$ put $H=4096/d$, $h=H-1$, $s=d(t+1)$. The two possible progressions $\pm1\bmod H$ cost at most $2(N/d)^{t+1}(h^{-s}+h^{1-s}/(H(s-1)))$. Their sum is nonsplit(t).

All operations that compress a positive rational weight or a positive recurrence coefficient to fixed precision round upward. The signed local sums are evaluated as exact fractions first.

## 7. Global lower bounds

Write $J(p,t;r,u;\ldots)$ for §5 with any prescribed label sets of the indicated sizes. The enclosure is uniform over those sets. The probabilities themselves need not depend only on cardinalities. Use the lower endpoint for an added term and the upper for a subtracted term.

**Combined failure.** Bonferroni on the 42 small primes gives the joint lower bound

$$
c_-=\sum_{p\in S}J_-(p,m)-\sum_{p<r\in S}J_+(p,m;r,m).
$$

Here and below inequalities such as $p<r$ range over distinct primes in the stated set.

**Every separate call fails.** Fix $p_0=12289$. Count its full coverage first. For each shift $a$ also count the disjoint case that $p_0$ covers the other $m-1$ shifts and misses $a$, while at least one other small prime covers $a$. These cases are disjoint over missing shifts. For each $a$ use two-term Bonferroni over $S'=S\setminus\{p_0\}$. Requiring a missing label is a difference of nested events. The joint lower bound is therefore

$$
\begin{aligned}
e_-={}&J_-(p_0,m)\\
 &+m\sum_{r\in S'}[J_-(p_0,m-1;r,1)-J_+(p_0,m;r,1)]\\
 &-m\sum_{r<s,\ r,s\in S'}[J_+(p_0,m-1;r,1;s,1)-J_-(p_0,m;r,1;s,1)] .
\end{aligned}
$$

The one-label events at $r,s$ always refer to the same missing $a$. Multiplication by $m$ uses the uniformity of the bounds over $a$. It makes no symmetry assumption about the rounded-normal law.

Finally divide by the denominator endpoints, reversing them for positive numerators. In particular

$$
(e_--c_+)/U_+\ \le\ \Pr(E\setminus C\mid U)\ \le\ (e_+-c_-)/U_-.
$$

The script checks strict separation $0<c_-<c_+<e_-<e_+$ at both moduli for each list. The lower construction deliberately ignores some covers, especially when several primes share many shifts. This explains why the enclosure for $E$ is wider than the one for $C$. A separate review of the analytic comparisons is needed even when every arithmetic check passes.
