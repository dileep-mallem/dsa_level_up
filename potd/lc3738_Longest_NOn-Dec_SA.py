from typing import List


class Solution:

  def longestSubarray(self, nums: List[int]) -> int:
    n = len(nums)
    if n <= 2:
      return n

    # left[i]: length of non-decreasing subarray ending at i
    left = [1] * n
    for i in range(1, n):
      if nums[i] >= nums[i - 1]:
        left[i] = left[i - 1] + 1

    # right[i]: length of non-decreasing subarray starting at i
    right = [1] * n
    for i in range(n - 2, -1, -1):
      if nums[i] <= nums[i + 1]:
        right[i] = right[i + 1] + 1

    # Base case: replace either the first or last element
    result = max(1 + right[1], left[n - 2] + 1)

    # Test replacing each middle element nums[i]
    for i in range(1, n - 1):
      if nums[i - 1] <= nums[i + 1]:
        # Can bridge both sides by setting nums[i] between nums[i-1] and nums[i+1]
        result = max(result, left[i - 1] + 1 + right[i + 1])
      else:
        # Can only extend either the left streak or the right streak
        result = max(result, left[i - 1] + 1, right[i + 1] + 1)

    return result


# class Solution:
#     def longestSubarray(self, nums: List[int]) -> int:
#         n=len(nums)

#         if n<=2 :
#             return n

#         result=1
#         for i in range(n) : 
#             num=nums[i]
#             count=1
#             l=i
#             for j in range(l+1,n) : 
#                 if nums[j]>=nums[l] : 
#                     count +=1 
#                     l+=1
#                 else :
#                     break 
#             if j < n-1 : 
#                 count +=1 
            
#             result=max(result,count)
        
#         return result