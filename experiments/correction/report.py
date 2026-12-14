import json
import re
from collections import Counter
from pathlib import Path
from statistics import median

R = list(map(json.loads, Path("results.jsonl").read_text().splitlines()))
assert len(R) == 103 and len(set(x["digest"] for x in R)) == 103
assert all(x["verified"] and x["d"] > 1 for x in R)
for name in ["norm_pass", "filtered_16760833", "filtered_8380417", "all"]:
    L = [x for x in R if name == "all" or x["population"] == name]
    print(name, len(L), "shift counts", dict(Counter(x["tries"] for x in L)))
    print(
        "medians in ms for scaled solve and correction",
        *[
            round(1000 * median(x[k] for x in L), 3)
            for k in ("scaled_cpu", "correction_cpu")
        ],
    )
A = set(re.findall(r"[a-f0-9]{64}", Path("../ideals/bezout.txt").read_text()))
B = set(re.findall(r"[a-f0-9]{64}", Path("crosscheck.txt").read_text()))
H = {x["digest"] for x in R}
assert A.issubset(H) and B.issubset(H) and len(A) == 4 and len(B) == 12 and not (A & B)
print("prior full-adjugate digests matched", len(A))
print("P4 method digests matched", len(B))
print("other gcds", dict(Counter(r["d"] for r in R)))
