"""Exhaustive cross-check of tie-independent period 2n+1 patterns for small n."""
from itertools import combinations
def patterns(n,d):
    p=2*n+1
    out=set()
    for launches in combinations(range(p),n):
        x=[int(i in launches) for i in range(p)]
        word=''.join(map(str,x))
        if word!=max(word[k:]+word[:k] for k in range(p)):continue
        u=[x[t]+x[t-d] for t in range(p)]
        # Negative net input of one per period. After the first pass from zero
        # the boundary queue equals the maximum suffix excess and is stationary.
        q=[0]
        for j in u*2:q.append(max(0,q[-1]+j-1))
        assert q[p]==q[2*p]
        if all(q[p+t]+u[t]<=2 for t in range(p)) and all(q[p+t] or q[p+(t+d)%p] for t in launches):
            out.add(word)
    return out
for n in range(4,10):
    a=patterns(n,n-1);b=patterns(n,n+1)
    assert len(a)>0 and not b
    if n==6:assert a=={'1111100000100','1110100010010'}
    print(n,len(a),len(b))
