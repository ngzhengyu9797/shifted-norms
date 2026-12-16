from lift import *
n=2048
f=P([-111,2]);g=P([62,121])
def norm_linear(h):return int(h[0])**n+int(h[1])**n
nf,ng=norm_linear(f),norm_linear(g)
d=math.gcd(nf,ng)
assert d==12289*40961
for a in [0,1,-1]:
    v=math.gcd(ng,norm_linear(f+a*g))
    print(a,'gcd with n(g)',v,flush=True)
    assert v=={0:d,1:12289,-1:40961}[a]
for a in [1,-1]:
    cert,_=certificate(f,g,n,d,[a])
    assert cert is None
for q in [16760833,8380417]:
    assert nf%q and ng%q
    F,G,D=scaled(f,g,n,q)
    assert D==d
    cert,t=certificate(f,g,n,d)
    assert cert and t==2
    U,V=finish(f,g,n,q,F,G,d,cert)
    cert,t=certificate(f,g,n,d,[-1,1])
    assert finish(f,g,n,q,F,G,d,cert)==(U,V)
    print('q',q,'units, exact equation, residual, reversed order all pass',digest(n,f,g,U,V),flush=True)
