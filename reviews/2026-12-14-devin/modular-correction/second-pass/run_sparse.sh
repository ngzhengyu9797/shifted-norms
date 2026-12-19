#!/bin/bash
export ARCHIVE=$HOME/repos/ro FALCON_PY=$HOME/repos/falcon.py
export PYTHONPATH="$ARCHIVE/puncture/burn/ibe/extract:$FALCON_PY" OPENBLAS_NUM_THREADS=1 KEYDIR2048="$(mktemp -d)" P2_VERIFY=1 SETUP_N=2048
for q in 16760833 8380417; do Q2048=$q python3 sp_sparse.py > sp_sparse_q$q.log 2>&1; done
