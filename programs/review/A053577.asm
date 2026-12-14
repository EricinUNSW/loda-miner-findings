; A053577 | Modified during review stage | Apache-2.0
; Reference https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/053/A053577.asm
; Reference Submitted by Simon Strandgaard
#offset 1
sub $0,1
mov $1,1
mov $2,$0
pow $2,2
lpb $2
add $1,1
mov $3,$1
seq $3,10
sub $3,$1
mul $3,-1
dir $3,2
equ $3,1
sub $0,$3
mov $4,$0
max $4,0
equ $4,$0
mul $2,$4
sub $2,1
lpe
mov $0,$1
add $0,1
