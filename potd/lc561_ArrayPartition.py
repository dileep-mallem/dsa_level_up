class Solution:
    def arrayPairSum(self, nums: list[int]) -> int:
        nums.sort()

        # result=0
        # for i in range(0,len(nums)-1,2) : 
        #     result += min(nums[i],nums[i+1])
        # return result

        return sum(nums[::2])