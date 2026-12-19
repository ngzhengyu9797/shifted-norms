"""Research arithmetic on public synthetic fixtures. Not a production generator."""

import json
import math
import time
from hashlib import sha256
from pathlib import Path

import numpy as np
from flint import fmpz as Z
from flint import fmpz_poly as P
from gmpy2 import gcdext

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled for this experiment")


def vec(a, n):
    v = a.coeffs()
    assert len(v) <= n
    return v + [Z(0)] * (n - len(v))


def mul(a, b, n):
    v = (a * b).coeffs()
    if len(v) <= n:
        return P(v)
    for i in range(n, len(v)):
        v[i - n] -= v[i]
    return P(v[:n])


def star(a, n):
    v = vec(a, n)
    return P([v[0]] + [-x for x in v[:0:-1]])


def bar(a):
    return P([(-x if j & 1 else x) for j, x in enumerate(a.coeffs())])


def up(a):
    w = [0] * (2 * len(a))
    w[::2] = a.coeffs()
    return P(w)


def normdown(a, n):
    t = mul(a, bar(a), n).coeffs()
    assert not any(t[1::2])
    return P(t[::2])


def red(a, d):
    h = d // 2
    return P([(x + h) % d - h for x in a.coeffs()])


def adj(a, n, d=None):
    """Compute the modular adjugate or cancel common factors for exact projection."""
    # modulus d for the small correction, exact fractions for the projection
    if n == 1:
        return P([1]), a[0]
    t = normdown(a, n)
    x, z = adj(red(t, d) if d else t, n // 2, d)
    y = mul(bar(a), up(x), n)
    if d:
        return red(y, d), z
    c = math.gcd(int(y.content()), int(z))
    return y // c, z // c


def project(f, g, F, G, n):
    """Represent the projection as a polynomial numerator and a positive integer denominator."""
    fs, gs = star(f, n), star(g, n)
    D = mul(f, fs, n) + mul(g, gs, n)
    A = mul(F, fs, n) + mul(G, gs, n)
    B, z = adj(D, n)
    assert z > 0 and mul(D, B, n) == P([z])
    return mul(A, B, n), z


def reduce(f, g, F, G, n):
    A, z = project(f, g, F, G, n)
    b = P([(2 * x + z) // (2 * z) for x in A.coeffs()])
    assert all(-z <= 2 * x < z for x in (A - b * z).coeffs())
    return F - mul(f, b, n), G - mul(g, b, n)


def scaled(f, g, n, q):
    """Return the exactly reduced pair for determinant q*d and the scalar norm gcd d."""
    if n == 1:
        d, u, v = map(int, gcdext(int(f[0]), int(g[0])))
        if not d:
            raise ValueError("both zero")
        return P([-q * v]), P([q * u]), d
    F, G, d = scaled(normdown(f, n), normdown(g, n), n // 2, q)
    F = mul(up(F), bar(g), n)
    G = mul(up(G), bar(f), n)
    F, G = reduce(f, g, F, G, n)
    assert mul(f, G, n) - mul(g, F, n) == P([q * d])
    return F, G, d


def certificate(f, g, n, d, shifts=None):
    """Return a modular certificate and work count. A short list can be inconclusive."""
    # Returns A f + B g = 1 mod d or reports all failed shifts.
    if d % 2 == 0:
        return None, 0
    if d == 1:
        return (P([]), P([])), 0
    if shifts is None:
        # Zero is already accounted for by d. Visit the other n-1 consecutive shifts.
        shifts = (a for i in range(1, n // 2 + 1) for a in (i, -i) if a > -n // 2)
    D = d
    A = B = P([])
    tries = 0
    for a in shifts:
        tries += 1
        j, t = adj(red(f + a * g, d), n, d)
        D, u, v = map(int, gcdext(D, int(t)))
        A = red(u * A + v * j, d)
        B = red(u * B + (v * a) * j, d)
        if D == 1:
            assert not red(mul(A, f, n) + mul(B, g, n) - P([1]), d)
            return (A, B), tries
    return None, tries


def finish(f, g, n, q, F, G, d, cert, verify=True):
    """Center the modular correction and divide exactly. Recheck the interval unless timing."""
    assert d % 2 == 1 and cert is not None
    A, B = cert
    k = red(mul(A, F, n) + mul(B, G, n), d)
    U, V = F - mul(k, f, n), G - mul(k, g, n)
    assert not red(U, d) and not red(V, d)
    U, V = U // d, V // d
    assert mul(f, V, n) - mul(g, U, n) == P([q])
    if verify:
        t, z = project(f, g, U, V, n)
        assert all(-z <= 2 * x < z for x in t.coeffs())
    return U, V


def fixtures():
    """Replay the positions selected in the original experiment. These are public test inputs."""
    for name, L in json.loads(
        (Path(__file__).resolve().parents[1] / "positions.json").read_text()
    ).items():
        q = 16760833 if name == "norm_pass" else int(name.split("_")[-1])
        n = 2048
        rng = np.random.default_rng([0x50434133, q, n])
        sigma = 1.17 * math.sqrt(q / (2 * n))
        start = 0
        for seed, i, d in L:
            if seed is not None:
                rng = np.random.default_rng(seed)
                start = 0
            assert start < i
            while start < i:
                size = min(i - start, 64)
                draw = rng.normal(0, sigma, (size, 2, n))
                start += size
            f, g = map(P, np.rint(draw[-1]).astype(np.int64).tolist())
            yield name, seed, i, f, g, n, q, d


def digest(n, *polys):
    return sha256(
        np.array([list(map(int, vec(v, n))) for v in polys], dtype="<i8").tobytes()
    ).hexdigest()


def trial(row):
    name, seed, i, f, g, n, q, d0 = row
    start = time.process_time()
    F, G, d = scaled(f, g, n, q)
    assert d == d0 > 1
    tick = time.process_time()
    cert, tries = certificate(f, g, n, d)
    assert cert
    U, V = finish(f, g, n, q, F, G, d, cert, False)
    tock = time.process_time()
    A, z = project(f, g, U, V, n)
    assert all(-z <= 2 * x < z for x in A.coeffs())
    return dict(
        population=name,
        seed=seed,
        position=i,
        q=q,
        d=d,
        tries=tries,
        verified=True,
        digest=digest(n, f, g, U, V),
        scaled_cpu=round(tick - start, 6),
        correction_cpu=round(tock - tick, 6),
    )


_rows = None


def _load_positions():
    global _rows
    _rows = list(fixtures())


def by_index(j):
    return trial(_rows[j])


if __name__ == "__main__":
    from multiprocessing import Pool

    positions = json.loads(
        (Path(__file__).resolve().parents[1] / "positions.json").read_text()
    )
    count = sum(map(len, positions.values()))
    with Pool(2, initializer=_load_positions) as p:
        for row in p.imap(by_index, range(count), chunksize=1):
            print(json.dumps(row), flush=True)
