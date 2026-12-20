# Six lights | A first experiment in shared memory

## Start here

Unzip this folder, open it in MATLAB and run the following commands separately.

    demoResults = six_lights('demo');
    mainResults = six_lights('full');
    longResults = six_lights('long');

The demo uses 16 populations. Full uses 128 and compares each checkpoint with checkpoints.csv. Long checks long.csv. Keep those files next to six_lights.m. Outputs matlab_demo.csv, matlab_full.csv and matlab_long.csv are overwritten on rerun. The code uses modern base MATLAB with implicit expansion and strings. MATLAB was unavailable during development. The supplied results come from the executed Python reference. The MATLAB checks are included for cross-language verification and have not yet run.

## What is being learned?

Six lamps display fresh independent fair bits each trial. All six agents see the display before blackout. Each must answer three questions after blackout. A private slot copies one lamp value. The two unlabeled public slots each hold one bit. An agent may stay silent or copy any one lamp into either public slot. Simultaneous writes to the same slot leave it blank, even if the values agree. A blank gives a fair guess. Both public and private values reset each trial. The durable part is the agents' learned behavior.

Each agent has a plan with up to three private lamp selections, one writing choice and three read addresses. It may read the same address multiple times, read its own writing or use someone else's. No designated writers, dictionary, teaching or collective score. Allowed strategies are deliberately narrow. Agents cannot encode combinations of lamps, negotiate or remember earlier displays. Lookup addresses and the plan itself have no storage cost. Only retained task bits count against the budget. Zero slots means no private lamp values, not zero cognition.

Network 0 consists of two teams. Agents 1–3 need lights 123, agents 4–6 need 456. Network 1 is a ring with demands 123, 234, 345, 456, 561, 612. Every lamp is requested three times, and board access is identical. This changes the overlap of information needs, not communication access. There is no requirement that any agent depend on another to receive a reward.

One update opportunity picks one agent uniformly. Draw a new random candidate plan. Pick two active fields with replacement and substitute those fields from the candidate. The agent accepts if its own expected score increases and tosses a fair coin on ties. Other agents can lose from the change. Reward = expected correct answers minus 0.02 for writing, including failed attempts. Each correctly routed bit produces one correct response. Any unrelated bit or a guess averages one half. The exact expectation replaces noisy trial feedback. This is an optimistic learning assumption. A step is an opportunity for one agent, not a generation.

## Reading the experiment

The model supplies storage and the ability to copy. What can emerge is the choice of what to remember privately, who writes, what a slot represents, and who relies on it. A public bit used only by its writer is extra storage. A public bit used correctly by another person is evidence of cross-agent use. Successful recall does not establish a human institution.

For m private slots, at most 6m questions can be matched privately and each shared lamp can satisfy at most three further questions. The ceiling is min(18,6m+6) matched requests. Both layouts attain it for m=0,1,2,3. For m=2 a perfect group must publish two lamps whose requester sets are disjoint and cover the population. The teams have nine possible unordered pairs, one from each triple. The ring has three opposite pairs, 14, 25 or 36. This counts lamp pairs, not distinct behavioral plans or probabilities of finding them. A private-only agent needs three slots for perfect performance under these copy rules.

At m=2 a perfect arrangement has exactly two writers and six correct public reads. At least four of these reads depend on another agent. The full pilot's perfect endpoints all had exactly four cross-agent reads. Removing both public slots from such an arrangement reduces expected correct answers from 18 to 15. Each writer can benefit privately from recording its own answer while helping others incidentally. Cooperation is not required as an explicit objective.

## Results and limitations

Cold starts were random. Both layouts used the same random numbers within replicate. Results are exploratory. The longer runs were added after seeing the short runs, and their first 720 steps reproduce the shorter trajectories. Do not pool those steps as independent evidence.

| Layout | Perfect after 720 | Perfect after 7200 | Mean expected accuracy after 7200 | Privately trained accuracy after 7200 |
|---|---:|---:|---:|---:|
| Two teams | 0/128 | 71/128 | 95.64% | 83.33% |
| Ring | 0/128 | 24/128 | 94.77% | 83.33% |

At the final checkpoint 14 matched replicates solved both, 57 only teams, 10 only ring and 47 neither. Two further exploratory batches produced 67 versus 26, and 66 versus 16 successes out of 128 each. The last also relabeled lights, agents and recall order. The contrast is strong for exact completion, modest for mean accuracy. Feasible pair count is a candidate explanation. Overlap and connectedness also differ. A discriminating follow-up should compare multiple layouts with the same number of valid pairs and different overlap patterns.

A seeded control assigns writers 1 and 4 to lamps 1 and 4 with compatible readers. All 128 replicates per layout retained perfection at sampled checkpoints without turnover. This is largely mechanical. Writers would lose a required bit by stopping, and two field changes cannot freely rearrange a perfect coding scheme. With one random replacement every 120 updates in cyclic order, zero of 128 per layout were perfect at the final checkpoint. This is severe disruption with no teaching. It does not establish inability to maintain a convention more generally.

The same two-bit budget supports both formation and operation. No hard cognitive separation follows. No record persists outside the learned plans. The next test of maintenance should replace one agent and allow recovery at several intervals, comparing inherited rules, unrelated rules of equal size, and untrained replacements. Count rule complexity and training costs before claiming a net reduction in cognition.

## Data and reproduction

- checkpoints.csv and plans.csv cover m=0 through 3. Formation is the initial 720 updates. Inherited continues the same agents for another 720. Restart uses the original initial plans and second tape. Turnover continues with replacements. Inherited is continued learning, not transmission to a new generation.
- long.csv covers m=2. Cold and seeded are random and constructed starts. Seeded_turnover begins perfect. Private keeps writing disabled while matching update opportunities. Replacement consumes that step. Measurements occur before each replacement and after the last step.
- matched, private_only and swapped count correctly routed questions out of 18 under normal access, immediate erasure or reversal of the two public values. Convert any count k to expected accuracy by 0.5+k/36. Erasure is an immediate intervention on unchanged readers. Private in long.csv is a separately trained baseline. Cross_agent counts correct reads of another person's public bit. Writers counts attempts and usable counts slots with exactly one writer.
- plans.csv and long_plans.csv use 1-based lamp and agent numbers. Ignore private fields past m. Write 1 means silence, 2–7 copy lamps 1–6 to the first public slot and 8–13 to the second. Read addresses 1 through m index private slots, followed by the two public slots.
- With Python, NumPy, pandas and matplotlib, run reference.py, stress.py, verify.py, robustness.py and figure.py in that order. They regenerate the supplied CSVs and figure. Verify enumerates all 64 displays independently for all 256 final cold-start plans and checks the long trajectories. Robustness uses fresh seeds. All streams are deterministic Park–Miller draws. Default seed 12091. The reference and MATLAB scripts share the same tape order.
