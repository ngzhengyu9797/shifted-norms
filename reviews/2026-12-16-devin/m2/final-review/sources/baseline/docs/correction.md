# Recovering an integral NTRU solution by a modular correction

Independent research note, 14 December 2026. Proposed proof and prototype for review. No priority or security claim. Only synthetic public inputs were tested.

## Motivation

The [P4 fallback](https://github.com/ngzhengyu9797/pqc-research-archive/blob/c57941ccc246366fd79222036d00f674723c58af/puncture/burn/ibe/PILOT4_N2048.md#L24-L51) tries to solve the ordinary equation after replacing $f$ by $f+ag$. That approach succeeds when one such pair has coprime scalar norms. [M1 §A.3–A.6](https://github.com/ngzhengyu9797/pqc-research-archive/blob/02c5b4f5747b2a82bd7da2aa73f245803ec2524a/puncture/burn/ibe/m1/session/FROZEN_DERIVATION.md#L44-L76) distinguishes that condition from a combined gcd of 1. The [earlier construction](ideal-index.md) produced exact solutions using large integral adjugates of several inputs.

Here the same combined condition can instead be used to correct **one** scaled tower solution. The new calculations involving the shifted inputs can be done modulo a scalar gcd. Neither a factorization of that gcd nor a single individually successful shift is required. The final division automatically preserves the exact half-open projection interval. A separate check of that interval remains useful for testing the implementation.

## 1. Scaled solution

Let $R=\mathbb Z[X]/(X^N+1)$ for $N\ge2$ a power of two, and $q$ an odd project modulus. Write $n(h)$ for the absolute field norm. Exclude the zero pair. Put $d=\gcd(n(f),n(g))$. In the ordinary exact tower algorithm the scalar base case has integers $u,v$ with

$$
 u n(f)+v n(g)=d.
$$

Where the current code refuses for $d>1$, the experimental calculation takes the scalar outputs $-qv,qu$ and continues the usual lifts. Each lift preserves the determinant because $f(X)f(-X)$ is the embedded norm to the next smaller ring, and likewise for $g$. Subtracting a multiple of $(f,g)$ preserves it too. The result $(F_d,G_d)$ therefore satisfies

$$
 fG_d-gF_d=qd.
$$

No change to the public key is used. For $d=1$ this is already the usual output. For even $d$, the unique prime over 2 contains both $f$ and $g$, so the target equation with odd $q$ is impossible. A generator could reject in this case before lifting.

## 2. A small modular certificate

For each shift $a$ put $h_a=f+ag$. Compute $j_a$ with $h_a j_a=n(h_a)$ using the same tower adjugate recurrence modulo $d$. Concretely the bottom adjugate is 1. At the next level multiply its embedding by $h_a(-X)$. Reduction modulo $d$ commutes with every step. No division in a composite residue ring is needed.

If $\gcd(d,n(h_{a_1}),\ldots,n(h_{a_s}))=1$, integer extended gcd gives coefficients $b_i$ with $\sum b_i n(h_{a_i})=1\bmod d$. Thus

$$
 A=\sum b_i j_{a_i},\qquad B=\sum a_i b_i j_{a_i},\qquad Af+Bg=1\bmod d.
$$

In the prototype these are running sums, with each successive gcd step reweighting both old sums. Scalar norms are needed only modulo $d$, since $\gcd(D,t)=\gcd(D,t\bmod d)$ for every running $D\mid d$.

A short list may fail to certify a solvable input. Continuing until the shifts including 0 cover $N$ consecutive integers gives a complete test of $(f,g)=R$ by the [prime avoidance proof](ideal-index.md). For convenience, if $(f,g)=R$ and $p\mid d$, at least one prime over $p$ contains $g$ and forbids no shift. Each other prime over $p$ forbids at most one class modulo $p$. The number $r$ of primes over $p$ is at most $\min(p,N)$. For split odd primes $p\equiv1\bmod 2N$ this is immediate. Otherwise for odd $p$ the order of $p$ modulo $2N$ is $2^j$, $j\ge1$. The valuation identity $v_2(p^{2^j}-1)=\max(v_2(p-1),v_2(p+1))+j$ gives $2r=2N/2^j\le p+1$. For $p=2$ there is a single prime. Hence each $p$ has at least one permitted shift in the full list. These shifts may differ across $p$. Conversely a prime ideal containing both inputs rules out a combined gcd of one. If either input is a unit modulo $q$, the ideal condition is equivalent to solving $fG-gF=q$. Both units are required by the project's generator. Without either unit, solving the equation may be possible for a proper ideal.

## 3. Divide exactly and retain the canonical representative

For odd $d$ take the unique coefficientwise centered representative

$$
 k=AF_d+BG_d\bmod d,\qquad |k_i|\le(d-1)/2.
$$

Since $fG_d=gF_d\bmod d$, multiplication by $f$ gives $kf=F_d\bmod d$ and multiplication by $g$ gives $kg=G_d\bmod d$. Now set

$$
 F=(F_d-kf)/d,\qquad G=(G_d-kg)/d.
$$

All coefficients divide exactly in the integral ring. The determinant becomes $q$. The correction is independent of the modular certificate, because any two such values of $k$ agree after multiplication by both $f$ and $g$ modulo $d$, and $Af+Bg=1\bmod d$.

Use $h^*$ for the image of $h$ under the involution $X\mapsto X^{-1}$. Write

$$
 t_d=(F_d f^*+G_d g^*)/(ff^*+gg^*).
$$

The exact final reduction in the scaled tower gives $-1/2\le (t_d)_i<1/2$. By linearity the corrected projection is $t=(t_d-k)/d$. The centered bound on $k$ yields

$$
 -d/2\le(t_d)_i-k_i<d/2.
$$

Dividing by $d$ proves the original half-open interval. No second reduction is necessary. This relies on odd $d$, centered representatives and an already reduced scaled pair. When $(f,g)=R$, any two exact solutions differ by a multiple of $(f,g)$ over $R$, by the Bézout relation. Their projection coefficients differ by integers, so two reduced solutions must agree.

## 4. Two witnesses at the project's dimension

With $N=2048$, both rows below have $d=503369729=12289\cdot40961$. For $h=c+bX$ the norm is $c^{2048}+b^{2048}$. Thus the individual refusals are directly checkable with integer powers.

| $q$ | $f$ | $g$ | GS test divided by $q$ | C3 log base two |
|---|---|---|---:|---:|
| 16760833 | $-1656+1931X$ | $3111+1160X$ | 1.043804 | −29.6126 |
| 8380417 | $2346+343X$ | $-1781+756X$ | 1.117470 | −29.4179 |

For both, $\gcd(n(g),n(f+g))=12289$ and $\gcd(n(g),n(f-g))=40961$. The three P2 calls on $f,f+g,f-g$ with the same $g$ were all refused. Combining the two shifted residues worked in either order, with exactly equal outputs. Both inputs passed the initial tests. The corrected solutions passed C0, C1, C2 and C3 under [setup v1](https://github.com/ngzhengyu9797/pqc-research-archive/blob/c57941ccc246366fd79222036d00f674723c58af/puncture/burn/ibe/extract/setup_v1.py). These sparse inputs were deliberately constructed for arithmetic tests and must never be used as private keys. This establishes no probability under the proposal law. The comparison concerns the specified three individual calls only. Other shifts or orientations may work individually.

## 5. Evidence and boundaries

* The 12 original P3 solvable refusals and the separate 42 and 49 solvable refusals from earlier public streams all yielded exact reduced solutions. In this selected set, 94 combined certificates needed $+1$ only and nine needed $-1$ as well. Here needing both trials does not imply that both residues were essential. The sparse examples specifically test that case.
* On the original 12 fixtures the reduced-output hashes matched the P4 transformation using the pinned P2 solver with verification on and FLINT polynomial multiplication. Four other hashes matched the earlier full-adjugate construction. The other 87 were checked for exact equation and reduction, without an independent output comparison. C0–C3 were rerun only on the two sparse examples in this work.
* In 55,122 small tests the classification matched the integer Hermite normal form of the ideal lattice. This includes two separately rejected all-zero inputs. Of 20,000 degree-eight trials, 153 needed a longer list than $0,\pm1$.
* The median CPU time of the correction was 12.239 ms over the 103 fixtures. The scaled solve took a median 1.134 s on the same fixtures. The correction includes modular certification, division and an equation check. The independent projection recomputation is excluded from both timings. These figures measure a prototype, not an end-to-end speedup. A single unsuccessful base-case rejection is cheaper than solving.
* A practical experiment can compute the certificate after descending to the scalar gcd and before spending time on the upward lift. The current research script lifts first to isolate the algebra. Worst-case $d$ and the number of shifts could both be large. The prototype has no constant-time claim.
* The existing generator still refuses the additional pairs. Using the method to admit them would change the key distribution in the Decision-NTRU assumption. This result neither changes the KEM's security proof nor resolves secure erasure, reliability under an altered law, or either symbolic hardness premise. No dependence on ERH is used. Literature priority remains open.
