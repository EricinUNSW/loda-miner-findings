; A032665 | Modified during miner stage | Apache-2.0
; Reference https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/032/A032665.asm
; Reference Submitted by SkyHighWeFly
#offset 1
mov $2,$0
sub $0,1
add $2,1
pow $2,2
lpb $2
  mov $6,$1
  add $6,1
  log $6,10
  add $6,1
  mov $5,10
  pow $5,$6
  equ $3,$6
  add $3,1
  add $3,1
  mul $3,$5
  add $3,$1
  add $3,1
  seq $3,10051
  sub $0,$3
  add $1,2
  mov $4,$0
  max $4,0
  equ $4,$0
  mul $2,$4
  trn $2,1
lpe
mov $0,$1
sub $0,1
