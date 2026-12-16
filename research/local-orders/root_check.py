"""Public test inputs only. No cryptographic keys, setup or random trials.
Classify the split-prime factors recorded in the 103 selected norm gcds.
"""

import hashlib
import json
import math
from collections import Counter
from functools import cache
from pathlib import Path

import numpy as np

N = 2048
HERE = Path(__file__).parent
raw = (HERE.parents[1] / "experiments" / "positions.json").read_bytes()
assert (
    hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\x00" + raw).hexdigest()
    == "b50af7857f118308a752c4d3e3a5de5327ea387f"
)


def factors(x):
    j = 2
    while j * j <= x:
        if x % j == 0:
            e = 0
            while x % j == 0:
                e += 1
                x //= j
            yield j, e
        j += 1
    if x > 1:
        yield x, 1


@cache
def roots(p):
    assert p < 2**30 and p % (2 * N) == 1
    w = next(
        z
        for a in range(2, p)
        if pow((z := pow(a, (p - 1) // (2 * N), p)), N, p) == p - 1
    )
    R = np.array([pow(w, j, p) for j in range(1, 2 * N, 2)], dtype=np.int64)
    assert len(set(R.tolist())) == N
    if p == 12289:
        assert sorted(R.tolist()) == [a for a in range(p) if pow(a, N, p) == p - 1]
    return R


def lift_once(r, mod, p):
    # mod=p^j, r^N+1 = 0 mod mod. Lift the root to mod*p.
    v = pow(r, N, mod * p) + 1
    assert v % mod == 0
    deriv = N * pow(r, N - 1, p)
    new = r + mod * ((-(v // mod) * pow(deriv, -1, p)) % p)
    assert pow(new, N, mod * p) == mod * p - 1
    return new


def classify(h, p):
    assert np.max(np.abs(h)) < 2**20
    X = roots(p)
    z = np.zeros_like(X)
    for c in h[::-1]:
        z = (z * X + c) % p
    rows = []
    for r in sorted(X[z == 0].tolist()):
        mod, t = p, r
        for e in range(1, 16):
            t = lift_once(t, mod, p)
            v = 0
            for c in h[::-1]:
                v = (v * t + int(c)) % (mod * p)
            assert v % mod == 0
            if v != 0:
                rows.append(
                    dict(root=r, lift=t, valuation=e, first_nonzero_digit=v // mod)
                )
                break
            mod *= p
        else:
            raise ArithmeticError("valuation >= 16 unresolved")
    return rows


def public_cases():
    for group, positions in json.loads(raw).items():
        q = 16760833 if group == "norm_pass" else int(group.split("_")[-1])
        sigma = 1.17 * math.sqrt(q / 4096)
        rng = np.random.default_rng([0x50434133, q, N])
        start = 0
        for seed, pos, d in positions:
            if seed is not None:
                rng = np.random.default_rng(seed)
                start = 0
            assert pos > start
            while start < pos:
                n = min(64, pos - start)
                y = rng.normal(0, sigma, (n, 2, N))
                start += n
            f, g = np.rint(y[-1]).astype(np.int64)
            yield group, seed, pos, d, f, g


def main():
    out = []
    for group, seed, pos, d, f, g in public_cases():
        for p, e in factors(d):
            a, b = classify(f, p), classify(g, p)
            assert not {x["root"] for x in a} & {x["root"] for x in b}
            assert min(sum(x["valuation"] for x in v) for v in (a, b)) == e
            info = dict(group=group, seed=seed, pos=pos, p=p, exponent=e, f=a, g=b)
            if e > 1:
                info["plus"] = classify(f + g, p)
                info["minus"] = classify(f - g, p)
                print(json.dumps(info))
            out.append(info)
    hits = [x for row in out for side in ["f", "g"] for x in row[side]]
    assert (
        len(out) == 104 and len({(r["group"], r["seed"], r["pos"]) for r in out}) == 103
    )
    print("NumPy", np.__version__, "pair/prime incidences", len(out))
    print(
        "Local valuations for f and g",
        sorted(Counter(u["valuation"] for u in hits).items()),
    )
    print(
        "Number of distinct places on each side",
        sorted(Counter((len(r["f"]), len(r["g"])) for r in out).items()),
    )
    (HERE / "root_log.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
