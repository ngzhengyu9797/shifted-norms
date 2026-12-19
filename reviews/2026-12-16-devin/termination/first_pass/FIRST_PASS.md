# FIRST_PASS — termination and integer growth of the exact scaled NTRU solve

Blind first pass, frozen. Object: `experiments/correction/lift.py`, functions `adj` … `scaled` (plus `certificate`, `finish` for Q3),
repository `ngzhengyu9797/shifted-norms` at commit `9917e68d0697fbd77746a21d2d7c385cca7d7511` (detached checkout; nothing else of the repository was opened).

Status labels used below: **[P]** proved here; **[N]** checked numerically (finite range stated); **[A]** assumption about a primitive; **[–]** not checked.

## 0. Disclosure of what I saw before deriving

- The task statement itself (it states the invariant `f G' − g F' = q d`, the interval `[-1/2, 1/2)`, and asks about even `d`).
- Files at the pinned commit: `lift.py` in full; `tests/test_correction.py` and `experiments/correction/small.py` (first ~50 lines each).
- A `grep` over `docs/correction.md` at the pinned commit showed me lines 41–69 headings/sentences: "For odd d take the unique coefficientwise centered representative", "the corrected projection is t=(t_d−k)/d", "This relies on odd d, centered representatives and an already reduced scaled pair". So the *answer* to the odd-`d` half of Q3 was seen early; the proof in §4 is my own. I did not read the rest of `docs/`.
- No hint was seen for Q1, Q2 (no size bound appears in the files I read), the even-`d` analysis, or the completeness of the shift list.
- Not opened: any other branch, PR, later commit, `research/`, `reviews/`.

## 1. Setting and notation

`R_n = Z[X]/(X^n+1)`, `K_n = Q[X]/(X^n+1)`, `n | N` powers of two. `σ` ranges over the `n` complex embeddings of `K_n`.
`a* = a(X^{-1})` (complex conjugation in every embedding), `ā = a(−X)`, `N_n(a) = a·ā ∈ R_{n/2}` (relative norm, in `Y = X²`).
Tower: `f_N = f`, `f_{n/2} = N_n(f_n)`; same for `g`. `D_n = f_n f_n* + g_n g_n*`, so `σ(D_n) = |σ f_n|² + |σ g_n|² ≥ 0`.

Size parameter (top level only):

    S   = max_σ sqrt(|σ f|² + |σ g|²)            (σ over the N embeddings of K_N)
    S₁  = sqrt(‖f‖₁² + ‖g‖₁²)  ≥ S              (‖·‖₁ = sum of |coefficients|)
    S_n = max_τ sqrt(|τ f_n|² + |τ g_n|²)         (τ over embeddings of K_n)

Elementary facts **[P]** used throughout, for `a, b ∈ R_n` with coefficient vectors of length `n`:

- (E1) `|a_i| ≤ ‖a‖₂ ≤ max_σ |σ a|` (Parseval: `‖a‖₂² = (1/n) Σ_σ |σ a|²`), and `max_σ |σ a| ≤ ‖a‖₁`.
- (E2) Every coefficient of the *unreduced* integer product `a·b ∈ Z[X]` is `≤ ‖a‖₂‖b‖₂ ≤ max_σ|σ a| · max_σ|σ b|` (Cauchy–Schwarz); the same bound holds after folding `X^n = −1`.
- (E3) `S_n ≤ S^{N/n}`: `|τ f_n|² + |τ g_n|² = Π_{σ|τ}|σ f|² + Π_{σ|τ}|σ g|² ≤ Π_{σ|τ}(|σ f|²+|σ g|²)`.
- (E4) If `(f,g) ≠ (0,0)` then `(f_n, g_n) ≠ (0,0)` and `σ(D_n) > 0` for all `σ` (`K_n` is a field, norms of nonzero elements are nonzero), `N(D_n) = Π_σ σ(D_n)` is a positive integer, hence `S_n ≥ 1`, and `σ_j(D_n) ≥ S_n^{−2(n−1)}`.
- (E5) `d² ≤ N(D_n)` for every level `n`: `N(D_n) = Π_σ(|σ f_n|²+|σ g_n|²) ≥ N(f)² + N(g)² ≥ d²`. Hence `d ≤ S_n^n ≤ S^N`.

