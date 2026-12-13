n = list(map(int, input().split()))
dict = {'positives': 0,'negatives':0,'zeros':0}
for x in n:
  if n > 0:
    dict['positives'] += 1
  if n == 0:
    dict['zeros'] += 1
  if n < 0:
    dict['negatives'] += 1
print(dict)