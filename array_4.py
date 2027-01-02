'''
You have a set of integers s, which originally
contains all the numbers from 1 to n. Unfortunately, due to some error, one of the numbers
in s got duplicated to another number in the set, which results in repetition of one number and loss of another
number.
'''

nums = [2,2]
a = []
n = len(nums)
if n > 2:
    for i in range(0,n):
        for j in range(i+1,n):
            if nums[i] == nums[j]:
                a.append(nums[j])
                a.append(nums[j]+1)
else:
    a.append(nums[1])
    a.append(nums[1]-1)
print(a)
