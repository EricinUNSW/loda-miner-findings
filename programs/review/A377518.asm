; A377518 | Review-stage rewrite | Apache-2.0
; Reference https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/377/A377518.asm
; Snapshot program submitted by KetamiNO [YouTube]
#offset 1
mov $1,$0
log $1,2
mov $2,1
mov $3,$0
lpb $1
  add $2,1
  mov $4,$3
  lex $4,$2
  trn $4,$2
  mov $5,$2
  pow $5,$4
  div $0,$5
  dir $3,$2
  sub $1,1
lpe