Precondition found (not a termination issue): inputs must be given with degree `< n`; otherwise `vec` asserts or `mul` folds only once. `q` only enters as an integer factor.

## 2. Q1 — termination, exactness of every division, number of roundings

**Theorem 1 [P].** For every `(f,g) ≠ (0,0)` of degree `< N`, `scaled(f,g,N,q)` terminates without raising, all assertions hold, and it returns integral `(F,G,d)` with `f G − g F = q d`, `d = gcd(|N(f)|,|N(g)|) ≥ 1`, and the projection `t = (F f*+G g*)/(f f*+g g*)` has all coefficients in `[−1/2, 1/2)`. Assumption: the integer primitives (`fmpz` arithmetic, `gcdext`, `math.gcd`, floor division) terminate and are correct. For `(0,0)` it raises `ValueError` at degree one.

Complete inventory of control flow and divisions in `adj`…`scaled`:

| Item | Where | Why finite / exact |
|---|---|---|
| Recursion of `scaled` | `n → n/2` until `n == 1` | depth `log₂N + 1`, one recursive call per level, no loop around it |
| Recursion of `adj` | `n → n/2` until `n == 1` | depth `log₂n + 1`, called once per `project` |
| `for`/comprehensions in `mul`, `star`, `bar`, `up`, `red`, `reduce` | bounded by list lengths `≤ 2n−1` | finite; there is **no `while` loop** anywhere in `adj`…`scaled` |
| `assert not any(t[1::2])` in `normdown` | `a·ā` is fixed by `X → −X` (a ring automorphism of `R_n`, `n ≥ 2`), so it is even | always true |
| `y // c`, `z // c` in `adj` (exact branch) | `c = gcd(content(y), z)` | see Lemma 1: `z ≠ 0` so `c ≥ 1`; `c` divides `z` and every coefficient of `y`, so both divisions are exact |
| `assert z > 0 and D·B == z` in `project` | Lemma 1 with `a = D_n`, `N(D_n) > 0` | always true |
| `(2x + z) // (2z)` in `reduce` | denominator `2z ≥ 2` | floor division is total; result `b_i = ⌊x_i/z + 1/2⌋` |
| `assert −z ≤ 2x < z` in `reduce` | `x_i − b_i z ∈ [−z/2, z/2)` by definition of floor | always true |
| `gcdext` at `n = 1` | `d = 0` iff `f_1 = g_1 = 0` iff `f = g = 0` (E4) | no raise for nonzero input |
| `assert f G − g F == q d` | induction below | always true |
| `% d` in `red` | only reached with a nonzero modulus (`certificate`, `finish`) | not used by `scaled` (`d=None` branch) |

**Lemma 1 [P]** (`adj`, exact branch). For `a ∈ R_n \ {0}`, `adj(a,n)` returns `(B, z)` with `B ∈ R_n`, `z ∈ Z \ {0}`, `a·B = z`, and `(B, z) = (N(a)/a, N(a)) / C` for a positive integer `C` (`N` = absolute norm `K_n → Q`).
*Proof.* `n = 1`: returns `(1, a)`. Step: `t = N_n(a) ≠ 0`; by induction `(x, z')` with `t·x = z' ≠ 0`, `(x,z') = (N(t)/t, N(t))/C'`. `y = ā·x(X²)` gives `a·y = t(X²)x(X²) = z'`, and `y = N(a)/(a C')`. Since `z' ≠ 0`, `c = gcd(content(y), z') ≥ 1` divides both; output `(y/c, z'/c)`, `C = C'c`. ∎
For `a = D_n`: `N(D_n) > 0` so `z > 0`. (For `a = 0` the function would compute `gcd(0,0) = 0` and divide by zero; this is unreachable because `D_n ≠ 0` and all its relative norms are nonzero.)

**Invariant [P].** Base: `u f_1 + v g_1 = d`, `F = −q v`, `G = q u`, so `f_1 G − g_1 F = q d`. Lift: with `F = F'(X²) ḡ`, `G = G'(X²) f̄`: `f G − g F = (f f̄) G'(X²) − (g ḡ) F'(X²) = (f_{n/2} G' − g_{n/2} F')(X²) = q d`. `reduce` subtracts `b·(f,g)`, which preserves the determinant. `|gcd(f_1,g_1)| = gcd(|N(f)|,|N(g)|)` because `f_1 = N(f)`.

