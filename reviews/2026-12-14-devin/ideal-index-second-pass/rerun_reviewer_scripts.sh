#!/bin/bash
# reruns of the reviewer's scripts in a working copy; outputs to rerun_*.out
run(){ n=$1; shift; ( /usr/bin/time -f "wall %e s" "$@" ) > rerun_$n.out 2> rerun_$n.err; echo "$n exit $?" >> rerun_status.txt; }
: > rerun_status.txt
run shifts_bound python3 shifts_bound.py
cp shifts_bound.txt shifts_bound.orig.txt; cp rerun_shifts_bound.out shifts_bound.txt
run independent_count python3 independent_count.py
cp shifts_bound.orig.txt shifts_bound.txt
run independent_count_vs_orig python3 independent_count.py
run ideal_norm python3 ideal_norm.py
run statistics_check python3 statistics_check.py
run corrected_model python3 corrected_model.py
cc -O3 -std=c99 -fPIC -shared roots.c -o roots.so
run replay python3 replay.py
run shear_test python3 shear_test.py
run bezout python3 bezout.py
echo done >> rerun_status.txt
