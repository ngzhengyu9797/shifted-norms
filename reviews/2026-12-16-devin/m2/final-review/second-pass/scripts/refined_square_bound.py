"""Reviewer's second-pass refinement: threshold-two occupancy denominator. Exact rational arithmetic, explicit outward decimal endpoints."""
from fractions import Fraction as F
from math import comb, factorial, isqrt
N=2048;M=4096;p0=12289;Z=1<<160

def trunc(n,J):
 x=F(p0-1,p0*p0)
 return sum((-1)**j*comb(n,4+j)*sum(comb(4+j,k)*(k-1)*(4+j-k-1) for k in range(2,3+j))*x**(4+j) for j in range(J+1))
lo,hi=trunc(N,9),trunc(N,8)
x=F(p0-1,p0*p0)
exact=1-2*((1-x)**N+N*x*(1-x)**(N-1))+(1-2*x)**N+2*N*x*(1-2*x)**(N-1)+N*(N-1)*x*x*(1-2*x)**(N-2)
assert 0<lo<=exact<=hi
assert trunc(N-1,8)<=hi
# Prove/check pointwise truncations on small counts; proof is in final report.
for a in range(0,31):
 for b in range(0,31):
  for J in range(10):
   z=sum((-1)**(k+l-4)*(k-1)*(l-1)*comb(a,k)*comb(b,l) for k in range(2,min(a,2+J)+1) for l in range(2,min(b,4+J-k)+1))
   target=int(a>=2 and b>=2)
   assert (-1)**J*(z-target)>=0,(a,b,J,z)

def out(x,n=15,up=False):
 a=x.numerator*10**n
 k=-(-a//x.denominator) if up else a//x.denominator
 return str(k//10**n)+'.'+str(k%10**n).zfill(n)
primes=[p for p in range(M+1,10**6+1,M) if all(p%d for d in range(2,isqrt(p)+1))]
S4=sum(F(1,p**4) for p in primes)+F(1,M**4*3*((10**6-1)//M)**3)
A=sum(2*(N//d)**2*(F(1,(M//d-1)**(2*d))+F(1,(M//d)*(2*d-1)*(M//d-1)**(2*d-1))) for d in (2,4,8))
alpha=F(3,4);epsilon=F(1,2**58);delta=F(1,2**100)
bplus=alpha*(1+delta)*2*N*((N-1)+comb(N-1,2))*S4+F(1,2**59)
print('Exact threshold-two occupancy probability at p0:',out(exact,20),out(exact,20,True))
print('B9 <= exact <= B8:',out(lo,20),out(hi,20,True))
print('truncation width upper:',out(hi-lo,25,True))
print('N-1 upper <= N upper: checked; 9610 pointwise truncation tests passed')
for q in (16760833,8380417):
 lam=F(2*N,q)+F(1,8*N)+A
 sminus=alpha*(lo-lam*hi)-epsilon
 print('q',q,'Pr(U and S) >=',out(sminus,15),'Pr(B|U and S) <=',out(bplus/sminus,12,True),'percentage <=',out(100*bplus/sminus,9,True))
 assert bplus/sminus<F(2472,1000000)
