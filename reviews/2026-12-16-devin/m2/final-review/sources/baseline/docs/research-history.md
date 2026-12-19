# How the seven findings developed

The project began with a question about **offline first messages**. Could a recipient keep one public key, erase the ability to decrypt a processed message, and keep receiving through surviving slots? Plain ML-KEM with a reusable key was the baseline. In the experimental scheme, setting up those slots required solving an equation. A surprise in the setup logs led to a separate mathematical question.

**If the solver refuses a pair of inputs, does that mean the equation has no solution?**

This account follows the pilot reports, derivations and recorded experiments. It groups related ideas together. The result numbers below refer to the seven entries in the [README](../README.md). The work used AI assistance and remains open to review.

## The observation that changed the question

The equation is $fG-gF=q$. The target $q$ is an odd prime in our trials. The inputs $f,g$ and the unknowns $F,G$ are polynomials in $R=\mathbb Z[X]/(X^N+1)$, with $N$ a power of two. In the main experiments $N=2048$. The solver repeatedly halves the degree until it reaches two integers, the absolute norms $n(f)$ and $n(g)$. The implementation stops if their greatest common divisor $d$ exceeds one.

The second pilot described the generator as accepting solvable inputs subject to its other checks. The [third pilot corrected that description](https://github.com/ngzhengyu9797/pqc-research-archive/blob/c57941ccc246366fd79222036d00f674723c58af/puncture/burn/ibe/PILOT3_N2048.md#L68-L90). It constructed inputs whose norms shared the enormous factor $5^{1024}$. The solver refused them. Stopping the recursion one level earlier and using arithmetic in the Gaussian integers produced exact solutions at both project moduli.

The distinction was already present in [earlier work by Pornin and Prest](sources.md). The next experiment showed why the distinction matters in practice. At the larger modulus, the [P3 trial](https://github.com/ngzhengyu9797/pqc-research-archive/blob/c57941ccc246366fd79222036d00f674723c58af/puncture/burn/ibe/PILOT3_N2048.md#L210-L234) recorded **113 solver refusals** among 12,296 proposals. Replaying those refusals gave two very different outcomes.

| Outcome in the [P4 replay](https://github.com/ngzhengyu9797/pqc-research-archive/blob/c57941ccc246366fd79222036d00f674723c58af/puncture/burn/ibe/PILOT4_N2048.md#L24-L51) | Cases | Decisive check |
|---|---:|---|
| Impossible | 101 | Evaluating at $X=1$ modulo 2 forces the left side to be even, while $q$ is odd. |
| Solvable | 12 | Changing one input and then transforming the answer back produced exact solutions. |

That split made a concrete goal possible. Find a test that distinguishes a genuine obstruction from information lost when reducing the problem to two integers.

## Findings 1 and 2 · From a change of input to the exact ideal index

Replace $f$ by $h=f+ag$. If the solver returns $hG-gU=q$, then setting $F=U-aG$ recovers the original equation. This works because adding a multiple of $g$ leaves the ideal $(f,g)$ unchanged, even though the integer norm of $f$ can change. The replay recovered eight cases with $a=1$ and the remaining four with $a=-1$.

The next observation came from a **separate set of 91 selected inputs**. In four, combining what two tests had learned was enough even when the latest test still failed on its own. For example, at [position 45,566](../experiments/ideals/bezout.txt) the first gcd was 331,777. After replacing $f$ by $f+g$, the gcd with $n(g)$ was 12,289. Both exceed one, but they are coprime. No prime survived both tests. The [small worked example](../README.md#an-example-by-hand) makes this distinction visible without large polynomials.

**Finding 1.** This suggested keeping a running gcd. A rational prime can divide both norms because $f$ and $g$ vanish in different components above that prime. When $f$ and $g$ generate the whole ring, each component where $g$ is nonzero rules out at most one shift class, since $f+ag=0$ there fixes $a$. When the prime divides $n(g)$, at least one component rules out none. There are at most $N$ components over any prime, and the [residue-class count](ideal-index.md) also covers primes smaller than $N$. This gives the [criterion using $N$ consecutive shifts](math-note.md). A different shift may clear each prime. A [constructed degree-2048 example](../experiments/ideals/check_tight.json) still had gcd 12,289 after shifts 0 through 2,046. The last shift cleared it.

**Finding 2.** The question then changed from “Is the gcd one?” to “What do its remaining prime powers measure?” At each prime ideal, factor out the smaller of the valuations of $f$ and $g$. The same argument now avoids *extra* cancellation. This yields the proposed [exact index identity](ideal-index.md) for a nonzero ideal and any set $A$ of $N$ consecutive integers.

$$
\gcd\bigl(n(g),\{n(f+ag):a\in A\}\bigr)=[R:(f,g)].
$$

The right side counts the residue classes modulo the generated ideal. To check the proposed equality independently of the shifted-norm calculation, the [matrix experiment](../experiments/ideals/ideal_norm.py) built the ideal from signed rotations of the two inputs. It compared the integer lattice index with the gcd. The [459,186 checks](../experiments/ideals/ideal_norm.txt) include two zero-pair conventions, where the index itself is infinite.

## Findings 3 and 4 · Turning the certificate into a solution

**Finding 3.** Proving that a solution exists still leaves the problem of computing one. The [first construction](../experiments/ideals/bezout.py) combined full integer adjugates of several inputs. The [modular correction](correction.md) uses a different observation. The ordinary recursion already computes the gcd $d$ before stopping. Retaining that factor gives a scaled solution $fG_d-gF_d=qd$.

To divide by $d$, both output polynomials must become divisible by $d$. Subtracting $k(f,g)$ from $(F_d,G_d)$ preserves the equation. The combined certificate supplies $Af+Bg=1\bmod d$, so choosing $k=AF_d+BG_d\bmod d$ makes both divisions exact. The shifted calculations now need only residues modulo $d$.

Two deliberately constructed [degree-2048 inputs](../tests/test_correction.py) made the difference easy to test. The unshifted gcd was $12289\cdot40961$. The positive shift left 12,289 and the negative shift left 40,961. Combining them worked in either order. These examples test a mechanism. They give no estimate of how often it is needed.

**Finding 4.** Would this correction undo the solver's final reduction? The [exact solver](https://github.com/ngzhengyu9797/pqc-research-archive/blob/c57941ccc246366fd79222036d00f674723c58af/puncture/burn/ibe/PILOT2_N2048.md#L24-L39) already puts each projection coefficient $t_d$ in $[-1/2,1/2)$. After correction that coefficient becomes $(t_d-k)/d$. Choosing the centered representative gives $|k|\le(d-1)/2$ for odd $d$. The interval follows immediately.

$$
-\frac d2\le t_d-k<\frac d2.
$$

The proof uses odd $d$, centered coefficients and an already reduced scaled solution. The [prototype](../experiments/correction/lift.py) recomputes the projection to check the result. All [103 selected inputs](../experiments/correction/stats.txt) produced exact reduced solutions. That count combines the original 12 and the separate 91.

## Findings 5 and 6 · Asking how often a few shifts suffice

**Finding 5.** The short list looked effective on the selected cases. Yet the [exhaustive degree-four test](../experiments/ideals/ideal_norm.txt) found 320 coprime pairs missed by $0,1,-1$. This ruled out a general guarantee for that list. The useful question became the probability of a miss under a specified distribution.

The [M1 study](https://github.com/ngzhengyu9797/pqc-research-archive/blob/02c5b4f5747b2a82bd7da2aa73f245803ec2524a/puncture/burn/ibe/m1/session/M1.md#L26-L43) gave estimates under an independent-residue model. The [follow-up proof](short-shifts.md) instead assigns each failed shift a prime witnessing the failure. Grouping shifts that share a witness accounts for their dependence. For the *combined* gcd to fail, at least one prime must block every shift. Individual calls can each be blocked by different primes.

For the five shifts $0,\pm1,\pm2$, the proposed upper bounds are $2.862\times10^{-5}$ for failure of all individual calls and $2.132\times10^{-5}$ for failure of the combined certificate. Both concern solvable pairs of units under the ideal rounded-normal proposal **before** the Gram–Schmidt filter. The corresponding bounds after filtering remain open.

**Finding 6.** The project also investigated whether the OpenAI manuscript on the Extended Riemann Hypothesis could improve the count of large split primes. The [short-interval corollary](sources.md) left an unspecified constant. The original [tail estimate](../experiments/bounds/prime_model.txt) counted every integer of the form $1+4096k$ above a billion, including obvious composites. Excluding multiples of 3, 5, 7, 11 and 13 before bounding the remaining sum cut the split-prime allowance from about $1.024\times10^{-6}$ to [below $4.040\times10^{-7}$](../experiments/bounds/shifts_bound.txt). This step uses elementary sieving and needs no assumption about ERH.

## Finding 7 · Identifying the expensive operation

The manuscript survey also raised a practical question about fast multiplication. [Profiling the Python solver](https://github.com/ngzhengyu9797/pqc-research-archive/blob/02c5b4f5747b2a82bd7da2aa73f245803ec2524a/puncture/burn/ibe/m1/session/M1.md#L346-L362) put much of the time in its polynomial product. Substituting FLINT isolated the cost of that operation. The [two follow-up comparisons](../experiments/benchmarks/paired.txt) kept all eleven residual checks enabled and returned identical output polynomials. The measured solve ratios were 6.64× and 7.91×. FLINT is an existing library. These timings measure one solve at each modulus and exclude filling the receiver's slot pool.

## What the record supports

The project owner set the offline-message goal and asked whether recent OpenAI mathematics manuscripts could help. The initial solver refusals and shifted-input recovery were already recorded in the pilot work before the manuscript review. OpenAI models and Devin assisted with the mathematical proposals, implementation and checks. The [M1 exposure record](https://github.com/ngzhengyu9797/pqc-research-archive/blob/02c5b4f5747b2a82bd7da2aa73f245803ec2524a/puncture/burn/ibe/m1/session/M1.md#L62-L72) explains which conclusions were already in the brief. Agreement on a supplied question is useful evidence, but it cannot establish independent discovery.

The archive still rejects the recovered pairs. Accepting them would change the distribution used in its Decision-NTRU assumption. These findings concern setup arithmetic. The [review questions](../CONTRIBUTING.md) and [prior-work notes](sources.md) identify what still needs a mathematical reader before making a novelty or security claim.
