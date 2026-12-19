# FIRST_PASS — gcd of norms of shifted NTRU pairs in Z[X]/(X^N+1)

Independent first pass, frozen before seeing any other derivation. Research note only; no security or
deployment claim.

**Exposure statement.** I did not open PR #3, the branch `devin/1797239955-m1-session`, any path under
`puncture/burn/ibe/m1/`, or the repository at all. I opened **no** published source during this pass.
Everything below was derived here; the standard facts I used from memory, before deriving anything, are:
splitting of primes in cyclotomic fields; the lifting-the-exponent identity for `v_2(p^d-1)`; Poisson
summation for Gaussians; Banaszczyk's tail lemma (Math. Ann. 1993, Lemma 1.5 — re-proved in Lemma B, not
looked up); the idea of a smoothing parameter (Micciancio–Regev); the Bonferroni inequalities; the Chernoff
bound for chi-square. I had not seen a statement of Theorem 1 or Theorem 2 before deriving them.

**Status labels.** `proved` = complete argument in this note; `finite check` = a computation whose script
and output are attached; `model` = value under an explicitly stated idealised law; `simulation` = Monte
Carlo count. Nothing in this note is labelled heuristic or unverified except where said in section 7.

Notation: `R = Z[X]/(X^N+1)`, `N = 2^k`, `K = Frac(R)`; `R` is the maximal order of `K`. `n(h)` is the
absolute norm (`n(0)=0`), `N(I) = [R:I]` for a nonzero ideal. For a rational prime `p`, `r_p` is the number
of primes of `R` above `p` and `d_p` their common residue degree. `v_Q` is the valuation at a prime `Q`.

---------------------------------------------------------------------------------------------------------

## 1. The gcd theorem

**Lemma 1 (splitting) — proved; finite check [0].** The prime 2 is totally ramified: `2R = P_2^N`,
`P_2 = (1+X)`, `R/P_2 = F_2`, `r_2 = 1`. An odd `p` is unramified with `d_p` = order of `p` in
`(Z/2N)^*`, `r_p = N/d_p`, and

    r_p <= min(N, (p+1)/2).

*Proof.* The first statements are the standard decomposition law for the `2N`-th cyclotomic field.
`r_p <= N` is trivial. If `d_p = 1` then `2N | p-1`, so `r_p = N <= (p-1)/2`. If `d_p >= 2` it is a power
of two (the group has order `N`), and `2N | p^d - 1` with `d` even gives, by lifting the exponent,
`v_2(2N) <= v_2(p-1) + v_2(p+1) + v_2(d) - 1`, i.e. `2N <= 2^{v_2(p^2-1)} d/2`, so
`r_p = N/d <= 2^{v_2(p^2-1)}/4`. One of `p-1, p+1` has 2-adic valuation exactly 1 and the other is at most
`p+1`, so `2^{v_2(p^2-1)} <= 2(p+1)`. ∎

(Explicitly, for `N >= 2`: `r_p = min(N, 2^{s-1})`, `s = v_2(p-1)`, if `p ≡ 1 (4)`;
`r_p = min(N/2, 2^{s-1})`, `s = v_2(p+1)`, if `p ≡ 3 (4)` — finite check [0] only, not used below.)

**Local invariant.** Let `(f,g) != (0,0)` and `Q` a prime of `R`, `m_Q = min(v_Q(f), v_Q(g)) = v_Q((f,g))`.
Choose `π ∈ Q \ Q^2` and put `t_Q = [f/π^{m_Q} : g/π^{m_Q}] ∈ P^1(R/Q)` (reduction in the localisation; it
does not depend on `π` up to the common unit, so the point is well defined). Write `t_Q = ∞` when the second
coordinate is 0. For an integer `a`:

    v_Q(g) > m_Q        <=>  t_Q = ∞,
    v_Q(f + a g) > m_Q  <=>  t_Q = -a  (an element of the prime field F_p ⊂ R/Q),              (1)

and `v_Q(·) >= m_Q` always (with `v_Q(0) = +∞`).

**Theorem 1 (exact gcd) — proved; finite checks [1]–[6].** Let `f, g ∈ R`, `I = (f,g)`, and let `A` be a
finite set of integers. Put `D_A(f,g) = gcd( n(g), n(f+a g) : a ∈ A )`.

1. If `f = g = 0` then `D_A = 0`. Otherwise `N(I)` divides `D_A`, and for every prime `p`

       v_p(D_A) > v_p(N(I))   <=>   (some Q | p has t_Q = ∞)  and  (for every a ∈ A some Q | p has t_Q = -a mod p).   (2)

2. If (2) holds at `p` then `#(A mod p) <= r_p - 1`.
3. Consequently, if `#(A mod p) >= r_p` for every prime `p` — in particular if `A` contains `N` consecutive
   integers — then

       D_A(f,g) = N((f,g)) = [R : (f,g)]      exactly (all prime powers), for all (f,g) != (0,0).

   In particular `D_A = 1` iff `(f,g) = R`.
