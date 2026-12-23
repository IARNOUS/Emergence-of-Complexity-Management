import numpy as np, pandas as pd
from math import gcd
d=pd.read_csv('runs.csv')
keys=['teams','gap','joined','fifo','start','outage','exception']
def max_teams(gap):
    g=gcd(12,gap)
    return g*(12//g//2)
for t in [24,120,600,1200,2400]:
    d['by'+str(t)]=d['first'].between(1,t)
d['rate']=d.late_products/(100*d.teams)
d.loc[d.joined==0,'rate']=np.nan
d['delay']=d.late_wait/1200
s=d.groupby(keys).agg(runs=('trial','size'),**{'by'+str(t):('by'+str(t),'sum') for t in [24,120,600,1200,2400]},wait_per_tick=('delay','mean'),output_fraction=('rate','mean')).reset_index()
s['max_teams']=np.where(s.joined==1,s.gap.map(max_teams),6)
assert (s.loc[s.teams>s.max_teams,'by2400']==0).all()
assert (s.loc[s.start==1,'by24']==s.loc[s.start==1,'runs']).all()
assert (s.runs==512).all()
s.to_csv("summary.csv",index=False,float_format='%.7f')
print(s.query('teams==6 and fifo==1').round(4).to_string(index=False))
