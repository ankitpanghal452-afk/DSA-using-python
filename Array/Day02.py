# Reverse an array without modifying array
# arr = [10, 25, 7, 18, 30]
# left=0
# right=len(arr)-1
# while left<right:
#     arr[left],arr[right]=arr[right],arr[left]
#     left+=1
#     right-=1
# print(arr)


# Copy an array
# arr = [12, 25, 8, 41, 19]
# copied_arr=[]
# for num in arr:
#     copied_arr.append(num)
# print("Original array is : ",arr)
# print("Copied array is :",copied_arr)




# Check if array is sorted or not
# arr = [2, 5, 8, 12, 15]
# is_sorted = True
# for i in range(len(arr) - 1):
#     if arr[i] > arr[i + 1]:
#         is_sorted = False
#         break
# if is_sorted:
#     print("Sorted")
# else:
#     print("Not Sorted")




# Find Index of an element
# arr = [15, 22, 35, 10, 28, 5]
# target = 28
# index=-1
# for num in range(len(arr)):
#     if arr[num]==target:
#         index=num
#         break
# if index!=-1:
#     print(num)
# else:
#     print("not found")




# Frequency Count
# arr = [2, 5, 2, 8, 2, 10, 7]
# freq = {}
# for num in arr:
#     if num not in freq:
#         freq[num] = 1
#     else:
#         freq[num] += 1
# for key, value in freq.items():
#     print(key, "->", value)



# Find 2 in the array
# arr = [2, 5, 2, 8, 5, 2]
# target = 2
# for num in range(len(arr)):
#     if arr[num]==target:
#         print(num)
#         break
#     else:
#         print("Not found")




# Count 2
# arr = [2, 5, 2, 8, 5, 2]
# target = 2
# count=0
# for num in arr:
#     if num==target:
#         count+=1
# print(count)



# Frequency of Every element
arr = [2, 5, 2, 8, 5, 2]
freq={}
for num in arr:
    if num not in freq:
        freq[num]=1
    else:
        freq[num]+=1
for key,values in freq.items():
    print(key,"->",values)