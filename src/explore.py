from clockwork import step
from math import factorial, prod
from collections import Counter
from itertools import combinations_with_replacement
import numpy as np, scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
def graph(n,d):
    P=2*n
    def start(s): return tuple((x,x+d) for x in s)
    ini={start(s):factorial(n)//prod(factorial(c) for c in Counter(s).values()) for s in combinations_with_replacement(range(P),n)}
    idx={s:i for i,s in enumerate(ini)}; states=list(idx); rows=[];cols=[];values=[]
    for i,s in enumerate(states):
        jj=list(step(s,d,True,P))
        for y in jj:
            if y not in idx: idx[y]=len(states);states.append(y)
            rows.append(i);cols.append(idx[y]);values.append(1/len(jj))
    N=len(states)
    adj=sp.csr_matrix((values,(rows,cols)),shape=(N,N))
    nc,l=connected_components(adj,directed=True,connection='strong')
    closed=set(range(nc))-{l[i] for i,j in zip(rows,cols) if l[i]!=l[j]}
    weights=np.zeros(N);weights[:len(ini)]=list(ini.values());weights/=weights.sum()
    return states,idx,adj,nc,l,closed,weights
