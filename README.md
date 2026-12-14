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