**Projection [P].** `num/z = A·B/z = A/D` exactly, so `reduce` computes `b = ⌊t' + 1/2⌋` coefficientwise for the exact rational projection `t'` and leaves `t = t' − b ∈ [−1/2,1/2)^n`.

**Number of rounding steps [P].** `reduce` is a single pass (no "repeat until `k = 0`" as in the floating-point Reduce of Pornin–Prest / Falcon): one floor division per coefficient. Level `n` performs `n` roundings (the code skips trailing zero coefficients of the numerator, whose rounding is `0`), so

    reduce calls = log₂ N,    coefficient roundings = Σ_{n=2,4,…,N} n = 2N − 2      (4094 for N = 2048).

No second pass can change anything: after one exact pass the projection is already in `[−1/2,1/2)^n`, so a second rounding returns `b = 0`. **[N]** rounding count `2N−2` asserted for every tested input.

## 3. Q2 — explicit bound on every exposed integer

**Assumption G [A]** (only needed for degree one and the lift to degree two). `gcdext(a,b)` returns the GMP-documented normalised cofactors: `|u| ≤ max(1, |b|/(2d))`, `|v| ≤ max(1, |a|/(2d))`, with `u = 0` when `a = 0` and `v = 0` when `b = 0`. Then `u² + v² ≤ a² + b²`. This follows from the GMP manual's specification of `mpz_gcdext` (normal case `|s| < |b|/(2g)`, `|t| < |a|/(2g)`, plus listed exceptional cases with cofactors in `{0, ±1}`); it is a documented property of the primitive, not something I proved; **[N]** it held in all 26 000+ base cases tested. Without some bound on the Bézout pair no size bound at degree one is possible (any `(u + k g_1/d, v − k f_1/d)` is a valid pair).

Per-embedding energy at level `n`: `E_n(σ) = |σ F_n|² + |σ G_n|²` for the reduced pair, `E'_n(σ)` for the lifted, unreduced pair. Write `s = S_n`.

**Lemma 2 [P]** (reduced pair, `n ≥ 2`, independent of Assumption G). For every embedding `σ`,

    E_n(σ) = q² d² / σ(D_n) + |σ t|² σ(D_n)  ≤  q² s^{2(n−1)} + (n/2)² s².

*Proof.* In `C²` decompose `(σF, σG)` along `w = (σ f_n, σ g_n)` and its orthogonal complement. The orthogonal part has length `|det| / |w| = q d / sqrt(σ(D_n))`; the parallel part is `σ(t)·w`. `|σ t| ≤ ‖t‖₁ ≤ n/2`. `d²/σ_j(D_n) ≤ N(D_n)/σ_j(D_n) = Π_{i≠j} σ_i(D_n) ≤ s^{2(n−1)}` by (E5). ∎

**Lemma 3 [P].** `E_1 = q²(u²+v²) ≤ q² S_1²` under G. For `n ≥ 2`: `E'_n(σ) ≤ E_{n/2}(σ|_{K_{n/2}}) · s²` (since `|σ F|² + |σ G|² = |τF'|²|σ ḡ|² + |τG'|²|σ f̄|²`).

**Consequences [P]** (coefficient bounds via E1/E2; `T := S^N ≥ S_n^n`):

| Integer (level `n`) | Bound on absolute value |
|---|---|
| coefficients of `f_n, g_n` | `s ≤ S^{N/n}` |
| `d` | `S^N` |
| reduced `F_n, G_n` (`n ≥ 2`) | `q s^{n−1} + (n/2) s` |
| base `F_1, G_1` | `q S^N` (G) |
| lifted `F, G` | `(q + n/4) s^{n−1}` for `n ≥ 4`; `q s³` for `n = 2` (G) |
| `D_n` | `s²` |
| `A = F f* + G g*` | `sqrt(E'_n) · s` (Cauchy–Schwarz) |
| `B` from `adj(D_n)` | `z/σ_j(D) ≤ s^{2(n−1)}` |
| denominator `z` | `1 ≤ z ≤ N(D_n) ≤ s^{2n} ≤ S^{2N}` |
| everything inside `adj(D_n)` (relative norms, `y`, `z'`, `c`, raw products) | `s^{2n} ≤ S^{2N}` |
| numerator `A·B` | `sqrt(E'_n) · s^{2n−1}` |
| `2x + z` | `2 sqrt(E'_n) s^{2n−1} + s^{2n}` |
| multiplier `b` | `sqrt(E'_n) s^{n−1} + 1/2` (using `σ_j(D) ≥ s^{−2(n−1)}`) |
| raw products `b·f`, `b·g` | `(sqrt(E'_n) s^{n−1} + n/2) · s` |

