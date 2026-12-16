#!/bin/bash
# Rerun of Astra's own scripts, unmodified copies, in a scratch directory.
set -x
export ARCHIVE=$HOME/repos/ro FALCON_PY=$HOME/repos/falcon.py
python3 search.py > search.out 2>&1
python3 example.py > example.out 2>&1
python3 norm_fixture.py > norm_fixture.out 2>&1
python3 small.py > small.out 2>&1
python3 lift.py > results.jsonl 2> lift.err
python3 report.py > report.out 2>&1
export PYTHONPATH="$ARCHIVE/puncture/burn/ibe/extract:$FALCON_PY" OPENBLAS_NUM_THREADS=1 KEYDIR2048="$(mktemp -d)" P2_VERIFY=1
Q2048=16760833 python3 crosscheck.py > crosscheck.out 2>&1
SETUP_N=2048 Q2048=16760833 python3 setup_check.py > setup_16760833.out 2>&1
SETUP_N=2048 Q2048=8380417 python3 setup_check.py > setup_8380417.out 2>&1
echo DONE
