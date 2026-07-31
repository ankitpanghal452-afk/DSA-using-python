# arr = [1, 1, 2, 2, 3, 4, 4, 5]

# # First element is always unique
# left = 0

# # Start checking from the second element
# for right in range(1, len(arr)):

#     # If a new unique element is found
#     if arr[left] != arr[right]:

#         # Move left to the next position
#         left += 1

#         # Place the new unique element here
#         arr[left] = arr[right]

# # Print the modified array
# print("Modified Array:", arr)

# # Number of unique elements
# print("Unique Count:", left + 1)

# # Only the unique elements
# print("Unique Elements:", arr[:left + 1])