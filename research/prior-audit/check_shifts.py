"""Reconstruct all 103 public fixture positions and separate three tests.
Run with the documented shifted-norms checkout on PYTHONPATH.
"""

from math import gcd
from collections import Counter
from pathlib import Path
import json
from flint import fmpz_poly as P
import lift


def norm(a, n):
    # Direct resultant, independent of the modular certificate recurrence.
    return abs(int(a.resultant(P([1] + [0] * (n - 1) + [1]))))


def tower_norm(a, n):
    # N_{2r/r}(even(X^2)+X odd(X^2))=even(Y)^2-Y odd(Y)^2.
    while n > 1:
        entries = a.coeffs()
        n //= 2
        a = (P(entries[::2]) ** 2 - P([0, 1]) * P(entries[1::2]) ** 2) % P(
            [1] + [0] * (n - 1) + [1]
        )
    return abs(int(a[0]))


def classify(a, b):
    return "both" if a and b else "plus" if a else "minus" if b else "neither"


def main():
    r = []
    for name, seed, i, f, g, n, q, d in lift.fixtures():
        v = [tower_norm(x, n) for x in (f, g, f + g, f - g)]
        if len(r) == 0:
            assert [norm(x, n) for x in (f, g, f + g, f - g)] == v
        assert gcd(*v[:2]) == d and v[0] % q and v[1] % q
        p4 = [gcd(v[1], x) for x in v[2:]]
        corr = [gcd(d, x) for x in v[2:]]
        assert gcd(*corr) == 1 and min(p4) == 1
        r.append(dict(group=name, seed=seed, position=i, d=d, p4=p4, correction=corr))
    assert len(r) == 103
    for key in ("p4", "correction"):
        print(key, dict(Counter(classify(*[x == 1 for x in v[key]]) for v in r)))
    for s, sign in enumerate(["+1", "-1"]):
        mismatch = [
            (v["group"], v["position"], v["d"], v["p4"][s])
            for v in r
            if v["p4"][s] > 1 and v["correction"][s] == 1
        ]
        print("extra successes for", sign, len(mismatch), mismatch)
    for q, f, g in [
        (16760833, (-1656, 1931), (3111, 1160)),
        (8380417, (2346, 343), (-1781, 756)),
    ]:

        def lin(v):
            return sum(x**2048 for x in v)

        v = [gcd(lin(g), lin([x + a * y for x, y in zip(f, g)])) for a in [0, 1, -1, 2]]
        print("sparse", q, "P4 gcds for 0,+1,-1,+2", v)
        assert v == [503369729, 12289, 40961, 1]
    print("Gaussian demo", gcd(170, 4**2 + 21**2))
    Path("shift_data.json").write_text(json.dumps(r, indent=1) + "\n")


if __name__ == "__main__":
    main()
