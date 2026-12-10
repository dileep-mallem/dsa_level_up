class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n=len(nums)
        map={}

        for i, v in enumerate(nums) : 
            map[v]=i 
        
        for i, v in operations:
            idx=map[i]
            nums[idx]=v 
            map[v]=idx
            del map[i]
        
        return nums

# class Solution:
#     def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
#         pos = {val: i for i, val in enumerate(nums)}
        
#         for old_val, new_val in operations:
#             idx = pos.pop(old_val)
#             nums[idx] = new_val
#             pos[new_val] = idx
            
