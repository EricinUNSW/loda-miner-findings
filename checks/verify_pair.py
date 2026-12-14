"""Independent arithmetic checks. Python 3.10+, no LODA runtime required."""
from math import isqrt

def check():
    x = int(format(81, 'b'))
    assert x == 3 * 336667
    assert all(336667 % d for d in range(2, isqrt(336667)+1))
    print('A077806(81):', x, '= 3 * 336667')
    # Floor of 8*sqrt(2-sqrt(2))*10^999 by exact integer bounds.
    k = 64 * 10**1998
    digits = str(isqrt(2*k - isqrt(2*k*k) - 1))
    assert len(digits) == 1000
    for n, digit in enumerate(digits, 1):
        a = b = c = d = 0
        for i in range(4*n, 0, -1):
            a -= i
            c = abs(c) % abs(a)
            a += d
            b += a
            c += 2*b
            d += c
        got = (2*abs(a) // (abs(b)//(4*10**(n-1)))) % 10
        assert got == int(digit), (n, got, digit)
    print('A365164: translated recurrence matches digits 1..1000')

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    check()