4. `N` is optimal for `N >= 2`: for every set `A` with `|A| <= N-1` there are `f, g` with `(f,g) = R` and
   `D_A(f,g) > 1`.

*Proof.* (1) For `h != 0`, `v_p(n(h)) = d_p Σ_{Q|p} v_Q(h)` and `v_p(N(I)) = d_p Σ_{Q|p} m_Q`. Every element
of the list `g, f+ag` lies in `I`, so each term has `v_Q >= m_Q`; hence `N(I) | D_A`. `v_p(D_A) > v_p(N(I))`
means that *each* listed element `h` has `Σ_Q v_Q(h) > Σ_Q m_Q`, i.e. `v_Q(h) > m_Q` for at least one
`Q | p` (this includes `h = 0`); by (1) that is (2).

(2) Assume (2). The primes with `t_Q = ∞` are not of the form `t_Q = -a`, so all the primes `Q_a` chosen for
the shifts lie among the at most `r_p - 1` remaining ones. If `Q_a = Q_{a'}` then `-a = t_Q = -a'` in `F_p`,
i.e. `a ≡ a' (p)`. So `a mod p -> Q_a` is injective on `A mod p`.

(3) If `#(A mod p) >= r_p` for all `p`, (2) fails everywhere, so `v_p(D_A) = v_p(N(I))` for all `p`. If `A`
contains `N` consecutive integers then `#(A mod p) = min(N, p) >= r_p` by Lemma 1 (for `p = 2`: `r_2 = 1`).

(4) Take a prime `p ≡ 1 (mod 2N)` (Dirichlet), so `r_p = N`, residue fields `F_p`, `p > N`. List the primes
above `p` as `P_1, …, P_N` and `A = {a_2, …, a_M}`, `M <= N`. By CRT choose `g_0, f_0 ∈ R` with
`g_0 ≡ 0, f_0 ≡ 1 (P_1)`; `g_0 ≡ 1, f_0 ≡ -a_i (P_i)` for `2 <= i <= M`; `g_0 ≡ f_0 ≡ 1` at the others, and
take `g = g_0` (nonzero). This is coprime **at p only**. *Global coprimality:* the finitely many primes `Q`
containing `g` are `P_1` (where `f_0 ∉ P_1` already) and primes not above `p` (as `g ≡ 1` at the other
`P_i`); for the latter `p` is a unit mod `Q`, so by CRT there is `h ∈ R` with `f_0 + p h ∉ Q` for all of
them. Then `f = f_0 + p h` has the same residues mod `p`, `(f,g) = R`, while `p | n(g)` and
`p | n(f + a_i g)` for all `i`: `D_A >= p > 1`. ∎

**Remarks (all proved by the above; finite checks listed).**

* *Prime powers.* The statement is an equality of integers, not of radicals: e.g. `f = g = 3` in degree `N`
  gives `D_A = 3^N`; common factors `(1+X)^e` give `2^e` — check [1] (8259 of 18150 random pairs have a
  non-squarefree index).
* *Zero inputs.* `f = g = 0`: `D_A = 0` (index infinite). `g = 0, f != 0`: `D_A = |n(f)| = N((f))`.
  `f = 0`: `D_A = |n(g)|`. `f + a g = 0` for some `a ∈ A`: `D_A = |n(g)|`. All are instances of the
  theorem (a zero element has `v_Q = ∞ > m_Q`, consistent with (1)) — check [2].
* *Global coprimality in sharpness constructions.* A CRT construction modulo `p` controls only the
  `p`-part of `(f,g)`; in check [3], 91 of 300 raw CRT lifts for `N=4, p=17` had `(f,g) != R` because of an
  unrelated prime, so the lift `f -> f + p h` in step (4) is necessary, and it is always available.
* *Combined gcd versus one individual shift.* `D_A = 1` does **not** imply that some single shift has
  `gcd(n(g), n(f+ag)) = 1`. For `(f,g) = R`, shift `a` fails iff there are a prime `p` and primes
  `P != Q` above `p` with `g ∈ P`, `f + a g ∈ Q` (Theorem 1 with `A = {a}`). Different shifts can be killed
  by different rational primes: with `N` distinct primes `p_a ≡ 1 (2N)`, CRT plus the same global lift
  gives `(f,g) = R`, every one of `N` consecutive individual gcds `> 1`, and combined gcd 1 — explicit
  instances for `N = 2, 4, 8` in check [4]. Conversely the combined gcd over fewer than `N` shifts can
  exceed 1 with `(f,g) = R` (item 4). For the shift sets `{-b..b}` of section 3, `2b+1 <= 9 < N`, so
  neither event is excluded by Theorem 1, and the two events are different.

---------------------------------------------------------------------------------------------------------

## 2. Specialisation: setting and events

