"""Usage: python3 checks/verify_dec16.py /path/to/built/LODA-Miner-Current"""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root))
from backend import Worker

snapshot = root / 'snapshot'
revision = 'f1b383b2344ab03ae8f79f41289360a6bd4394bd'
if (snapshot / 'OEIS-PROGRAMS-REV').read_text().strip() != revision:
    raise ValueError('Unexpected program snapshot')
config = json.loads((root / 'config.example.json').read_text())
worker = Worker(dict(config, max_steps=2_000_000, timeout_seconds=20), snapshot)
programs = Path(__file__).resolve().parents[1] / 'programs'


def verify(path, offset, expected):
    code = path.read_text()
    first = worker.evaluate(code, offset, 64)
    for i in range(0, len(expected), 128):
        want = tuple(expected[i:i+128])
        result = worker.evaluate(code, offset+i, len(want))
        if getattr(result, 'values', None) != want:
            raise ValueError((path, offset+i, result, want))
    print(path.name, path.parent.name, 'PASS', len(expected), 'length', first.length,
          'steps for first 64', first.steps)


def multiplicative(n):
    out = 1
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        out *= p ** (e % p)
        p += 1
    return out*n


try:
    dp = [0]
    for n in range(1, 10001):
        dp.append(1 + min(dp[n-k] for k in (1,64,729,4096) if k <= n))
    verify(programs/'review/A374012.asm', 1, dp[1:])
    bits = [(x & -x)-1 for x in range(1,65537)]
    verify(programs/'miner/A135481.asm', 0, bits)
    for uid, offset, want in [('135481', 0, bits),
                              ('327938', 1, [multiplicative(n) for n in range(1,20001)])]:
        verify(snapshot/'oeis'/uid[:3]/f'A{uid}.asm', offset, want[:64])
        verify(programs/'review'/f'A{uid}.asm', offset, want)
finally:
    worker.close()
