ds = input().split()
d = {}
for i in range(0, len(ds), 2):
  key = ds[i]
  value = int(ds[i+1])
  d[key] = value
a = int(input())
newd = {}

for key in d:
  if d[key] > a:
    newd[key] = d[key]
print(newd)
  