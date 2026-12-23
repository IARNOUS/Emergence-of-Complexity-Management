"""Finite-horizon check using state probabilities instead of simulated samples."""
from explore import graph
import numpy as np
for d in [5,7]:
    states,_,G,_,_,_,weights=graph(6,d)
    # A tick without waiting has at most one outstanding request, so its next state is unique.
    free=np.array([sum(v<=0 for pair in s for v in pair)<2 for s in states])
    safe=free.copy()
    for k in range(1,24):
        safe=free & ((G @ safe.astype(float)) > .5)
    # Empirically verify invariance on every reachable vertex with a 24-tick quiet future.
    assert np.all((G @ safe.astype(float))[safe]==1.)
    p=safe.astype(float)
    for k in range(2400-24):
        p=G @ p
    value=weights @ p
    observed = {5:33,7:491}[d]
    se=(value*(1-value)/512)**.5
    print('Gap',d,'finite probability %.10f, expected in 512 trials %.3f, observed %d, standardized difference %.3f'% (value,512*value,observed,(observed/512-value)/se))
