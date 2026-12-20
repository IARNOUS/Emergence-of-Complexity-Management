"""Six lights. NumPy reference, using 1-based codes and 0 for a blank."""
import numpy as np
from itertools import combinations
from pathlib import Path
import csv
OUT=Path(__file__).resolve().parent
def tasks(net):
    start=np.repeat([0,3],3) if net==0 else np.arange(6)
    return (start[:,None]+np.arange(3))%6+1
def tape(B,T,seed=12091):
    # Deterministic shared random tape for MATLAB cross-checks.
    total=B*T*11
    import array
    v=array.array('I')
    for _ in range(total):
        seed=16807*seed%2147483647
        v.append(seed)
    return np.frombuffer(v,dtype=np.uint32).reshape(T,B,11)/2147483647.
def rule(u,m):
    return (u*np.array([6,6,6,13,m+2,m+2,m+2])).astype(int)+1
def panel(G):
    w=G[:,:,3]-1
    return np.stack([np.where(((w>6*s)&(w<=6*(s+1))).sum(1)==1,
            np.where((w>6*s)&(w<=6*(s+1)),w-6*s,0).sum(1),0) for s in range(2)],1)
def measure(G,D,m):
    b=panel(G); B=len(b);r=np.arange(B)
    match=G[:,:,4:]-1
    source=np.concatenate([G[:,:,:m],np.broadcast_to(b[:,None,:],(B,6,2))],2)
    val=np.take_along_axis(source,match,axis=2)
    ok=val==D
    internal=match<m
    own=(G[:,:,3]-2)//6
    other=ok & ~internal & ((match-m)!=own[:,:,None])
    swap=np.concatenate([G[:,:,:m],np.broadcast_to(b[:,None,::-1],(B,6,2))],2)
    scr=np.take_along_axis(swap,match,axis=2)==D
    return np.column_stack([ok.sum((1,2)),(ok&internal).sum((1,2)),scr.sum((1,2)),
        other.sum((1,2)),(G[:,:,3]!=1).sum(1),(b>0).sum(1)])
def pay(x,b,d,m):
    source=np.concatenate([x[:,:m],b],1)
    correct=(np.take_along_axis(source,x[:,4:]-1,axis=1)==d).sum(1)
    # Expected number correct = 1.5 + correct/2. Writing costs 0.02.
    return 25*correct-(x[:,3]!=1).astype(int)
def train(g,D,m,U,renew=False,private=False):
    g=g.copy();B=len(g);r=np.arange(B); records=[]
    if private:g[:,:,3]=1
    for t,u in enumerate(U):
        if t==0 or t%120==0:records.append(measure(g,D,m))
        i=(u[:,0]*6).astype(int)
        if renew and t%120==0:
            g[r,t//120%6]=rule(u[:,1:8],m)
            continue
        x=g[r,i].copy();y=x.copy()
        a=(u[:,8]*(m+4)).astype(int)
        j=(u[:,9]*(m+4)).astype(int)
        a+=3*(a>=m)-m*(a>=m); j+=(3-m)*(j>=m)
        proposal=rule(u[:,1:8],m)
        y[r,a]=proposal[r,a];y[r,j]=proposal[r,j]
        if private:y[:,3]=1
        old=pay(x,panel(g),D[i],m)
        g[r,i]=y
        new=pay(y,panel(g),D[i],m)
        reject=(new<old)|((new==old)&(u[:,10]>=.5))
        g[r[reject],i[reject]]=x[reject]
    records.append(measure(g,D,m))
    return g,np.stack(records)
def oracle(D,m):
    # Any two copied facts. Private slots cover up to m other required facts each.
    return max(np.minimum(3,m+np.isin(D,p).sum(1)).sum() for p in combinations(range(1,7),2))
def main(B=128,T=720):
    U=tape(B,6+2*T)
    with open(OUT/'checkpoints.csv','w',newline='') as f,open(OUT/'plans.csv','w',newline='') as h:
        w=csv.writer(f);w.writerow('network memory branch step replicate matched private_only swapped cross_agent writers usable'.split())
        p=csv.writer(h);p.writerow('network memory branch replicate agent p1 p2 p3 write read1 read2 read3'.split())
        for m in range(4):
            initial=rule(U[:6,:,1:8].transpose(1,0,2),m)
            for net in (0,1):
                D=tasks(net);opt=oracle(D,m)
                founder,log=train(initial,D,m,U[6:6+T])
                for name in ['formation','inherited','restart','turnover']:
                    if name=='formation':g,q=founder,log
                    else:g,q=train(initial if name=='restart' else founder,D,m,U[6+T:],name=='turnover')
                    assert q[:,:,0].max()<=opt
                    assert q[:,:,1].max()<=6*m
                    assert (q[:,:,3]<=q[:,:,0]-q[:,:,1]).all()
                    for k,rows in enumerate(q):
                        w.writerows([net,m,name,120*k,b+1,*row] for b,row in enumerate(rows))
                    p.writerows([net,m,name,b+1,i+1,*x] for b,G in enumerate(g) for i,x in enumerate(G))
                    print(net,m,name,opt,q[-1].mean(0).round(2),(q[-1,:,0]==opt).sum(),flush=True)
if __name__=='__main__':main()
