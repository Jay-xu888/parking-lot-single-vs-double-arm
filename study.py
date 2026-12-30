"""Run python study.py in this directory with NumPy installed."""
from lot import run
import csv
def scan(w,tilt,k,n):
    return run(k,n,W=w,step=.25,tilt=tilt)[0]
def passes(r):
    return r['min_lx']>=10 and r['min_mean']>=.25
if __name__=='__main__':
    with open('screen.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['width_m','tilt_deg','layout','stations','poles','heads','min_lx','mean_lx','min_over_mean','pass'])
        for w in [20,24,28,30,32,34,36,38,40]:
            for tilt in [40,50,60]:
                for k in ['single','twin']:
                    for n in range(2,17):
                        r=scan(w,tilt,k,n)
                        out.writerow([w,tilt,k,n,r['poles'],r['heads'],round(r['min_lx'],6),round(r['mean_lx'],6),round(r['min_mean'],6),int(passes(r))])
