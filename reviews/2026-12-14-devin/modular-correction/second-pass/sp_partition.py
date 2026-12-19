"""Partition of the 103 selected rows by the kind of output comparison available. Reads only text records.
usage: python3 sp_partition.py  -> sp_partition.txt"""
import json, re, collections
B = "/home/ubuntu/repos/astra_bundle/M1-correction/"
mine = [json.loads(l) for l in open("sp_rows.jsonl")]; bund = [json.loads(l) for l in open(B + "results.jsonl")]
assert len(mine) == len(bund) == 103
key = lambda r: (r["population"], r["seed"], r["position"])
M = {key(r): r for r in mine}; assert len(M) == 103
for b in bund: assert M[key(b)]["digest"] == b["digest"] and M[key(b)]["d"] == b["d"] > 1
p3 = [l.split() for l in open("astra_rerun/crosscheck.out") if l.strip().endswith("match")]
p3b = [l.split() for l in open(B + "crosscheck.txt") if l.strip().endswith("match")]
assert [x[:4] for x in p3] == [x[:4] for x in p3b] and len(p3) == 12
P3 = {x[3] for x in p3}; assert P3 == {r["digest"] for r in mine if r["population"] == "norm_pass"} and len(P3) == 12
arch = json.load(open("/home/ubuntu/repos/ro/puncture/burn/ibe/extract/p4_refusals_summary.json"))
assert [(s["seed"], s["proposal"], s["a"], s["odd part of gcd"]) for s in arch["solvable"]] == \
       [(int(x[0]), int(x[1]), int(x[2]), M[("norm_pass", int(x[0]), int(x[1]))]["d"]) for x in p3]
txt = open(B + "prior_bezout.txt").read()
prior = re.findall(r"^(filtered_\d+) (\d+) ", txt, re.M); pd = re.findall(r"'digest': '([0-9a-f]{64})'", txt); assert len(prior) == len(pd) == 4
for (pop, pos), dg in zip(prior, pd):
    r = M[(pop, None, int(pos))]; assert r["digest"] == dg and r.get("equal to d = 1 solve on (f, f+g), then reduction") is True
PR = set(pd); assert not (PR & P3)
rest = [r for r in mine if r["digest"] not in P3 | PR]; assert len(rest) == 87
assert all(r["equation exact"] and r["residual in [-1/2, 1/2)"] and r["equal to d = 1 solve on shift a, then reduction"] in (1, -1, 2, -2, 3, -3) for r in mine)
out = []
out.append("103 rows: every frozen-qdlib digest equals bundled results.jsonl; every row: exact equation, residual in [-1/2, 1/2),")
out.append("  and equality with my own d = 1 solve on one usable shift followed by one exact reduction (shift used: %s)" %
           dict(collections.Counter(r["equal to d = 1 solve on shift a, then reduction"] for r in mine)))
out.append("class A (12, P3 twelve = archive p4_refusals_summary 'solvable'): digest equals pinned-solver P4 route (crosscheck.py rerun, FLINT multiplication)")
out.append("class B (4, prior_bezout.txt): digest equals recorded full-adjugate digest; also equals my d = 1 solve on (f, f+g)")
out.append("class C (87): no Astra-side output comparison; my shift-route comparison only")
out.append("rows with a second route through (f, f+g): %d" % sum(1 for r in mine if r.get("equal to d = 1 solve on (f, f+g), then reduction")))
out.append("qdlib certificate lengths: %s" % dict(collections.Counter(len(r["qdlib certificate [(a, m_a)]"]) for r in mine)))
out.append("astra tries: %s" % dict(collections.Counter(r["astra tries"] for r in mine)))
out.append("rows with gcd(n(g),n(f+g)) > 1 and gcd(n(g),n(f-g)) > 1: %d" % sum(1 for r in mine if r["gcd(n(g), n(f+g))"] > 1 and r["gcd(n(g), n(f-g))"] > 1))
out.append("naive division by d exact (no correction needed): %d" % sum(1 for r in mine if r["naive division by d exact"]))
out.append("d values: %s" % dict(collections.Counter(r["d"] for r in mine)))
open("sp_partition.txt", "w").write("\n".join(out) + "\nALL ASSERTIONS PASSED\n"); print("\n".join(out))
