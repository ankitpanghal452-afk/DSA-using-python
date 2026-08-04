#  Maximum subarray Sum 
# subarray is the continous part of any array 

# brute force 
nums=[-2,1,-3,4,-1,2,1,-5]
n=len(nums)
maxi=float("-inf")  # minus inf is taen because of the sum of the two number must be negative and we are taken negativevalue also 
for i in range(n): # range start from 0 to n
    total=0
    for j in range(i,n):  #range start from i to n
        total=total+nums[j]   # total the sum 
        maxi=max(maxi,total)  # find the maxi value 
    print(maxi)


