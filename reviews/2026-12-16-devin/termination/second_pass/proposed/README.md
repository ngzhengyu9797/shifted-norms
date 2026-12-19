# Earlier mathematical review and public reruns

These AI-assisted notes are proposals for independent review. They predate the local-orders experiment. The results do not authorize any protocol or generator change.

## Questions and findings

* [The fixed shift list](shift-sets.md). Determine whether the number of residue classes at each prime characterizes exactly which integer lists recover the ideal index. The example in degree four tests a nonsplit prime.
* [Scaled solver termination](termination.md). The exact algorithm performs one rounding on each ascent. The proof includes a bit-length estimate for exposed coefficients. Library scratch space and practical running time remain separate.
* [Two-sided short-shift bounds](bounds.md). The proposed intervals concern ideal rounded Gaussians before the Gram–Schmidt test. See [the numerical endpoints](intervals.txt). The denominator is the set of solvable pairs of units modulo $q$.
* [Related work](citation-draft.md). The cited anonymous manuscript contains closely related monomial and CRT results. The comparison makes no determination of priority.

## Selected examples

The [103 positions](../../experiments/positions.json) all have a usable individual shear among the two signs. Four gain an additional usable plus sign when testing against the scalar gcd instead of the entire norm of $g$. None of these 103 needs a combined three-shift certificate if both signs are available. The two sparse constructed examples have a different role. Their individual gcds at shifts $0,1,-1,2$ are $503369729,12289,40961,1$. See [the sign checks](check_shifts.txt).

The [12 recorded shifted solves](pinned_replay.jsonl) use the original integer Karatsuba multiplication inside the exact tower. Out of the twelve, four needed the negative shift. Each successful solve checked eleven reductions, then a twelfth after undoing the shear. The output field was relabelled checked_reductions for clarity. FLINT handles the public input and digest helpers. The [four full-adjugate runs](full_adjugates.txt) use the archive's separate Bézout script. Both routes matched the archived correction digests. This is limited reproducibility evidence on selected public inputs.

## Run the checks

Run inside this directory with assertions enabled. The interval, sanity and log checks require Python 3.12 and the source tree. The sign check and optional full replays use the versions in [requirements.txt](../../requirements.txt).

    export PYTHONPATH="$PWD/../../experiments/bounds:$PWD/../../experiments/correction"
    python3 -B intervals.py | diff -u intervals.txt -
    python3 -B sanity.py | diff -u sanity.txt -
    python3 -B verify_replays.py | diff -u verify_replays.txt -
    python3 -B check_shifts.py | diff -u check_shifts.txt -

The last command regenerates shift_data.json. The first three commands do not regenerate the full solver logs.

## Optional full replays

Use a disposable copy to avoid changing the recorded timings. The original multiplier replay additionally requires the [parent archive at c57941c](https://github.com/ngzhengyu9797/pqc-research-archive/tree/c57941ccc246366fd79222036d00f674723c58af) and [Falcon Python at 5145a81](https://github.com/tprest/falcon.py/tree/5145a818c9512b4a443507d3375e75dae3076af6). Set ARCHIVE and FALCON_PY to their respective absolute paths. Follow [the repository reproduction guide](../../REPRODUCING.md) for dependencies, including PyCryptodome and beartype. Start with the PYTHONPATH above.

    python3 -B ../../experiments/ideals/bezout.py > full_adjugates.txt
    export FALCON_PY
    export PYTHONPATH="$PYTHONPATH:$ARCHIVE/puncture/burn/ibe/extract:$FALCON_PY"
    export KEYDIR2048="$(mktemp -d)"
    export P2_VERIFY=1 OPENBLAS_NUM_THREADS=1 Q2048=16760833
    python3 -B pinned_replay.py > pinned_replay.jsonl
    python3 -B verify_replays.py

The replay script checks Git blob identities for the arithmetic sources. The verification script compares the regenerated digests and signs with the records. Neither reruns setup certification.
