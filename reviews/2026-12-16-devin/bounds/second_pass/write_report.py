#!/usr/bin/env python3
"""Assemble SECOND_PASS.md from audit_results.json and audit_text.md (outward rounding)."""
import json
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING
from pathlib import Path
r=json.loads(Path('audit_results.json').read_text())
def sci(s,up=False,d=9):
    x=Decimal(s); unit=Decimal(1).scaleb(x.adjusted()-d)
    return format(x.quantize(unit,rounding=ROUND_CEILING if up else ROUND_FLOOR),'E')
def iv(x,d=9): return '['+sci(x[0],False,d)+', '+sci(x[1],True,d)+']'
t='''# SECOND PASS — audit of `research/prior-audit/bounds.md` and reconciliation

**16 December 2026.** Audited revision: `ngzhengyu9797/shifted-norms` at
`6aa893bb1cfba27f551c771a3040da18bec9e623` (detached, read only; `git status` empty before and
after). Read there: `research/prior-audit/bounds.md`, `intervals.py`, `intervals.txt`, `README.md`,
`sanity.py`/`sanity.txt`; `experiments/bounds/shifts_bound.py`, `prime_model.py` (imported by
`intervals.py`); in `reviews/`: `README.md`, and parts of
`2026-12-14-devin/ideal-index-second-pass/SECOND_PASS.md` (§§2–5), `aux_checks.py`, and the statements
of Lemmas B/U/G/T in `ideal-index-first-pass/FIRST_PASS.md`. **Not opened:** `termination.md`,
`shift-sets.md`, anything else. The frozen first-pass files are unchanged
(`first_pass_unchanged_*.txt`: every SHA-256 still verifies). Nothing was committed, pushed or tagged.
No security, novelty, deployment or parameter claim is made.

## 1. Verdict in brief

1. **Audit.** I found no failing inequality in `bounds.md`. Every step is confirmed (table in §2), with
   one harmless slack (mε where ε suffices in c_+). Their 18 intervals are valid enclosures as far as I
   can check by proof reading plus exact recomputation.
2. **Rerun.** `intervals.py` and `sanity.py` reproduce `intervals.txt` and `sanity.txt` byte for byte
   (Python 3.10.12; the README names 3.12).
3. **Reconciliation.** All 18 pairs of intervals overlap. Theirs is tighter at 32 of 36 endpoints; mine
   is tighter at 4: the lower endpoints of E and of E \\ C at b = 4, both q.
4. **Best enclosure and a stronger result.** Using the larger Fourier budget (which I now confirm) in
   my own finite-event transfer lemma with all 42 split primes below 10^6, I prove enclosures that are
   strictly inside the intersection of both earlier sets at all 36 endpoints (§4, §5). They are proved
   by me in this pass and have **not** been independently reviewed.

### Best enclosures I can vouch for (conditional on U, ideal rounded-Gaussian law)

| q | b | Pr(E given U) | Pr(C given U) | Pr(E \\ C given U) | additional certificates per million U-pairs |
|---:|---:|---|---|---|---|
'''
for row in r['best_rows']:
    c=row['conditional']
    t+=f"| {row['q']} | {row['b']} | {iv(c['E'])} | {iv(c['C'])} | {iv(c['D'])} | {iv(row['additional_per_million'],6)} |\n"
t+='\nPr(U): '+'; '.join(f"q = {q}: [{v[0][:14]}, {v[1][:13]}{int(v[1][13])+1}]" if False else f"q = {q}: {iv(v,9)}" for q,v in r['improved_U'].items())+'.\n'
t+='''
All endpoints are outward rounded; 30-digit values are in `audit_results.json`. "Additional
certificates per million" is the expectation 10^6·Pr(E \\ C | U), not a guaranteed count.

### All 18 intervals side by side (24-digit values in `audit_results.json`)

| q | b | event | first pass (frozen) | proposed (`intervals.txt`) | tighter lower / upper | second-pass best |
|---:|---:|---|---|---|---|---|
'''
best={(row['q'],row['b']):row for row in r['best_rows']}
name={'E':'E','C':'C','D':'E \\\\ C'}
for x in r['reconciliation']:
    b=best[(x['q'],x['b'])]['conditional'][x['event']]
    t+=f"| {x['q']} | {x['b']} | {name[x['event']]} | {iv(x['first'],6)} | {iv(x['proposed'],6)} | {x['tighter_lower']} / {x['tighter_upper']} | {iv(b,6)} |\n"
t+='\n'+Path('audit_text.md').read_text()
Path('SECOND_PASS.md').write_text(t)
