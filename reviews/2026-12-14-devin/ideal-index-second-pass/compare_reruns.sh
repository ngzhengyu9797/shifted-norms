#!/bin/bash
# SECOND PASS: compare reruns (in ../rerun, a working copy of the bundle) with the bundle's recorded outputs.
# usage: bash compare_reruns.sh   (run from new/, after rerun_reviewer_scripts.sh has been run inside ../rerun)
R=../rerun; B=../review/M1-follow-up
strip(){ grep -v '^wall' "$1"; }
cmp1(){ if diff -q <(strip $R/rerun_$1.out) $B/$2 >/dev/null; then echo "$1: IDENTICAL to $2"; else echo "$1: DIFFERENT from $2: $(diff <(strip $R/rerun_$1.out) $B/$2 | grep -c '^<') of $(wc -l < $B/$2) lines differ"; fi; }
cmp1 shifts_bound shifts_bound.txt
cmp1 independent_count independent_count.txt
cmp1 independent_count_vs_orig independent_count.txt
cmp1 ideal_norm ideal_norm.txt
cmp1 statistics_check statistics_check.txt
diff <(strip $R/rerun_statistics_check.out) $B/statistics_check.txt
python3 - <<'PY'
import json
a=json.load(open('../review/M1-follow-up/fixed.json')); b=json.loads(open('../rerun/rerun_corrected_model.out').read().rsplit('wall',1)[0])
d=[]
def c(x,y,p=''):
    if isinstance(x,dict):
        for k in sorted(set(x)|set(y)):
            if k not in x or k not in y: d.append(p+'/'+k+' (missing)')
            else: c(x[k],y[k],p+'/'+k)
    elif isinstance(x,list) and isinstance(y,list) and len(x)==len(y):
        for i,(u,v) in enumerate(zip(x,y)): c(u,v,p+'[%d]'%i)
    elif x!=y: d.append(p)
c(a,b); print('corrected_model: JSON fields differing from fixed.json:',d)
PY
t(){ sed -E 's/ sec [0-9.]+$//; s/ seconds [0-9.]+$//' "$1"; }
if diff -q <(strip $R/rerun_replay.out | t /dev/stdin | sort) <(t $B/replayed.txt | sort) >/dev/null; then echo "replay: IDENTICAL to replayed.txt after sorting lines and dropping the trailing elapsed seconds ($(wc -l < $B/replayed.txt) lines)"; else echo "replay: DIFFERENT"; fi
echo "shear_test: lines differing from shear_test.txt:"; diff <(strip $R/rerun_shear_test.out) $B/shear_test.txt
if diff -q <(strip $R/rerun_bezout.out | t /dev/stdin) <(t $B/bezout.txt) >/dev/null; then echo "bezout: IDENTICAL to bezout.txt after dropping trailing seconds"; else echo "bezout: DIFFERENT"; diff <(strip $R/rerun_bezout.out | t /dev/stdin) <(t $B/bezout.txt); fi
echo "wall times:"; grep -H '^wall' $R/rerun_*.out | sed 's|.*/rerun_||'
echo "exit codes:"; cat $R/rerun_status.txt
