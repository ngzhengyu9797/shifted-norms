# What the gcd of shifted norms measures

Proposed mathematical result for a fresh reader. I have not established priority. Relevant search terms include fixed divisors of binary norm forms, content of a norm polynomial, ideal norms, prime avoidance and two-generator ideals.

## An exact index identity

Let $N\ge2$ be a power of two, let $R=\mathbb Z[X]/(X^N+1)=\mathbb Z[\zeta_{2N}]$, let $n$ denote the absolute norm and let $A$ consist of any $N$ consecutive integers. For $I=(f,g)\ne(0)$ I get

$$
 D=\gcd\bigl(n(g),\{n(f+ag):a\in A\}\bigr)=[R:I].
$$

The right side is the absolute ideal norm. The formula retains **all prime powers** even when the ideal is proper. For two zero inputs take $D=0$ separately. The index of the zero ideal is infinite.

**Proof.** The ring is the full ring of integers of a cyclotomic field. At a rational prime $p$ write $m_P=\min(v_P(f),v_P(g))$ and let $d_P$ be the residue degree for $P\mid p$. Use $v_P(0)=+\infty$. Every norm in the gcd is divisible by $p^{e_p}$ for $e_p=\sum_{P\mid p} d_Pm_P$, since the elements belong to $I$. This is the exponent of $p$ in $[R:I]$.

If $v_P(g)=m_P$ for every $P$ above $p$, $n(g)$ already attains that exponent. Otherwise some $P$ has $v_P(g)>m_P$ and at that place $f+ag$ has exactly the required valuation for every $a$. At any other place divide locally by a uniformizer to power $m_P$. The resulting two residues are not both zero. A cancellation is impossible or excludes just one class $a\bmod p$. Thus if $r$ is the number of primes above $p$, at most $r-1$ classes are forbidden.

There are at least $r$ classes in the list. Above 2 the prime is unique. A split odd $p$ exceeds $N$. For any other odd $p$ write $2N=2^k$ and $d=\operatorname{ord}_{2N}(p)=2^j$ with $j\ge1$. Then

$$
 k\le v_2(p^{2^j}-1)=\max(v_2(p-1),v_2(p+1))+j,
 \qquad 2r=2^{k-j}\le p+1.
$$

Consequently $r\le\min(p,N)$. A permitted $a$ attains all the minima over this $p$. Taking the minimum over the list separately at each rational prime proves the identity. If $g=0$ the same conclusion follows directly from the norm of $f$.

When $f$ or $g$ is a unit modulo $q$, $q\in I$ iff $I=R$, so $D=1$ detects solvability of $fG-gF=q$. Without that hypothesis the condition remains $q\in I$. No extra unit hypothesis is needed for the index formula itself.

## Relation to fixed divisors

Let $P(T)=\operatorname{Norm}(f+Tg)$, an integer polynomial of degree at most $N$ with coefficient $n(g)$ on $T^N$. Its fixed divisor is the gcd of $P(a)$ over all integers $a$. Since $\Delta^N P=N!\,n(g)$, knowing $n(g)$ and $N$ consecutive values modulo a common divisor forces every further value to vanish modulo that divisor, in both directions. Thus reducing an infinite list to $N$ consecutive values **with the leading coefficient retained** follows directly from finite differences. The ideal-index assertion additionally identifies the gcd with $[R:I]$ using local valuations. A priority search should examine both steps separately.

## From local residues to global coprimality

