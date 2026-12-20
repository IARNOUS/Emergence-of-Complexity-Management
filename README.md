# Emergence of Complexity Management

Computational and mathematical investigation of how cognitively bounded agents develop collective mechanisms for managing complexity, coordination, and functional interdependence.

**Can a group maintain a way of sharing knowledge that it struggles to discover on its own?** We study how the overlap between people's tasks affects what they remember privately, what they record for others, and how well the group performs.

## Experiment 01 · Six Lights

Six agents see six lights. Each must recall three after blackout. Each has two private memory slots and access to two shared slots. Writing carries a small cost. No one assigns writers or specifies which lights the shared slots should represent. Agents change their plans according to their own recall scores.

Every light matters to three agents in both layouts. In **two teams**, three people need the same three lights and the others need the remaining three. In the **ring**, each person's questions overlap with those of their neighbors.

| Layout | Perfect groups after 720 updates | Perfect groups after 7,200 updates | Mean recall after 7,200 updates |
|---|---:|---:|---:|
| Two teams | 0 / 128 | 71 / 128 | 95.64% |
| Ring | 0 / 128 | 24 / 128 | 94.77% |

![Learning curves comparing perfect group recall and average accuracy in the two layouts](experiments/six-lights/six-lights.png)

**Exploratory finding.** The layouts differed by 36.7 percentage points in the frequency of perfect recall, yet by less than one point in mean accuracy. Both layouts admitted perfect solutions at the same private memory budget. The short run alone would have missed that result.

All 128 groups per layout initialized with a working plan retained perfect recall at every sampled checkpoint without turnover. Replacing one agent every 120 updates disrupted the arrangement in both layouts. These controls leave open whether a group can transmit a useful convention to newcomers.

## Reproduce the pilot

From the repository root in MATLAB, run

```matlab
cd experiments/six-lights
demoResults = six_lights('demo');
```

The published results come from the Python reference implementation. The MATLAB port includes checkpoint comparisons and awaits execution in MATLAB.

To verify the data and reproduce the Python runs in a temporary directory, use Python 3.12 in a fresh environment.

```sh
python -m pip install -r requirements.txt
python experiments/six-lights/reproduce.py
```

- [Six Lights model, controls and data dictionary](experiments/six-lights/README.md)
- [MATLAB implementation](experiments/six-lights/six_lights.m) and [Python reference](experiments/six-lights/reference.py)
- [Research question, mathematical argument and related work](docs/research.md)
- [Long-run measurements](experiments/six-lights/long.csv) and [final plans](experiments/six-lights/long_plans.csv)

The pilot counts stored light values. It leaves the cost of learning and remembering the plans themselves unmeasured. The results concern this model and do not establish a cognitive threshold for human institutions.
