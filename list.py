# def find_max(arr):
#     result = arr[0]
#     for x in arr:
#         if x > result:
#             result = x
#     return result 
# print(find_max([3, 7, 2, 9, 1]))        

## 1 sum of array elements

def sum_array(arr):
    total = 0
    for x in arr:
        total += x
    return total     

# ##  2 reverse an array 

# def reverse_array(arr):
#     result = []
#     for i in range(len(arr) - 1, -1, -1):
#         result.append(arr[i])
#      return result 

# print(reverse array[1, 2, 3, 4,])   

##  3 find second largest 

# def find_second_largest(arr):
#     first = second = float('-inf')
#     for x in arr:
#         if x > first:
#             second = first
#             first = x
#         elif first > x > second:
#             second = x 
#     return second
# print(find_second_largest([10,30,20,40,50]))  

##  5 def remove_duplicates(arr)

# def remove_duplicates(arr):
#     seen = set()
#     result = []
#     for x in arr:
#         if x not in  seen:
#             seen.add(x)
#             result.append(x)
#     return result 
# print(remove_duplicates([2, 2, 3, 4, 5, 6, 7,]))

# #  6 Rotated Array
# def rotate_array(arr, k):
#     n = len(arr)
#     k = k % n
#     return arr[-k:] + arr[:-k] if k else arr[:]

# arr = [1, 2, 3, 4, 5, 6, 7]
# k = 5

# result = rotate_array(arr, k)
# print("Rotated array:", result)

## 7  Merge two sorted Arrays 

# def merge_sorted_arrays(arri, arr):
#     i, j, result = 0, 0, []
#     while i < len(arr1) and j < len(arr2):
#         if arr[i] <= arr 2[j]:
#               result.append(arr1[i]); i += 1
#         else:
#              result.append(arr2[j]); j += 1

# ## 8  find missing number 

# def find_missing_number(arr, n):
#      expected_sum = n * ( n + 1) // 2
#      return expected_sum - sum(arr)

# ##  9 two sum problem 

# def two_sum(arr, target):
#     seen = {}
#     for i , num in enumerate(arr):
#         complement = target - num
#         if complement in seen:
#             return[seen[complement], i]
#         seen[num]

# ##  10 move zeros to end 
# def move_zeros_to_end(arr):
#     result = [x for x in arr if x != 0]
#     result.extend([0] * (len(arr) - len(result)))
#     return result

# arr = [0, 1, 0, 3, 12]

# result = move_zeros_to_end(arr)
# print("Array after moving zeros to the end:", result)

## 11 count characters
# def count_characters(text):
#     counts = {}

#     for ch in text:
#         counts[ch] = counts.get(ch, 0) + 1

#     return counts

# text = "vishva"

# result = count_characters(text)
# print(result)