`N = 2048`, `q ∈ {16760833, 8380417}` (both prime, both `≡ 1 mod 4096`: finite check in `bounds.py`).
`σ = 1.17 sqrt(q/4096)` (74.843431, resp. 52.922299), `s := σ sqrt(2π)` (187.604660, resp. 132.656531).
`f = round(y)`, `g = round(y')` coefficientwise with `y, y'` independent `N(0, σ^2 I_N)`.
`E = { f, g units mod q, (f,g) = R }`. For `|a| <= b`:

    F_a  = { gcd(n(g), n(f+a g)) > 1 },
    P1(b) = P( F_a for every |a| <= b | E ),            ("every individual gcd exceeds one")
    P2(b) = P( gcd(n(g), n(f+a g) : |a| <= b) > 1 | E ).  ("the combined gcd exceeds one")

Trivially `P2(b) <= P1(b)`. On `E`, by Theorem 1 and (1) (`m_Q = 0`), with `F_{a,p}` := "there are primes
`P != Q` above `p` with `g ∈ P`, `f+ag ∈ Q`":

    F_a = ∪_p F_{a,p},        {combined gcd > 1} = ∪_p ∩_{|a|<=b} F_{a,p},                      (3)

where `p` runs over odd primes `!= q` (`r_2 = 1`; `g` is a unit mod `q`). For a prime `Q | p > 2b` say that
`Q` has *type ∞* if `g ∈ Q, f ∉ Q`, *type a* if `g ∉ Q, f + a g ∈ Q` (`|a| <= b`), *type 00* if
`f, g ∈ Q`. The types are mutually exclusive, and on `E` no prime has type 00. Let `Z_p` and `Y_{a,p}` be
the numbers of primes above `p` of type ∞ and of type `a`. On `E`, for a set `S` of shifts,

    ∩_{a∈S} F_{a,p}  =  { Z_p >= 1 and Y_{a,p} >= 1 for all a ∈ S }.                            (4)

So the same-prime, same-`P` configuration (one prime containing `g`, and `|S|` further conjugate primes)
costs about `(N/p)^{|S|+1}`, much more than the `(N/p)^{2|S|}` an independence assumption across shifts
would give. With `p = 12289` (`N/p ≈ 1/6`) this single configuration dominates both probabilities.

---------------------------------------------------------------------------------------------------------

## 3. Lemmas on the rounded Gaussian modulo ideals

Coefficient vectors identify `R` with `Z^N`; `‖·‖` is the Euclidean norm of the coefficient vector.

**Lemma A (norm and length) — proved.** For `w ∈ K`: `|n(w)| <= ‖w‖^N`. For a nonzero ideal `J`, every
nonzero `v ∈ J` has `‖v‖ >= N(J)^{1/N}`, and every nonzero `w` in the dual lattice
`J^* = {w ∈ R^N : <w,x> ∈ Z for all x ∈ J}` has `‖w‖ >= N(J)^{-1/N}`.

*Proof.* `‖w‖^2 = (1/N) Σ_i |σ_i(w)|^2 >= (Π_i |σ_i(w)|^2)^{1/N} = |n(w)|^{2/N}` (the `N` embeddings; the
first equality is orthogonality of the powers of `X` under the trace form, the inequality is AM–GM).
`v ∈ J \ 0` has `N(J) | n(v)`. For `w ∈ J^*`: `<w, x>` is the constant coefficient of `w̄ x`
(`w̄ = w(X^{-1})`); applying this to `X^i x ∈ J` shows all coefficients of `w̄ x` are integers, so
`w̄ J ⊂ R` is a nonzero integral ideal and `|n(w)| N(J) >= 1`. ∎

**Lemma B (Banaszczyk tail) — proved.** Let `Λ` be a lattice of rank `n`, `ρ(x) = exp(-π‖x‖^2)`,
`C(c) = c sqrt(2πe) exp(-π c^2)`. For `c >= 1/sqrt(2π)`:
`Σ_{x∈Λ, ‖x‖ >= c sqrt n} ρ(x) <= C(c)^n ρ(Λ)`. Hence if all nonzero vectors of `Λ` have length
`>= c sqrt n` and `C(c) < 1`, then `ρ(Λ \ 0) <= C^n/(1 - C^n)` and `ρ(Λ) <= 1/(1 - C^n)`. Moreover
`Σ_{x∈Λ} exp(-π t ‖x‖^2) <= t^{-n/2} ρ(Λ)` for `0 < t <= 1`, and `ρ(Λ + z) <= ρ(Λ)` for all `z`.

