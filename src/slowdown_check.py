"""Necessary-condition search for constant extra waits k >= 2.

Anchor one launch at zero. The largest possible wait is n-1 because a
single team cannot have both visits outstanding when the gap is n+1.
"""
from itertools import combinations


def check(n, k):
    d = n + 1
    period = 2*n + k
    tested = 0
    for rest in combinations(range(1, period), n-1):
        launches = (0,) + rest
        arrivals = [0]*period
        for t in launches:
            arrivals[t] += 1
            arrivals[(t+d) % period] += 1
        # After one pass the boundary backlog is the maximum suffix
        # excess, unchanged by any further pass because total drift is -k.
        q = [0]
        for a in arrivals*2:
            q.append(max(0, q[-1]+a-1))
        assert q[period] == q[2*period]
        before = q[period:-1]
        # At an occupied tick the last arrival waits exactly this long.
        last = [v+a-1 for v, a in zip(before, arrivals)]
        # At least one of the two visits must be capable of waiting k.
        assert not all(max(last[t], last[(t+d) % period]) == k for t in launches)
        tested += 1
    return tested


if __name__ == '__main__':
    for n in range(4, 9):
        print(n, sum(check(n, k) for k in range(2, n)), 'anchored patterns excluded')
