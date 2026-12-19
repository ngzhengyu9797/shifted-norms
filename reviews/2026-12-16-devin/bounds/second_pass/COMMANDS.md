Second-pass commands (run 16 Dec 2026, Python 3.10.12, standard library only)

    git -C /home/ubuntu/repos/shifted-norms checkout --detach 6aa893bb1cfba27f551c771a3040da18bec9e623
    cd research/prior-audit; export PYTHONPATH="$PWD/../../experiments/bounds:$PWD/../../experiments/correction"
    python3 -B intervals.py > <bundle>/intervals_rerun.txt; python3 -B sanity.py > <bundle>/sanity_rerun.txt
    diff intervals_rerun.txt intervals.txt; diff sanity_rerun.txt sanity.txt     # both empty
    cp bounds.md intervals.py intervals.txt shifts_bound.py prime_model.py -> <bundle>/inputs/ (unmodified copies)
    cp first-pass results.json, split_primes.txt -> <bundle>/inputs/first_*.{json,txt}
    python3 -B audit.py > audit.log; python3 -B sanity2.py > sanity2.log; python3 -B check_tails.py > check_tails.log
    python3 write_report.py
    (cd first-pass dir; sha256sum -c SHA256SUMS) > first_pass_unchanged_{before,after}.txt
    git -C /home/ubuntu/repos/shifted-norms status --porcelain   # empty
Files read at 6aa893b: see SECOND_PASS.md header. termination.md and shift-sets.md were not opened.
