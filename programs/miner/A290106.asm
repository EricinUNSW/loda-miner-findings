; A290106 | Modified during miner stage | Apache-2.0
; Reference https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/290/A290106.asm
; Reference Submitted by Simon Strandgaard
#offset 1
mov $1,1
mov $2,1
lpb $0
  mov $3,$0
  lpb $3
    mov $4,$0
    mod $4,$2
    mov $5,$2
    equ $5,1
    add $2,1
    max $4,$5
    sub $3,$4
  lpe
  mov $3,$2
  seq $3,252759
  mov $5,1
  lpb $0
    dif $0,$2
    mul $5,$3
  lpe
  dif $5,$3
  mul $1,$5
lpe
mov $0,$1
