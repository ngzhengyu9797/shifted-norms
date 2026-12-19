#!/usr/bin/env python3
"""Blind first pass: exact rational and directed-integer probability bounds.
Standard library only. Does not import, modify, or execute repository code.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt, perm
import json
from pathlib import Path

N, M, B, K = 2048, 4096, 10**9, 38
S = (12289, 40961)
Z = 1 << 160
ETA = F(1, 1 << 59)
FUDGE = 1 + F(1, 1 << 100)

def ceildiv(a, b):
    return -(-a // b)

def upz(v):
    return ceildiv(v.numerator * Z, v.denominator)

def dec(v, places=24, upper=False):
    scale = 10**places
    n = ceildiv(v.numerator * scale, v.denominator) if upper else v.numerator * scale // v.denominator
    sign = '-' if n < 0 else ''
    a = abs(n)
    return f'{sign}{a // scale}.{a % scale:0{places}d}'

def enclosure(a, b, places=24):
    return [dec(a, places), dec(b, places, True)]

def progression_primes():
    """Eratosthenes on k in 4096*k+1; every composite has a factor <=sqrt(B)."""
    limit = isqrt(B)
    small = bytearray(b'\x01') * (limit + 1)
    small[:2] = b'\x00\x00'
    for ell in range(2, isqrt(limit) + 1):
        if small[ell]:
            start = ell * ell
            small[start::ell] = b'\x00' * ((limit - start) // ell + 1)
    size = (B - 1) // M + 1
    flags = bytearray(b'\x01') * size
    flags[0] = 0
    for ell in range(3, limit + 1, 2):
        if not small[ell]:
            continue
        root = (-pow(M, -1, ell)) % ell
        start = root
        if M * start + 1 == ell:
            start += ell  # do not cross out the prime ell itself
        if start < size:
            flags[start::ell] = b'\x00' * ((size - 1 - start) // ell + 1)
    return [M * k + 1 for k, a in enumerate(flags) if a]

def split_tail(t):
    cutoff = (B - 1) // M
    if t != 1:
        return F(N**(t + 1), M**(t + 1) * t * cutoff**t)
    wheel = 15015
    # One upward rounding per retained progression; the infinite tail is integrated.
    v = sum(upz(F(1, k*k) + F(1, wheel*k))
            for k in range(cutoff + 1, cutoff + wheel + 1)
            if gcd(1 + M*k, wheel) == 1)
    return F(N*N*v, M*M*Z)

def nonsplit(t):
    result = F(0)
    for d in (2, 4, 8):
        H = M // d
        h = H - 1
        ell = d * (t + 1)
        result += 2 * (N // d)**(t + 1) * (F(1, h**ell) + F(1, H*(ell-1)*h**(ell-1)))
    return result

def local_exact(m):
    """Unnormalized: no common root at either p, then E_S or C_S."""
    arrays = []
    for p in S:
        den = p**(2*N)
        powers = [((p-1)*(p+1-j))**N for j in range(m+2)]
        avoid = [powers[1] + powers[t] - powers[t+1] for t in range(m+1)]
        cover = sum((-1)**j * comb(m+1, j) * powers[j] for j in range(m+2))
        arrays.append((den, powers[0], avoid, cover))
    (den1,v1,g1,c1),(den2,v2,g2,c2)=arrays
    den=den1*den2
    e=F(sum((-1)**t*comb(m,t)*g1[t]*g2[t] for t in range(m+1)), den)
    c=F(c1*v2+v1*c2-c1*c2, den)
    assert 0 < c < e < 1
    return {'E': e, 'C': c, 'D': e-c}, F(v1*v2,den)

def occupancy_dp(p, m):
    """Independent nonnegative interval Markov recurrence conditional on no common root."""
    lo=[[0]*(m+1) for _ in range(2)]
    hi=[[0]*(m+1) for _ in range(2)]
    lo[0][0]=hi[0][0]=Z
    for _ in range(N):
        nl=[[0]*(m+1) for _ in range(2)]
        nh=[[0]*(m+1) for _ in range(2)]
        for h in (0,1):
            for k in range(m+1):
                stay=p+1-(m-k)-(1-h)
                a=lo[h][k]*stay
                b=hi[h][k]*stay
                if k:
                    a+=lo[h][k-1]*(m-k+1)
                    b+=hi[h][k-1]*(m-k+1)
                if h:
                    a+=lo[0][k]
                    b+=hi[0][k]
                nl[h][k]=a//(p+1)
                nh[h][k]=ceildiv(b,p+1)
        lo,hi=nl,nh
    left=[lo[1][0]+sum(lo[0])]+lo[1][1:]
    right=[hi[1][0]+sum(hi[0])]+hi[1][1:]
    return left,right

def dp_check(m, exact, no_common):
    (l1,u1),(l2,u2)=[occupancy_dp(p,m) for p in S]
    results={a:[F(0),F(0)] for a in ('E','C','D')}
    for i in range(m+1):
        for j in range(m+1):
            if i+j < m:
                continue
            factor=F(comb(i,m-j),comb(m,j))
            a=F(l1[i]*l2[j],Z*Z)*factor
            b=F(u1[i]*u2[j],Z*Z)*factor
            keys=('E','C') if i==m or j==m else ('E','D')
            for key in keys:
                results[key][0]+=a
                results[key][1]+=b
    report={}
    for key,(a,b) in results.items():
        a*=no_common
        b*=no_common
        assert a <= exact[key] <= b, (m,key)
        assert b-a < F(1,10**40)
        report[key]={'enclosure':enclosure(a,b,42),'width_upper':dec(b-a,48,True)}
    return report

def verify_constants():
    # Machin's formula and alternating arctan series give this lower bound for pi.
    pi_lower=16*(F(1,5)-F(1,3*5**3))-F(4,239)
    assert pi_lower > F(25,8)
    # exp(7/10)>2, so log(2)<7/10.
    assert sum(F(7,10)**j/factorial(j) for j in range(6)) > 2
    assert N*2-pi_lower*pi_lower*52**2 < -30000*F(7,10)
    for q in (16760833,8380417):
        sigma2=F(117**2*q,100**2*4096)
        assert 52**2 < sigma2 < 75**2
    assert F(1,2**14)+F(1,130) < F(1,128)
    assert F(1,64)+F(1,130) < F(1,32)
    assert F(1,3)+F(1,130) < F(1,2)
    assert F(1,64)+F(2,130) < F(1,32)
    assert F(1024**2,2*75**2) > 132*F(7,10)
    assert (4*63)**16 < 2**128
    assert 1+24*K+110 <= 1024
    assert 2*N*(9+2)+3*N < 2**16
    for p in range(3,64,2):
        assert pow(p,32,4096) != 1
    assert sum(F(1,2**j) for j in (69,74,124,100,61,120)) < ETA
    # Fourier accumulation bound: 9[(sum 4^j C(L,j)) + (3^K+1)2^K C(L,K)] < 2^2000.
    L=2**16
    accumulation=9*(sum(4**j*comb(L,j) for j in range(K))+(3**K+1)*2**K*comb(L,K))
    assert accumulation < 2**2000


def main():
    verify_constants()
    primes=progression_primes()
    assert len(primes)==24732
    assert tuple(primes[:2])==S
    assert 16760833 in primes and 8380417 in primes
    Path('split_primes.txt').write_text('\n'.join(map(str,primes))+'\n')
    # e[m] >= Z * m! [x^m] of the product of full finite-prime factors.
    e=[Z]+[0]*9
    sums=[0]*10
    outside=[0]*10
    for p in primes:
        weights=[0]+[ceildiv(Z*perm(N,t+1),p**(t+1)) for t in range(1,10)]
        for t in range(1,10):
            sums[t]+=weights[t]
            if p not in S:
                outside[t]+=weights[t]
        for m in range(9,0,-1):
            e[m]+=ceildiv(sum(comb(m,t)*e[m-t]*weights[t] for t in range(1,m+1)),Z)
    tails=[F(0)]+[split_tail(t)+nonsplit(t) for t in range(1,10)]
    wt=[0]+[upz(tails[t]) for t in range(1,10)]
    exp=[Z]
    for m in range(1,10):
        exp.append(ceildiv(sum(comb(m-1,t-1)*wt[t]*exp[m-t] for t in range(1,m+1)),Z))
    c0=F(1,8*N)+nonsplit(1)
    report={
        'pinned_commit':'9917e68d0697fbd77746a21d2d7c385cca7d7511',
        'arithmetic':'exact Fraction, integer dyadic scale 2^160, outward decimal rendering',
        'prime_sieve':{'B':B,'count':len(primes),'first_ten':primes[:10]},
        'split_tail_t1_upper':dec(split_tail(1),36,True),
        'nonsplit_t1_upper':dec(nonsplit(1),36,True),
        'common_ideal_sum_c0_upper':dec(c0,36,True),
        'irregular_eta':dec(ETA,36,True),
        'U':{},'rows':[], 'local_dp_checks':{}
    }
    exacts={}
    for m in (3,5,9):
        exacts[m],v=local_exact(m)
        report['local_dp_checks'][str(m)]=dp_check(m,exacts[m],v)
    for q in (16760833,8380417):
        ul=F(3,4)-F(2*N,q)-c0-F(1,2**55)
        uu=F(3,4)+F(1,2**55)
        assert F(749,1000)<ul<uu<1
        report['U'][str(q)]=enclosure(ul,uu)
        qfactor=F((q-1)**(2*N),q**(2*N))
        for m in (3,5,9):
            lam=(m+1)*sum(F(N,p) for p in S)+F(2*N,q)
            delta=2*(3**K+1)*lam**K/factorial(K)
            model={key:v*qfactor for key,v in exacts[m].items()}
            lower={key:F(3,4)*v*(1-c0)-delta*(1+c0)-F(1,2**58) for key,v in model.items()}
            cout=F(3,4)*FUDGE*(F(outside[m],Z)+tails[m])+ETA
            lower['D']-=cout
            ue=F(3,4)*FUDGE*F(sum(comb(m,t)*e[t]*exp[m-t] for t in range(m+1)),Z*Z)+m*ETA
            uc_witness=F(3,4)*FUDGE*(F(sums[m],Z)+tails[m])+ETA
            uc_local=F(3,4)*model['C']+delta+F(1,2**200)+cout
            uc=min(uc_witness,uc_local)
            # These differences remove SINGLE-BLOCK terms from the same positive
            # recurrence, not arbitrary upper endpoints from one another.
            multi=F(e[m]-sums[m]+exp[m]-wt[m],Z)
            multi+=F(sum(comb(m,t)*e[t]*exp[m-t] for t in range(1,m)),Z*Z)
            ud_multi=F(3,4)*FUDGE*multi+m*ETA
            ud=min(ud_multi,ue-lower['C'])
            upper={'E':min(ue,uc+ud),'C':uc,'D':ud}
            assert all(0<lower[key]<upper[key] for key in lower)
            row={'q':q,'b':(m-1)//2,'m':m,
                 'lambda_upper':dec(lam,36,True),
                 'transfer_delta_upper':dec(delta,48,True),
                 'C_outside_S_joint_upper':dec(cout,36,True),
                 'local_uniform_unconditioned_no_common_S_q_units':{key:enclosure(v,v,36) for key,v in model.items()},
                 'joint_bounds':{key:enclosure(lower[key],upper[key],30) for key in lower},
                 'conditional_bounds':{key:enclosure(lower[key]/uu,upper[key]/ul,24) for key in lower},
                 'additional_per_million_U_pairs':enclosure(10**6*lower['D']/uu,10**6*upper['D']/ul,18)}
            report['rows'].append(row)
    Path('results.json').write_text(json.dumps(report,indent=2)+'\n')
    print('All rational assertions and independent directed DP checks passed.')
    print('Split primes <= 10^9:',len(primes))
    print('U:',report['U'])
    for r in report['rows']:
        print('q=',r['q'],'b=',r['b'],'E=',r['conditional_bounds']['E'],'C=',r['conditional_bounds']['C'],'E\\C=',r['conditional_bounds']['D'],'additional/million=',r['additional_per_million_U_pairs'])
        print(' transfer delta <=',r['transfer_delta_upper'])

if __name__=='__main__':
    main()