*Proof.* Poisson summation: `Σ_Λ exp(-π t‖x‖^2) = t^{-n/2} det(Λ)^{-1} Σ_{Λ^*} exp(-π‖w‖^2/t)
<= t^{-n/2} det(Λ)^{-1} Σ_{Λ^*} exp(-π‖w‖^2) = t^{-n/2} ρ(Λ)`. Then
`Σ_{‖x‖>=r} ρ(x) <= exp(-π(1-t) r^2) Σ_Λ exp(-π t‖x‖^2) <= exp(-π(1-t) r^2) t^{-n/2} ρ(Λ)`; put
`r = c sqrt n`, `t = 1/(2π c^2) <= 1`. The shift inequality is Poisson summation with positive Fourier
coefficients (for `z` outside the span the orthogonal component only decreases the sum). ∎

**Lemma U (uniformity modulo small ideals) — proved.** Let `J` be a nonzero ideal and
`c := s / (sqrt N · N(J)^{1/N}) >= 1/sqrt(2π)` with `C(c) < 1`. Then for every class `x ∈ R/J`

    | P(f ≡ x mod J) · N(J) - 1 |  <=  ε(c) := C(c)^N / (1 - C(c)^N).

*Proof.* `f ≡ x (J)` iff `y ∈ x + J + [-1/2,1/2)^N` (ties have probability 0). The density of `y mod J`
on `R^N/J` is `h(z) = Σ_{v∈J} γ(z+v) = N(J)^{-1} Σ_{w∈J^*} exp(-π s^2 ‖w‖^2) e^{2πi<w,z>}`, so
`|h(z) N(J) - 1| <= ρ(sJ^* \ 0)`. By Lemma A the nonzero vectors of `sJ^*` have length
`>= s N(J)^{-1/N} = c sqrt N`; apply Lemma B and integrate `h` over the unit cube. ∎

Fix `c_0 = 0.45`: `C(c_0) = 0.98443…`, `ε_0 := ε(c_0) < 1.0·10^-14` (finite check), and

    ℓ_0 := s/(c_0 sqrt N) = 9.212259 (q = 16760833),  6.514051 (q = 8380417);
    uniform regime:  N(J) <= ℓ_0^N = 2^6560.9, resp. 2^5536.9.

Since `f, g` are independent, for `J` in the uniform regime and any set `S ⊂ (R/J)^2`:
`P((f,g) mod J ∈ S) ∈ [(1-ε_0)^2, (1+ε_0)^2] · |S|/N(J)^2`. Call `|S|/N(J)^2` the *uniform value*.

**Lemma G (anti-concentration modulo large ideals) — proved; numerical value is a finite check.** Let `Q`
be an ideal with `ℓ := N(Q)^{1/N} >= ℓ_0`. Then for every `x ∈ R` and every `1 <= k <= N`

    P(f ∈ x + Q)  <=  s^{-k} · max_{0<=n<=k} Φ(n),   Φ(0) = 1,
    Φ(n) = min_{c >= 1/sqrt(2π), C(c)<1}  max(1, s c sqrt(n)/ℓ_0)^n / (1 - C(c)^n).

Minimising over `k` (script): `δ := sup_{Q,x} P(f ∈ x+Q) <= 1.09·10^-40` (q = 16760833, k = 192) and
`<= 9.9·10^-20` (q = 8380417, k = 97).

*Proof.* Condition on `f_k, …, f_{N-1}`. The remaining event is that `(f_0..f_{k-1})` lies in a coset (or
the empty set) of `Λ_k = {v ∈ Z^k : Σ v_i X^i ∈ Q}`, a lattice of some rank `n <= k` whose nonzero vectors
have length `>= ℓ` (Lemma A). As in Lemma U (integrate over the unit cube, then use the shift inequality)
the conditional probability is at most `Σ_{λ∈Λ_k} γ_k(λ) = s^{-k} ρ(Λ_k / s)`. With `s_0 = ℓ/(c sqrt n)`
the lattice `Λ_k/s_0` satisfies the hypothesis of Lemma B, so `ρ(Λ_k/s_0) <= 1/(1-C^n)`, and
`ρ(Λ_k/s) <= max(1, s/s_0)^n ρ(Λ_k/s_0)` by the `t`-inequality (or monotonicity if `s < s_0`). ∎

**Lemma T (sizes) — proved.** `P(g = 0) <= s^{-N}`. `P(‖g‖ >= s sqrt N) <= (x e^{1-x})^{N/2}` with
`x = ((s - 1/2)/σ)^2` (since `‖g‖ <= ‖y'‖ + sqrt(N)/2`; Chernoff for `χ^2_N`): `< 10^-1500` for both `q`.
If `g != 0` and `‖g‖ < s sqrt N` then the number of distinct primes `Q ∋ g` with `N(Q) > ℓ_0^N` is at most
`κ := ⌈ln(s sqrt N)/ln ℓ_0⌉ - 1 = 4` (both `q`), because their norms multiply to at most
`|n(g)| <= ‖g‖^N`.

**Lemma C (Bonferroni) — proved.** For odd `K` and an integer `Y >= 0`, with
`B_K(Y) := Σ_{k=1}^K (-1)^{k-1} binom(Y,k)`: `B_K(0) = 0` and `B_K(Y) = 1 + binom(Y-1, K) >= 1` for
`Y >= 1`. So `1[Y >= 1] <= B_K(Y)` and `B_K >= 0`.

