# Emergence of Complexity Management

**Can a group reach a workable timetable simply by waiting for a shared resource?**

Six teams each make a two-part product. One press serves one request per tick. Each team must finish both parts before it can restart. A delay to either part shifts the timing of both requests on the next product. No team plans a timetable.

[Read the checked study](study/Gap_Study_Checked.pdf) · [Download the verification archive](study/Gap_Verification_Checked.zip) · [Inspect the MATLAB example](src/baseline/shared_press.m) · [Read the conjecture](math/conjecture.md)

## Two gaps, the same feasible launch sets

With a nominal 12-tick cycle, a team's requests are separated by five or seven ticks. Both gaps permit all teams to launch on even ticks, or all on odd ticks. The queue serves the oldest request first, breaking ties independently and uniformly. A quiet timetable means that eventually no request waits again.

| Six-team result | Gap 5 | Gap 7 |
|---|---:|---:|
| Reachable states after removing team labels | 81,087 | 112,755 |
| Closed classes of the Markov chain | 3 | 1 |
| Eventual quiet operation from random starts | 7.1368% | 100% |
| Recovery after one launch is delayed in steady operation | 31.5561% | 100% |

The probabilities come from finite-state calculations, rounded for display. Initial launches are independent and uniform on ticks 0 through 11 with no work in progress. Recovery starts from an operating quiet timetable. The gap-five system has two persistent congested patterns with a 13-tick rhythm. Even these patterns produce 12/13 of peak output.

This model supplies the queue discipline and the production dependency. Its emergent outcome is the timing of access. It does not establish how people invent rules or choose managers.

## Does the longer gap always converge?

For even **n ≥ 4**, set the period to **2n** and separate the two requests by **n + 1** ticks. From every allowed start, will the press eventually operate without a single further wait, with probability one?

**Open in general.** The exhaustive check succeeds through ten teams, including the two-team boundary case. The new proof rules out every fixed common slowdown that would survive all tie choices. A closed family of changing schedules remains possible in principle.

| Teams | Starting multisets | Reachable tie states | Closed congested components |
|---:|---:|---:|---:|
| 2 | 10 | 3 | 0 |
| 4 | 330 | 364 | 0 |
| 6 | 12,376 | 25,479 | 0 |
| 8 | 490,314 | 1,453,152 | 0 |
| 10 | 20,030,010 | 77,870,695 | 0 |

These counts use a smaller graph that skips deterministic transitions. They count only states where two or more oldest requests tie. The six-team study above counts every reachable state in its own representation.

[Read the new proofs](math/convergence.md) · [Inspect the C++ verifier](src/convergence.cpp) · [Reproduce the larger checks](src/README.md#convergence-check)

The broader issue is whether a feasible schedule can emerge from local decisions alone. Reversing the gap preserves the available pairs of slots but changes how a delay affects future competition. Convergence can still be slow, and its time scale matters for practical applications.

## Verify the results

With Python 3.11 or later and the standard library, run these commands from the repository root.

```sh
python src/check.py
python src/phase_check.py
```

The first command reads the exact certificates from the checked archive into a temporary directory and verifies every probability equation. The second tests periodic launch patterns up to rotation for four through nine teams. Keep Python assertions enabled.

See [reproduction instructions](src/README.md) for the solver, simulations and MATLAB example. [SHA-256 checksums](study/SHA256SUMS) cover both checked artifacts.

## Project history

[Six Lights and the original research notes](https://github.com/IARNOUS/Emergence-of-Complexity-Management/tree/3c23126cc03d111fedf52abc511b682c57de5998) are preserved at their original commit. That earlier experiment concerned shared memory. Its measurements are separate from the shared press.
