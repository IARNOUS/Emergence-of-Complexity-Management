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
