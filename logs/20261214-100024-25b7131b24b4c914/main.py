a = list(map(int,input().split()))
b = list(map(int,input().split()))
giao = []
for i in a:
  if i in b and i not in giao:
    giao.append(i)
  elif i not in b:
    print([])
print(giao)