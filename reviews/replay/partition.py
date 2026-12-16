"""Replay the archived 103-row comparison in a temporary directory.

Run with Python 3.10+ from any working directory. Only the temporary source copy
has its two absolute input paths redirected. No archived file is opened for writing.
"""

import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parent / "2026-12-14-devin" / "modular-correction" / "second-pass"
FROZEN_SCRIPT = "5fdfc3b203367466a8dfaed20de14f0e2244ebc8580115440b4aebc8f08ff7fd"
P4_DIGEST = "5cf285ccb384bdb0c5b1a8412537b3b1387d093669cc83b9617044bb4ba21b3e"


def checked_bytes(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"SHA-256 mismatch for {path.name}")
    return data


def main():
    source = checked_bytes(ARCHIVE / "sp_partition.py", FROZEN_SCRIPT).decode()
    summary = checked_bytes(HERE / "p4_refusals_summary.json", P4_DIGEST)
    for old, new in (
        ("/home/ubuntu/repos/astra_bundle/M1-correction/", "inputs/"),
        (
            "/home/ubuntu/repos/ro/puncture/burn/ibe/extract/p4_refusals_summary.json",
            "inputs/p4_refusals_summary.json",
        ),
    ):
        if source.count(old) != 1:
            raise ValueError("Unexpected input path in the frozen script")
        source = source.replace(old, new)

    with TemporaryDirectory(prefix="shifted-norms-") as scratch:
        work = Path(scratch)
        inputs = work / "inputs"
        inputs.mkdir()
        (work / "astra_rerun").mkdir()
        for name in ("sp_rows.jsonl", "astra_rerun/crosscheck.out"):
            shutil.copyfile(ARCHIVE / name, work / name)
        for name in ("crosscheck.txt", "prior_bezout.txt", "results_bundled.jsonl"):
            dest = "results.jsonl" if name == "results_bundled.jsonl" else name
            shutil.copyfile(ARCHIVE / "astra_rerun" / name, inputs / dest)
        (inputs / "p4_refusals_summary.json").write_bytes(summary)
        (work / "replay.py").write_text(source, encoding="utf-8")
        subprocess.run([sys.executable, "-I", "-B", "replay.py"], cwd=work, check=True)
        if (work / "sp_partition.txt").read_bytes() != (
            ARCHIVE / "sp_partition.txt"
        ).read_bytes():
            raise ValueError("Replayed report differs from the archived report")
    print("Exact match for the archived 103-row comparison.")


if __name__ == "__main__":
    main()
