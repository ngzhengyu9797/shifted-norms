#!/bin/bash
# archive-dependent part of Astra's README commands (first attempt in run.sh failed: pycryptodome was missing)
set -x
export ARCHIVE=$HOME/repos/ro FALCON_PY=$HOME/repos/falcon.py
export PYTHONPATH="$ARCHIVE/puncture/burn/ibe/extract:$FALCON_PY" OPENBLAS_NUM_THREADS=1 KEYDIR2048="$(mktemp -d)" P2_VERIFY=1
Q2048=16760833 python3 crosscheck.py > crosscheck.out 2>&1
SETUP_N=2048 Q2048=16760833 python3 setup_check.py > setup_16760833.out 2>&1
SETUP_N=2048 Q2048=8380417 python3 setup_check.py > setup_8380417.out 2>&1
echo DONE
