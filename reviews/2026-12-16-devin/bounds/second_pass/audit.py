#!/usr/bin/env python3
"""Second pass: audit checks, all-18 reconciliation, and stronger finite-prime bounds.
Run with python3 -B audit.py. All endpoints use Fraction or directed integer arithmetic.
The inputs directory contains unmodified, pinned copies; no repository is accessed.
"""
from fractions import Fraction as F
from math import comb, factorial, perm
from pathlib import Path
from functools import lru_cache
from itertools import product
import sys,json,contextlib,io
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'inputs'))
import intervals as proposed
N=2048
S=proposed.S
P=proposed.P
assert P==list(map(int,(ROOT/'inputs/first_split_primes.txt').read_text().split()))
Z=1<<192
PAR=F(3,4)
ETA=F(1,2**59)
EPS=F(1,2**58)
SMALL=F(1,2**200)
FUDGE=1+F(1,2**100)

def ceildiv(a,b):return -(-a//b)
def floorz(x):return x.numerator*Z//x.denominator
def ceilz(x):return ceildiv(x.numerator*Z,x.denominator)
def dec(x,n=30,up=False):
    scale=10**n
    k=ceildiv(x.numerator*scale,x.denominator) if up else x.numerator*scale//x.denominator
    sign='-' if k<0 else ''
    k=abs(k)
    return f'{sign}{k//scale}.{k%scale:0{n}d}'
def out(lo,hi,n=30):return [dec(lo,n),dec(hi,n,True)]
def point(x):return floorz(x),ceilz(x)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[1],x[1]-y[0]
def mul(x,y):
    assert min(x+y)>=0
    return x[0]*y[0]//Z,ceildiv(x[1]*y[1],Z)
def ipow(x,n):
    ans=(Z,Z)
    while n:
        if n&1:ans=mul(ans,x)
        n//=2
        if n:x=mul(x,x)
    return ans

def polynomial_signed(terms):
    lo=hi=0
    for coefficient,(a,b) in terms:
        if coefficient>=0:lo+=coefficient*a;hi+=coefficient*b
        else:lo+=coefficient*b;hi+=coefficient*a
    return lo,hi

def integer_checks():
    pi_lo=16*(F(1,5)-F(1,375))-F(4,239)
    assert pi_lo>F(314,100)
    assert sum(F(11,10)**j/factorial(j) for j in range(6))>3
    assert sum(F(7,10)**j/factorial(j) for j in range(6))>2
    assert pi_lo**2*52**2/2-N*F(11,10)>15000*F(7,10)
    rho=F(1,2**12952)
    assert 2*rho+rho*rho<F(1,2**12950)
    assert 9*220+1+48==2029<2048
    assert 20*(18+30)+110+1==1071<2048
    assert -12950+128*9+37 < -2000
    assert -12950+140+11 < -2000
    assert 24*80+110+1<=2048
    assert 42*N*11+3*N<2**20
    for K in range(1,81):
        L=2**20
        accumulation=9*(sum(4**j*comb(L,j) for j in range(K))+(3**K+1)*2**K*comb(L,K))
        assert accumulation<2**2500
    assert sum(F(1,2**j) for j in (69,74,124,100,61,120))<ETA
    # All N-1/N upper comparisons, not just combinations called by intervals.py.
    local_count=0
    for p in S:
        for t in range(1,10):
            l,u=proposed.local(p,t)
            lm,um=proposed.local(p,t,N-1)
            assert 0<lm<=um<=u and 0<l<=u
            for n,lower,upper in ((N,l,u),(N-1,lm,um)):
                h=t+1
                den=p**(2*n)
                exact=sum((-1)**j*comb(h,j)*(p*p-j*(p-1))**n for j in range(h+1))
                assert lower*den<=exact<=upper*den
                local_count+=1
    # Includes zero label counts, in addition to the repository sanity test.
    vectors=0
    for h in range(1,5):
        for counts in product(range(7),repeat=h):
            coeff=[1]+[0]*9
            for c in counts:
                coeff=[sum(coeff[j]*comb(c,i-j+1) for j in range(i+1) if i-j+1<=c) for i in range(10)]
            target=int(all(counts))
            for J in range(10):
                value=sum((-1)**j*coeff[j] for j in range(J+1))
                assert (-1)**J*(value-target)>=0
            vectors+=1
    return {'local_exact_checks':local_count,'pointwise_count_vectors':vectors,
            'pointwise_truncations_per_vector':10,'monotonic_N_minus_1_checks':42*9}

@lru_cache(None)
def local_arrays(p):
    return [ipow(point(F(p*p-1-j*(p-1),p*p)),N) for j in range(11)]

@lru_cache(None)
def finite_model(m):
    v=(Z,Z)
    no_full=(Z,Z)
    products=[(Z,Z) for _ in range(m+1)]
    for p in S:
        fp=local_arrays(p)
        v=mul(v,fp[0])
        if m:
            cp=polynomial_signed([((-1)**j*comb(m+1,j),fp[j]) for j in range(m+2)])
            assert cp[0]>0
            no_full=mul(no_full,sub(fp[0],cp))
        for t in range(m+1):
            gp=add(fp[1],sub(fp[t],fp[t+1]))
            assert gp[0]>0
            products[t]=mul(products[t],gp)
    e=polynomial_signed([((-1)**t*comb(m,t),products[t]) for t in range(m+1)])
    if not m:
        assert e[0]<=v[1] and v[0]<=e[1]
        return {'E':v,'C':(0,0),'D':v,'V':v}
    c=sub(v,no_full)
    d=sub(e,c)
    assert min(e+c)>0
    assert m not in (3,5,9) or d[0]>0
    return {'E':e,'C':c,'D':d,'V':v}


def tail_common():
    v=F(0)
    for d in (2,4,8):
        H=4096//d;h=H-1;ell=2*d
        v+=2*(N//d)*(F(1,h**ell)+F(1,H*(ell-1)*h**(ell-1)))
    return v


def outside_weights():
    e=[Z]+[0]*9
    sums=[0]*10
    common=0
    for p in P:
        if p in S:continue
        common+=ceildiv(Z*N,p*p)
        w=[0]+[ceildiv(Z*perm(N,t+1),p**(t+1)) for t in range(1,10)]
        for t in range(1,10):sums[t]+=w[t]
        for m in range(9,0,-1):
            e[m]+=ceildiv(sum(comb(m,t)*e[m-t]*w[t] for t in range(1,m+1)),Z)
    tail=[F(0)]+[proposed.split_tail(t)+proposed.nonsplit(t) for t in range(1,10)]
    w=[0]+[ceilz(tail[t]) for t in range(1,10)]
    b=[Z]
    for m in range(1,10):b.append(ceildiv(sum(comb(m-1,t-1)*b[m-t]*w[t] for t in range(1,m+1)),Z))
    out=[F(sum(comb(m,t)*e[t]*b[m-t] for t in range(m+1)),Z*Z) for m in range(10)]
    all_one=[F(0)]+[F(sums[m],Z)+tail[m] for m in range(1,10)]
    c_ext=F(common,Z)+proposed.split_tail(1)/N+tail_common()
    return out,all_one,c_ext


def transfer_delta(s,q,K):
    lam=(s+1)*sum(F(N,p) for p in S)+F(2*N,q)
    return 2*(3**K+1)*lam**K/factorial(K)


def main():
    checks=integer_checks()
    first=json.loads((ROOT/'inputs/first_results.json').read_text())
    first={(row['q'],row['m']):row for row in first['rows']}
    original={}
    reconciliation=[]
    for m,one,joint in proposed.weights():
        for q in proposed.Q:
            vals=proposed.enclose(m,q,one,joint)
            common=F(1,8*N)+proposed.nonsplit(1)
            pu_lo=PAR*(1-F(2*N,q)-common)-EPS
            pu_hi=PAR*(1-F(2*N,q)+F(comb(2*N,2),q*q))+EPS
            joint_bounds={key:(pair[0]*pu_hi,pair[1]*pu_lo) for key,pair in zip(('E','C','D'),vals)}
            original[q,m]=(joint_bounds,pu_lo,pu_hi)
            for key,pro in zip(('E','C','D'),vals):
                f=list(map(F,first[q,m]['conditional_bounds'][key]))
                lo=max(f[0],pro[0]);hi=min(f[1],pro[1])
                assert lo<hi
                reconciliation.append({'q':q,'b':(m-1)//2,'event':key,'first':out(*f,24),
                  'proposed':out(*pro,24),'intersection':out(lo,hi,24),
                  'tighter_lower':'proposed' if pro[0]>f[0] else 'first',
                  'tighter_upper':'proposed' if pro[1]<f[1] else 'first','overlap':True})
    outside,c_single,c_ext=outside_weights()
    models={s:finite_model(s) for s in range(10)}
    report={'checks':checks,'reconciliation':reconciliation,
            'c_ext_upper':dec(c_ext,40,True),'nonsplit_common_upper':dec(tail_common(),40,True),
            'outside_weights_upper':{str(k):dec(outside[k],40,True) for k in range(1,10)},
            'finite_model':{str(s):{key:out(F(a,Z),F(b,Z),40) for key,(a,b) in model.items()} for s,model in models.items()},
            'best_rows':[],'improved_U':{}}
    for q in proposed.Q:
        qfactor=ipow(point(F(q-1,q)),2*N)
        hU=mul(models[0]['V'],qfactor)
        delU=transfer_delta(9,q,80)
        u_lo=PAR*F(hU[0],Z)*(1-c_ext)-delU*(1+c_ext)-EPS
        u_hi=PAR*F(hU[1],Z)+delU+SMALL
        assert 0<u_lo<u_hi<PAR
        report['improved_U'][str(q)]=out(u_lo,u_hi,30)
        for m in (3,5,9):
            H={key:mul(model,qfactor) for key,model in models[m].items()}
            delta=transfer_delta(m,q,80)
            lo={key:PAR*F(H[key][0],Z)*(1-c_ext)-delta*(1+c_ext)-EPS for key in ('E','C','D')}
            cout=PAR*FUDGE*c_single[m]+ETA
            lo['D']-=cout
            uc=PAR*F(H['C'][1],Z)+delta+cout+SMALL
            ue=PAR*F(H['E'][1],Z)+delta+m*EPS
            cross=[]
            for k in range(1,m+1):
                s=m-k
                K=(2048-1-110*k)//24
                assert 1<=K<=80 and 24*K+110*k+1<=2048
                hs=mul(models[s]['E'],qfactor)
                d=transfer_delta(s,q,K)
                term=comb(m,k)*(PAR*F(hs[1],Z)+d)*outside[k]
                ue+=term
                cross.append({'outside_shifts':k,'K':K,'term_upper':dec(term,40,True),'delta_upper':dec(d,60,True)})
            hi={'E':ue,'C':uc,'D':ue-lo['C']}
            pjoint,pu_lo,pu_hi=original[q,m]
            raw={key:(lo[key]/u_hi,hi[key]/u_lo) for key in lo}
            assert pu_lo<u_lo<u_hi<pu_hi
            for key in lo:
                fj=list(map(F,first[q,m]['joint_bounds'][key]))
                lo[key]=max(lo[key],pjoint[key][0],fj[0])
                hi[key]=min(hi[key],pjoint[key][1],fj[1])
            # Linear implication propagation for E=C+D, on the same U-joint scale.
            for _ in range(6):
                lo['E']=max(lo['E'],lo['C']+lo['D'])
                hi['E']=min(hi['E'],hi['C']+hi['D'])
                lo['C']=max(lo['C'],lo['E']-hi['D'])
                hi['C']=min(hi['C'],hi['E']-lo['D'])
                lo['D']=max(lo['D'],lo['E']-hi['C'])
                hi['D']=min(hi['D'],hi['E']-lo['C'])
            assert all(0<lo[key]<=hi[key] for key in lo)
            vals={key:(lo[key]/u_hi,hi[key]/u_lo) for key in lo}
            for key,val in vals.items():
                f=list(map(F,first[q,m]['conditional_bounds'][key]))
                pro=(pjoint[key][0]/pu_hi,pjoint[key][1]/pu_lo)
                assert val[0]>max(f[0],pro[0]) and val[1]<min(f[1],pro[1]),(q,m,key)
            rel=max(max((vals[k][0]-raw[k][0])/raw[k][0],(raw[k][1]-vals[k][1])/raw[k][1]) for k in raw)
            assert 0<=rel<F(1,10**6)
            report['best_rows'].append({'q':q,'b':(m-1)//2,'m':m,
              'new_formulas_alone_conditional':{key:out(*v,30) for key,v in raw.items()},
              'max_relative_endpoint_gain_from_intersection_and_propagation':dec(rel,12,True),
              'joint':{key:out(lo[key],hi[key],36) for key in lo},
              'conditional':{key:out(*v,30) for key,v in vals.items()},
              'additional_per_million':out(vals['D'][0]*10**6,vals['D'][1]*10**6,24),
              'finite_transfer_delta_upper':dec(delta,60,True),'C_outside_S_joint_upper':dec(cout,40,True),
              'E_outside_terms':cross})
    (ROOT/'audit_results.json').write_text(json.dumps(report,indent=2)+'\n')
    print('All checks passed:',checks)
    print('All 18 proposed/first intervals overlap.')
    print('All 18 new intervals strictly improve both endpoints of their intersection.')
    print('c_ext <=',report['c_ext_upper'])
    print('U=',report['improved_U'])
    for row in report['best_rows']:
        print(row['q'],'b',row['b'],row['conditional'],'additional/million',row['additional_per_million'])

if __name__=='__main__':main()
