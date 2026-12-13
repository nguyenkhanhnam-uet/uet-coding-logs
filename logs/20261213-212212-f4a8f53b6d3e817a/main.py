a = input().strip()
dict = {}
if a:
  for item in a.split():
    key, value = item.split(":", 1)
    if key not in dict:
      dict[key] = []
    dict[key].append(value)
print(dict)