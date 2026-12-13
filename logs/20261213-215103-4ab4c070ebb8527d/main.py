a = []
for x in input().split():
  a.append(int(x))

sonhieunhat = 0
b = a[0]
for x in a:
  c = nums.count(x)
  if c > sonhieunhat :
    sonhieunhat = c
    b = x
  elif c == sonhieunhat and x < b :
    b = x
print(b)