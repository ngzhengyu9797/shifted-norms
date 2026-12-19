"""Independent public fixture replay, exact norm tower, adaptive Hensel orders."""
from pathlib import Path
import json,math,hashlib,sys,time
import numpy as np
from flint import fmpz_poly as Poly
from sympy import factorint, isprime
N=2048
BASE=Path(__file__).resolve().parents[2]

def norm(a):
    while len(a)>1:
        h=len(a)//2
        E=Poly(a[::2])**2; O=Poly(a[1::2])**2
        # E(Y)^2 - Y O(Y)^2 reduced by Y^h+1, independently of repo's packing.
        prod=E-Poly([0,1])*O
        a=[int(prod[i]-prod[i+h]) for i in range(h)]
    return abs(a[0])

def value(a,r,m):
    v=0
    for c in reversed(a): v=(v*r+c)%m
    return v

def orders(a,p):
    z=next(t for i in range(2,p) if pow(t:=pow(i,(p-1)//(2*N),p),N,p)==p-1)
    roots=np.array([pow(z,j,p) for j in range(1,2*N,2)],dtype=np.int64)
    assert len(set(map(int,roots)))==N
    v=np.zeros(N,dtype=np.int64)
    for c in reversed(a):v=(v*roots+c)%p
    out=[]
    for rt in roots[v==0]:
        r=int(rt); modulus=p; chain=[{'modulus':p,'root':r,'value':0}]; order=1
        while True:
            newmod=modulus*p
            correction=-( (pow(r,N,newmod)+1)//modulus)*pow(N*pow(r,N-1,p),-1,p)%p
            r+=modulus*correction; modulus=newmod
            assert (pow(r,N,modulus)+1)%modulus==0
            w=value(a,r,modulus); chain.append({'modulus':modulus,'root':r,'value':w})
            if w:break
            order+=1
        out.append({'root_mod_p':int(rt),'order':order,'hensel':chain})
    return out

def main():
    rows=[]
    for pop, entries in json.loads((BASE/'sources/baseline/experiments/positions.json').read_text()).items():
        q=16760833 if pop=='norm_pass' else int(pop.split('_')[-1]); sd=1.17*math.sqrt(q/(2*N))
        rng=np.random.default_rng([0x50434133,q,N]); pos=0
        for seed,index,expected in entries:
            if seed is not None:rng=np.random.default_rng(seed);pos=0
            while pos<index:
                k=min(64,index-pos); draw=rng.normal(0,sd,(k,2,N));pos+=k
            pair=np.rint(draw[-1]).astype(np.int64); f,g=pair.tolist(); nf,ng=norm(f),norm(g); D=math.gcd(nf,ng)
            assert D==expected and nf%q and ng%q
            factors={int(p):int(e) for p,e in factorint(D).items()}; locals=[]
            for p,e in factors.items():
                assert isprime(p) and (p-1)%(2*N)==0
                of,og=orders(f,p),orders(g,p)
                assert set(v['root_mod_p'] for v in of).isdisjoint(v['root_mod_p'] for v in og)
                def ordint(n):
                    o=0
                    while n%p==0:o+=1;n//=p
                    return o
                assert sum(v['order'] for v in of)==ordint(nf)
                assert sum(v['order'] for v in og)==ordint(ng)
                locals.append({'p':p,'v_D':e,'v_norm_f':ordint(nf),'v_norm_g':ordint(ng),'f':of,'g':og})
            assert math.gcd(D,norm([x+y for x,y in zip(f,g)]),norm([x-y for x,y in zip(f,g)]))==1
            row={'population':pop,'seed':seed,'position':index,'q':q,'D':D,'input_sha256':hashlib.sha256(pair.astype('<i8').tobytes()).hexdigest(),'energy':sum(x*x for x in f+g),'nf_bits':nf.bit_length(),'ng_bits':ng.bit_length(),'norm_f_sha256':hashlib.sha256(str(nf).encode()).hexdigest(),'norm_g_sha256':hashlib.sha256(str(ng).encode()).hexdigest(),'local':locals}
            rows.append(row)
            print(pop,seed,index,'D',D,[(r['p'],r['v_norm_f'],r['v_norm_g'],[x['order'] for x in r['f']],[x['order'] for x in r['g']]) for r in locals],flush=True)
    (BASE/'first-pass/outputs/local_orders.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('DONE',len(rows),'rows',sum(len(r['local']) for r in rows),'prime incidences')
if __name__=='__main__':
    sys.set_int_max_str_digits(100000);main()
