# Which integer lists always recover the index?

**Proposed extension for review.** The report gives sufficiency for consecutive shifts and a necessary condition at split primes. The same reasoning gives a necessary and sufficient test at *every* prime.

Fix $N\ge2$ a power of two. In $R=\mathbb Z[\zeta_{2N}]$, let $r_p$ be the number of distinct prime ideals above $p$. Let $A$ be a nonempty finite set of integers, fixed independently of $f,g$. Write $n(h)$ for the absolute field norm, with $n(0)=0$.

The following conditions are equivalent.

1. For every $f,g$ with $(f,g)\ne(0)$, the gcd of $n(g)$ and all $n(f+ag)$ for $a\in A$ is $[R:(f,g)]$.
2. The same test returns one for every pair generating the unit ideal.
3. At every rational prime $p$, the image of $A$ modulo $p$ contains at least $r_p$ elements.

## Proof

**3 implies 1.** For nonzero $g$, at each prime ideal $P\mid p$ put $m_P=\min(v_P(f),v_P(g))$, with $v_P(0)=+\infty$. The index has $p$-valuation $\sum_{P\mid p}[\kappa(P):\mathbb F_p]m_P$ because $R$ is the full ring of integers and prime ideal norms multiply. Every tested norm has at least this valuation.

If $g$ attains every minimum over $p$, it suffices by itself. Otherwise at least one place has $v_P(g)>m_P$. There $f+ag$ attains the minimum regardless of $a$. At each other place divide locally by a uniformizer to the power $m_P$. The residue of the scaled $g$ is nonzero. Cancellation excludes at most one class from the prime field, even in a larger residue field. At most $r_p-1$ classes are excluded. Condition 3 leaves a shift attaining the entire required valuation at this $p$. The choice may depend on $p$. Taking the gcd proves 1. For $g=0$ use the principal ideal of $f$ directly. If both are zero the gcd convention is zero while the index is infinite, hence the exclusion.

**1 implies 2** by the definition of the index.

**2 implies 3.** Suppose $A$ occupies $s<r_p$ classes. Label distinct places $P_0,P_1,\ldots,P_s$ over $p$. First choose $g$ by the Chinese remainder theorem, zero at $P_0$ and one at all other places over $p$. This $g$ is nonzero. Choose $f$ equal to one at *every* prime ideal dividing $(g)$, and $-a_i$ at $P_i$ for representatives $a_i$ of the $s$ classes, $1\le i\le s$. These finite conditions are compatible, since none of $P_1,\ldots,P_s$ divides $(g)$. Thus $(f,g)=R$. Yet $p$ divides $n(g)$ and every $n(f+ag)$ tested. This contradicts 2. The second CRT step is what rules out unintended common factors away from $p$.

## Consequences and a small example

For odd primes $r_p=N/\operatorname{ord}_{2N}(p)$. At 2 there is one place. If an odd $p$ splits completely then $p\ge2N+1$. Otherwise write $2N=2^k$, $\operatorname{ord}_{2N}(p)=2^j$ with $j\ge1$. The 2-adic lifting formula gives $k\le\max(v_2(p-1),v_2(p+1))+j$, hence $2r_p\le p+1$. Therefore $r_p\le\min(p,N)$ and any $N$ consecutive integers suffice. A split prime exists by Dirichlet's theorem, so fewer than $N$ fixed integer shifts cannot work universally. This says nothing about the number required by one input or an adaptive method.

The split-prime condition alone misses examples. For $N=4$, $A=\{0,3,6,9\}$ has four distinct classes at every split prime, yet only one at $p=3$ where $r_3=2$. Take

$$f=X^2-X-1,\qquad g=X^2+X-1.$$

The norm of $g$ is 9. The four listed norms are 9, 1296, 15129 and 69696. The norm at shift one is 64. This proves coprimality while the four listed shifts fail. See sanity.py.

The same sufficiency proof applies to the monomial probes $0,1,X,\ldots,X^{N-2}$. At each odd place their residues are distinct because the image of $X$ has exact order $2N$. At 2 the sole place is already covered by the excess-place argument. This recovers multiplicities for this list as well. The prior preprint's Theorem 27 gives the primitive-pair monomial result. No literature-priority claim is made here.
