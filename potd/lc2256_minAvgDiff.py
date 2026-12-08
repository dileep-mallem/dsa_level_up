class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        
        if n==0 : 
            return 0 
        # Build Prefix and Suffix Arrays 
        prefix=[0]*n
        suffix=[0]*n

        prefix[0]=nums[0]
        suffix[n-1]=nums[n-1]

        for i in range(1,n) : 
            prefix[i]=prefix[i-1]+nums[i]
            suffix[n-i-1]=suffix[n-i]+nums[n-i-1]
        
        # finding avg diff 
        avg=[]

        for i in range(n-1) : 
            avg_diff=abs(prefix[i]//(i+1) - suffix[i+1]//(n-i-1))
            avg.append(avg_diff)
        
        # for last index 
        avg.append(abs(prefix[n-1]//n))

        # Finding Min_index 
        min_index=0 

        for i in range(1,n) : 
            if avg[i] < avg[min_index] : 
                min_index=i 
            
        return min_index 



    #     class Solution:
    # def minimumAverageDifference(self, nums: list[int]) -> int:
    #     n = len(nums)
    #     total_sum = sum(nums)
    #     prefix_sum = 0
        
    #     min_diff = float('inf')
    #     min_index = 0
        
    #     for i, num in enumerate(nums):
    #         prefix_sum += num
    #         left_avg = prefix_sum // (i + 1)
            
    #         # Avoid division by zero at the last index
    #         if i == n - 1:
    #             right_avg = 0
    #         else:
    #             suffix_sum = total_sum - prefix_sum
    #             right_avg = suffix_sum // (n - i - 1)
                
    #         diff = abs(left_avg - right_avg)
            
    #         if diff < min_diff:
    #             min_diff = diff
    #             min_index = i
                
    #     return min_index
