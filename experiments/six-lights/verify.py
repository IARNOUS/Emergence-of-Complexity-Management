from reference import *
from itertools import product
import pandas as pd
F=pd.read_csv(OUT/'long.csv')
B=128;U=tape(B,7206)
X=np.array(list(product([0,1],repeat=6)))
rows=[]
for net in (0,1):
    D=tasks(net)
    good=[p for p in combinations(range(1,7),2) if np.isin(D,p).any(1).all()]
    print(net,good)
    assert len(good)==[9,3][net]
    g=rule(U[:6,:,1:8].transpose(1,0,2),2)
    g,Q=train(g,D,2,U[6:])
    df=F[(F.network==net)&(F.branch=='cold')]
    np.testing.assert_array_equal(df.iloc[:,4:].to_numpy(),Q.reshape(-1,6))
    for rep,G in enumerate(g):
        # Independent replay on all 64 displays. A blank has expected accuracy 0.5.
        b=np.full((64,2),.5); senders=[[],[]]
        for i,z in enumerate(G[:,3]):
            if z>1:senders[(z-2)//6].append((i,(z-2)%6))
        for s,people in enumerate(senders):
            if len(people)==1:b[:,s]=X[:,people[0][1]]
        acc=0
        for i,h in enumerate(G):
            y=np.column_stack([X[:,h[:2]-1],b])[:,h[4:]-1]
            acc+=(1-abs(y-X[:,D[i]-1])).sum()/64
            rows.append([net,rep+1,i+1,*h])
        assert 2*acc-18==Q[-1,rep,0]
        if acc==18:
            assert tuple(sorted(p[0][1]+1 for p in senders)) in good
            assert Q[-1,rep,3]==4
    print('final means',Q[-1].mean(0))
pd.DataFrame(rows,columns='network replicate agent p1 p2 unused write read1 read2 read3'.split()).to_csv(OUT/'long_plans.csv',index=False)
a=F[(F.branch=='cold')&(F.step==7200)].pivot(index='replicate',columns='network',values='matched')
print(pd.crosstab(a[0]==18,a[1]==18))
print('all 256 groups validated')