---------------------------------------------------------------------------------------------------------

## 4. Theorem 2: upper bounds for P1(b), P2(b)

**Local bound.** For a prime `p` with `r = r_p`, `d = d_p`, put `u = (p^d - 1)/p^{2d}` (the uniform value
of "a given prime above `p` has a given type ∞ or `a`"). For `m >= 1` classes plus the class ∞ and odd `K`:

    β_p^{(K)}(m) := Σ_{k ∈ {1..K}^{m+1}} (-1)^{Σ(k_i - 1)} · r!/(Π k_i! · (r - Σ k_i)!) · u^{Σ k_i}
                 =  uniform-law expectation of  B_K(Z_p) · Π_{a ∈ S} B_K(Y_{a,p}),   |S| = m,

(multinomial count of disjoint sets of primes of prescribed exclusive types; terms with `Σ k_i > r` vanish).
For `K = 1` this is the plain union bound `r(r-1)…(r-m) u^{m+1}`. By Lemma C, `β_p^{(K)}(m) >= ` the
uniform-law probability of the right side of (4), `>= 0`.

**Three ranges of primes.** `T_1 := 2^300`.
*Main*: odd `p != q` with `p^{d_p} <= T_1` (the smallest is `p = 127`, `d_p = 32`, so all have `p > 2b`; the primes 3, 5, 7
have `p^{d_p} >= 2^1437`; finite check). *Far*: `T_1 < p^{d_p} <= ℓ_0^N`. *Gap*: `p^{d_p} > ℓ_0^N`.
In the main range use `K = 5` for the 42 primes `p ≡ 1 (4096)`, `p <= 10^6`, and `K = 1` otherwise;
write `β_p(m)` for the resulting value.

**Theorem 2 — proved, given the numerical evaluation (finite check `bounds.py`).** With `n = 2b+1`,

    U1(b) = (3/4) [ X_n + ((1+ε_0)^2 - 1) X_n^abs ] + n·φ + γ(n),
    U2(b) = (3/4) [ Γ(n) + ((1+ε_0)^2 - 1) Γ^abs(n) ] + φ + γ(1),
    X_n   = n! [x^n] Π_{p main} ( 1 + Σ_{m>=1} β_p(m) x^m/m! ),         Γ(m) = Σ_{p main} β_p(m),
    φ     = (1+ε_0)^2 N^2/T_1,          γ(j) = s^{-N} + (x e^{1-x})^{N/2} + j κ (N-1) δ,
    L     = 1 - 2N(1+ε_0)/q - (1+ε_0)^2 Σ_Q N(Q)^{-2} - (s^{-N} + (x e^{1-x})^{N/2} + κ δ),

(`X^abs, Γ^abs`: same expressions with all Bonferroni signs made positive; `Σ_Q` over all primes of `R`)

    P(E) >= L,      P1(b) <= U1(b)/L,      P2(b) <= U2(b)/L.

No independence across primes or across shifts is used: only the independence of `f` and `g`, Lemma U for
single ideals (which are products of primes above several rational primes, so CRT *is* the statement that
their residues are jointly near-uniform), and union/Bonferroni bounds.

*Proof.*

*(a) Lower bound for `P(E)`.* `E^c ⊂ {f ∈ Q for some Q | q} ∪ {g ∈ Q for some Q | q} ∪ {f, g ∈ Q for some Q}`.
For `Q | q`, `N(Q) = q` is in the uniform regime: each of the first two has probability `<= N(1+ε_0)/q`.
For `N(Q) <= ℓ_0^N`: `P(f,g ∈ Q) <= (1+ε_0)^2 N(Q)^{-2}`. For `N(Q) > ℓ_0^N`: outside
`{g = 0} ∪ {‖g‖ >= s sqrt N}` there are at most `κ` such primes containing `g` (Lemma T), and given `g`,
each contains the independent `f` with probability `<= δ` (Lemma G).

*(b) Main range.* Let `F_a^main = ∪_{p main} F_{a,p}`. Then
`∩_a F_a^main = ∪_{(p_a)_a} ∩_a F_{a,p_a}` over all assignments of a main prime to each shift. Fix an
assignment and let `S_p = {a : p_a = p}`. On `E`, by (4) and Lemma C,

    1[E ∩ ∩_a F_{a,p_a}]  <=  1[(f,g) ∉ P_2 × P_2] · Π_{p : S_p != ∅} B_K(Z_p) Π_{a∈S_p} B_K(Y_{a,p}).

