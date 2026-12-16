"""python3 checks/verify_A248106.py /path/to/loda"""
from fractions import Fraction
from math import factorial
from pathlib import Path
import subprocess
import sys
import tempfile

path = Path(__file__).resolve().parents[1] / 'programs/review/A248106.asm'
code = path.read_text()
def run(file, count, *args):
    result = subprocess.check_output([sys.argv[1], 'eval', str(file), '-t', str(count), *args])
    data = list(map(int, result.strip().split(b',')))
    if len(data) != count:
        raise ValueError('short output')
    return data

# Independent rational bounds on e^2 and exact integer powers.
lo = sum(Fraction(2**i, factorial(i)) for i in range(61))
hi = lo + 2 * Fraction(2**61, factorial(61))
def check(n, k):
    if k < 3:
        raise ValueError((n,k))
    for j, passes in ((k-1,False),(k,True)):
        num = (j+1)**j * n*n - (j-1)**j
        den = (j-1)**j * n*n
        bound = lo if passes else hi
        diff = num * bound.denominator - den * bound.numerator
        if not (diff < 0 if passes else diff > 0):
            raise ValueError((n,k,j,diff))

values = run(path, 1000)
for n,k in enumerate(values, 1):
    check(n,k)
print('PASS 1..1000, a(82) =', values[81], 'first 64 steps',sum(run(path,64,'-s')))
with tempfile.TemporaryDirectory() as tmp:
    test = Path(tmp)/'test.asm'
    # Start at 16 bits to force precision refinement.
    test.write_text(code.replace('mov $4,32','mov $4,8'))
    if run(test,100) != values[:100]:
        raise ValueError('retry mismatch')
    print('PASS low initial precision, first 100')
    for n in (15625, 32768):
        test.write_text(code.replace('#offset 1', f'#offset 1\nadd $0,{n-1}'))
        k = run(test,1)[0]
        check(n,k)
        print('PASS',n,k)
