"""A degree-two worked example. All arithmetic uses integers, with i^2 = -1."""

from math import gcd


def times(a, b):
    x, y = a
    s, t = b
    return (x * s - y * t, x * t + y * s)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def conj(a):
    return (a[0], -a[1])


def norm(a):
    return a[0] ** 2 + a[1] ** 2


def center(a, d):
    return tuple((x + d // 2) % d - d // 2 for x in a)


def exact_div(a, d):
    if any(x % d for x in a):
        raise ArithmeticError("Expected exact division")
    return (a[0] // d, a[1] // d)


def worked_example():
    f, g = (11, 10), (7, -11)
    h = add(f, g)
    norms = [norm(f), norm(g), norm(h)]
    d = gcd(norms[0], norms[1])
    pairwise = (d, gcd(norms[1], norms[2]), gcd(norms[2], norms[0]))
    assert all(value > 1 for value in pairwise) and gcd(*norms) == 1

    # An exactly reduced pair for the scaled right-hand side d, with q = 1.
    Fd, Gd = (-5, -3), (-1, 4)
    assert sub(times(f, Gd), times(g, Fd)) == (d, 0)
    # A = B = conjugate(h)/norm(h) modulo d.
    u = pow(norm(h), -1, d)
    A = center(tuple(u * x for x in conj(h)), d)
    k = center(times(A, add(Fd, Gd)), d)
    F = exact_div(sub(Fd, times(k, f)), d)
    G = exact_div(sub(Gd, times(k, g)), d)
    assert sub(times(f, G), times(g, F)) == (1, 0)

    denominator = norm(f) + norm(g)
    for U, V in [(Fd, Gd), (F, G)]:
        numerator = add(times(U, conj(f)), times(V, conj(g)))
        assert all(-denominator <= 2 * x < denominator for x in numerator)
    return norms, pairwise, k, F, G


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    norms, pairs, k, F, G = worked_example()
    print("Norms of f, g and f+g:", *norms)
    print("Pairwise gcds:", *pairs)
    print("Combined gcd:", gcd(*norms))
    print("Coefficients in the basis (1, i): k =", k, "F =", F, "G =", G)
    print("Verified fG - gF = 1 and the reduced interval for both pairs.")
