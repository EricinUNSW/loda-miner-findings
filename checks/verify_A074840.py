"""Usage: python3 checks/verify_A074840.py /path/to/loda /path/to/reference.asm"""
import subprocess
import sys
from pathlib import Path

loda, ref = sys.argv[1:]
candidate = Path(__file__).resolve().parents[1] / 'programs/review/A074840.asm'
count = 100000
a = 0
expected = []
for n in range(1, count + 1):
    expected.append(a)
    if (a + 1)**2 < 2 * (n - a)**2:
        a += 1

def evaluate(path, *flags):
    data = subprocess.check_output([loda, 'eval', str(path), '-t', str(count), *flags])
    return list(map(int, data.strip().split(b',')))

for path in (ref, candidate):
    values = evaluate(path)
    steps = evaluate(path, '-s')
    if len(values) != count or len(steps) != count:
        raise ValueError('Incomplete native output')
    for n, (v, want) in enumerate(zip(values, expected), 1):
        if v != want:
            raise ValueError((path, n, v, want))
    print(path, 'PASS', count, 'a(99)', values[98], 'steps (64, all)', sum(steps[:64]), sum(steps))
print('First rational mismatch:', next(n for n, v in enumerate(expected, 1) if 75*n//128 != v))
