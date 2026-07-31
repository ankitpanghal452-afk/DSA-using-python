# Reverse an Array Using Two Pointers
# arr = [10, 20, 30, 40, 50]
# left=0
# right=len(arr)-1
# while left<right:
#     arr[left],arr[right]=arr[right],arr[left]
#     left+=1
#     right-=1
# print(arr)


# Move All Zeroes to the End
# arr = [4, 0, 5, 0, 0, 6]
# left=0
# right=left+1
# while right<=len(arr)-1:
#     if arr[left]==0 and arr[right]!=0:
#         arr[left],arr[right]=arr[right],arr[left]
#         left+=1
#         right+=1
#     elif arr[left]==0 and arr[right]==0:
#         right+=1
#     elif arr[left]!=0 and arr[right]!=0:
#         left+=1
#         right+=1
#     elif arr[left]!=0 and arr[right]==0:
#         left+=1
#         right+=1
# print(arr)




# arr = [4, 0, 5, 0, 0, 6]
# left = 0
# for right in range(len(arr)):
#     if arr[right] != 0:
#         arr[left], arr[right] = arr[right], arr[left]
#         left += 1
# print(arr)