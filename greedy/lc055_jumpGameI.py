class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n=len(nums)
        # if nums[0]==0 :
        #     return False
        # if no zero -> always Zero 
        # index + nums[i] >= last index , max Jump , max Index 
        maxindex=0
        # We have to go n-1 
        for i in range(n) :  # Time : O(n)
            if i>maxindex : 
                return False
            maxindex=max(maxindex,i+nums[i])
        return True
        