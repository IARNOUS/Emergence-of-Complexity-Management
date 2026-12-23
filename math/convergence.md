# What can keep the press congested?

[Model and conjecture](conjecture.md) · [Checked study, especially pp. 3–5](../study/Gap_Study_Checked.pdf) · [Verifier](../src/convergence.cpp)

For the long gap $d=n+1$ and nominal period $P=2n$, convergence holds by exhaustive computation for every even size through ten. The general question remains open here. The following arguments restrict what a counterexample could look like.

## 1. A constant slowdown of two or more ticks is impossible with distinct launches

**Theorem.** Suppose every team launches once per $H=2n+k$ ticks at a fixed phase, the $n$ phases are distinct, and $k\ge 2$. No sequence of oldest-first tie resolutions can sustain this timetable indefinitely. The proof works for either parity of $n$.

**Proof.** Every product would need its larger wait to be exactly $k$. In a period the press receives $2n$ requests, so a finite initial backlog must eventually clear. After an idle tick the backlog repeats with period $H$. Indeed the same arrivals recur, and the queue reset to zero after that idle tick must be empty again one period later by monotonicity from the preceding period. There are exactly $k$ idle ticks per period.

Write $x(t)$ for the binary launch indicator, $q(t)$ for backlog before arrivals, and $I(a,b)$ for the number of idle ticks in $[a,b)$. Counting arrivals and services over $d$ ticks gives

$$
q(t+d)-q(t)=\sum_{j=t-d}^{t+d-1} x(j)-d+I(t,t+d).
$$

The two request streams count adjacent blocks of launches. Together they cover $2d=H-(k-2)$ ticks. At most $k-2$ launches are missing from a full period because phases are distinct. Thus

$$
1-k+I(t,t+d)\le q(t+d)-q(t)\le -1+I(t,t+d).
$$

Choose a busy tick $t$ immediately after an idle tick, well inside this periodic regime. Then $q(t)=0$. The interval $[t,t+d)$ omits the preceding idle tick even modulo $H$, so it contains at most $k-1$ idles. The interval $[t-d,t)$ contains at least one. Applying the upper bound forward and the lower bound backward gives

$$
q(t+d)\le k-2,\qquad q(t-d)\le k-2.
$$

The request served at $t$ waits zero. Its partner arrives at either $t+d$ or $t-d$. There is at most one other simultaneous arrival, so the partner waits at most $k-1$. This product must restart early, a contradiction. $\square$

The key is the product served immediately after an idle tick. Its other request cannot have waited enough to reproduce the assumed clock.

**Corollary.** For $n\ge4$ there is no fixed timetable with any common positive extra delay that persists under *every* tie choice. The checked study proves the $k=1$ case. For coincident phases, choose the same team order for both sets of coincident requests. Both service times increase strictly down that order, so the next launches, given by the maximum of the two shifted service times, are distinct. Thus the coincidences cannot persist under every choice.

[An independent pattern search](../src/slowdown_check.py) tests a necessary condition without using the inequality. It excludes 549,493 anchored patterns for $4\le n\le8$ and $2\le k\le n-1$. Anchoring requires a launch at zero and can count several rotations of one pattern. The proof does not rely on these counts.

## 2. A restriction on variable delays

**Lemma.** In a periodic service trajectory with maximum request wait $K\ge2$, each request arriving at $t$ that waits $K$ ticks must have an idle tick in $[t-n+2,t)$.

**Proof.** Otherwise all $n+K-1$ ticks from $t-n+2$ through $t+K$ are busy. All requests served there were due by $t$ because the specified request remains in the queue until its service. A B service cannot be followed by that team's next A in the window. That A is due at least $n-1$ ticks after B service, hence after $t$. Any repeated team therefore contributes just one A then one B. For B to be due by $t$, its A was due by $t-n-1$ and served by $t-n-1+K$. Only $K-2$ slots in the window can hold such an A. This permits at most $n+K-2$ services, one too few. $\square$

In particular a periodic trajectory with maximum wait two must have a nearby idle before each such maximum. The lemma alone gives no contradiction when those idle ticks exist.

## 3. What a proof for every even size still needs

The finite chain criterion is equivalent to finding a finite path into quiet operation from **each reachable state**. Existence of such a path from each initial vector alone would be weaker. A bad choice along the way could enter a closed congested class.

A useful reduction is to fix any deterministic rule for resolving ties in the finite state graph. Following that rule from any state ends on a cycle. It suffices to prove that each reachable cycle of that rule has a finite path to quiet operation when ties are allowed to vary again. Conversely every closed congested class contains such a cycle. A tie change that only reaches another congested cycle is insufficient.

For example, one may consistently prefer A and break remaining ties by team label. In the labeled model any coincident launches separate on their next launches because both A and B service orders agree. Distinct launch times stay strictly ordered on renewal by FIFO. After the initial launches, distinct phases in the sense of no simultaneous starts therefore suffice when searching these deterministic cycles. This does not imply a common period for the teams.

A counterexample to almost-sure convergence would require a **reachable set closed under all tie outcomes** that never reaches quiet operation. Section 1 excludes a common fixed slowdown as a complete explanation. A set with different timetables connected by tie changes or with variable delays could still qualify. No claim about typical convergence time follows from eventual convergence.
