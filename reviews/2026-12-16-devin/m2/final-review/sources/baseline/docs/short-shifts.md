# What a short list of shifts can certify

Proposed proof for independent review, 14 December 2026. This is an AI derivation. It has no human or formal verification. Its scope is the ideal rounded-normal law **before** the Gram–Schmidt test. The prior proof of the Fourier lemma and the large-prime estimate is included in [math-note.md](math-note.md) §§3.1 and 3.4. The argument does not assume that all prime residues are independent.

## Claim

Take $N=2048$, $R=\mathbb Z[X]/(X^N+1)$ and either $q=16760833$ or $8380417$. Write $n(h)$ for the absolute field norm. Each coefficient of each of $f,g$ is independently drawn by rounding a normal of mean zero and standard deviation $1.17\sqrt{q/4096}$. Let $U$ mean both polynomials are units modulo $q$ and $(f,g)=R$. This is the same as both being units modulo $q$ and admitting an integral solution of $fG-gF=q$.

Fix $m\le9$ consecutive integers $A$. Let $E_A$ mean every $a\in A$ has $\gcd(n(g),n(f+ag))>1$. Let $C_A$ mean the combined gcd of $n(g)$ and all the $n(f+ag)$ exceeds one. The second event implies the first. Both probabilities below are conditional on $U$. The first tests individual scalar solver calls. The second tests the existence of a combined certificate.

| Shifts | Independent-residue estimate for $E_A$ | Proposed upper bound for $E_A$ | Proposed upper bound for $C_A$ |
|---|---:|---:|---:|
| $0,\pm1$ | $6.4\cdot10^{-4}$ | $9.035\cdot10^{-4}$ | $7.792\cdot10^{-4}$ |
| $0,\pm1,\pm2$ | $1.68\cdot10^{-5}$ | $2.862\cdot10^{-5}$ | $2.132\cdot10^{-5}$ |
| $-4,\ldots,4$ | $1.34\cdot10^{-8}$ | $3.470\cdot10^{-8}$ | $1.619\cdot10^{-8}$ |

