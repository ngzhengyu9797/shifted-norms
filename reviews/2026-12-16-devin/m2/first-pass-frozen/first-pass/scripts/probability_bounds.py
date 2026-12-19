"""Exact rational bounds proved in FIRST_PASS; no simulation or cross-prime assumption."""
from fractions import Fraction as F
from math import comb, factorial
import json
N=2048; M=4096; p0=12289; p1=40961
eps=F(1,10**16)
c=F(1,8*N)+F(1,2**22)

def weights(t):
    # All split p=1+4096k, k>=3, with a decreasing integral tail.
    z=F(N,M)**(t+1)*(F(1,3**(t+1))+F(1,t*3**t))
    for d in [2,4,8]:
        r=N//d;H=M//d;h=H-1;l=d*(t+1)
        z+=2*r**(t+1)*(F(1,h**l)+F(1,H*(l-1)*h**(l-1)))
    return z

def falling(n,k):
    x=1
    for i in range(k): x*=n-i
    return x

def local_survival(p,t,m):
    return (1-F(1,p))**N * (1-F(m,p))**(N-t-1)

def fmt(x):return f'{float(x):.15g}'

w=[F(0)]+[weights(t) for t in range(1,10)]
# Bell polynomial recurrence: exp(sum w_t x^t/t!)
e=[F(1)]
for m in range(1,10): e.append(sum(F(k)*w[k]/factorial(k)*e[m-k] for k in range(1,m+1))/m)
print('common regular allowance',fmt(c),'Fourier log2 ceiling requires sigma>52')
num=N*N*(N+1)*F(2,81*M**4)+F(1,10**12)
A=F(comb(N,2)*comb(N-2,2),p0**4)
for q in [16760833,8380417]:
    den=A*(1-F(2*N-4,p0)-F(2*N,q)-F(1,4)-c)-F(1,10**12)
    print('B given U,S:',q,'num <=',fmt(num),'den >=',fmt(den),'ratio <=',fmt(num/den))
    Ulo=F(3,4)-F(2*N,q)-c-eps
    print('U lower',fmt(Ulo))
    for m in [3,5,9]:
        base=F(falling(N,m+1),p0**(m+1))
        L=base*(F(3,4)*(1-F(1,q))**(2*N)*local_survival(p0,m,m)-c)-eps
        JEup=F(3,4)*factorial(m)*e[m]+eps
        JCup=F(3,4)*w[m]+eps
        Wtwo=F(falling(N,2),p0**2)*F(falling(N,m),p1**m)
        Jdifflo=Wtwo*(F(3,4)*(1-F(1,q))**(2*N)*local_survival(p0,1,m)*local_survival(p1,m-1,m)-c-w[m])-eps
        assert Jdifflo>0
        print('m',m,'C_lower',fmt(L),'C_upper',fmt(JCup/Ulo),'E_lower',fmt(L),'E_upper',fmt(JEup/Ulo),'EminusC_lower',fmt(Jdifflo),'EminusC_upper',fmt((JEup-L)/Ulo))
print('truncation 32, mu<=3: relative gap <=',fmt(F(3**32,factorial(32))))
print('nonsplit common bound overcount',fmt(sum(2*(N//d)**2*(F(1,(M//d-1)**(2*d))+F(1,(M//d)*(2*d-1)*(M//d-1)**(2*d-1))) for d in [2,4,8])))
