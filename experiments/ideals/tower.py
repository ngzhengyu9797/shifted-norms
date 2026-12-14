"""Exact absolute norms in Z[x]/(x^N+1) and elementary resultants.
No lattice estimator, private data or approximation."""


assert __debug__


def sq(a):
    """Negacyclic square by integer packing, large enough for full product."""
    n = len(a)
    if n == 1:
        return [a[0] * a[0]]
    # each product coefficient has absolute value at most n max|a_i|^2.
    bound = n * max(map(abs, a)) ** 2
    width = max(1, (bound.bit_length() + 1 + 7) // 8)
    bias = 1 << (width * 8 - 1)
    assert bias > bound

    def pack(sign):
        return int.from_bytes(
            b"".join(max(0, sign * x).to_bytes(width, "little") for x in a), "little"
        )

    z = pack(1) - pack(-1)
    offset = int.from_bytes(bias.to_bytes(width, "little") * (2 * n), "little")
    raw = (z * z + offset).to_bytes(width * 2 * n, "little")
    read = lambda i: int.from_bytes(raw[i * width : (i + 1) * width], "little")
    assert read(2 * n - 1) == bias
    return [read(i) - read(n + i) for i in range(n)]


def normstep(a):
    ev = sq(a[::2])
    od = sq(a[1::2])
    return [ev[0] + od[-1]] + [x - y for x, y in zip(ev[1:], od)]


def tower(a):
    """Each row is the relative norm down one level. Last two give Z[i], Z."""
    v = [a]
    while len(v[-1]) > 1:
        v.append(normstep(v[-1]))
    return v


def res(a):
    return tower(a)[-1][0]
