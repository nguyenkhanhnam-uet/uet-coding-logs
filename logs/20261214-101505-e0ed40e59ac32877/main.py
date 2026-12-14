nums = []
for i in input().split():
  nums.append(int(i))

tong = 0
for i in range(1, len(nums) - 1):
  if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
    tong += nums[i]

print(tong)