**Theorem 2 [P, under G].** Every integer exposed by `scaled` — inputs, relative norms, Bézout data, lifted and reduced `F, G`, `D`, `A`, `B`, numerators, denominators, cancelled gcds, multipliers, and all unreduced polynomial-product coefficients, including those in the assertions — has absolute value at most

    M(N, q, f, g) = N (N + 2q) · S^{3N}  ≤  N (N + 2q) · (‖f‖₁² + ‖g‖₁²)^{3N/2}.

The same `M` bounds every integer exposed by `certificate` and `finish` (centred residues `≤ d/2`, their products `≤ N d²`, `k·f`, `U, V`, and the final verification projection).
*Proof sketch of the dominant term.* The largest quantity is `2x + z` at the level where `sqrt(E'_n) s^{2n−1}` peaks: for `n ≥ 4` it is `≤ (q + n/4) s^{3n−2} ≤ (q+N/4) T³`, for `n = 2` it is `≤ q s⁶ ≤ q T³`; adding `z ≤ T²` gives `≤ (2q + N/2 + 1) T³`. The correction step contributes at most `N (q + N/2) T²` (product of a centred residue polynomial with the reduced top-level pair). All are `≤ N(N+2q)T³`. ∎

**Bit length.** `log₂ M ≤ log₂ N + log₂(N + 2q) + 3N log₂ S`, and for coefficients bounded by `β`: `S ≤ S₁ ≤ √2 N β`, so

    bits ≤ log₂ N + log₂(N+2q) + 3N (1/2 + log₂ N + log₂ β) + 1  =  O(N (log N + log β) + log q).

Yes: polynomial (quasi-linear in `N`) in `N`, `log q` and the input size. `q` contributes only additively (`log₂(N+2q)` bits), never multiplied by `N`.

**Evaluation, N = 2048, q = 16760833, |coefficients| ≤ 1024:** `log₂ M ≤ 11 + 25.0 + 6144 · 21.5 = 132 132.0`, so every exposed integer has at most **132 133 bits** (about 16.5 kB). Level-wise the bound gives: denominators `z ≤ 2^{88064}`; reduced top-level `F, G ≤ 2^{44036}`; `d ≤ 2^{44032}`.

**What is and is not covered.**
- Covered [P]: the mathematical integers listed above, at every recursion level, including unreduced product coefficients.
- Depends on [A] Assumption G: only `F_1, G_1`, the lifted pair / `A` / numerator / `b` at `n = 2`. Reduced pairs at `n ≥ 2`, `z`, `B`, `D`, `d` do not depend on it.
- Not covered [–]: FLINT/GMP internal scratch (Kronecker-substitution packing, FFT buffers, temporaries inside `gcdext`), Python object overhead, total memory (sum over live objects), running time or bit complexity, and the `fixtures`/`digest`/`trial` code (`int64` conversion there is outside the bound).
- Tightness [–]: I do not claim the exponent `3N` is attained. Measured maxima were ≤ 0.49 of the bound in bits at `N = 2048` (§5). The bound in terms of `S₁` is loose for random inputs (`S ≈ β sqrt(N log N)` rather than `Nβ`).
- The bound is unconditional in `(f,g)`: unlike Pornin–Prest Lemma 3 it needs no hypothesis on the Gram–Schmidt norm `β`; the price is the factor `q d / sqrt(σ(D))`, which is real: when `d` is huge the reduced pair is huge (measured: `±1024` sign inputs at `N = 2048` gave a 22 528-bit `d` and 22 532-bit final `F, G`).

## 4. Q3 — correction and division step (`certificate`, `finish`)

