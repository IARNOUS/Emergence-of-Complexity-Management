# Reproduction

Run `python src/check.py` from the repository root for the standard-library audit. The audit represents workers by product age and elapsed time since service. It explores every permitted tie winner. It checks the recurrent classes, exact rational hitting probabilities, initial multiplicities and the one-launch repair experiment. The compressed certificates reside in the checked archive.

To rebuild from scratch with Python 3.12, NumPy and SciPy, use the commands below. The solver was tested with NumPy 2.3.5 and SciPy 1.17.0. It uses the reverse topological component order returned by that version. This run writes new certificates and class tables locally.

```sh
cd src
python -m pip install numpy==2.3.5 scipy==1.17.0
python rational.py
python audit.py
python horizon.py
```

The third script gives a numerical finite-time probability. For the original simulation, run the following from this directory with a C++17 compiler and pandas.

```sh
cd baseline
g++ -std=c++17 -O3 reference.cpp -o press
./press > runs.csv
python -m pip install pandas
python stats.py
```

The MATLAB script `baseline/shared_press.m` illustrates the two gaps with matched trials and a different random stream. The reported numbers come from C++ and Python. The MATLAB port has not been executed here.

The archive README describes the state encoding, data and report build. Its baseline startup shock and the audit's steady-operation shock are different experiments.

## Convergence check

The C++17 verifier checks all even sizes up to a specified limit. Run from the repository root with assertions enabled. The default limit is eight. Ten teams require substantially more memory, so allow about 8 GiB of free RAM and a large stack. The shell example uses Bash on Linux.

```sh
g++ -O3 -std=c++17 -Wall -Wextra src/convergence.cpp -o /tmp/press-check
(ulimit -s 262144 && /tmp/press-check 10)
python src/slowdown_check.py
```

The negative control must first detect a closed congested component at six teams and gap five. The other runs use gap n + 1. A timeout guard, failed assertion or resource failure aborts the check. None is treated as convergence.

| Teams | Starting multisets | Tie states | Strongly connected components | Largest component |
|---:|---:|---:|---:|---:|
| 2 | 10 | 3 | 2 | 2 |
| 4 | 330 | 364 | 339 | 17 |
| 6 | 12,376 | 25,479 | 25,212 | 155 |
| 8 | 490,314 | 1,453,152 | 1,450,747 | 1,232 |
| 10 | 20,030,010 | 77,870,695 | 77,850,256 | 9,213 |

### Why the compressed graph works

1. Each team needs only the due time of its next unserved request relative to now, its type, and a correction for B. FIFO always serves A before that team's B. When A is served after waiting u, its B is still due at the original launch plus d. The correction is the positive part of u minus the wait B would incur if served at the earliest possible tick from now. It decreases by one for each further tick B waits, down to zero. On B service the next A is due P − d ticks later plus that correction.
2. Sorting removes labels. Trying one winner per identical team record preserves every possible successor. A hash collision cannot merge distinct keys because the map compares the entire byte array. All initial multisets are generated in nondecreasing order.
3. Between ties the next state is forced. Two consecutive P-tick blocks with service exactly on time at every tick certify quiet operation. Each block must contain n A and n B services because a team's services of the same type are at least P ticks apart. Every launch in the first block gets both visits on time within the two blocks, so its next launch is exactly P ticks later. These repeated phases cover every tick, including B visits crossing the block boundary.
4. The depth-first search uses Tarjan's algorithm. When a component is completed, an edge to quiet operation or to a previously certified component gives every member a path to quiet. A component without such an exit would be closed. The recursion examines every reachable tie branch, including those after an exit is found. Finiteness and positive probability for each branch then imply almost-sure convergence. The algorithm computes no mean settling time.

The independent Python script checks the constant-slowdown theorem for small sizes. With gap n + 1 an A request cannot wait as long as the gap. Up to the first proposed violation each team has at most one outstanding request, so FIFO bounds the wait by n − 1. This also bounds B waits and explains the search limit in the script.
