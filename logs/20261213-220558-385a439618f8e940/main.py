a = input().split()
d = {}
for i in range(0, len(a), 2):
    key = a[i]
    val = a[i + 1]
    d[key] = val

dao_nguoc = {}
for k, v in d.items():
    dao_nguoc[v] = k

print(dao_nguoc)