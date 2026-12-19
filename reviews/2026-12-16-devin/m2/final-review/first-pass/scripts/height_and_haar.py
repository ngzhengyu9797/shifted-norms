import mpmath as mp
mp.mp.dps=70
N=2048

def K(T):
 q=1/T;l=1-q;F=lambda t:t*mp.log(t) if t else mp.mpf(0)
 D=F(2)-2*F(1+q)+F(2*q)
 # all calls T<4; only 2 and 3 can contribute, including powers.
 C=0
 for p in [2,3]:
  j=1
  while p**j<T:C+=mp.log(p)*(mp.mpf(p)**(-j)-q);j+=1
 return -mp.euler-mp.log(2*mp.pi)+(-F(q)-F(l)+D/2+2*C)/l
for T in ['1.5','1.9','2','2.1','2.25','2.5','3']:
 print('K_plus',T,mp.nstr(K(mp.mpf(T)),35))
best=min((K(mp.mpf(j)/1000),j/1000) for j in range(1001,3001))
print('grid minimum (not certified global optimum)',best)
for p in [12289,40961]:
 y=mp.mpf(1)/p
 S=(1-y*y)**N-2*(1-y)**N*(1+N*y*(1-y))+(1-y)**(2*N)*(1+2*N*y+N*(N-1)*y*y)
 S_nohigh=(1-y)**(2*N)*((1+2*y)**N-2*(1+y)**N-2*N*y*(1+y)**(N-1)+1+2*N*y+N*(N-1)*y*y)
 print('uniform Haar local',p,'S and no common',mp.nstr(S,40),'B and no common',mp.nstr(S-S_nohigh,40),'ratio',mp.nstr((S-S_nohigh)/S,40))
print('single double local height cost',mp.nstr(mp.log(12289)/2048,25))
print('square fixture log energy less spectral constant',mp.nstr(mp.log(22716449)-mp.mpf('0.8588'),25))
print('matrix Frobenius extra log sqrt N',mp.nstr(mp.log(N)/2,25))

# Exact check of the two closed forms by enumerating per-place orders.
from fractions import Fraction as Fr
def closed(N,p):
 y=Fr(1,p)
 S=(1-y*y)**N-2*(1-y)**N*(1+N*y*(1-y))+(1-y)**(2*N)*(1+2*N*y+N*(N-1)*y*y)
 T=(1-y)**(2*N)*((1+2*y)**N-2*(1+y)**N-2*N*y*(1+y)**(N-1)+1+2*N*y+N*(N-1)*y*y)
 return S,T
def enum(N,p):
 y=Fr(1,p)
 # state: (min(total f,2), min(total g,2), any order>=2); place types with no common zero
 types=[((0,0),False,(1-y)**2),((1,0),False,y*(1-y)**2),((0,1),False,y*(1-y)**2),((2,0),True,y*y*(1-y)),((0,2),True,y*y*(1-y))]
 st={(0,0,False):Fr(1)}
 for _ in range(N):
  nx={}
  for (a,b,h),w in st.items():
   for (da,db),hh,pr in types:
    k=(min(2,a+da),min(2,b+db),h or hh);nx[k]=nx.get(k,0)+w*pr
  st=nx
 return st.get((2,2,False),0)+st.get((2,2,True),0),st.get((2,2,False),0)
for N_,p_ in [(4,3),(6,5),(7,2)]:
 assert closed(N_,p_)==enum(N_,p_),(N_,p_)
print('closed forms for s_p and t_p equal exact enumeration at (N,p)=(4,3),(6,5),(7,2)')
