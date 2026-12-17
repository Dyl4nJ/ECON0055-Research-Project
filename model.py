"""Run python model.py with Python 3.10+ and numpy. No input data."""
import numpy as np
from math import log2
def costs(d=.853,f=.029,b=.05,F=10,v=.05,e=.25):
    return b+F*(f+(d-f)*v),b+F*(f+(d-f)*e)
V,R=costs()
def share(y):
    return .5+.5*np.tanh(.5*y)
def grid(g,h=.2,n=100,k=1.8,d=.853,T=300,path=False,v=.05,e=.25,fpr=.029):
    # n is the grid width. The three publication classes are 4,8,16.
    cv,cr=costs(d=d,v=v,e=e,f=fpr)
    assert k<2 # 8 cannot saturate, even if everyone publishes 4
    a=(np.arange(n)+.5)/n
    x,y=np.meshgrid(a,a)
    u,w=np.log(x/(1-x)),np.log(y/(1-y))
    z=2.**(-g)
    def rhs(u,w):
        l,j=share(u),share(w)
        D=2*(1-l)*z+4*(l+1-j)
        p=k/(z*D+8*j)
        # If 16 saturates, allocate residual across the two smaller classes.
        t=np.where(p>1,(k-8*j)/np.maximum(D,1e-100),p*z)
        s=np.minimum(1,p)
        return 4*(1-(2*cr-z*cv)*t),8*(1-2*cr*s+cv*t)
    trace=[]
    for i in range(round(T/h)):
        if path:trace.append([i*h,share(u).item(),share(w).item()])
        a,b=rhs(u,w)
        c,e=rhs(u+h*a/2,w+h*b/2)
        f,j=rhs(u+h*c/2,w+h*e/2)
        m,o=rhs(u+h*f,w+h*j)
        u=u+h*(a+2*c+2*f+m)/6
        w=w+h*(b+2*e+2*j+o)/6
    if path:return np.array(trace)
    l,j=share(u),share(w)
    labels=np.where((l<.001)&(j<.001),1,np.where((l>.999)&(j>.999),-1,0))
    print('gamma, step, n, k, d, V, R, unresolved:',g,h,n,k,d,*[(labels==i).sum() for i in (1,-1,0)])
    return labels
if __name__=='__main__':
    k=1.8; d=.853;f=.029;z=1/16
    p=1/(2*R-V);t=.9/p-3
    print("cV, cR, denominator, p*, critical A (eta=0,0.5), line intercept, exact area",V,R,2*R-V,p,.3/p,(.3/p)**2,t,t*t/4)
    print('pool',8*p,4/R,log2(k*V/(2*k*R-8)))
    print('recovery',4+k*V,2*k*R-8,log2((4+k*V)/(2*k*R-8)),k*(2*R-V*z)/8.25,k*2*R/8)
    print('dcrit',f+(8.25/k-(.05+10*f)*(2-z))/(10*(.5-.05*z)))
    p16=1.8/8.25;p15=p16*(15/16)**4
    print('consolidation',p15,16*(1-R*p16),8*(1-V*z*p16),15*(1-R*p15),15*(1-R*p15)-8*(1-V*z*p16))
    for A in [1,1.5]:
        good=.95*(6*A-f*k);bad=.75*(12*A-f*k)
        ev=.05*(6*A-d*k);er=.25*(12*A-d*k)
        print('welfare',A,good,bad,ev,er,er-ev,bad-good,ev/(good+ev),er/(bad+er),good/bad,(bad-good)/(er-ev),.2*k*f,.2*k*d)
    for g in (0,2,4):
        a=grid(g);b=grid(g,.1)
        np.testing.assert_array_equal(a,b)
        assert np.count_nonzero(a==1)=={0:1024,2:9172,4:10000}[g] and np.all(a)
        print('disagreements',np.sum(a!=b),'upper right',np.sum(a[-10:,-10:]==1))
        np.savetxt('grid%d.csv'%g,a,delimiter=',',fmt='%d')
        if g==0:
            x,y=np.meshgrid(*([(np.arange(100)+.5)/100]*2))
            np.testing.assert_array_equal(x+2*y<t,a==1)
            print('vs exact',np.sum((x+2*y<t)!=(a==1)))
            pi0=(a==1).mean()
        print('gain',*[((a==1).mean()-pi0)*(.95*(6-f*k)-.75*(12-f*k)+H*(2.7-.2*k*d)) for H in (.5,5)])
    a=grid(2,.002,1,T=10,path=True)
    print('peak',a[a[:,1].argmax()])
    np.savetxt('path.csv',a,delimiter=',')
    for g in (0,2,4):
        for h in [.2,.1]:
            grid(g,h,n=50,v=.2,e=.4)
    for h in [.2,.1]:grid(4,h,n=50,d=.80,T=600)
