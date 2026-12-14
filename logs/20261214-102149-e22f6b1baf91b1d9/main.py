ds = input().split()
d = {}
for i in range(0, len(ds), 2):
  key = ds[i]
  giatri = int(ds[i + 1])
  d[key] = giatri
k = int(input())
kq = {}
for key in d:
  if d[key] > k:
    kq[key] = d[key]
print(kq)
