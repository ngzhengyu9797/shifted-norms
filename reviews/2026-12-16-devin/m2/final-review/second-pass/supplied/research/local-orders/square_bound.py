"""Outward rounding under the pre-filter mathematical model. See local-orders.md."""

from fractions import Fraction as F
from math import comb, isqrt, perm

N = 2048
M = 2 * N
p0 = 12289
B = 10**6
K = (B - 1) // M
eps = F(1, 2**100)
irregular = F(1, 2**59)
alpha = F(3, 4)
primes = [
    p for p in range(M + 1, B + 1, M) if all(p % j for j in range(2, isqrt(p) + 1))
]
assert len(primes) == 42 and primes[0] == p0


def split_sum(s):
    # All split primes, dropping primality above B. The remaining indices exceed K.
    return sum(F(1, p**s) for p in primes) + F(1, M**s * (s - 1) * K ** (s - 1))


def round_out(x, n, up=False):
    k = x.numerator * 10**n
    a = -(-k // x.denominator) if up else k // x.denominator
    return str(a // 10**n) + "." + str(a % 10**n).zfill(n)


# Sum over split primes, choice of side with a deep zero, place on that side,
# and either one deep or two distinct zero places on the other side.
prefactor = 2 * N * ((N - 1) + comb(N - 1, 2))
bad = alpha * (1 + eps) * prefactor * split_sum(4) + irregular
# Non-split regular common-ideal loss, bounded by all ordered factor pairs.
non = F(0)
for d in (2, 4, 8):
    h = M // d
    r = N // d
    non += (
        2
        * r
        * r
        * (F(1, (h - 1) ** (2 * d)) + F(1, h * (2 * d - 1) * (h - 1) ** (2 * d - 1)))
    )
assert non < F(16, 10**8)
print("Upper joint probability for a deep split square and U", round_out(bad, 15, True))
print(
    "Upper conditional probability of a deep split square given U",
    round_out(bad / F(749, 1000), 15, True),
)
for q in [16760833, 8380417]:
    base = alpha * F(comb(N, 2) * comb(N - 2, 2), p0**4)
    loss = F(2 * N, p0) + F(2 * N, q) + F(1, 8 * N) + non
    good = base * ((1 - eps) - (1 + eps) * loss) - irregular
    assert good > 0
    print("q", q)
    print(
        "Lower joint probability for the selected simple pattern and U",
        round_out(good, 15),
    )
    print(
        "Upper fraction deep given U and some split square",
        round_out(bad / good, 12, True),
    )
    print(
        "Lower percentage with only valuation one at all split squares",
        round_out(100 * (1 - bad / good), 5),
    )
    assert bad / good < F(3, 1000)

# Optional bound for an entire centered shift list blocked by one split prime
# with at least one order >= 2 among its witnesses (infinity and the slopes).
for m in (3, 5, 9):
    assert (m + 1) * 110 + 1 <= 2048
    x = alpha * (1 + eps) * (m + 1) * perm(N, m + 1) * split_sum(m + 2) + irregular
    print(
        "m",
        m,
        "upper conditional given U for one deep split blocker",
        round_out(x / F(749, 1000), 20, True),
    )