**Finiteness [P].** `certificate` is one `for` loop over the shift list: at most `n − 1` iterations by default, each a modular `adj` (depth `log₂ n`), one `gcdext`, and reductions modulo `d ≥ 3`. `finish` has no loop; its only divisions are `% d` and the exact `// d`. Everything terminates.

**Loop invariant [P].** `A f + B g ≡ D (mod d)`: holds for `(A,B,D) = (0,0,d)`; if `j·(f + a g) ≡ t` and `u D + v t = D'` then `(uA + v j) f + (uB + v a j) g ≡ uD + v t = D'`. The modular `adj` returns `j·h ≡ t ≡ N(h) (mod d)` by the same induction as Lemma 1 without cancellation.

**Completeness of the default list [P].** For odd `d`, a certificate is returned iff `(f,g) = R_N`.
*If returned:* `(f,g) + dR = R`, and `d ∈ (f,g)` (it is an integer combination of `N(f) ∈ fR` and `N(g) ∈ gR`), so `(f,g) = R`.
*If `(f,g) = R`:* fix a prime `p | d` and call a residue `a mod p` bad if `p | N(f + a g)`, i.e. `f + a g ∈ 𝔓` for some prime `𝔓 | p`. Each `𝔓` makes at most one residue bad (two would put `g`, then `f`, in `𝔓`), and a prime `𝔓' ∋ g` (exists since `p | N(g)`) makes none (`f ∉ 𝔓'`). So there are at most `g_p − 1` bad residues, `g_p = n/r` the number of primes above `p`, `r` the order of `p` mod `2n`. Since `p^r ≡ 1 (mod 2n)` forces `p ≡ ±1 (mod 2n/r)`, we get `g_p ≤ (p+1)/2`, hence bad `≤ min(n − 1, (p−1)/2)`. The list `{0} ∪ shifts` is `n` consecutive integers, covering `min(n, p)` distinct residues `> ` number of bad residues; `0` is bad, so some listed nonzero shift is good for `p`. The loop only stops early when `D = 1`, so after the full list `D = 1`. ∎
`n − 1` tries are sometimes needed: **[N]** explicit inputs at `n = 4, 8` with `d = 17` need exactly `n − 1` tries and fail with the first `n − 2` shifts (`outputs/shifts_tight.txt`).

**Exact division [P].** With `A f + B g ≡ 1` and `k ≡ A F + B G (mod d)`: `F − k f ≡ F(1 − A f) − B G f ≡ −B (f G − g F) = −B q d ≡ 0`, `G − k g ≡ A (f G − g F) ≡ 0`. So `U = (F − k f)/d`, `V = (G − k g)/d` are integral and `f V − g U = q`.

**Which representative [P].** The projection of `(U, V)` is `t = (t_d − k)/d` with `t_d ∈ [−1/2, 1/2)^n`. For odd `d`, the centred residues `k_i ∈ [−(d−1)/2, (d−1)/2]` give `t_i ∈ [−1/2, 1/2)`: the extremes are `(−1/2 − (d−1)/2)/d = −1/2` and `< (1/2 + (d−1)/2)/d = 1/2`. It is the only choice: the class of `k` mod `d` is forced (if `k'` also works then `(k − k') f ≡ (k − k') g ≡ 0`, so `k − k' ≡ (k−k')(A f + B g) ≡ 0`), and `k' = k + d m` shifts `t` by the integer vector `−m`. So exactly one multiplier keeps the half-open interval, and no second reduction is needed. **[N]** perturbing one coefficient of `k` by `±d` broke the interval in every tested case.

