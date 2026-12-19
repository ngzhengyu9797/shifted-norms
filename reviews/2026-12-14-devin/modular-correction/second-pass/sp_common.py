"""Second-pass helpers.  Imports the FROZEN first-pass qdlib.py read-only (sha256 asserted) and Astra's lift.py
from the verified bundle (sha256 asserted).  Nothing in either directory is written."""
import sys, os, hashlib, json
FROZEN = os.path.expanduser("~/repos/qd_first_pass"); BUNDLE = os.path.expanduser("~/repos/astra_bundle/M1-correction")
def sha_file(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
assert sha_file(FROZEN + "/qdlib.py") == "2922009f702d6c6e3833bd07110f056f95e209a2ad7fc8fda0908c2b1b2bd9a8"
_sums = dict(l.split()[::-1] for l in open(BUNDLE + "/SHA256SUMS").read().splitlines() if l.strip())
assert sha_file(BUNDLE + "/lift.py") == _sums["lift.py"]
sys.path.insert(0, FROZEN); sys.path.insert(0, BUNDLE)
import qdlib
import numpy as np
def digest(*polys):
    """Astra's digest format (README): sha256 of the row-major '<i8' array of the given length-N rows."""
    return hashlib.sha256(np.array([list(map(int, p)) for p in polys], dtype="<i8").tobytes()).hexdigest()
def tolist(p, n):
    v = [int(x) for x in p.coeffs()]; return v + [0] * (n - len(v))
def versions():
    import platform, gmpy2, flint, numpy
    return {"python": platform.python_version(), "gmpy2": gmpy2.version(), "gmp": gmpy2.mp_version(), "numpy": numpy.__version__,
            "python-flint": flint.__version__, "qdlib sha256": sha_file(FROZEN + "/qdlib.py"), "lift.py sha256": sha_file(BUNDLE + "/lift.py")}
