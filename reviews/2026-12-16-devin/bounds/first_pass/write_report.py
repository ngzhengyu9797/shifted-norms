#!/usr/bin/env python3
"""Build the frozen Markdown report from outward-rounded results and proof text."""
import json
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING
from pathlib import Path
r=json.loads(Path('results.json').read_text())
def sci(s, upper=False):
    x=Decimal(s)
    unit=Decimal(1).scaleb(x.adjusted()-11)
    return format(x.quantize(unit,rounding=ROUND_CEILING if upper else ROUND_FLOOR),'E')
def interval(x):
    return '['+sci(x[0])+', '+sci(x[1],True)+']'
head='''# FIRST PASS — two-sided shifted-norm bounds

**Frozen first-pass research, 16 December 2026.** No later derivation was sought or read.

Pinned source: `ngzhengyu9797/shifted-norms`, detached at
`9917e68d0697fbd77746a21d2d7c385cca7d7511`.
The repository working tree remained unchanged. All generated files are in a separate,
non-repository directory. No branch, PR, later commit, `research/`, `reviews/`, or
`review/local-orders` was opened. No commit, push, tag, or PR was made.

## 1. Statement and endpoints

Let the law and U, E, C be exactly those in the question. Write D = E \\ C,
m = 2b+1, N = 2048, M = 4096. The following are **proved enclosures under the ideal
rounded-normal law**, with elementary analytic proofs below and exact/directed
arithmetic in `calculate.py`. They are deliberately not claimed optimal.
All displayed endpoints are rounded outwards; the 24-decimal enclosures and
intermediate quantities are in `results.json`.

| q | b | Pr(E given U) | Pr(C given U) | Pr(D given U) |
|---:|---:|---|---|---|
'''
for row in r['rows']:
    head+='| '+str(row['q'])+' | '+str(row['b'])+' | '+' | '.join(interval(row['conditional_bounds'][k]) for k in ('E','C','D'))+' |\n'
head+='''
An additional combined certificate means a U-pair in D: none of the listed individual
scalar tests succeeds, but their combined gcd is 1. Thus the **expected additional
certificates per million U-pairs** lie in the following intervals. These are expectations,
not concentration bounds or guaranteed integer counts in a batch.

| q | b | Additional certificates per million U-pairs |
|---:|---:|---|
'''
for row in r['rows']:
    head+='| '+str(row['q'])+' | '+str(row['b'])+' | '+interval(row['additional_per_million_U_pairs'])+' |\n'
head+='''
The conditioning probability is bounded on both sides:

| q | Pr(U) |
|---:|---|
'''
for q,vals in r['U'].items():
    head+='| '+q+' | ['+', '.join(vals)+'] |\n'
head+='''
**Status distinctions.**

- **Proved here:** the probability enclosures, residue comparison, all prime tails,
  finite-event transfer, conditioning inequalities, and directions of all bounds.
- **Checked by exact/directed computation:** all constants used by the proof; the
  progression sieve through 10^9; both q values; all six cases; and a separate
  nonnegative Markov recurrence for the complete local model at 12289 and 40961.
- **Model only unless transferred by the proved lemma:** the independent uniform
  CRT model. Independence across primes is not assumed for sampled rounded Gaussians.
- **Not checked:** filtered or floating-point generation, full Gaussian-law simulation,
  cryptographic claims, implementation certification, and any post-pinned material.

**Early exposure / independence disclosure.** Before deriving these bounds I read the
permitted `docs/short-shifts.md` and `docs/math-note.md`, including their earlier upper
bounds and independent-residue estimates. I also read `docs/sources.md` and
`experiments/bounds/shifts_bound.py`. Thus this is blind to the prohibited proposed
answers, not blind to the permitted earlier upper-bound argument. The Fourier,
large-prime, and witness ideas below reuse that argument, with their proofs checked
and supplied here. The finite-event lower-bound transfer, its use to retain U, the
local occupancy calculation and the multi-prime upper bound for D are derived here.
The new calculation imports no repository code and executes none of it.

'''
Path('FIRST_PASS.md').write_text(head+Path('proof.md').read_text())
