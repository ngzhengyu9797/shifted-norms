#!/usr/bin/env bash
# Reproduce every output file.  Python 3.10, sympy 1.14.0, cypari2 2.2.0 (PARI/GP).
set -e
export PYTHONWARNINGS=ignore
python3 check_g.py        > out_check_g.txt
python3 examples.py       > out_examples.txt
python3 exhaustive.py N2  > out_exh_N2.txt
python3 exhaustive.py N4a > out_exh_N4a.txt
python3 exhaustive.py N4b > out_exh_N4b.txt      # ~390k pairs, several minutes
python3 random_highN.py   > out_random_highN.txt
python3 probes_poly.py    > out_probes_poly.txt
python3 adversarial.py    > out_adversarial.txt  # writes out_adversarial.json; ~20 min
