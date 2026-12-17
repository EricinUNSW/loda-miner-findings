"""python3 checks/verify_power_divisors.py /path/to/LODA-Miner-Current"""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root))
from backend import Worker

snapshot = root / 'snapshot'
if (snapshot / 'OEIS-PROGRAMS-REV').read_text().strip() != 'f1b383b2344ab03ae8f79f41289360a6bd4394bd':
    raise ValueError('Unexpected reference snapshot')
worker = Worker(json.loads((root / 'config.example.json').read_text()), snapshot)
review = Path(__file__).resolve().parents[1] / 'programs/review'
ids = {2:'006519', 3:'038500', 4:'234957', 5:'060904', 6:'234959',
       7:'268354', 8:'268355', 9:'264981', 11:'268357'}


def template(b):
    return f'#offset 1\nmov $1,$0\ndir $1,{b}\ndiv $0,$1\n'


def check(code, start, size, powers):
    values = tuple(max(p for p in powers if n % p == 0)
                   for n in range(start, start+size))
    r = worker.evaluate(code, start, size)
    if getattr(r, 'values', None) != values:
        raise ValueError((start, size, r))
    return r.steps


total = 0
try:
    for b in range(2, 33):
        powers = [1]
        while powers[-1]*b < 10_000_000:
            powers.append(powers[-1]*b)
        code = template(b)
        if b in (3, 5):
            code = (review / f'A{ids[b]}.asm').read_text()
        if b in ids:
            uid = ids[b]
            ref = (snapshot/'oeis'/uid[:3]/f'A{uid}.asm').read_text()
            print(b, uid, check(ref, 1, 64, powers), check(code, 1, 64, powers))
        for start in range(1, 4097, 128):
            check(code, start, 128, powers)
            total += 128
        for p in powers:
            if p > 4096:
                check(code, p-1, 3, powers)
                total += 3
    print('PASS', total, 'template evaluations')
finally:
    worker.close()
