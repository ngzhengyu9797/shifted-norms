"""Replay P3's twelve public fixtures using P2 without replacing multiplication.
Use the script with the pinned files and PYTHONPATH described in README.md.
No setup, no private inputs and no changes to the generator.
"""

import json
from pathlib import Path
from hashlib import sha1
from multiprocessing import get_context
from time import process_time

import n2048_p2 as p2
import n2048 as base
import ntrugen as alg
import lift


def check_blob(module, expected):
    body = Path(module.__file__).read_bytes()
    assert (
        sha1(b"blob " + str(len(body)).encode() + b"\x00" + body).hexdigest()
        == expected
    )


def check_one(target):
    assert __debug__ and p2.VERIFY and alg.q == 16760833
    check_blob(base, "630b351456342b8f1ad289db92b56bcfd90598d3")
    check_blob(p2, "b25b19f0abf22bef38801a58630ad78a57a4f304")
    check_blob(alg, "8bfbd6d22e5b16c3c2b807898d4fe26dd0a0149b")
    check_blob(lift, "89e92924462ef5dffc8cb5bf40d3e9685fdc803a")
    assert base._nmul is base.karamul is alg.karamul
    assert alg.karamul.__module__ == "ntrugen"
    for name, seed, i, f, g, n, q, d in lift.fixtures():
        if (seed, i) == (target["seed"], target["position"]):
            break
    assert name == "norm_pass" and n == 2048 and q == alg.q

    def coeffs(v):
        return list(map(int, lift.vec(v, n)))

    vf, vg = coeffs(f), coeffs(g)
    start = process_time()
    for a in [1, -1]:
        p2.RESID.clear()
        try:
            Y, Z = alg.ntru_solve(coeffs(f + a * g), vg)
        except ValueError:
            assert a == 1
            continue
        break
    else:
        raise AssertionError("no successful shift")
    assert [j for j, _ in p2.RESID] == list(p2.ALL_DEGREES)
    F, G = base.reduce_exact(vf, vg, [x - a * y for x, y in zip(Y, Z)], Z)
    num, den = base.projection(vf, vg, F, G)
    assert den > 0 and all(-den <= 2 * t < den for t in num)
    assert [x - y for x, y in zip(alg.karamul(vf, G), alg.karamul(vg, F))] == [q] + [
        0
    ] * (n - 1)
    digest = lift.digest(n, f, g, lift.P(F), lift.P(G))
    assert digest == target["digest"]
    return dict(
        seed=seed,
        position=i,
        shift=a,
        checked_reductions=len(p2.RESID),
        digest=digest,
        verified=True,
        cpu_s=round(process_time() - start, 3),
    )


if __name__ == "__main__":
    path = Path(lift.__file__).with_name("results.jsonl")
    targets = [
        r
        for r in map(json.loads, path.read_text().splitlines())
        if r["population"] == "norm_pass"
    ]
    assert len(targets) == 12
    with get_context("spawn").Pool(2) as pool:
        for result in pool.imap(check_one, targets):
            print(json.dumps(result), flush=True)
