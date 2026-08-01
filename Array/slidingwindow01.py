# Maximum Sum of subarray
# arr = [2, 1, 5, 1, 3, 2]
# k = 3
# sum=sum(arr[:k])
# maximum=sum
# for right in range(k,len(arr)):
#     sum=sum-arr[right-k]+arr[right]
#     if sum>maximum:
#         maximum=sum
# print(maximum)




# Maximum Average of subarray
# arr = [1, 12, -5, -6, 50, 3]
# k = 4
# sum=sum(arr[:k])
# average=sum/k
# max_avg=average
# for right in range(k,len(arr)):
#     sum=sum-arr[right-k]+arr[right]
#     average=sum/k
#     if average>max_avg:
#         max_avg=average
# print(max_avg)



# Maximum Number of Vowels in a Substring of Given Length
# s = "abciiidef"
# k = 3
# count=0
# for ch in range(0,k):
#     if s[ch] in "aeiou":
#         count+=1
# max_count=count
# for right in range(k,len(s)):
#     if s[right - k] in "aeiou":
#         count -= 1
#     if s[right] in "aeiou":
#         count += 1
#     if max_count<count:
#         max_count=count
# print(max_count)




# Minimum Size Subarray Sum
arr = [2, 3, 1, 2, 4, 3]
target = 7
left=0
sum=0
min_length=float("inf")
for right in range(len(arr)):
    sum+=arr[right]
    while sum>=target:
        current_length=right-left+1
        if current_length < min_length:
            min_length = current_length
        sum-=arr[left]
        left+=1
if min_length==float("inf"):
    print(0)
else:
    print(min_length)