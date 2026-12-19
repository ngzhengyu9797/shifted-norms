# Commands (first pass)

Repository (read only, detached; nothing committed, pushed or tagged):

    git -C shifted-norms checkout --detach 9917e68d0697fbd77746a21d2d7c385cca7d7511
    cat docs/short-shifts.md docs/math-note.md docs/sources.md
    sed -n '1,260p' experiments/bounds/shifts_bound.py
    git -C shifted-norms status --porcelain     # empty

Computation (Python 3.10.12, standard library only, separate directory):

    python3 calculate.py > run.log 2>&1
    python3 write_report.py
    sha256sum <payload files> > SHA256SUMS
