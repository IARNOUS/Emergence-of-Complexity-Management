from reference import *
def seed_plan(D,B):
    g=np.ones((B,6,7),int)
    for i,t in enumerate(D):
        priv=[x for x in t if x not in [1,4]]
        g[:,i,:2]=priv
        for j,x in enumerate(t):
            g[:,i,4+j]=3 if x==1 else 4 if x==4 else priv.index(x)+1
    g[:,0,3]=2;g[:,3,3]=11
    assert (measure(g,D,2)[:,0]==18).all()
    return g
def stress():
    B=128;U=tape(B,7206)
    with open(OUT/'long.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow('network branch step replicate matched private_only swapped cross_agent writers usable'.split())
        for net in (0,1):
            D=tasks(net)
            for name in ['cold','seeded','seeded_turnover','private']:
                G=rule(U[:6,:,1:8].transpose(1,0,2),2) if name in ('cold','private') else seed_plan(D,B)
                G,q=train(G,D,2,U[6:],name=='seeded_turnover',name=='private')
                for k,rows in enumerate(q):
                    w.writerows([net,name,120*k,b+1,*row] for b,row in enumerate(rows))
                print(net,name,[(k,int((q[k,:,0]==18).sum()),round(q[k,:,0].mean(),3)) for k in [0,6,12,30,60]],'ever perfect', (q[:,:,0].max(0)==18).sum(),flush=True)
if __name__=='__main__':stress()
