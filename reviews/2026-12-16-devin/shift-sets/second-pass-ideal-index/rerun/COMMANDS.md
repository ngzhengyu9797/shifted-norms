# Rerun commands (second pass)

Tree: `git archive 6aa893bb1cfba27f551c771a3040da18bec9e623 | tar -x -C rerun/tree` (a copy outside the repository; the checkout itself was not written to).
Environment: CPython 3.10.12, python-flint 0.9.0, gmpy2 2.3.2, numpy 2.2.6, sympy 1.14.0, cypari2 2.2.0.
The README pins CPython 3.12 and numpy 2.3.5; those two differ here.

    cd rerun/tree/research/prior-audit
    export PYTHONPATH="$PWD/../../experiments/bounds:$PWD/../../experiments/correction"
    python3 -B sanity.py       > sanity.rerun.txt        # assertions enabled
    python3 -B check_shifts.py > check_shifts.rerun.txt  # also rewrites shift_data.json in the copy
    diff -u sanity.txt sanity.rerun.txt               # empty
    diff -u check_shifts.txt check_shifts.rerun.txt   # empty
    cmp shift_data.json <recorded copy>               # identical

Own checks (first-pass library, copied unchanged):

    SYMPY_GROUND_TYPES=python python3 audit_example.py > out_audit_example.txt
    SYMPY_GROUND_TYPES=python python3 audit_checks.py  > out_audit_checks.txt

`SYMPY_GROUND_TYPES=python` is needed because python-flint, once installed, makes sympy 1.14 fail when sorting modular factors.
The extracted tree and the manuscript PDF are not in the ZIP; the PDF's SHA-256 and an excerpt of Appendix A are in `lit/`.
