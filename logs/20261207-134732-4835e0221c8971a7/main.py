list = list(map(int, input().split()))
tongtichluy = []
tong = 0
for i in list :
  tong += i
  tongtichluy.append(tong)
print(tongtichluy)