**Even `d` [P].**
1. `d` even ⇔ `f, g ∈ 𝔭 = (1 + X)` (the unique prime above 2, residue field `F_2`; `N(a)` is even iff `a ∈ 𝔭`) ⇒ `(f,g) ⊆ 𝔭` is proper ⇒ no certificate `A f + B g ≡ 1 (mod d)` exists. Returning `None` immediately loses nothing as far as certificates go.
2. For odd `q` (both moduli used in the repository), even `d` implies the NTRU equation has no solution at all (`q ∉ 𝔭 ⊇ (f,g)`), so the rejection is exact.
3. For even `q` the equation can be solvable although the step declines: `f = g = 1 + X`, `q = 2` (**[N]** explicit solution verified, `n = 2, 4, 8`). More generally the step succeeds iff `(f,g) = R`, which is stronger than solvability `q ∈ (f,g)`; odd example `f = g = 3`, `q = 3`, `d = 3^n` (**[N]**).
4. Representative: if one nevertheless had a multiplier class mod an even `d`, no fixed residue system works. Residue `d/2` must be represented by `+d/2` where `t_{d,i} ≥ 0` and by `−d/2` where `t_{d,i} < 0` (the interval for `k_i` is `(t_{d,i} − d/2, t_{d,i} + d/2]`). `red` returns `−d/2`, which would give `t_i = 1/2 + t_{d,i}/d ≥ 1/2` in the first case. The sign of the projection coefficient, or a second rounding pass, would be required. This situation is moot under item 1.

## 5. Q4 — numerical checks (own code)

`scripts/mine.py` is an independent, instrumented re-implementation (even/odd norm formula, generic fold) that records the maximum absolute value of every integer by kind and level, including unreduced products. Each run asserts: identical output to the repository's `lift.py`; rounding count `2N − 2`; Assumption G at the base; every recorded integer `≤ M` (exact integer comparison, `S₁` form); the level-wise bounds of §3 with measured `S_n` (float embeddings, tolerance `1e-6` bit); certificate success ⇔ `(f,g) = R` via an independent Hermite normal form; `tries ≤ n − 1`; interval after correction.

| Run | Range | Result |
|---|---|---|
| `exhaustive.py` | all `(f,g)`: `N = 2`, coefficients in `[−3,3]` (2401 pairs); `N = 4`, coefficients in `[−1,1]` (6561 pairs); each for `q ∈ {1, 2, 17}` | all assertions pass |
| `run_small.py` | 830 inputs, `N ∈ {2,…,64}`, `q ∈ {1,2,3,12289,16760833}`, coefficients up to 1024, random, all-`±β`, and special pairs | all assertions pass; max measured/bound bit ratio 0.923 (at `N = 2`); ≤ 0.60 for random inputs at `N ≥ 8` |
| `run_2048.py` | `N = 2048`, `q = 16760833`: one repository fixture (`d = 12289`), one uniform `[−1024,1024]` pair, one `±1024` sign pair | all assertions pass (unit-ideal HNF check skipped at this size) |
| `shifts_tight.py` | constructed pairs, `n = 4, 8`, `d = 17`; `f=g=3`; `f=g=1+X` | `n − 1` tries needed; non-unit solvable examples confirmed |

Measured versus bound at `N = 2048`, `q = 16760833` (bits; full per-level tables in `outputs/run_2048.txt`):

| Input | largest integer exposed | bound `M` for that input | generic bound (β = 1024) | top-level `z` | final `F, G` |
|---|---|---|---|---|---|
| repository fixture (max coeff 352) | 49 291 | 106 860 | 132 133 | 24 644 | 22 |
| uniform `[−1024, 1024]` | 61 474 | 125 914 | 132 133 | 30 737 | 15 |
| all `±1024` (`d` even, 22 528 bits) | 64 708 | 132 132 | 132 133 | 9 848 | 22 532 |

Observations [N]: the largest integer is the unreduced numerator at `n = 2` (about `2 log₂ N(D)` bits), i.e. roughly `T²`-sized where the proof allows `T³`; the denominators `z` stay near `log₂ N(D)` at all levels, well under the `S^{2N}` bound.

Caveats: floats are used only for the level-wise embedding comparisons; the master-bound comparison is exact. Environment was Python 3.10.12 with `numpy 2.2.6` (the pinned `numpy 2.3.5` needs Python ≥ 3.11); the replayed fixture reproduced the recorded `d = 12289`.

## 6. Q5 — prior art (short search)

