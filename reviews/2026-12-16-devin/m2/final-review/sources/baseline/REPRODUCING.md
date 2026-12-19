# Reproducing the arithmetic

All paths below are relative to the repository root unless a command changes directory. Use CPython 3.12 on Linux with assertions enabled. The reference run used Python 3.12.14 and the versions in [requirements.txt](requirements.txt). Nothing in the core suite requires a GPU, a repository login or a copy of the original KEM archive.

## Three levels of checking

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python verify.py
python verify.py --extended
python verify.py --extended --fixtures
```

Each successive command includes the smaller checks. The last command can take several minutes. It reconstructs the inputs, compares all non-timing fields and leaves the archived records untouched. Use `python demo.py` for the standalone example without dependencies.

| Run | What it verifies |
|---|---|
| Default | Nine unit tests, two probability calculations, the second numerical implementation and the archived fixture summary. |
| Extended | Two independent small-degree matrix comparisons, generation of the two sparse fixtures and a replay of the shift and root checks. |
| Fixtures | Exact scaled solves, certificates, division, determinant, projection and output digests on all 103 selected pairs. |

The [GitHub Actions workflow](.github/workflows/checks.yml) runs the extended command. Its hosted execution depends on GitHub and package availability. Local verification is independent of that service.

## Record boundaries

* [ideal_norm.txt](experiments/ideals/ideal_norm.txt) records 459,186 gcd comparisons with Hermite normal form. Two all-zero inputs test the rank-zero convention. The ideal index is infinite in that case.
* [small.txt](experiments/correction/small.txt) records 55,122 comparisons of the correction criterion with a unit-ideal test. The sets overlap the index experiments, so do not add their counts.
* [positions.json](experiments/positions.json) records the positions of 12 previously identified P3 examples and 42 and 49 additional examples at the two moduli. The latter came from earlier streams through 2,048 norm passes per modulus. They differ from the separate 16-stream study. The replay verifies these selected examples and does not repeat the original selection process.
* [results.jsonl](experiments/correction/results.jsonl) contains one record per fixture. The digest covers coefficient vectors in order $f,g,F,G$, padded to 2048 and encoded row-major as signed little-endian 64-bit integers. Relative timings depend on hardware. The verification script excludes only the two CPU-time fields from equality.
* The [full-adjugate calculation](experiments/ideals/bezout.py) provides a different route for four of the 91 additional cases. Run it from the root with `python experiments/ideals/bezout.py`. Compare the four certificate digests to [bezout.txt](experiments/ideals/bezout.txt), ignoring times. The 12 original cases have a separate [P4 comparison](experiments/correction/crosscheck.txt). The remaining 87 have equation and projection checks only.
* The [prime table](experiments/bounds/prime_model.txt) gives the original estimate. The [refinement](experiments/bounds/shifts_bound.txt) narrows the tail and reports individual and combined failure bounds separately. The two scripts use different numerical implementations of the same mathematical reasoning. Neither verifies the underlying proof.

For chance of failure, read the denominator before using a number. The five-shift upper bound of 0.00002862 concerns **all** solvable pairs of units under the stated ideal law. It does not measure the fraction remaining after an initial failure, the norm filter or the certificate checks.

## Optional comparisons with the parent project

These commands require external source checkouts. The repository does not distribute the parent project's code or Falcon. Use a disposable research environment and the [revisions listed here](docs/sources.md). Set `ARCHIVE` and `FALCON_PY` to absolute paths of the checked-out source directories. The reference environment also used PyCryptodome and beartype. These optional dependencies supply the Crypto and beartype modules for Falcon.

```sh
export FALCON_PY
export PYTHONPATH="$ARCHIVE/puncture/burn/ibe/extract:$FALCON_PY"
export P2_VERIFY=1 OPENBLAS_NUM_THREADS=1
export KEYDIR2048="$(mktemp -d)"
(
  cd experiments/correction
  Q2048=16760833 python crosscheck.py
  SETUP_N=2048 Q2048=16760833 python setup_check.py
  SETUP_N=2048 Q2048=8380417 python setup_check.py
)
Q2048=16760833 python experiments/benchmarks/paired.py
Q2048=8380417 python experiments/benchmarks/paired.py
```

The setup comparison is limited to the [larger](experiments/correction/setup_16760833.txt) and [smaller](experiments/correction/setup_8380417.txt) modulus examples. The [benchmark](experiments/benchmarks/paired.py) times a fixed solve with all eleven residual checks enabled. It switches the multiplication implementation inside one Python process. Input selection, setup certification, identity extraction, storage and erasure are outside the timed region. The smaller-modulus fixture consumes two comparison vectors before proposal 101.

The [degree-2048 sharpness output](experiments/ideals/check_tight.json) comes from a separate run of `python crit.py tight 2048 12289` inside the [M1 session directory](https://github.com/ngzhengyu9797/pqc-research-archive/tree/02c5b4f5747b2a82bd7da2aa73f245803ec2524a/puncture/burn/ibe/m1/session). This takes a different checkout from the setup tests.
