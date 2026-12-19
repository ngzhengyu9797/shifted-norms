#!/usr/bin/env python3
"""Cross-check the repository tail functions (used by audit.py) against the frozen
first-pass implementation (read-only import). Run: python3 -B check_tails.py"""
import sys, contextlib, io
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'inputs'))
sys.path.insert(0,str(ROOT.parent/'shifted-norms-first-pass'))
with contextlib.redirect_stdout(io.StringIO()):
    import shifts_bound as repo
import calculate as mine
for t in range(1,10):
    assert repo.nonsplit(t)==mine.nonsplit(t)
    if t>1: assert repo.split_tail(t)==mine.split_tail(t)
d=repo.split_tail(1)-mine.split_tail(1)
assert 0<=d<F(1,2**120)   # same formula; repo rounds at 2^-144, first pass at 2^-160
print('nonsplit(t), t=1..9: identical rationals; split_tail(t), t=2..9: identical rationals')
print('split_tail(1): repo - first pass in [0, 2^-120) (rounding denominators 2^144 vs 2^160)')
