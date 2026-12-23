"""Independent of the simulations. Track outstanding requests and part finish times."""
from itertools import combinations_with_replacement
from math import factorial,prod
from collections import Counter
import csv

def step(state,d,fifo,P=12):
    # For unserved parts the entry is ticks to request (negative means waiting).
    # For served parts it is 100 plus ticks left before part completion.
    pending=[(x,i,j) for i,pair in enumerate(state) for j,x in enumerate(pair) if x<=0]
    if fifo and pending:
        first=min(pending)[0]
        pending=[p for p in pending if p[0]==first]
    for _,worker,part in pending or [(0,-1,-1)]:
        dest=[]
        for i,pair in enumerate(state):
            a,b=pair
            u=a-1 if a<100 else max(100,a-1)
            v=b-1 if b<100 else max(100,b-1)
            if i==worker:
                if part==0: u=99+P
                else: v=99+P-d
                if min(u,v)>=100:
                    u=max(u,v)-100
                    v=u+d
            assert -45<=u<=140 and -45<=v<=140
            dest.append((u,v))
        yield tuple(sorted(dest))

