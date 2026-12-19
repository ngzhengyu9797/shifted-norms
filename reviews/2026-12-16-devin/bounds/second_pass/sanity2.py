#!/usr/bin/env python3
"""Independent check of the 42-prime uniform local model used in audit.py.
Only nonnegative transitions (no inclusion-exclusion): a per-prime occupancy chain over
the 2048 places, then a chain over primes for the size of the union of blocked shifts.
Directed integers with denominator 2^192. Run: python3 -B sanity2.py
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
N=2048; Z=1<<192
ROOT=Path(__file__).resolve().parent
S=[int(x) for x in (ROOT/'inputs/first_split_primes.txt').read_text().split() if int(x)<10**6]
assert len(S)==42
def cd(a,b): return -(-a//b)
def occupancy(p,m):
    # conditional on no common zero at any place; state (h,k)
    lo=[[0]*(m+1) for _ in range(2)]; hi=[[0]*(m+1) for _ in range(2)]
    lo[0][0]=hi[0][0]=Z
    for _ in range(N):
        nl=[[0]*(m+1) for _ in range(2)]; nh=[[0]*(m+1) for _ in range(2)]
        for h in (0,1):
            for k in range(m+1):
                stay=p+1-(m-k)-(1-h)
                a=lo[h][k]*stay; b=hi[h][k]*stay
                if k: a+=lo[h][k-1]*(m-k+1); b+=hi[h][k-1]*(m-k+1)
                if h: a+=lo[0][k]; b+=hi[0][k]
                nl[h][k]=a//(p+1); nh[h][k]=cd(b,p+1)
        lo,hi=nl,nh
    return ([lo[1][0]+sum(lo[0])]+lo[1][1:], [hi[1][0]+sum(hi[0])]+hi[1][1:])
def nocommon(p):
    a=F(p*p-1,p*p)**N
    return a
res={}
main=json.loads((ROOT/'audit_results.json').read_text())['finite_model']
for m in (3,5,9):
    # state: (union size u, flag some prime blocked everything)
    lo={(0,0):Z}; hi={(0,0):Z}
    v=F(1)
    for p in S:
        l,h=occupancy(p,m); v*=nocommon(p)
        nl={}; nh={}
        for (u,fl),a in lo.items():
            b=hi[(u,fl)]
            for i in range(m+1):
                for add in range(0,min(i,m-u)+1):
                    if i-add>u: continue
                    num=comb(m-u,add)*comb(u,i-add); den=comb(m,i)
                    key=(u+add, 1 if (fl or i==m) else 0)
                    nl[key]=nl.get(key,0)+(a*l[i]//Z)*num//den
                    nh[key]=nh.get(key,0)+cd(cd(b*h[i],Z)*num,den)
        lo,hi=nl,nh
    out={}
    for name,keys in (('E',[(m,0),(m,1)]),('C',[(m,1)]),('D',[(m,0)])):
        a=F(sum(lo.get(k,0) for k in keys),Z)*v; b=F(sum(hi.get(k,0) for k in keys),Z)*v
        ml,mh=(F(x) for x in main[str(m)][name])
        assert a<=mh and ml<=b, (m,name)          # enclosures intersect
        assert b-a<F(1,10**45) and mh-ml<F(1,10**38)
        out[name]=[float(a),str(b-a.__class__(a)) if False else '%.3e'%float(b-a)]
    res[m]=out
    print('m',m,{k:('%.15e'%x[0],'width<'+x[1]) for k,x in out.items()},'agrees with audit.py enclosure')
print('All 9 values (E,C,D; m=3,5,9) of the 42-prime local model agree between the two algorithms.')
