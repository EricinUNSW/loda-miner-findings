# loda-miner-findings
LODA finding little asms

## December 2026 · reviewed candidates

| Program | Finding | Recorded prefix steps (snapshot → candidate) |
| --- | --- | ---: |
| [A077806](programs/A077806.asm) | Correction to the sampled reference | 25,278 → 17,848 |
| [A365164](programs/A365164.asm) | Reduced precision margin, finite verification only | 112,832 → 84,608 |

[LODA Programs snapshot](https://github.com/loda-lang/loda-programs/tree/f1b383b2344ab03ae8f79f41289360a6bd4394bd) · [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) · OEIS revision `1adc65f9f1fda16f4c380b63a2d49e283518ee11`. Counts come from the original miner export. They measure interpreter steps, not elapsed time. Both entries lacked pinned extended files and remain separate from automatic certification.

### [A077806](https://oeis.org/A077806)

Reading binary digits as decimal preserves order and enumerates exactly the positive decimal integers over {0,1}. Thus A006530(A007088(n)) implements the definition, assuming correct dependencies and greatest prime factor of 1 defined as 1. At n=81 the decimal integer is 1010001 = 3 × 336667. The extra A327937 call in the snapshot maps 81 to 9, giving 1001 = 7 × 11 × 13 instead. The local native comparison observed 13 versus 336667. This finding concerns the pinned version only.

### [A365164](https://oeis.org/A365164)

Removing the addition of 11 before multiplication by 4 reduces the loop from 4(n+11) to 4n. The local native comparison agreed for 256 extra terms. An independent Python translation matched the first 1,000 digits (including the leading 6) of 8√(2−√2). Correctness for all positions remains open.

### Reproduce

Run [the checks](checks/verify_pair.py) with `python3 checks/verify_pair.py` from the repository root. Only the standard library is required. The script checks the factorization and primality, then derives the octagon digits using integer square roots. For k = 64 × 10^1998, the squared scaled perimeter is 2k − √(2k²). Since the radical is irrational, its ceiling is its integer square root plus one. The script does not run the native interpreter or benchmark execution.

## Deep review · December 2026

The table reports native interpreter steps for the first 64 inputs, starting at each OEIS offset. Click a step count for the exact program. Miner outputs and review-time revisions have separate provenance. The last column gives the number of independently checked terms per linked file. These are finite checks, with no priority claim or general equivalence guarantee.

| OEIS | Snapshot | Miner | Review | Terms |
|---|---:|---:|---:|---:|
| [A276234](https://oeis.org/A276234) | 13248 | — | [192](programs/review/A276234.asm) | 1024 |
| [A336651](https://oeis.org/A336651) | 11306 | [6470](programs/miner/A336651.asm) | [2974](programs/review/A336651.asm) | 4096 |
| [A290106](https://oeis.org/A290106) | 118479 | [43314](programs/miner/A290106.asm) | [28214](programs/review/A290106.asm) | 1024 |
| [A359430](https://oeis.org/A359430) | 9646 | [7598](programs/miner/A359430.asm) | [7406](programs/review/A359430.asm) | 512 |
| [A069192](https://oeis.org/A069192) | 56782 | [43342](programs/miner/A069192.asm) | — | 256 |
| [A032665](https://oeis.org/A032665) | 951396 | [795328](programs/miner/A032665.asm) | [781140](programs/review/A032665.asm) | 256 |
| [A053577](https://oeis.org/A053577) | 920829 | [724835](programs/miner/A053577.asm) | [650903](programs/review/A053577.asm) | 256 |

A276234 is a definition-based repair. Removing every factor of two fails at 512, where division by gcd(512,256) gives 2. The snapshot baseline was timed on the first 64 inputs only. A336651 and A290106 independently dropped the same Boolean conversion in divisor search. The review variants use the radical of the odd part and prime counting respectively. A069192 retains the shorter miner variant.

Run `python3 checks/verify_deep.py /path/to/built/miner` with the pinned programs snapshot. The checker raises the worker budget to 2,000,000 steps and 12 seconds per request, without modifying the miner configuration. Step counts do not measure elapsed time. See the source credits in each ASM and [the upstream license](programs/LICENSE).

## A227140 · loop elimination (2026-12-15)

[Three-instruction program](programs/miner/A227140.asm) · [OEIS definition](https://oeis.org/A227140) · [snapshot by tazzduke](https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/227/A227140.asm)

The loop counter follows 18 → 9 → 4 → 2 → 1 → 0. Five conditional divisions remove exactly min(5, v₂(n)) factors of two for positive n. Their product is gcd(n, 32). At zero both implementations return zero since gcd(0, 32) = 32. This directly implements the known definition. The earlier [A276234 review](programs/review/A276234.asm) uses the same pattern with 256 and offset 1.

Native loda-cpp replay of both programs agreed with Python n // math.gcd(n, 32) for 0 ≤ n < 65,536. Static instructions fell from 7 to 3. Interpreter steps fell from 1,408 to 192 over the first 64 terms and from 11,792 to 1,608 over the first 536. The miner reported 116.0 → 46.7 µs per validation group locally. Timing was not independently reproduced.

## A074840 · review-stage simplification (2026-12-15)

[Six instructions](programs/review/A074840.asm) · [Definition](https://oeis.org/A074840) · [Science United reference](https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/074/A074840.asm)

The miner's approximation floor(75n/128) first fails at n=99 (58 instead of 57). This separate rewrite keeps 2n in the output register and builds 2n² in the other. It returns 2n − floor(√(2n²)) − 1 = floor(c n) for c = 2 − √2, since n√2 is irrational for positive integers n.

Proof from the recurrence: floor(c) = 0. Given a = floor(c n), the increment condition a+1 < √2(n−a) is equivalent to a+1 < c(n+1). Since 0 < c < 1 and c(n+1) is irrational, this is precisely when the floor increases by one.

Both native programs matched the integer-only recurrence for n=1 through 100,000. Steps fell from 512 to 384 for 64 terms and from 800,000 to 600,000 overall. No wall-clock speedup is claimed. Run `python3 checks/verify_A074840.py /path/to/loda /path/to/reference.asm` with the linked reference.

## Divisor programs · 2026-12-16

Two miner disagreements prompted three review-stage rewrites. The original candidates fail at 125 for A060904 and 81 for A377518. Only the rewrites are archived here.

| Program | Instructions | Native steps for n = 1 through 64 |
| --- | ---: | ---: |
| [A060904](programs/review/A060904.asm) | 6 → 3 | 426 → 192 |
| [A377518 standalone](programs/review/A377518.asm) | 18 → 15 | 375,664 → 3,600 |
| [A377518 with sequence calls](programs/review/A377518-seq.asm) | 18 → 4 | 375,664 → 16,202 |

For [A060904](https://oeis.org/A060904), dividing n by its 5-free part leaves exactly the largest power of 5 dividing n.

For [A377518](https://oeis.org/A377518), [A207481](https://oeis.org/A207481) requires each prime exponent e to be at most p. The maximum divisor retains min(e,p) copies of each prime. The standalone loop visits integers from 2 through floor(log₂ n)+1. Removing all smaller prime factors from the working copy leaves no composite divisor equal to the current trial integer. For each prime p the program removes max(e−p,0) copies from the output. Larger primes cannot exceed the exponent cap since e ≤ floor(log₂ n).

The short version multiplies A327936 by A327937. On prime powers their specified exponents are the indicator of e ≥ p and min(e,p−1), respectively. Their sum is min(e,p). This argument assumes the dependencies implement their definitions.

Run [the replay](checks/verify_divisors.py) with `python3 checks/verify_divisors.py /path/to/LODA-Miner-Current`. All three rewrites passed independent checks on 1–20,000 and six larger inputs. The largest input (10,125,000) uses an input addition to accommodate the worker's offset limit. The unmodified programs were used for step counts. These counts do not establish wall-clock speedups.

## A248106 · correction at n=82

[Independent implementation](programs/review/A248106.asm) · [Proof and replay notes](A248106.md) · [Verifier](checks/verify_A248106.py)

The least k is 182, not 183. The review implementation uses binary search with adaptive integer precision. Native replay passed the first 1,000 terms and two larger inputs against exact rational bounds. On the original 61-term prefix, interpreter steps fell from 234,269 to 90,870. Static length increased from 17 to 82 instructions.

## December 16, 2026 · three selected findings

| OEIS | Source and implementation | Independent checks | Steps on first 64 inputs |
| --- | --- | ---: | ---: |
| [A135481](https://oeis.org/A135481) | [Miner XOR](programs/miner/A135481.asm) and [simplified XOR](programs/review/A135481.asm) | 65,536 each | 701 upstream → 448 miner → 256 simplified |
| [A327938](https://oeis.org/A327938) | [Review generalization](programs/review/A327938.asm) | 20,000 | 11,503 upstream → 1,648 |
| [A374012](https://oeis.org/A374012) | [Review implementation](programs/review/A374012.asm) | 10,000 | 5,376 (no snapshot reference) |

Run [the replay](checks/verify_dec16.py) with `python3 checks/verify_dec16.py /path/to/LODA-Miner-Current` using the built 3.2 worker and the pinned snapshot. Counts measure interpreter steps. Integer arguments and proofs below assume adequate resources.

**A135481.** The miner found ceil(n/2) XOR floor(n/2). For even n the halves are equal. For n=2k+1, incrementing k flips exactly 1+v₂(k+1) low bits, giving 2^v₂(n+1)−1.

**A327938.** The mined shortcut stripped powers of 4 and 27 but failed at 3125. The review visits increasing d and strips all factors d^d. At a prime p the remaining exponent becomes e mod p. A composite d cannot act because a smaller prime divisor p already has exponent below p. Once d^d exceeds the remaining value, no later divisor can act. The loop quotient strictly decreases until zero.

**A374012.** The mined base-64 digit sum gives 36 instead of 1 at 729. The 51-instruction review program enumerates the counts of j^6 for every j from 3 through floor(n^(1/6)), using mixed radices floor(n/j^6)+1. Over-budget tuples receive a penalty of n and cannot improve the initial all-ones solution. For each feasible remainder r the minimum cost is floor(r/64)+(r mod 64), since one 64 replaces 64 ones. This covers every representation. The verifier uses a separate dynamic program. Runtime can grow rapidly as more sixth powers enter the search.

**Provenance check before publication.** Seiichi Manyama's OEIS entry dates to June 25, 2024 and lists PARI and Python programs, including Python by Chai Wah Wu. The expected file `oeis/374/A374012.asm` was absent in both the [miner snapshot](https://github.com/loda-lang/loda-programs/tree/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/374) and [later upstream tree](https://github.com/loda-lang/loda-programs/tree/d97d84d22f6abd7b2e6fc79ebb0e91acb9bdc8a6/oeis/374). Searches for A374012 in GitHub assembly code and upstream commit messages found no earlier LODA implementation. Coverage is incomplete. No priority claim is made.

## A331739 · December 17, 2026

[Three-instruction program](programs/review/A331739.asm) · [OEIS](https://oeis.org/A331739) · [Reference](https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/331/A331739.asm)

For every positive integer n, write n = 2^k m with m odd. Every odd divisor of n divides m, so m is the largest one. The miner clears register 1 and adds n. A single move does the same. Repeated exact division by 2 then leaves m in register 1, and subtraction returns n − m. The reference loop sums n/2 through n/2^k, giving the same result by the geometric sum (zero for k = 0).

All three programs matched an independent low-bit calculation for n = 1 through 65,536 and at 2^k and both neighbors for k = 17 through 23. The reference, miner and review versions used 509, 256 and 192 native interpreter steps respectively over the first 64 inputs. No elapsed-time claim is made. Run [the check](checks/verify_A331739.py) with `python3 checks/verify_A331739.py /path/to/LODA-Miner-Current`.

## Highest dividing powers · December 17, 2026

[New A038500 rewrite](programs/review/A038500.asm) · [Earlier A060904 rewrite](programs/review/A060904.asm) · [Replay](checks/verify_power_divisors.py)

For positive n and any fixed integer b ≥ 2, copy n, strip all factors of b from the copy with `dir`, and divide n by the result. If k is maximal with b^k dividing n, write n = b^k m. Each successful division removes one b, and the process stops at m because b does not divide m. The quotient is exactly b^k. Composite bases work even when m and b share a factor, e.g. 72 = 6² × 2.

This pattern is already used in the [pinned upstream tree](https://github.com/loda-lang/loda-programs/tree/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis) for bases 4, 6, 7, 8, 9 and 11 (A234957, A234959, A268354, A268355, A264981, A268357). Their first 64 inputs cost 192 steps each. Base 3 improves from 256 to 192 and base 5 from 426 to 192. For base 2 the existing A006519 bitwise code wins at 128 steps. These are interpreter counts only.

Run `python3 checks/verify_power_divisors.py /path/to/LODA-Miner-Current`. The native worker passed 127,285 base/input pairs for bases 2 through 32, covering n = 1 through 4,096 and larger powers below ten million with their immediate neighbors. The oracle enumerates powers and tests divisibility directly.
