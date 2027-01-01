'''
Given the array nums consisting of 2n elements in the form [x1,x2,...,xn,y1,y2,...,yn].
Return the array in the form [x1,y1,x2,y2,...,xn,yn].
'''

nums = [2,5,1,3,4,7]
n = 3
a = []
for i in range(0,n):
    a.append(nums[i])
    a.append(nums[i+n])
print(a)
