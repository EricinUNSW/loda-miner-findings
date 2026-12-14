; A359430 | Modified during miner stage | Apache-2.0
; Reference https://github.com/loda-lang/loda-programs/blob/f1b383b2344ab03ae8f79f41289360a6bd4394bd/oeis/359/A359430.asm
; Reference Submitted by Rene
mov $2,1
sub $2,4
seq $0,3415
gcd $0,$2
mov $1,$0
div $0,2
