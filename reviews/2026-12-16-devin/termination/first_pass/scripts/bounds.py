"""Proved bounds of FIRST_PASS.md, evaluated (exact integers for the master bound, float log2 otherwise)."""
import math
import numpy as np


def l1(v):
    return sum(abs(int(x)) for x in v)


def master_int(N, q, f, g):
    """Exact integer N(N+2q) * S1^(3N) with S1^2 = |f|_1^2 + |g|_1^2 >= S^2 (rigorous)."""
    s2 = l1(f) ** 2 + l1(g) ** 2
    return N * (N + 2 * q) * s2 ** (3 * N // 2)


def log2_master(N, q, beta):
    """Bound for coefficients |.|<=beta: S <= sqrt(2) N beta."""
    return math.log2(N) + math.log2(N + 2 * q) + 3 * N * (0.5 + math.log2(N) + math.log2(beta))


def log2_emb(v, n):
    """log2 |sigma_j(a)| for a = sum v_i X^i in R_n (float; scaled so huge ints are fine)."""
    v = [int(x) for x in v] + [0] * (n - len(v))
    e = max((abs(x).bit_length() for x in v), default=0)
    sh = max(0, e - 900)
    a = np.array([float(x >> sh) if x >= 0 else -float((-x) >> sh) for x in v])
    w = np.exp(1j * np.pi * np.arange(n) / n)
    s = n * np.fft.ifft(a * w)
    with np.errstate(divide="ignore"):
        return np.log2(np.abs(s)) + sh


def log2_S(f, g, n):
    """log2 max_j sqrt(|sigma_j f|^2 + |sigma_j g|^2)."""
    a, b = log2_emb(f, n), log2_emb(g, n)
    m = np.maximum(a, b)
    m = np.where(np.isfinite(m), m, 0.0)
    tot = m + 0.5 * np.log2(np.exp2(2 * (a - m)) + np.exp2(2 * (b - m)))
    return float(np.max(tot))


def lse2(*xs):
    """log2(sum 2^x)."""
    m = max(xs)
    return m + math.log2(sum(2 ** (x - m) for x in xs))
