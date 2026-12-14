nums = []
for i in input().split():
  nums.append(int(x))
a = tuple(nums)
chan = []
le = []
for i in a:
 if i  % 2 == 0:
   chan.append(i)
 else:
   le.append(i)
print(tuple(chan))
print(tuple(le))