from explore import graph
from clockwork import step
from fractions import Fraction as F
from math import factorial, prod
from collections import Counter
import numpy as np
def calc(d):
    st,idx,G,nc,label,closed,w=graph(6,d)
    blocks=[[] for _ in range(nc)]
    for i,c in enumerate(label): blocks[c].append(i)
    print("Gap",d,"states",len(st),"closed sizes",sorted(len(blocks[c]) for c in closed))
    assert sorted(len(blocks[c]) for c in closed)==([2,19,19] if d==5 else [2])
    import csv
    with open(f'classes_{d}.csv','w',newline='') as f:
        out=csv.writer(f);out.writerow(['id','class','state','launches','arrivals','backlog','next_ids'])
        patterns=set()
        for c in sorted(closed):
            ids=blocks[c];h=len(ids)
            assert all((sum(t<=0 for pair in st[i] for t in pair)<=1) for i in ids) if h==2 else any(sum(t<=0 for pair in st[i] for t in pair)>1 for i in ids)
            for i in ids:
                a=st[i]
                out.writerow([i,c,a,sum(x==0 for x,y in a),sum(t==0 for pair in a for t in pair),sum(t<0 for pair in a for t in pair),[idx[t] for t in step(a,d,True)]])
            # Check every branch from every vertex for one full period plus one tick.
            phase={ids[0]:0}
            period=13 if h>2 else 2
            todo=[ids[0]]
            for i in todo:
                for j in G[i].indices:
                    t=(phase[i]+1)%period
                    if j not in phase: phase[j]=t;todo.append(j)
                    assert phase[j]==t
            assert len(phase)==h
            bits=[]
            for tick in range(period):
                outputs={sum(x==0 for x,y in st[i]) for i in ids if phase[i]==tick}
                assert len(outputs)==1
                bits.append(str(outputs.pop()))
            word=''.join(bits)
            canon=max(word[k:]+word[:k] for k in range(period))
            patterns.add(canon)
            print("Closed class",c,"period",period,"launch word",canon)
        assert patterns==({'10','1111100000100','1110100010010'} if d==5 else {'10'})
    # The order returned by scipy is reverse topological. Verify during substitution.
    value=[None]*len(st)
    total=F()
    for c,block in enumerate(blocks):
        if c in closed:
            for i in block: value[i]=int(len(block)==2)
            continue
        if d==7:
            # All paths to recurrent classes end in the sole quiet one. The constant solution is checked below.
            for i in block: value[i]=1
            continue
        rows={}
        for i in block:
            r=Counter(idx[t] for t in step(st[i],d,True))
            row={i:sum(r.values())}; row[-1]=0
            for j,n in r.items():
                if label[j]==c:row[j]=row.get(j,0)-n
                else:
                    assert value[j]!=None
                    row[-1]+=n*value[j]
            rows[i]=row
        # Sparse rational elimination. Equations have positive diagonal and nonpositive off-diagonal.
        if len(block)==1:
            i=block[0]; value[i]=F(rows[i][-1],rows[i][i]);continue
        todo=set(block); order=[]
        while todo:
            i=min(todo,key=lambda j:len(rows[j]))
            todo.remove(i);order.append(i)
            diag=rows[i].pop(i)
            assert diag>0
            rows[i]={k:F(v,diag) for k,v in rows[i].items()}
            for j in todo:
                coeff=rows[j].pop(i,0)
                if coeff:
                    for k,v in rows[i].items():rows[j][k]=rows[j].get(k,0)-coeff*v
        for i in reversed(order):
            value[i]=rows[i][-1]-sum(v*value[k] for k,v in rows[i].items() if k!=-1)
    for i,s in enumerate(st):
        z=[value[idx[t]] for t in step(s,d,True)]
        assert len(z)*value[i]==sum(z) and 0<=value[i]<=1
        if w[i]:
            total+=value[i]*(720//prod(factorial(k) for k in Counter(s).values()))
    result=total/12**6
    print(result,float(result))
    with open(f'certificate_{d}.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['state','p'])
        for i,s in enumerate(st):out.writerow([s,value[i]])
    assert result==(F(27538297220964206519,385862376302523187200) if d==5 else F(1))
    state=tuple((x,x+d) for x in range(0,12,2))
    for k in range(24): state=next(step(state,d,True))
    assert state[0]==(0,d)
    held=list(state);held[0]=(1,1+d)
    def get(s,limit=20):
        if s in idx:return value[idx[s]]
        assert limit>0
        vals=[get(u,limit-1) for u in step(s,d,True)]
        return F(sum(vals),len(vals))
    repair=get(tuple(sorted(held)))
    print("In-operation repair after one delayed launch",repair,float(repair))
    assert repair==(F(1888,5983) if d==5 else F(1))
if __name__=='__main__':
    for d in [5,7]:calc(d)