The right side is a finite signed sum of indicators of events "the primes in prescribed disjoint sets have
prescribed types, and `(f,g) mod P_2 != (0,0)`", each of which is a union of classes modulo an ideal `J`
that is a product of `P_2` and at most `Σ_p K_p(|S_p|+1) <= 2nK_p` distinct primes; its norm is at most
`2·max(T_1, 10^{6K})^{2n} <= 2^{5401} <= ℓ_0^N` (finite check, both `q`). By Lemma U each indicator has
probability within a factor `(1±ε_0)^2` of its uniform value, and uniform values multiply over distinct
rational primes (CRT), the factor at `P_2` being exactly `3/4`. Hence

    P(E ∩ ∩_a F_{a,p_a}) <= (3/4) [ Π_p β_p(|S_p|) + ((1+ε_0)^2 - 1) Π_p β_p^abs(|S_p|) ].

Summing over all assignments (each prime used for a set of shifts, distinct primes for distinct blocks) is
the exponential generating function identity `Σ_{assignments} Π_p β_p(|S_p|) = n! [x^n] Π_p (1 + Σ_m β_p(m) x^m/m!)`.
For the combined gcd, (3) is the sub-family of constant assignments: `Σ_p β_p(n) = Γ(n)`.

*(c) Far range.* If `F_{a,p}` holds with `T_1 < p^d <= ℓ_0^N` then `g ∈ P`, `f ≡ -a g (Q)` for some ordered
pair `P != Q` above `p`. `P(g ∈ P) <= (1+ε_0)/p^d` and, given `g`, `P(f ≡ -ag mod Q) <= (1+ε_0)/p^d`
(Lemma U for the single ideals `P` and `Q`). The integers `p^{d_p}` are distinct for distinct `p`, so the
total over the far range is `<= (1+ε_0)^2 N^2 Σ_{m > T_1} m^{-2} <= φ` per shift.

*(d) Gap range.* If `F_{a,p}` holds for some `|a| <= b` with `p^d > ℓ_0^N`, then `g` lies in a prime `P` of
norm `> ℓ_0^N` and `f ∈ -a g + Q` for one of at most `N - 1` conjugates `Q != P` of the same norm. Outside
`{g=0} ∪ {‖g‖ >= s sqrt N}` there are at most `κ` such `P` (Lemma T); given `g`, each of the at most
`j κ (N-1)` candidate cosets (`j` shifts) has probability `<= δ` (Lemma G). Total `<= γ(j)`.

*(e) Assembly.* `E ∩ ∩_a F_a ⊂ (E ∩ ∩_a F_a^main) ∪ ∪_a (E ∩ F_a^{far}) ∪ (gap event for the n shifts)`
gives `P(E ∩ ∩_a F_a) <= U1`. The combined event is contained in
`(E ∩ ∪_{p main} ∩_a F_{a,p}) ∪ F_0^{far} ∪ (gap event for a = 0)`, giving `U2`. Divide by `P(E) >= L`. ∎

**Numerical evaluation (finite check, `bounds.py`, output `out_bounds.txt`).**

* Primes `p ≡ 1 (4096)` up to `10^11` by an exact sieve (2 011 584 primes; smallest 12289, 40961, 61441,
  65537); beyond `10^11` the terms are bounded by `N^{m+1} Σ_{j ≡ 1 (4096), j > 10^11} j^{-(m+1)}
  <= N^{m+1}/(4096 m (10^11 - 4096)^m)`.
* All odd primes `<= 10^6` with `d_p >= 2` with their exact `(d_p, r_p)` (smallest norms: `6143^2`,
  `8191^2`, `r = 1024`); beyond `10^6`, `r_p <= N/2`, `p^{d} >= p^2`:
  `Σ <= (N/2)^{m+1}/((2m+1) 10^{6(2m+1)})`.
* The product over the primes outside the `K = 5` set is bounded coefficientwise by
  `exp(Σ_p Σ_m β_p(m) x^m/m!)` (non-negative coefficients).
* `Σ_Q N(Q)^{-2} <= 1/4 + Σ_{p odd} r_p p^{-2 d_p} <= 0.2500170183`; `L = 0.7497386` (q = 16760833),
  `0.7494942` (q = 8380417).
* `Γ(1..9)` (q = 16760833): 3.04085e-2, 3.82538e-3, 5.62070e-4, 8.52226e-5, 1.30167e-5, 1.99146e-6,
  3.04732e-7, 4.66187e-8, 7.12928e-9 (for q = 8380417 only `Γ(1)`, `Γ(2)` differ, in the 7th digit).
* Local values at `p = 12289` (`m = 3, 5, 9`): union bound 7.688e-4, 2.126e-5, 1.615e-8; `K = 5` bound
  5.53822e-4, 1.30011e-5, 7.12920e-9; exact uniform probability 5.53822e-4, 1.30011e-5, 7.12919e-9.
* Uniformity-error, far and gap terms: `< 2·10^-17`, `< 2·10^-83`, `< 10^-14` in all six cases.
* Arithmetic: 60-digit mpmath; the two float64 sums over 2·10^6 primes and the final quotients are
  inflated by `1 + 10^-9`. This is not interval arithmetic (see section 7).

