"""Transparent planning model, not fixture photometry. Python 3.9+."""
import csv
from math import cos, sin, radians, sqrt, pi
from statistics import mean

def poles(kind, n, L=62.5, W=34):
    """Return x, y and horizontal aiming azimuths in degrees."""
    if kind in ("triple","single"):
        for y,a in [(-1,90),(W+1,270)]:
            for i in range(n):
                yield (i+.5)*L/n,y,([a-40,a,a+40] if kind=="triple" else [a])
    elif kind in ("twin","quad"):
        for i in range(n):
            yield (i+.5)*L/n,W/2,([90,270] if kind=="twin" else [50,130,230,310])
    else: raise ValueError("unknown layout")

def run(kind="triple",n=3,L=62.5,W=34,h=8,flux=15000,loss=.8,tilt=50,order=3,step=.5,failed=None):
    if not (n>=1 and int(n)==n and min(L,W,h,flux,step)>0 and 0<loss<=1 and 0<=tilt<90 and order>0):
        raise ValueError("invalid inputs")
    import numpy as np
    def axis(d): return np.linspace(0,d,int(np.ceil(d/step))+1)
    X,Y=np.meshgrid(axis(L),axis(W))
    Z=np.zeros_like(X)
    P=list(poles(kind,n,L,W))
    t=radians(tilt)
    for k,(x,y,angles) in enumerate(P):
        if k==failed:continue
        dx,dy=X-x,Y-y
        d=np.sqrt(dx**2+dy**2+h*h)
        for a in map(radians,angles):
            mu=(sin(t)*(dx*cos(a)+dy*sin(a))+h*cos(t))/d
            Z+=flux*loss*(order+1)/(2*pi)*np.maximum(0,mu)**order*h/d**3
    j,i=np.unravel_index(Z.argmin(),Z.shape)
    return dict(layout=kind,stations=n,poles=len(P),heads=sum(len(p[2]) for p in P),
                points=Z.size,min_lx=float(Z.min()),mean_lx=float(Z.mean()),max_lx=float(Z.max()),
                min_mean=float(Z.min()/Z.mean()) if Z.mean() else 0,x_m=X[j,i],y_m=Y[j,i]),Z

cases=[("base",{}),("fine",dict(step=.25)),("wide",dict(order=1)),("narrow",dict(order=6)),("tilt40",dict(tilt=40)),("tilt60",dict(tilt=60)),("outage",dict(failed=0)),("long",dict(L=85,W=25))]
def generate():
    with open("results.csv","w",newline="",encoding="utf8") as f:
        w=csv.writer(f)
        w.writerow(["case",*run()[0]])
        for label,kw in cases:
            for k,ns in [("triple",[2,3,4]),("single",[6]),("twin",[6]),("quad",[3])]:
                for n in ns:
                    r,_=run(k,n,**kw)
                    w.writerow([label,*[round(float(v),6) if isinstance(v,float) else v for v in r.values()]])
if __name__=="__main__":
    generate()

