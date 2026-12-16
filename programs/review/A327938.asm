; A327938 | Review-stage implementation | Apache-2.0
#offset 1
mov $1,$0
mov $2,1
lpb $1
  add $2,1
  mov $3,$2
  pow $3,$2
  dir $0,$3
  mov $1,$0
  div $1,$3
lpe
