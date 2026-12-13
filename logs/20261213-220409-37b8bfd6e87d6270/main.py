a = []
for x in input().split():
  a.append(int(x))
k = int(input())

res = []
n = len(a)

for i in range(n):
  for j in range(i + 1, n):
    if a[i] + a[j] == k:
      pair = (a[i], a[j])
      if pair not in res:
        res.append(pair)

res.sort()
print(res)