| Source | What it says about termination / sizes | Relation |
|---|---|---|
| Pornin, Prest, "More Efficient Algorithms for the NTRU Key Generation using the Field Norm", PKC 2019, ePrint 2019/015 (revised version read) | Algorithm 1 `Reduce` is a `do … while k ≠ 0` loop ("several iterations may be needed, especially if k is computed in low precision"). Lemma 2: `log|Res(xⁿ+1, f)| ≤ n log‖f‖₁`. Lemma 3 (space, `q = 1`): reduced `‖(F,G)‖² = β² + ‖parallel part‖² = O(n²‖(f,g)‖²)` **under the added hypothesis** `β = O(n‖(f,g)‖)`; the note "About Lemma 3" states an earlier unconditional version had an erroneous bound on `β`. `q` is handled by a remark ("at most O(n log q) bits"). The text says "termination is addressed below", but I found no termination proof for the `Reduce` loop. Also the remark that the solver succeeds iff `gcd(N(f),N(g)) | q`, with the degree-4 witness used in the repository tests. | Closest prior analysis. Same orthogonal decomposition as Lemma 2 here. It is an asymptotic space bound for the `gcd = 1` case with a hypothesis on `β`; it does not treat exact rational projection, denominators, or the scaled `q d` variant. |
| Falcon specification v1.2, Algorithms 6–7 (`NTRUSolve`, `Reduce`) | Same loop, floating-point `k`; aborts if the degree-one gcd is not 1. No size or termination proof; refers to [PP19]. | Floating-point practice. |
| Pornin, "Improved Key Pair Generation for Falcon, BAT and Hawk", ePrint 2023/290 | Integer-only (fixed-point) implementation; array sizes set from "extensive experiments" (mean + 5σ); "all the process is based on heuristics on coefficient sizes"; nonzero failure rate accepted. | Integer but approximate and heuristic, not exact-rational. |
| Hoffstein et al., NTRUSign (CT-RSA 2003); Ducas–Lyubashevsky–Prest (Asiacrypt 2014) | Resultant-based solver, then Babai reduction; cited by PP19 for `‖(F̃,G̃)‖`. Not re-read here. | Earlier, non-tower solver. |
| Kirchner, Espitau, Fouque, "Algebraic and Euclidean Lattices: Optimal Lattice Reduction and Beyond", ePrint 2019/1436 | Abstract only read: heuristic complexity for rank-2 module reduction over cyclotomic towers. | Related tower technique; heuristic. |

Result of the search: I found no published explicit worst-case bit bound or termination proof for an exact-rational tower solver, and none for the `q d`-scaled variant. This is a statement about a short search (four papers read in part), not a novelty claim.

## 7. Summary of status

- **Proved:** Theorem 1 (termination, all assertions, `2N − 2` roundings, single pass); Lemmas 1–3; Theorem 2 under Assumption G; Q3 (finiteness, exact division, uniqueness of the centred multiplier for odd `d`, completeness of the `n − 1` default shifts, even-`d` statements).
- **Assumed:** GMP's documented `gcdext` cofactor normalisation (G); correctness/termination of integer primitives.
- **Checked numerically:** ranges in §5 only.
- **Modelled:** nothing.
- **Not checked:** library scratch space, memory totals, running time, tightness of the exponent `3N`, non-power-of-two degrees, inputs of degree `≥ n`, `q ≤ 0`, the benchmark/fixture code paths other than one replayed fixture.
- No security, novelty, deployment or parameter claim is made. No repository was modified.

## 8. Commands

    git -C shifted-norms checkout --detach 9917e68d0697fbd77746a21d2d7c385cca7d7511
    python3 -m venv .venv && .venv/bin/pip install python-flint==0.9.0 gmpy2==2.3.2 numpy==2.2.6 sympy==1.14.0 mpmath==1.3.0
    # scripts expect the checkout at ~/repos/shifted-norms
    export PYTHONDONTWRITEBYTECODE=1
    .venv/bin/python scripts/run_small.py    > outputs/run_small.txt
    .venv/bin/python scripts/exhaustive.py   > outputs/exhaustive.txt
    .venv/bin/python scripts/shifts_tight.py > outputs/shifts_tight.txt
    PYTHONPATH=~/repos/shifted-norms/experiments/correction:scripts .venv/bin/python scripts/run_2048.py > outputs/run_2048.txt

Sources consulted: the pinned repository files listed in §0; ePrint 2019/015 and 2023/290 and 2019/1436 (PDFs via web.archive.org copies of eprint.iacr.org); Falcon specification (falcon-sign.info/falcon.pdf); GMP manual, "Number Theoretic Functions", `mpz_gcdext` (gmplib.org/manual/Number-Theoretic-Functions.html).
