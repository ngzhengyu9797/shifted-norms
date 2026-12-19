"""Check published numerical tables and selected public fixtures without overwriting them."""

import argparse
from difflib import unified_diff
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent / "experiments"


def run(directory, name):
    folder = ROOT / directory
    print("Running", name, flush=True)
    return subprocess.run(
        [sys.executable, "-B", name + ".py"],
        cwd=folder,
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    ).stdout


def compare(directory, name, output=None):
    expected = (ROOT / directory / ((output or name) + ".txt")).read_text()
    actual = run(directory, name)
    if actual != expected:
        diff = unified_diff(
            expected.splitlines(),
            actual.splitlines(),
            fromfile="recorded",
            tofile="new",
            lineterm="",
        )
        raise AssertionError("\n".join(diff))


def fixture_check():
    new = run("correction", "lift")
    saved = (ROOT / "correction/results.jsonl").read_text()

    def stable(text):
        rows = list(map(json.loads, text.splitlines()))
        if len(rows) != 103:
            raise AssertionError("Expected 103 records")
        for row in rows:
            del row["scaled_cpu"], row["correction_cpu"]
        return rows

    for j, (a, b) in enumerate(zip(stable(saved), stable(new)), 1):
        if a != b:
            raise AssertionError(f"Fixture {j} differs from the original")
    print("Matched all 103 records, excluding timing fields")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for these checks")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "--extended",
        action="store_true",
        help="Include Hermite form comparisons and shear checks",
    )
    cli.add_argument(
        "--fixtures",
        action="store_true",
        help="Also reconstruct all 103 degree-2048 fixtures (several minutes)",
    )
    args = cli.parse_args()
    subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=ROOT.parent,
        check=True,
    )
    compare("bounds", "prime_model")
    compare("bounds", "shifts_bound")
    compare("bounds", "independent_count")
    compare("correction", "report", "stats")
    if args.extended:
        compare("ideals", "ideal_norm")
        compare("correction", "small")
        compare("correction", "norm_fixture")
        compare("ideals", "shear_test")
    if args.fixtures:
        fixture_check()
    print("All requested checks passed.")


if __name__ == "__main__":
    main()
