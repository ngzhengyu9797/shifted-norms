"""Independent second-pass cross-checks. Exact Fractions where a claim is checked; float64 only for the labelled heuristic model."""
from fractions import Fraction as F
from math import comb, perm, isqrt, gcd, log, sqrt, exp, pi
import mpmath as mp
N=2048;M=4096;p0=12289

def primes_upto(B):
    s=bytearray([1])*(B+1);s[0:2]=b'\0\0'
    for i in range(2,isqrt(B)+1):
        if s[i]:s[i*i::i]=bytearray(len(s[i*i::i]))
    return s
B=10**9
# split primes up to 1e9 by trial division in progression using a small-prime sieve
small=[i for i,v in enumerate(primes_upto(isqrt(B)+1)) if v]
def isp(n):
    for d in small:
        if d*d>n:return True
        if n%d==0:return False
    return True
split=[1+M*k for k in range(1,(B-1)//M+1) if isp(1+M*k)]
print('split primes <=1e9:',len(split),'first',split[:3],'<=1e6:',sum(p<=10**6 for p in split))

# 1. local-orders square_bound: independent recomputation of b+ and s-.
S4=sum(F(1,p**4) for p in split if p<=10**6)+F(1,M**4*3*((10**6-1)//M)**3)
eps=F(1,2**100); alpha=F(3,4)
bplus=alpha*(1+eps)*2*N*((N-1)+comb(N-1,2))*S4+F(1,2**59)
A=sum(2*(N//d)**2*(F(1,(M//d-1)**(2*d))+F(1,(M//d)*(2*d-1)*(M//d-1)**(2*d-1))) for d in (2,4,8))
for q in (16760833,8380417):
    lam=F(2*N,p0)+F(2*N,q)+F(1,8*N)+A
    sminus=alpha*F(comb(N,2)*comb(N-2,2),p0**4)*((1-eps)-(1+eps)*lam)-F(1,2**59)
    print('local-orders q',q,'b+',float(bplus),'s-',float(sminus),'ratio',float(bplus/sminus))
# Tighter numerator check with exact split sum to 1e9 + tail (shows how much is slack)
S4b=sum(F(1,p**4) for p in split[:2000])
print('S4 to 1e6 majorant',float(S4),' partial exact sum first 2000 split primes',float(S4b))
# Correct denominators: is 1/(8N) really >= sum N/p^2 over split p (all k>=3)?
print('sum_{k>=3} N/(1+Mk)^2 (actual k-sum, not primes) =',float(mp.nsum(lambda k: N/(1+M*k)**2,[3,mp.inf])),' vs 1/(8N)=',1/(8*N))

# 2. paper-comparison: one-interval first-layer optimisation and constants
def gain(c,S,w):
    f=lambda u: min(u*w/2,c-u*w/2)/u**2
    return mp.quad(f,[1,c/w if 1<c/w<2 else 1.5,2])-S*w
for S in [0,0.1,0.3,log(2)/2,0.5]:
    best=max(gain(1,S,w) for w in [i/2000 for i in range(1,4001)])
    print('first-layer test c=1 S',round(S,4),'numeric 2*max',float(2*best),'formula',max(0,sqrt(2)*exp(-S)-1))
G=mp.euler;K=lambda e:-G-mp.log(2*mp.pi)+2*mp.log(2)+e*(2*mp.log(2)-3*mp.log(1.5))
print('K_+(2)',K(1),'K_-(2)',K(-1),'K/4',K(1)/4,K(-1)/4)
# Diagonal-metric family for the order-one test: slope/const of elementary bound vs h+K/4
worst=None
for i in range(0,201):
    u=(log(2)/2)*i/200
    al=sqrt(2)*exp(u)-1; be=max(0,sqrt(2)*exp(-u)-1)
    # elementary: gain<= al*a+be*b, a<=h-u, a+b<=2h-log2  => <= (al+be)h - al*u + be*(u-log2)
    slope=al+be; const=-al*u+be*(u-log(2))
    margin=min((float(K(-1))/4 - const) - (slope-1)*h for h in [log(2)/2+0.0, 1, 10, 100, 1000])
    worst=margin if worst is None else min(worst,margin)
    assert slope<=1+1e-12
print('diagonal metrics diag(e^u,e^-u), 0<=u<=log2/2: elementary bound minus spectral RHS <=',-worst,'(negative means elementary is stronger at every tested h)')

# 3. prior-audit: exact local occupancy and a heuristic independent-prime product model
def occ(p,h,n=N):
    x=F(p-1,p*p)
    return sum((-1)**i*comb(h,i)*(1-i*x)**n for i in range(h+1))
for t in (3,5,9):
    v=occ(p0,t+1)
    print('exact local uniform coverage p0 t',t,float(v))

def model(m,q):
    # float64 heuristic: independent uniform local laws at every split prime <=1e9, coprime at each p.
    labs=m+1
    full=(1<<m)-1
    st=[0.0]*(1<<m); st[0]=1.0; nofull=[0.0]*(1<<m); nofull[0]=1.0
    for p in split:
        if p==q: continue
        x=(p-1)/p**2; y=1-1/p**2
        # Pr(present labels subset X | coprime at p) for X containing infinity or not
        def sub(k,inf):
            return ((y-(labs-k-(1 if inf else 0))*x)/y)**N
        # exact distribution of W_p (subset of shifts) on coprime-at-p
        dist=[0.0]*(1<<m)
        # Pr(infinity present and shift labels exactly T): mobius over subsets of T
        import itertools
        pk=[0.0]*(m+1)
        for k in range(m+1):
            # Pr(inf present, shift-label set subset of a fixed k-set) = sub(k,True)-sub(k,False)
            pk[k]=sub(k,True)-sub(k,False)
        ex=[sum((-1)**(k-j)*comb(k,j)*pk[j] for j in range(k+1)) for k in range(m+1)]
        for T in range(1<<m):
            dist[T]=ex[bin(T).count('1')]
        dist[0]+=1-sum(dist)
        if dist[full]<1e-300 and p>10**6 and m>=5 and all(d<1e-30 for d in dist[1:]): break
        new=[0.0]*(1<<m); newnf=[0.0]*(1<<m)
        for a,wa in enumerate(st):
            if wa==0:continue
            for T,wt in enumerate(dist):
                if wt: new[a|T]+=wa*wt
        for a,wa in enumerate(nofull):
            if wa==0:continue
            for T,wt in enumerate(dist):
                if wt and T!=full: newnf[a|T]+=wa*wt
        st,nofull=new,newnf
    E=st[full]; C=E-nofull[full]
    return E,C
for m in (3,5):
    for q in (16760833,8380417):
        E,C=model(m,q)
        print('heuristic independent-prime model m',m,'q',q,'P1',E,'P2',C,'P1-P2',E-C)
