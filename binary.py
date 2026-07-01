def find_max(arr):
    result = arr[0]
    for x in arr:
        if x > result:
            result = x
    return result
print(find_max([3, 7, 2, 9, 1]))