[Section A.4 of the first derivation](https://github.com/ngzhengyu9797/pqc-research-archive/blob/b6c619f51b992167292ab17e5fc31e0b80aa36ab/puncture/burn/ibe/m1/session/FROZEN_DERIVATION.md#L60-L64) prescribes residues at a split prime $p$. This suffices locally. To obtain global coprimality, first fix a nonzero integral lift $g$ with zero at one prime above $p$ and one at every other prime above it. For each of up to $N-1$ proposed shifts $a$, prescribe $f=-a$ on a different one of the latter primes. Prescribe $f=1$ at the first prime and at every additional prime ideal dividing $g$. There are only finitely many and the prescriptions are compatible by the Chinese remainder theorem. Then $(f,g)=R$ and $p$ divides every norm in the shorter test, including $n(g)$. For $p\ne q$ one may also set both lifts equal to one modulo $q$ while choosing them, to ensure the unit condition. For $p=q$ this version with $g$ a unit is impossible. These constructions do not assert passage of the norm test.

This proves sharpness even for an arbitrary fixed list of at most $N-1$ integer shifts. At degree 2048 the M1 example with $p=12289$ checks directly. The [recorded check](../experiments/ideals/check_tight.json) gives a running gcd of 12289 through shift 2046, then 1 with shift 2047.

## No universal finite list for an individual successful shift

There is a different obstruction if we require $\gcd(n(g),n(f+ag))=1$ for some single shift. For any **finite** list choose distinct split primes $p_a\ne q$, one per shift. Infinitely many exist by Dirichlet's theorem. For every $a$, choose $g$ zero in one component above $p_a$ and one in the others, and $g=1\bmod q$. After lifting it, take $f=1$ at every prime ideal dividing $g$, $f=-a$ in a second component at $p_a$, and $f=1\bmod q$. CRT again applies. Then all listed individual tests fail on a coprime pair of units modulo $q$. There is no contradiction with existence of an input-dependent good shift by CRT or with the $N$-term **combined** gcd.

A small example illustrates the distinction. In the Gaussian integers take $f=11+10i$, $g=7-11i$. The three norms for $f,g,f+g$ are $221,170,325$. The pairwise gcds are $17,5,13$, and the combined gcd is 1. Substitute $i=X^{N/2}$ to obtain the same phenomenon at degree 2048, since each norm becomes the corresponding norm raised to the power $N/2$. Neither project modulus divides any of the three.

## Numerical and constructive checks

[ideal_norm.py](../experiments/ideals/ideal_norm.py) compares the full gcd with the index from a row Hermite normal form of the signed rotations of $f,g$. Counts include two zero ideals as separate rank-zero checks. There were 459,186 comparisons and no disagreement, including 28,561 exhaustive degree-2 cases, 390,625 exhaustive degree-4 cases, 20,000 new random degree-8 cases and 20,000 additional degree-8 cases with both inputs multiplied by 6. The degree-4 list $0,1,-1$ missed 320 coprime pairs. My degree-8 draws use a separate seed, so their counts differ from Devin's.

Two different sets of four cases illustrate the distinction. Among the **12 P3 fixtures** eight get a single successful shift at $+1$ and four only at $-1$ when tried in that order. Among the **91 additional fixtures** of the earlier probability study, four already get a combined gcd of one at $+1$ while $\gcd(n(g),n(f+g))>1$. In all four, $\gcd(n(f),n(f+g))=1$, so reversing the orientation would also work. See [shear_test.txt](../experiments/ideals/shear_test.txt) and [bezout.txt](../experiments/ideals/bezout.txt). The Gaussian example above shows that in general a third term can be essential even after allowing any pair of the three norms.

For the latter four fixtures, [bezout.py](../experiments/ideals/bezout.py) constructs the integral solution directly at degree 2048. For each $h=f,g,f+g$ compute $h^\# h=n(h)$ by relative norms. If $a n(f)+b n(g)+c n(f+g)=1$, set

$$
 G=q(a f^\#+c(f+g)^\#),\qquad F=-q(b g^\#+c(f+g)^\#).
$$

Check $fG-gF=q$, apply the exact nearest projection with half-up ties, and check the equation again along with all residual coefficients in $[-1/2,1/2)$. All four passed. This was an arithmetic check on selected public fixtures. It did not run C0–C3 or replace the generator. No claim is made about the efficiency of this fallback.
