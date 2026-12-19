"""Independent small-degree exact scaled solver; no baseline imports."""
from flint import fmpz_poly as ZP,fmpq_poly as QP
from random import Random
from math import gcd

def ringmul(a,b,n):
 p=a*b;return type(p)([p[i]-p[i+n] for i in range(n)])
def bar(a,n):return type(a)([a[i]*(-1 if i%2 else 1) for i in range(n)])
def star(a,n):return type(a)([a[0]]+[-a[n-i] for i in range(1,n)])
def normdown(a,n):
 p=ringmul(a,bar(a,n),n);assert not any(p[i] for i in range(1,n,2));return ZP([p[i] for i in range(0,n,2)])
def up(a):return ZP([a[i//2] if i%2==0 else 0 for i in range(2*len(a))])
def egcd(a,b):
 if b==0:return(abs(a),1 if a>=0 else -1,0)
 d,x,y=egcd(b,a%b);return d,y,x-(a//b)*y

def project(f,g,F,G,n):
 den=QP(ringmul(f,star(f,n),n)+ringmul(g,star(g,n),n));num=QP(ringmul(F,star(f,n),n)+ringmul(G,star(g,n),n))
 mod=QP([1]+[0]*(n-1)+[1]);d,inv,_=den.xgcd(mod);assert d==1
 return (num*inv)%mod

def solve(f,g,n,q):
 if n==1:
  d,u,v=egcd(int(f[0]),int(g[0]));assert d;return ZP([-q*v]),ZP([q*u]),d
 F,G,d=solve(normdown(f,n),normdown(g,n),n//2,q)
 F=ringmul(up(F),bar(g,n),n);G=ringmul(up(G),bar(f,n),n)
 t=project(f,g,F,G,n);k=ZP([(2*int(t[i].p)+int(t[i].q))//(2*int(t[i].q)) for i in range(n)])
 F-=ringmul(k,f,n);G-=ringmul(k,g,n)
 assert ringmul(f,G,n)-ringmul(g,F,n)==ZP([q*d])
 r=project(f,g,F,G,n)
 assert all(-1<=2*r[i]<1 for i in range(n))
 H=max(1,max(abs(int(x)) for x in list(f)+list(g)));bound=q*d*(n*H)**(n-1)+(n*H+1)//2
 assert max([0]+[abs(int(x)) for x in list(F)+list(G)])<=bound
 return F,G,d
rng=Random(385)
count=0
for n in [2,4,8]:
 for _ in range(150):
  f=ZP([rng.randrange(-3,4) for i in range(n)]);g=ZP([rng.randrange(-3,4) for i in range(n)])
  if f==0 and g==0:continue
  solve(f,g,n,7);count+=1
 for f,g in [(ZP([]),ZP([2])),(ZP([2]),ZP([]))]:solve(f,g,n,7);count+=1
print('exact determinant, projection interval, proved embedding coefficient bound:',count,'small cases')
print('all-zero pair excluded before recursion')
