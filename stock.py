# class Solution(object):
#     def maxProfit(self, prices):
#         buy = prices[0]
#         profit = 0

#         for price in prices:
#             if price < buy:
#                 buy = price
#             if price - buy > profit:
#                 profit = price - buy

#         return profit
    
    #remove duplicates
#     # best time to buy and seel stock
# def maxProfit(prices):
#         min_price = float('inf')
#         max_profit = 0
#         for price in prices:
#             if price < min_price:
#                 min_price = price
#             elif price - min_price > max_profit:
#                 max_profit = price - min_price
#         return max_profit
# print(maxProfit([7,1,5,3,6,4]))


## 1 Finding the Best Day to Buy and Sell Stock
# class Solution:
#     def maxProfit(self, prices):
#         left = 0  # Buy
#         right = 1  # Sell
#         max_profit = 0
#         while right < len(prices):
#             current_profit = prices[right] - prices[left]
#             if prices[left] < prices[right]:
#                 max_profit = max(current_profit, max_profit)
#             else:
#                 left = right
#             right += 1
#         return max_profit
    
# ## 2 removeDuplicate
# class Solution(object):
#     def removeDuplicates(self, nums):
#         left=0
#         right=0
#         n=len(nums)

#         while right<n:
#             if nums[left]!=nums[right]:
#                 left+=1
#                 nums[left]=nums[right]
            
#             else:
#                 right+=1
#         return left+1

# ## 3  groupAnagrams
# class Solution:
#     def groupAnagrams(self, strs):
#         anagram_map = defaultdict(list)
        
#         for word in strs:
#             sorted_word = ''.join(sorted(word))
#             anagram_map[sorted_word].append(word)
        
#         return list(anagram_map.values())

# class Solution:
#     def maxProfit(self, prices):
#         left = 0      # Buy day
#         right = 1     # Sell day
#         max_profit = 0

#         while right < len(prices):
#             if prices[right] > prices[left]:
#                 current_profit = prices[right] - prices[left]
#                 max_profit = max(max_profit, current_profit)
#             else:
#                 left = right

#             right += 1

#         return max_profit


# # Driver Code
# n = int(input("Enter the number of stock prices: "))

# prices = list(map(int, input("Enter the stock prices separated by space: ").split()))

# if len(prices) != n:
#     print("Error: Number of prices entered does not match n.")
# else:
#     solution = Solution()
#     print("Maximum Profit:", solution.maxProfit(prices))
    

# #day 3
#  #Binary Search

# def binarySearch(nums, target):
#     left = 0
#     right = len(nums) - 1

#     while left <= right:
#         mid = (left + right) 

#         if nums[mid] == target:
#             return mid
#         elif nums[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1

#     return -1
# nums = [-1, 0, 3, 5, 9, 12]
# target = 9
# result = binarySearch(nums, target)

# print("Array:", nums)
# print("Target:", target)
# print("Index:", result)

# #search insert position

def searchInsert(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) 

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return left


# Input
nums = [1, 3, 5, 6]
target = 5
result = searchInsert(nums, target)

print("Array:", nums)
print("Target:", target)
print("Insert Position:", result)

#Search in rotated sorted Array

# def search(nums, target):
#     left = 0
#     right = len(nums) - 1

#     while left <= right:
#         mid = (left + right) // 2

#         if nums[mid] == target:
#             return mid

    
#         if nums[left] <= nums[mid]:
#             if nums[left] <= target < nums[mid]:
#                 right = mid - 1
#             else:
#                 left = mid + 1

        
#         else:
#             if nums[mid] < target <= nums[right]:
#                 left = mid + 1
#             else:
#                 right = mid - 1

#     return -1
# nums = [4, 5, 6, 7, 0, 1, 2]
# target = 0
# result = search(nums, target)

# print("Array:", nums)
# print("Target:", target)
# print("Index:", result)