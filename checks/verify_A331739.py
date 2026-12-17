"""Run with python3 checks/verify_A331739.py /path/to/LODA-Miner-Current"""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root))
from backend import Worker

snapshot = root / "snapshot"
if (snapshot / "OEIS-PROGRAMS-REV").read_text().strip() != "f1b383b2344ab03ae8f79f41289360a6bd4394bd":
    raise ValueError("Unexpected snapshot")
codes = {
    "reference": (snapshot / "oeis/331/A331739.asm").read_text(),
    "miner": "#offset 1\nsub $1,$1\nadd $1,$0\ndir $1,2\nsub $0,$1\n",
    "review": (Path(__file__).resolve().parents[1] / "programs/review/A331739.asm").read_text(),
}
worker = Worker(json.loads((root / "config.example.json").read_text()), snapshot)
try:
    for label, code in codes.items():
        def check(start, count):
            r = worker.evaluate(code, start, count)
            expected = tuple(n - n // (n & -n) for n in range(start, start + count))
            if getattr(r, "values", None) != expected:
                raise ValueError((label, start, r))
            return r

        prefix = check(1, 64)
        for start in range(1, 65537, 128):
            check(start, 128)
        for k in range(17, 24):
            check(2**k - 1, 3)
        print(label, "PASS 65536 + 21 inputs, length", prefix.length, "first 64 steps", prefix.steps)
finally:
    worker.close()
