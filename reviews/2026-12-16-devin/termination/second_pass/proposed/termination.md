# Termination and coefficient growth of the scaled solve

**Proposed proof for review.** The object here is the mathematical algorithm in [lift.py, functions adj through scaled](https://github.com/ngzhengyu9797/shifted-norms/blob/9917e68d0697fbd77746a21d2d7c385cca7d7511/experiments/correction/lift.py#L54-L103). The older P1 floating-point iteration is a different algorithm. The [P2 loader](https://github.com/ngzhengyu9797/pqc-research-archive/blob/c57941ccc246366fd79222036d00f674723c58af/puncture/burn/ibe/extract/n2048_p2.py) sets every nontrivial tower degree to exact reduction. P2 still has the original scalar acceptance predicate. Its replay in this bundle is a test of the shifted determinant-$q$ route.

## 1. The recursive procedure

Let $N\ge2$ be a power of two, $R_n=\mathbb Z[X]/(X^n+1)$ at tower degree $n$, $q\ge1$, and $f,g\in R_N$ not both zero. Write $d=\gcd(|N(f)|,|N(g)|)$ using absolute field norms. The scaled procedure returns an integral pair with

$$fG'-gF'=qd.$$

It executes exactly $\log_2 N$ projection roundings. For $N=2048$ this is eleven. The optional final residual check computes one more projection without rounding.

At degree $n>1$ write $\overline h=h(-X)$, distinct from complex conjugation $h^*=h(X^{-1})$. Descend using $h\overline h=h_\downarrow(X^2)$. The rings are domains and nonzero elements stay nonzero under the descent. At degree one the two integers are the norms. The extended Euclidean algorithm terminates, returning $uf_1+vg_1=d$. Return $(-qv,qu)$. If both inputs were zero the implementation would raise at this base case.

On ascent take $F=F_\downarrow(X^2)\overline g$ and $G=G_\downarrow(X^2)\overline f$. Substitution preserves the determinant. Form

$$
D=ff^*+gg^*,\qquad A=Ff^*+Gg^*,\qquad t=A/D.
$$

At every complex embedding $D$ is a positive real number. The adjugate recursion computes $D B=z$ with $z$ a positive integer. Indeed each descent halves the degree, and multiplication by the conjugate under $X\mapsto-X$ lifts the inverse numerator. Dividing numerator and denominator by a common positive integer at any level preserves the quotient. No zero denominator occurs.

Choose $b_i=\lfloor t_i+1/2\rfloor$ on the power-basis coefficients. Subtract $b(f,g)$ from $(F,G)$. The determinant is unchanged and the new projection is exactly $t-b$, with each coefficient in $[-1/2,1/2)$. A tie at $+1/2$ becomes $-1/2$. There is no loop that must converge. This proves termination over exact integers, assuming terminating integer primitives.

## 2. A uniform, deliberately loose height bound

Take $M=\max(2,\|f\|_1,\|g\|_1)$ at the top, with coefficient 1-norm. Put

$$
T=M^N,\quad P=2^N T^2,\quad L=N(NT+qT^2).
$$

A sufficient bound on absolute values of coefficients and scalar numerators and denominators exposed by the scaled solve is

$$B=16(N+1)LPT.$$

Use a conventional reduced extended gcd at the scalar base so $|u|,|v|\le T$, including a zero input by taking its coefficient zero. Any implementation using a different representative can normalize it by a single integer division. The bound is for the displayed mathematical operations, excluding internal scratch representations of multiplication and gcd libraries.

**Tower inputs.** Negacyclic product is submultiplicative for the coefficient 1-norm. The sign changes and even lift preserve that norm. At degree $n=N/s$ both inputs thus have norm at most $H=M^s$, whence $H^n=T$ and $d\le T$.

**Reduced outputs.** For any nonzero input at that degree, the product of the absolute values at its $n$ embeddings is a positive integer. Each factor is at most $H$, so each is at least $H^{1-n}$. Thus at every embedding $\sqrt{D}\ge H^{1-n}$. For a reduced solution with current projection $t$,

$$F=ft-qd\,g^*/D,\qquad G=gt+qd\,f^*/D.$$

At each embedding $|t|\le n/2$. Hence both coordinates have absolute value at most $nH/2+qdH^{n-1}\le NT+qT^2$. Each power-basis coefficient is an inverse Fourier average over the roots, bounded by the same quantity. Both 1-norms are at most $L$. This holds at the base as a size estimate directly from the gcd coefficients. It avoids multiplying a loose per-level rounding loss through the tower.

**Temporary values.** Before reduction each lifted coordinate has 1-norm at most $LH$. Write $W=2H^2$. Then $\|D\|_1\le W$ and $\|A\|_1\le LW$. The adjugate recursion on $D$ has numerator norm at most $W^{n-1}$ and scalar denominator at most $W^n$. Induct on $n$, squaring the input bound on descent and charging one factor $W$ on ascent. Intermediate downward products are bounded by $W^n$ too. The exact divisions by contents can only decrease these estimates. Now $W^n=2^nT^2\le P$. The projection numerator has 1-norm at most $LP$, and the rounding vector has 1-norm at most $LP+n$. The products to subtract have norm at most $H(LP+n)$. These bounds, the scalar doubling in half-up rounding and the determinant and adjugate checks all fit under $B$. Unfolded polynomial convolutions satisfy the same product bound before folding.

Consequently the exposed integer bit lengths are $O(N\log M+N+\log q)$. For illustration, $N=2048$, $q=16760833$ and input coefficients bounded by 1024 permit $M=2^{21}$ and give a cap of 217,138 bits of magnitude. The Gaussian law has unbounded support. This example supplies no universal fixed memory allocation. Runtime, stack limits, library internals, constant-time operation and setup acceptance are separate questions.

## 3. Correcting and dividing

For $Af+Bg=1\bmod d$, put $k=AF'+BG'\bmod d$. The determinant is zero modulo $d$, so $kf=F'$ and $kg=G'$ modulo $d$. Subtract $k(f,g)$ and divide by $d$. The result has determinant $q$. This is the sign convention of the code. A formulation that adds the correction uses the negative representative.

If $(f,g)=R_N$, then $d$ is odd because there is only one prime over 2. For odd $d$, choose each $k_i$ between $-(d-1)/2$ and $(d-1)/2$. If the scaled pair is reduced, then $(t_i-k_i)/d$ belongs to $[-1/2,1/2)$ directly. The upper endpoint stays strict. The case $d=1$ has $k=0$. The certificate search is also finite for the default list of $N-1$ additional shifts, with the zero shift already included via $d$. An arbitrary external iterator is outside this claim.

The size bound above covers the scaled solve. The modular step uses reduced residues, a separate finite list and exact divisions. It does not authorize changing the sampling law of the parent project.
