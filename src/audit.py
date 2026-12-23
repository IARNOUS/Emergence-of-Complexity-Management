"""Standard-library verification. Uses product ages and service order, not due-time updates."""
from itertools import combinations_with_replacement, combinations
from fractions import Fraction as F
from collections import Counter
from math import factorial,prod
import ast,csv

# Each pair records product age and number of ticks since A was served (0 if unserved).
# FIFO and d>0 guarantee A is always served before B for each product.
def successors(s,d):
    ages=[age-d*(elapsed>0) for age,elapsed in s]
    top=max(ages)
    for winner in ([i for i,v in enumerate(ages) if v==top] if top>=0 else [-1]):
        t=[]
        for i,(age,e) in enumerate(s):
            if winner!=i:t.append((age+1,e+1 if e else 0))
            elif not e:t.append((age+1,1))
            else:t.append((min(e,d)-11,0))
        yield tuple(sorted(t))

def verify(d):
    with open(f'certificate_{d}.csv') as f:
        cert={ast.literal_eval(a['state']):F(a['p']) for a in csv.DictReader(f)}
    def key(s):
        return tuple(sorted((100+max(12-e,0) if e else -age,d-age) for age,e in s))
    start=[tuple((-v,0) for v in reversed(z)) for z in combinations_with_replacement(range(12),6)]
    states=list(start);ids={s:i for i,s in enumerate(states)}
    edges=[];reverse=[[] for _ in states];blocked=set();p=[]
    for i,s in enumerate(states):
        v=cert[key(s)]
        p.append(v)
        if sum(age>=d*(e>0) for age,e in s)>1:blocked.add(i)
        row=[]
        for t in successors(s,d):
            if t not in ids:
                ids[t]=len(states);states.append(t);reverse.append([])
            j=ids[t];row.append(j);reverse[j].append(i)
        edges.append(row)
    assert len(cert)==len(set(map(key,states)))
    # Kosaraju's algorithm without recursion
    seen=set();order=[]
    for k in range(len(states)):
        stack=[k]
        while stack:
            i=stack.pop()
            if i<0:order.append(~i);continue
            if i in seen: continue
            seen.add(i);stack.append(~i);stack.extend(edges[i])
    seen=set(); bottom=[]
    for k in reversed(order):
        if k in seen:continue
        scc={k};q=[k];seen.add(k)
        for i in q:
            for j in reverse[i]:
                if j not in seen:seen.add(j);q.append(j);scc.add(j)
        if all(j in scc for i in scc for j in edges[i]):
            quiet=not scc.intersection(blocked)
            assert all(p[i]==int(quiet) for i in scc)
            # Follow every possible branch through the cycle of launches.
            period=2 if quiet else 13
            layers=[{k}]
            for t in range(2*len(scc)+period):
                layers.append({j for i in layers[-1] for j in edges[i]})
            bits=[]
            for t in range(period):
                group=set.union(*layers[t::period])
                choices={sum(age==0 for age,e in states[i]) for i in group}
                assert len(choices)==1
                bits.append(str(choices.pop()))
            word=''.join(bits)
            bottom.append((len(q),max(word[i:]+word[:i] for i in range(period))))
    assert sorted(bottom)==([(2,'10'),(19,'1110100010010'),(19,'1111100000100')] if d==5 else [(2,'10')])
    for i,row in enumerate(edges):
        assert 0<=p[i]<=1 and len(row)*p[i]==sum(p[j] for j in row)
    counts=[0]*3;total=0
    for i,s in enumerate(start):
        mult=720//prod(factorial(x) for x in Counter(s).values())
        counts[0 if p[i]==0 else 2 if p[i]==1 else 1]+=mult
        total+=mult*p[i]
    assert sum(counts)==12**6
    assert counts==([1809979,1174565,1440] if d==5 else [0,0,12**6])
    assert len(states)==(81087 if d==5 else 112755)
    print('gap',d,'states',len(states),'closed classes',sorted(bottom),'counts',counts,'probability',total/(12**6))
    assert total/12**6==(F(27538297220964206519,385862376302523187200) if d==5 else F(1))
    s=tuple((i,0) for i in range(-10,1,2))
    for _ in range(24):s=next(successors(s,d))
    delayed=list(s);delayed[delayed.index((0,0))]=(-1,0)
    def lookup(a):
        if a in ids:return p[ids[a]]
        z=list(successors(a,d));return sum(lookup(b) for b in z)/len(z)
    assert lookup(tuple(sorted(delayed)))==(F(1888,5983) if d==5 else F(1))
    print('Repair check passed')
if __name__=='__main__':
    for d in (5,7):verify(d)
