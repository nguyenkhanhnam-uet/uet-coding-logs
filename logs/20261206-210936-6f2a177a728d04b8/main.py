def is_perfect_number(x:int) -> bool:
  tong = 0
  if x < 2 :
    return False
  for i in range (1,x):
   if x % i == 0:
     tong += i
  if tong == x :
   return True
  return False
   

x = int(input())
print(is_perfect_number(x))