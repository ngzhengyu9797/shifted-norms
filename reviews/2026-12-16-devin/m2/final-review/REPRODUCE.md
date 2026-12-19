# Reproducing the M2 review

Layout of the ZIP:

- `M2_FINAL_REPORT.md` — consolidated report (first pass and reading log appended verbatim).
- `first-pass/` — frozen first pass: FIRST_PASS.md, READING_LOG.md, SOURCES.md, scripts, outputs, SHA256SUMS, SOURCE_SHA256SUMS. Do not edit; `sha256sum -c SHA256SUMS` inside it must pass.
- `second-pass/scripts`, `second-pass/outputs` — reviewer's second-pass checks.
- `second-pass/supplied/research` — the research directory at c076e5d, as audited.
- `second-pass/*replay*` — regenerated solver logs (check_shifts, full adjugates, twelve pinned solves).
- `sources/` — brief, baseline snapshot at 9917e68, literature URL list. Large upstream PDFs and the OpenAI checkout are referenced by pin and hash, not bundled.

Environment used: Linux, CPython 3.10, numpy 2.2.6, python-flint, sympy, mpmath, gmpy2 2.3.2, g++ (see first-pass/outputs/environment.txt). Run with assertions enabled.

First pass (from the ZIP root; `sources/baseline` must be the 9917e68 tree):

    python3 first-pass/scripts/local_check.py          # about 2 minutes
    python3 first-pass/scripts/probability_bounds.py
    python3 first-pass/scripts/height_and_haar.py
    python3 first-pass/scripts/scaled_small.py
    g++ -O3 -std=c++17 first-pass/scripts/beal_finite.cpp -o /tmp/beal && /tmp/beal

Second pass:

    python3 second-pass/scripts/refined_square_bound.py   # refined 0.2471% bound
    python3 second-pass/scripts/crosscheck_supplied.py    # several minutes; includes a heuristic model, not proof
    python3 second-pass/scripts/metric_family.py          # exploratory
    python3 second-pass/scripts/compare_evidence.py       # needs the regenerated logs in place

Supplied checks: place `research/` inside a checkout of shifted-norms at 9917e68 and follow research/local-orders/README.md and research/prior-audit/README.md. The optional pinned replay also needs pqc-research-archive at c57941c and falcon.py at 5145a81.
