"""Run with a built LODA-Miner 3.2 checkout and its pinned snapshot."""
from pathlib import Path
import json
import sys

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root))
from backend import Worker

snapshot = root / "snapshot"
if (snapshot / "OEIS-PROGRAMS-REV").read_text().strip() != "f1b383b2344ab03ae8f79f41289360a6bd4394bd":
    raise ValueError("Unexpected reference snapshot")
cfg = json.loads((root / "config.example.json").read_text())
worker = Worker(dict(cfg, max_steps=2000000, timeout_seconds=15), snapshot)
folder = Path(__file__).resolve().parents[1] / "programs/review"


def target(uid, n):
    if uid == "A060904":
        power = 1
        while n % (5 * power) == 0:
            power *= 5
        return power
    result = 1
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        result *= p ** min(e, p)
        p += 1
    return result * n


def check(uid, code, start, count):
    # The worker caps the starting input at 10 million.
    shift = max(0, start - 10000000)
    if shift:
        code = code.replace("#offset 1\n", f"#offset 1\nadd $0,{shift}\n", 1)
    r = worker.evaluate(code, start - shift, count)
    want = tuple(target(uid, n) for n in range(start, start + count))
    if getattr(r, "values", None) != want:
        raise ValueError((uid, start, r, want))
    return r.steps


try:
    for name in ("A060904", "A377518", "A377518-seq"):
        uid = name[:7]
        ref = snapshot / "oeis" / uid[1:4] / (uid + ".asm")
        code = (folder / (name + ".asm")).read_text()
        before = check(uid, ref.read_text(), 1, 64)
        after = check(uid, code, 1, 64)
        for start in range(1, 20001, 200):
            check(uid, code, start, 200)
        for n in (2**20, 3**14, 5**10, 7**8, 4 * 81 * 15625, 8 * 81 * 15625):
            check(uid, code, n, 1)
        print(name, "PASS 20000 + 6 inputs, first 64 steps", before, after)
finally:
    worker.close()
