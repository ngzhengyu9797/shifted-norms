"""Order-one, interval [1,2), targets 0 and infinity, metric diag(e^u,e^-u). Exact elementary optimum versus spectral RHS (h+K/4)."""
import mpmath as mp
mp.mp.dps=40
K=-mp.euler-mp.log(2*mp.pi)+2*mp.log(2)+(2*mp.log(2)-3*mp.log(1.5))  # K_+(2), CM field (not totally real)
def elem(u,h):
    al=mp.sqrt(2)*mp.e**u-1; be=max(mp.mpf(0),mp.sqrt(2)*mp.e**(-u)-1)
    # maximize al*a+be*b, a,b>=0, log-sum-exp constraint 0.5*log(e^{2(a+u)}+e^{2(b-u)})<=h (Jensen + integrality a,b>=0)
    best=mp.mpf('-inf')
    lim=h-u  # a<=h-u
    if lim<0: return None
    for i in range(0,401):
        a=lim*i/400
        r=mp.e**(2*h)-mp.e**(2*(a+u))
        if r<=0: b=None
        else:
            b=mp.log(r)/2+u
        if b is None or b<0: continue
        best=max(best,al*a+be*b)
    return best
rows=[];worst=(-1,None)
for i in range(0,21):
    u=(mp.log(2)/2)*i/20
    for h in [mp.log(2)/2+mp.mpf(j)/50 for j in range(0,101)]:
        e=elem(u,h)
        if e is None: continue
        d=e-(h+K/4)
        if d>worst[0]: worst=(d,(float(u),float(h),float(e),float(h+K/4)))
print('K_+(2)/4 =',mp.nstr(K/4,15))
print('max over grid of [elementary optimum - spectral RHS]:',mp.nstr(worst[0],12),'at (u,h,elem,spectral)=',worst[1])
print('positive means the spectral inequality would be stronger than this elementary optimum for that weighted contact sum')
