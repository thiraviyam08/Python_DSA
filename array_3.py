'''
Given a binary array nums,
return the maximum number of consecutive 1's in the array.
'''

nums = [1,1,0,1,1,1,0]
n = len(nums)
count = 0
ans = 0
for i in range(n):
    if nums[i] == 1:
        count += 1
        ans = max(ans, count)
    else:
        count = 0
print(ans)
