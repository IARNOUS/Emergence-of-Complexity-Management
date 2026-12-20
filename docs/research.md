# Can a group build the shared memory it needs?

## From cognitive offloading to a measurable question

A ledger lets two people settle an account without either reconstructing every exchange. Someone still has to decide what to record, learn the notation, and keep entries current. Creating that practice, using it, and teaching it to newcomers may place different demands on individuals.

The broader project asks how those demands change as tasks become more interdependent. [Six Lights](../experiments/six-lights/) takes one small part of the question. The storage medium exists from the beginning. The identities of writers and the meaning of each slot can change. The public values vanish after each trial, while the agents retain their plans.

## Why two layouts can have the same capacity and different outcomes

Each of six agents must reproduce three independent fair bits using two private copies and two shared slots. A wrong source gives an expected half point. A blank produces a fair guess. For perfect recall, every requested light must therefore be available at the correct address.

Six agents need 18 correct answers. Private storage covers at most 12. Each public lamp can supply at most three more because exactly three people need it. Perfect recall requires each public slot to supply three answers to different agents. The two sets of recipients must be disjoint since every agent needs at least one public bit.

| Layout | Requested triples | Public pairs that allow perfect recall |
|---|---|---|
| Two teams | 123, 123, 123, 456, 456, 456 | Any one from 123 and one from 456, giving nine pairs |
| Ring | 123, 234, 345, 456, 561, 612 | 14, 25 or 36, giving three pairs |

Conversely, for each pair, choose one writer among each lamp's three recipients. Let each agent keep its other two lights privately and read the appropriate public slot. This construction achieves perfect recall. In every perfect plan at least four agents use a bit written by somebody else.

These counts describe feasible pairs. They do not imply equal probabilities of discovering each pair. The two layouts also differ in connectedness and the pattern of overlap between tasks. The data cannot isolate the effect of pair count alone.

## How to interpret the comparison

An initial budget of 720 updates produced zero perfect groups. The exploratory extension to 7,200 updates reused the same trajectory prefixes. At the final checkpoint, 14 paired replicates solved both layouts, 57 solved only the teams layout, 10 solved only the ring and 47 solved neither. Use replicates as the units of comparison. Checkpoints from the same run are dependent.

The same private budget permits discovery and continued use. A hard separation in the required memory remains unproven. In particular, a perfect plan can persist simply because the available local changes seldom improve a writer's payoff. A stronger maintenance test would measure recovery after one person leaves, including the cost of teaching a replacement.

## Next comparisons

1. Match the number of feasible public pairs across task layouts while varying overlap.
2. Compare a single replacement with repeated turnover. Measure recovery time, private recall and cross-agent reads.
3. Charge for storing lookup rules and compare trained groups with groups given the same information in an unfamiliar order.
4. Retain both exact completion and mean accuracy. A strong effect on one may accompany little change in the other.

## Selected reading

- [Miton and Jackson, *Complex technology requires cultural innovations for distributing cognition*](https://doi.org/10.1016/j.tics.2025.08.003). Distributing cognitive work can itself create coordination costs.
- [Vinicius and colleagues, *Cultural evolution, social ratcheting and the evolution of human division of labour*](https://doi.org/10.1098/rstb.2023.0277). A computational precedent for memory limits and differentiated knowledge.
- [Hollingshead, *Cognitive interdependence and convergent expectations in transactive memory*](https://pubmed.ncbi.nlm.nih.gov/11761309/). How expectations about expertise and incentives shape what people remember together.
- [Dall’Asta and colleagues, *Nonequilibrium dynamics of language games on complex networks*](https://doi.org/10.1103/PhysRevE.74.036105). Network structure, convergence and memory during convention formation.
- [Weber, *Managing Growth to Achieve Efficient Coordination in Large Groups*](https://doi.org/10.1257/000282806776157588). Why a group's history matters when comparing established practices with new starts.
