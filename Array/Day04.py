# Remove Duplicates
# arr = [1, 1, 2, 2, 3, 4, 4, 5]
# left=0
# right=left+1
# while right<len(arr)-1:
#     if arr[left]==arr[right]:
#         left+=1
#         right+=1
#         if arr[left]==arr[right]:
#             right+=1
#             arr[left],arr[right]=arr[right],arr[left]
#         else:
#             arr[left],arr[right]=arr[right],arr[left]
#     else:
#         left+=1
#         right+=1
# print(arr)



# Two Sum
arr = [2, 7, 11, 15]
target = 9
left=0
right=left+1
while right<len(arr):
    result=target-arr[left]
    if arr[right]==result:
        break
print(left,right)