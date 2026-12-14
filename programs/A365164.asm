; A365164: Length of the perimeter of the regular octagon with unit circumradius.
; Modified by LODA-Miner. Original submitted by Science United.
; Apache-2.0 | https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/365/A365164.asm
; 2026-12-08T07:59:47+00:00 | ticket 15344549 | seed 14221210836588718177
; Candidate ID f12bce0cafdbcb5e838e4ce3e67ebec445a29966b6e9cc5fdaeb1fed96780914
; Removed 11 guard units (44 iterations). Finite checks only.

#offset 1
mov $3,$0
sub $0,1
mul $3,4
lpb $3
  sub $1,$3
  gcd $5,0
  mod $5,$1
  add $1,$6
  add $2,$1
  sub $3,1
  add $5,$2
  add $5,$2
  add $6,$5
lpe
mov $4,10
pow $4,$0
div $2,4
div $2,$4
mul $1,2
div $1,$2
mov $0,$1
mod $0,10
