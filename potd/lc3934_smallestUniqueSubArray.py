from typing import List


class Solution:

  def smallestUniqueSubarray(self, nums: List[int]) -> int:
    n = len(nums)
    MOD1, MOD2 = 10**9 + 7, 10**9 + 9
    BASE1, BASE2 = 1315423911, 2654435761

    # Precompute shifted values once to avoid repeated addition inside loops
    shifted = [x + 10**6 + 1 for x in nums]

    def has_unique(length: int) -> bool:
      seen = set()
      duplicates = set()

      h1 = h2 = 0
      p1 = pow(BASE1, length - 1, MOD1)
      p2 = pow(BASE2, length - 1, MOD2)

      for i, val in enumerate(shifted):
        if i >= length:
          out_val = shifted[i - length]
          h1 = (h1 - out_val * p1) % MOD1
          h2 = (h2 - out_val * p2) % MOD2

        h1 = (h1 * BASE1 + val) % MOD1
        h2 = (h2 * BASE2 + val) % MOD2

        if i >= length - 1:
          # Pack both 32-bit hashes into a single fast integer (no tuple allocation!)
          combined = (h1 << 32) | h2
          if combined in seen:
            duplicates.add(combined)
          else:
            seen.add(combined)

      # True if at least one hash was seen only once
      return len(seen) > len(duplicates)

    # Binary search for the smallest valid length
    left, right = 1, n
    ans = -1

    while left <= right:
      mid = (left + right) // 2
      if has_unique(mid):
        ans = mid
        right = mid - 1  # Try finding an even shorter length
      else:
        left = mid + 1  # Need a longer subarray

    return ans




# class Solution:
#     def smallestUniqueSubarray(self, nums: List[int]) -> int:
#         count={}

#         n=len(nums)

#         # Two large primes and bases to virtually eliminate hash collisions
#         MOD1, MOD2 = 10**9 + 7, 10**9 + 9
#         BASE1, BASE2 = 1315423911, 2654435761

#         if n==1 :
#             return 1

#         for i in range(n-1):
#             for j in range(i,n) : 
#                 l=tuple(nums[i:j+1])

#                 if l not in count :
#                     count[l]=1
#                 else :
#                     count[l]+=1
                

#         # Checking 
#         min_length=float('inf')
#         for key,value in count.items():
#             if value==1:
#                 if len(key)<=min_length:
#                     min_length=min(min_length,len(key))

#         return min_length