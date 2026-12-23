# The complementary-gap convergence conjecture

Let **n ≥ 4 be even**, with nominal period **P = 2n** and gap **d = n + 1**. Each of n teams starts its first product at a prescribed integer time in {0, …, P − 1}. The queue starts empty. Simultaneous launches are allowed.

A team launching at s requests one tick of service at s and one at s + d. The second request is independent of when the first is served. At every tick the press serves one oldest outstanding request if there is one, choosing uniformly and independently among ties. If the two waits are u and v, the team next launches at s + P + max(u,v).

**Conjecture.** For every such n and every prescribed starting vector, with probability one there is a finite time after which no request waits again.

This is an almost-sure statement. An exceptional infinite sequence of tie choices alone cannot disprove it. The process has finitely many states after removing absolute time. A pending request has at most 2n − 1 competitors at its arrival, and later requests cannot overtake it. A counterexample would be a reachable closed class that experiences contention.

## Why the comparison matters

With gap n − 1 or n + 1 the unordered slot pairs are the same modulo 2n. For even n each gap is coprime to 2n. The graph is a single even cycle and its perfect matchings give the even and odd launch sets. Feasibility alone cannot settle the conjecture. For odd n there are two odd cycles, so the parity assumption is essential.

[New analysis and proofs](convergence.md) · [Exhaustive checks](../src/README.md#convergence-check)

The checked note proves a persistent one-tick slowdown for n − 1 and excludes a tie-independent slowdown of that particular form for n + 1. The follow-up extends the fixed-timetable exclusion to every positive common extra delay. Exhaustive checks establish convergence for n = 4, 6, 8 and 10. The boundary case n = 2 also passes. A larger recurrent class could in principle have varying delays or varying launch patterns.
