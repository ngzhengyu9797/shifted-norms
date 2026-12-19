"""Find a small synthetic two-prime example, using exact powers."""
from math import gcd
from itertools import product
n=2048
def norm(h):
    return sum(a**n for a in h)
p,r=12289,40961
d=p*r
def ok(h,p):
    return (pow(h[0],n,p)+pow(h[1],n,p))%p==0
def add(f,g,a):
    return (f[0]+a*g[0],f[1]+a*g[1])
L=[(i,j) for j in range(1,151) for i in range(-150,151) if ok((i,j),p) and ok((i,j),r) and (i+j)%2==1]
print(len(L))
for f,g in product(L,L):
    if f==g: continue
    if not (ok(add(f,g,1),p) and ok(add(f,g,-1),r)): continue
    if gcd(norm(f),norm(g))!=d:continue
    if gcd(norm(add(f,g,1)),d)!=p or gcd(norm(add(f,g,-1)),d)!=r:continue
    if f[0]*g[1]==f[1]*g[0]:continue
    print(f,g,d, [gcd(norm(add(f,g,a)),norm(g)) for a in [0,1,-1]])
    break
