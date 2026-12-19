"""Compare both experiment logs with the public correction digests."""

from pathlib import Path
from ast import literal_eval
import json
import hashlib


def blob(name, expected):
    x = Path(name).read_bytes()
    assert (
        hashlib.sha1(b"blob " + str(len(x)).encode() + b"\0" + x).hexdigest()
        == expected
    )
    return x.decode()


src = Path(__file__).resolve().parents[2] / "experiments/correction"
rows = list(
    map(
        json.loads,
        blob(
            src / "results.jsonl", "d48b5ed3946321f18edc34286ab326b2d0796936"
        ).splitlines(),
    )
)
replay = list(map(json.loads, Path("pinned_replay.jsonl").read_text().splitlines()))
assert len(rows) == 103 and len(replay) == 12
bykey = {(x["population"], x["seed"], x["position"]): x for x in rows}
assert len(bykey) == 103
assert len({(x["seed"], x["position"]) for x in replay}) == 12
for x in replay:
    assert x["verified"] and x["checked_reductions"] == 12
    assert x["digest"] == bykey["norm_pass", x["seed"], x["position"]]["digest"]
print(
    "Pinned Karatsuba with a shifted solve, 12 digest matches. Negative shifts",
    sum(x["shift"] == -1 for x in replay),
)
shifts = json.loads(Path("shift_data.json").read_text())
assert {(v["group"], v["seed"], v["position"]) for v in shifts} == set(bykey)
extra = {
    (v["group"], v["position"])
    for v in shifts
    if v["p4"][0] > 1 and v["correction"][0] == 1
}
lines = Path("full_adjugates.txt").read_text().splitlines()
assert len(lines) == 8
seen = set()
for a, b in zip(lines[::2], lines[1::2]):
    name, i = a.split()[:2]
    seen.add((name, int(i)))
    item = literal_eval(b.split("certificate ")[1].split(" seconds")[0])
    assert item["equation"] and item["residual"]
    assert item["digest"] == bykey[name, None, int(i)]["digest"]
assert seen == extra and len(seen) == 4
print(
    "Full adjugate with scalar Bezout, 4 digest matches at exactly the 4 differences for +1"
)
