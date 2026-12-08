# Verified LODA optimizations

Both programs were derived from candidates discovered by the local LODA miner and then simplified. Each matches the first 600 terms of the loda-cpp evaluation of its upstream reference, including the declared offset. The arguments below establish correctness over the sequence domains.

## A285326

The [three-instruction program](A285326.asm) replaces the [nine-instruction reference](https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/285/A285326.asm). Starting from zero, register 1 becomes −n. For n > 0 the bitwise AND of n and −n isolates the least significant set bit. The final subtraction adds n. For n = 0 the result is 0.

## A295297

The [nine-instruction program](A295297.asm) replaces the [40-instruction reference](https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/295/A295297.asm). For n ≥ 1, write n = 2^e m with m odd. Only odd divisors contribute to the parity of the divisor sum, and these are precisely the divisors of m. Pairing divisors d and m/d shows the divisor sum is odd exactly when m is a square. The program computes this indicator with an integer square root and equality test, then adds the binary digit sum and reduces modulo two.

Both optimizations apply established mathematical identities.