---------------------------------------------------------------------------------------------------------

## 5. Results

Columns are kept separate: **proved** = `U/L` of Theorem 2 (rounded up); **model** = value under the law
"residues of `(f,g)` modulo every prime are uniform, independent over rational primes, conditioned on `E`
prime by prime" (product over the enumerated primes, inclusion–exclusion over shifts; it is *not* a bound);
**simulation** = exact-norm Monte Carlo at `N = 2048` (section 6).

| q | b | P1 proved bound (finite-check evaluation) | P2 proved bound (finite-check evaluation) | P1 model | P2 model | simulation: accepted pairs (E) | simulation: P1 events | simulation: P2 events | bound × accepted (P1 / P2) |
|---|---|---|---|---|---|---|---|---|---|
| 16760833 | 1 | 6.579e-04 | 5.623e-04 | 6.3999e-04 | 5.6206e-04 | 749681 | 463 | 403 | 493.2 / 421.5 |
| 16760833 | 2 | 1.785e-05 | 1.303e-05 | 1.677e-05 | 1.3017e-05 | 749681 | 15 | 11 | 13.4 / 9.8 |
| 16760833 | 4 | 1.633e-08 | 7.132e-09 | 1.3417e-08 | 7.1293e-09 | 749681 | 0 | 0 | 0.012 / 0.005 |
| 8380417 | 1 | 6.582e-04 | 5.625e-04 | 6.3999e-04 | 5.6206e-04 | 749586 | 481 | 426 | 493.4 / 421.6 |
| 8380417 | 2 | 1.786e-05 | 1.303e-05 | 1.677e-05 | 1.3017e-05 | 749586 | 17 | 12 | 13.4 / 9.8 |
| 8380417 | 4 | 1.634e-08 | 7.135e-09 | 1.3417e-08 | 7.1293e-09 | 749586 | 0 | 0 | 0.012 / 0.005 |

Status of the columns: the inequalities behind columns 3–4 are **proved** (Theorem 2); their decimal values
are a **finite check** (section 7, item 1). Columns 5–6 are **model**. Columns 7–9 are **simulation** counts
out of 10^6 sampled pairs per `q`; the last column is arithmetic on the others.

Reading the counts honestly: several observed counts lie *above* bound × accepted (b = 2: 15 and 17 against
13.4; 11 and 12 against 9.8; q = 8380417, b = 1, P2: 426 against 421.6). Each is within about one Poisson
standard deviation (pooled b = 2, P1: 32 against 26.8, sd 5.2), so the simulation neither contradicts nor
independently confirms the bounds at this precision; it would detect an error of roughly 15 % at b = 1 and a
factor ~2 at b = 2, and nothing at b = 4.

The proved bounds exceed the model values by < 0.1 % (P2), 3 % (P1, b=1), 7 % (P1, b=2), 22 % (P1, b=4);
the excess for P1 is the union over cross-prime assignments. The two moduli differ only through the excluded
prime `q`, through `L` (term `2N/q`) and through the negligible `ε_0, δ` terms; the main terms do not depend
on `σ`.

Reading: with `b = 1, 2, 4` the probability that all `2b+1` shifts fail is at most `6.6·10^-4`,
`1.8·10^-5`, `1.7·10^-8`, and the single-shift failure probability is at most `3.05 %`
(model `3.02 %`). Most of each `P1` is the event that the combined gcd is itself `> 1` at `p = 12289`.

---------------------------------------------------------------------------------------------------------

## 6. Directed numerical checks

All scripts are attached; commands, seeds and versions are in `COMMANDS.md`.

* `gcd_theorem_check.py` (seed 20261214) → `out_gcd_theorem_check.txt`. Norms as resultants (and as
  determinants of the multiplication matrix) against `[R:(f,g)]` from the Hermite normal form of the
  `2N × N` ideal lattice (python-flint). [0] `r_p` for `N = 2..4096`, odd `p < 3000` (5148 cases, plus
  factorisation of `X^N+1 mod p` for `N <= 64`). [1] 18150 random pairs, `N = 1..32`, random windows of `N`
  consecutive shifts, with forced common factors: `D_A = index` in all cases. [2] zero inputs. [3] sharpness
  with global coprimality (`N = 2, 4, 8, 16`). [4] individual-versus-combined examples. [5] criterion (2)
  for arbitrary `A` at split primes (11906 pairs, 83 exceptional). [6] `index | D_A` for arbitrary `A`.
  0 failures.
