import math
class Solution:
    def maxLength(self, nums: list[int]) -> int:
        n=len(nums)
        
        res=0
        for i in range(n):
            prod_val=gcd_val=lcm_val=nums[i]
            for j in range(i+1,n):
                prod_val*=nums[j]
                gcd_val=math.gcd(gcd_val,nums[j])
                lcm_val=math.lcm(lcm_val,nums[j])

                if prod_val>gcd_val * lcm_val :
                    break

                if prod_val==gcd_val * lcm_val :
                    res=max(res,j-i+1)
        return res