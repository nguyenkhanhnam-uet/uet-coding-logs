nums = []
for i in input().split():
  nums.append(int(x))
a = tuple(nums)
chan = []
le = []
for x in a:
 if x  % 2 == 0:
   chan.append(x)
 else:
   le.append(x)
print(tuple(chan))
print(tuple(le))