* `sim_local_ntt.py` (seed 20261214, 2·10^6 pairs per `q`) → `out_sim_local_q*.txt`: evaluates `f, g` at
  the 2048 roots modulo 12289 and 40961 and counts the local events of (4) against the uniform values.
  | q | p | statistic | observed | uniform-law expectation | sd |
  |---|---|---|---|---|---|
  | 8380417 | 12289 | Z ≥ 1 | 307441 | 306998.6 | 554.1 |
  | 8380417 | 12289 | G(1) / G(3) / G(5) / G(9) | 47616 / 1097 / 17 / 0 | 47105.2 / 1107.6 / 26.0 / 0.014 | 217.0 / 33.3 / 5.1 / 0.12 |
  | 8380417 | 40961 | Z ≥ 1 | 97447 | 97537.7 | 312.3 |
  | 8380417 | 40961 | G(1) / G(3) / G(5) / G(9) | 4757 / 15 / 0 / 0 | 4754.6 / 11.3 / 0.027 / 0.000 | 69.0 / 3.4 / 0.16 / 0 |
  | 16760833 | 12289 | Z ≥ 1 | 307712 | 306999.2 | 554.1 |
  | 16760833 | 12289 | G(1) / G(3) / G(5) / G(9) | 47203 / 1128 / 30 / 0 | 47105.3 / 1107.6 / 26.0 / 0.014 | 217.0 / 33.3 / 5.1 / 0.12 |
  | 16760833 | 40961 | Z ≥ 1 | 97629 | 97537.5 | 312.3 |
  | 16760833 | 40961 | G(1) / G(3) / G(5) / G(9) | 4750 / 8 / 0 / 0 | 4754.6 / 11.3 / 0.027 / 0.000 | 69.0 / 3.4 / 0.16 / 0 |

  (simulation) Largest deviations: `G(1)` at `q = 8380417, p = 12289` is +2.35 sd and `G(5)` there is
  −1.77 sd; all others are within 1.3 sd. With 16 non-trivial statistics this is not significant, but I
  did not rerun with a second seed to check the +2.35 sd entry.
* `sim_exact_norm.py` (seed 20261214, 10^6 pairs per `q`) → `out_sim_exact_q*.txt`: exact integer norms at
  `N = 2048` by the tower of relative norms (self-tested against the resultant), conditioning on `E`
  certified through Theorem 1, events counted with no model. Counts are in the table of section 5.
  (simulation) Acceptance: 749681/10^6 (q = 16760833) and 749586/10^6 (q = 8380417), against the proved
  lower bounds `L ≈ 0.749739` and `0.749494` (sd of the estimate 4.3·10^-4). Rejections: non-unit mod `q`
  255 / 467; common prime above 2: 250049 / 249930; other common prime 15 / 17; undetermined 0 / 0.
  Single-shift (a = 0) failures given `E`: 22517 (3.004 %) / 22719 (3.031 %), against the bound 3.05 %.
  Every listed event's gcds are products of primes `≡ 1 (mod 4096)` (12289, 40961, 61441, 65537, ...;
  e.g. 151019521 = 12289²), as the theory predicts; events with combined gcd 1 but all individual gcds > 1
  occur (60 and 55 at b = 1), which is the P1/P2 distinction of section 3 seen in the sample.

---------------------------------------------------------------------------------------------------------

## 7. What is not proved, stated plainly

1. **No blocking step remains in the argument for the upper bounds**, but the numbers of section 5 depend on
   `bounds.py` being correct and on floating-point/mpmath evaluation with an ad hoc `1+10^-9` inflation,
   not on interval arithmetic or a formal proof. The slack available is large (the neglected terms are
   below `10^-14`), but this is a finite check, not a proof of the last digits.
2. **Only upper bounds are proved.** I did not prove matching lower bounds; that the true values are close
   to the model column is supported only by the model and by the simulations (b = 1, 2). For `b = 4` no
   simulation event is expected in 10^6 samples, so the b = 4 rows rest on the proof and the model alone.
3. The model column is a model (infinite product over primes truncated at `10^11`; independence over
   infinitely many primes is not proved and not needed for the bounds).
4. The bound for `P1` is not tight: it is a union bound over assignments of primes to shifts (up to 22 %
   above the model at `b = 4`). The constants `c_0 = 0.45`, `T_1 = 2^300`, `K = 5` are convenient, not
   optimised.
5. Lemma U loses a factor `sqrt N` against what is presumably true (it uses only `‖w‖ >= |n(w)|^{1/N}`), so
   the uniform regime stops at `N(J)^{1/N} ≈ 6.5–9.2`. This is enough here only because Lemma G covers every
   larger ideal by a different argument; I did not prove near-uniformity modulo ideals in the gap range and
   do not claim it.
6. The law treated is exactly the one stated: independent rounded real Gaussians, conditioned on `E`,
   **before** the Gram–Schmidt filter. Nothing is claimed for the filtered law. (A filter with acceptance
   probability `α` can raise each probability by at most the factor `1/α`; I did not evaluate `α`.)
7. The explicit formula for `r_p` in the remark after Lemma 1, and the primality of the two `q`, are finite
   checks.
8. `P(E) >= L` is a lower bound only; the simulated acceptance rate is in section 6.
