import math
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        
        ans=0
        for left in range(n) : 
            min_val,max_val=math.inf,-math.inf 
            for right in range(left,n) : 
                max_val=max(max_val,nums[right])
                min_val=min(min_val,nums[right])
                ans+=max_val-min_val 
        return ans