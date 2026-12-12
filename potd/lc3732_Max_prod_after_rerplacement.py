class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # arr=[]
        # for i in range(len(nums)) : 
        #     arr.append(abs(nums[i]))
        
        # arr.sort()

        # return 10**5 * arr[-1] * arr[-2]

        nums.sort(key=abs)
        return abs(nums[-1]) * abs(nums[-2]) * 100000