These are fractions of all $U$ pairs, including pairs returned by the first call. They are not conditional on failing that first call. The rounded model values come from the [earlier calculation](https://github.com/ngzhengyu9797/pqc-research-archive/blob/02c5b4f5747b2a82bd7da2aa73f245803ec2524a/puncture/burn/ibe/m1/session/shifts.py). No bound here applies automatically to the actual binary64 generation process, the norm-pass population or the certified-key law. All choices of the list are fixed before the draw.

## 1. A witness for each failed call

Use $U$ for structure. For a failed call choose a rational prime $p$ dividing both norms. Some prime ideal $P_0$ above $p$ contains $g$, and some prime ideal $P_a$ above it contains $f+ag$. Those ideals differ since any common one would contain $f,g$. The unique prime at 2 is excluded, and so is $q$.

For an odd prime $p$ let $d=\operatorname{ord}_{4096}(p)$, $Q=p^d$ and $r=N/d$. Select as regular those with $d=1,2,4,8$ and $Q\le2^{110}$. Such $p$ exceed 8. Indeed for $d>1$ lifting the exponent gives $p=\pm1\bmod(4096/d)$, hence $p\ge511$. If two distinct shifts use the same regular $p$, their $P_a$ must differ. Otherwise the ideal contains $(a-b)g$, hence $g$ and $f$.

Group the labelled shifts by their chosen rational prime. A regular prime assigned a block of $t$ shifts has at most $(r)_{t+1}=r(r-1)\cdots(r-t)$ ordered choices of ideals. A single $P_0$ suffices for the entire block, even when $g$ vanishes at several places above $p$.

## 2. Simultaneous probability without the independent-residue assumption

Fix one such assignment involving only regular primes. First constrain $g$ to vanish at each $P_0$. For each realized $g$, constrain $f$ at each $P_a$ to equal $-ag$. These values may depend on $g$. Independence of the two polynomials and a uniform bound for **every** prescribed value suffice. Drop all unneeded requirements of $U$ except the allowed parity pairs at 2. Exactly three parity pairs are allowed because the unique prime above 2 cannot contain both.

In any one parity case the two residue-space sizes are

$$
 W_g=2\prod_{p}Q_p,\qquad W_f=2\prod_p Q_p^{t_p}.
$$

Both are at most $2^{991}$ since $m\le9$. By [math-note.md](math-note.md) §3.1 each specified probability differs from its reciprocal size by at most $2^{-30000}$. The relative error in each is at most $2^{-29009}$. Summing the three parity cases bounds the probability for this assignment by

$$
 \tfrac34(1+2^{-100})\prod_p Q_p^{-(t_p+1)}.
$$

This argument uses the unconditioned ideal draw for the upper bound on $U\cap E_A$. It never asserts a uniform conditional distribution given $U$.

For clarity, the key Fourier estimate works because a pulled-back nonzero character has a centered integer frequency vector $z$ with denominator $D$ the product of its active primes. Modulo each active prime, the span of the signed rotations of $z$ lies in a space of dimension at most the selected residue dimension $k_p$. Thus $\prod p^{N-k_p}$ divides the nonzero multiplication determinant of $z$. Hadamard gives $\|z/D\|^2\ge W^{-2/N}\ge 1/2$. Poisson summation for rounding, followed by independence of the coefficients, bounds the character by $3^N\exp(-\pi^2\sigma^2)<2^{-30000}$. The earlier note gives the details, including parity.

## 3. Count labelled blocks

Let $w_{p,t}=(r)_{t+1}/Q^{t+1}$. The union over assignments of regular witnesses has probability at most

$$
 \tfrac34(1+2^{-100})\,m![x^m]\prod_{p\ \mathrm{regular}}
 \left(1+\sum_{t=1}^m w_{p,t}\,x^t/t!\right).
$$

Each factor can be used for at most one block. The multiplier $m!/\prod t_p!$ assigns the shift labels. Overcounting pairs with multiple possible witnesses is safe. For $C_A$ a single prime must serve every shift, so replace the coefficient expression by $\sum_p w_{p,m}$.

Use the full factors for split primes through $B=10^9$, including the two candidate $q$ values as a harmless overcount. For all other regular primes bound their product coefficientwise by the exponential of the sum of the nonconstant terms. For each $t$ the following quantities bound the sum of those weights.

* For split primes above $B$ put $M=4096$ and $K=\lfloor(B-1)/M\rfloor$. Summing all $1+Mk$ with $k>K$ and integrating gives $(N/M)^{t+1}/(tK^t)$. At $t=1$ use the sharper bound in §5.
* For each $d=2,4,8$ put $H=4096/d$, $h=H-1$, $l=d(t+1)$. The two progressions $\pm1\bmod H$ cost at most $2(N/d)^{t+1}(h^{-l}+h^{1-l}/(H(l-1)))$. This uses their first possible terms and a decreasing integral.

## 4. Irregular witnesses and the denominator

Charge at most $2^{-59}$ **per shift** for an irregular witness on $U$. Here are the details for arbitrary fixed $a$. They also cover the common-ideal bounds used below with $a=0$ and without requiring distinct ideals.

* For $p\le2^{128}$, $d\le8$ and $Q>2^{110}$, a specified pair of ideals costs at most $(Q^{-1}+2^{-30000})^2$ by §3.1, since $Q\le2^{1024}$. Fix $g$ before imposing the $f$ constraint. There are at most $2^{128}N^2$ choices, for a total below $2^{-69}$.
* For $p\le2^{128}$ and $d\ge16$ use the residue point-mass bound $b_p\le 1/p+1/(\sigma\sqrt{2\pi})$ from [math-note.md](math-note.md) §3.4. After fixing other coefficients, the first $d$ form a basis in the residue field. The cost for the two polynomials is at most $b_p^{2d}$ even for nonzero prescribed $f$ residues. For $p\ge2^{14}$, $64\le p<2^{14}$ and odd $p<64$ use $1/128,1/32,1/2$, respectively. In the last range $d\ge64$. The three totals are at most $2^{-74},2^{-124},2^{-100}$.
* For $p>2^{128}$ first fix $g$. On $U$, $g\ne0$. Except for probability below $2^{-120}$ all its coefficients have absolute value at most 1024. Then $n(g)\le\|g\|_2^N<2^{16N}$ has at most 256 prime factors above this cutoff. For each such prime and each of at most $N$ ideals the prescribed $f$ residue costs at most $2^{-80}$. Indeed, leave the 16 coefficients at exponents $jN/16$ free. On any product of integer blocks of length 64 the map to the residue field is injective. A nonzero difference would have a degree-16 cyclotomic norm at most $(4\cdot63)^{16}<2^{128}$ divisible by $p$. The sum of block maximum masses per coefficient is at most $1/64+2/(\sigma\sqrt{2\pi})<1/32$. This gives $256N2^{-80}=2^{-61}$ before the exceptional draw. Swapping the roles of $f,g$ relative to the earlier note matters here. Conditioning on $g$ fixes the target $-ag$.

For a lower bound on $\Pr(U)$ start with $3/4$ for parity up to the Fourier error. Subtract at most $2N/q$ plus negligible errors for nonunits at $q$. It suffices now to bound odd common prime ideals while both inputs are units modulo $q$. For regular split primes the uniform part is at most $\sum N/p^2\le1/(8N)$ because the first split prime is 12289 and $\sum_{k\ge3} k^{-2}\le1/2$. For the remaining regular primes use the nonsplit allowance at $t=1$ above. The irregular allowance and all Fourier errors here fit inside $2^{-55}$, since there are fewer than $2^{128}N^2$ regular tests. The resulting lower bound exceeds $0.749$ at both moduli. Thus add $m2^{-59}$ to each joint upper bound and divide by $0.749$.

## 5. A small unconditional improvement to the earlier prime tail

Write $W=3\cdot5\cdot7\cdot11\cdot13=15015$. For $k>K$, retain only $\gcd(1+Mk,W)=1$. This keeps every prime in the range. For each retained $k$ in the first period $K+1,\ldots,K+W$, charge

$$
 (N/M)^2\left(k^{-2}+(Wk)^{-1}\right).
$$

The second term covers all later terms of that progression by the integral test. Summing gives at most $4.03981\cdot10^{-7}$ for the split weights at $t=1$. No prime-distribution hypothesis is involved. With the earlier nonsplit and exceptional allowances the total unlisted allowance of [math-note.md](math-note.md) falls below $5.633\cdot10^{-7}$. The resulting **proposed** joint ideal-law intervals before the filter are $[0.02266444226,0.02266556942]$ and $[0.02265887154,0.02265999870]$ in descending $q$ order. This last refinement also uses the earlier note's §§3.2–3.5. The short-shift bound itself avoids its first-zero Bonferroni comparison.

## Numerical checks and limits

[shifts_bound.py](../experiments/bounds/shifts_bound.py) uses a sieve, fractions and upward integer rounding with denominator $2^{144}$. [independent_count.py](../experiments/bounds/independent_count.py) uses a separate prime list, ordinary polynomial multiplication, an explicit finite exponential series and upward decimal rounding. It checks the two conditional columns for every $m=1,\ldots,9$ and checks the counting identity directly for three primes through six labels. These are numerical checks by the same author. A fresh reader should independently audit the witness assignment, applicability of the low-dimensional Fourier lemma, all exceptional ranges and the conditioning. Neither this calculation nor M1 proves an error rate after the Gram–Schmidt filter. Changing which proposals are admitted would change the law in the Decision-NTRU premise.
