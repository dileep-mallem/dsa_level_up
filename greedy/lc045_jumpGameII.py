class Solution:
    def jump(self, nums: list[int]) -> int:
        n=len(nums)

        # min Jumps to reach Last index 
        # Recusion 
        # def minJumps(index : int, jumps : int ) : 
        #     if index > n-1 :
        #         return jumps 
        #     mini=float('inf')

        #     for i in range(1,nums[index]) : 
        #         mini=min(mini,minJumps(index+i,jump+1))
        #     return mini

        # return minJumps() # O(n^n) , sc : O(n)

        # Carried a Jump Range , tewo points 
        # l - > r+1 , r to the fasrthest  , r>=n-1 , jumps is the answer 


        l=0
        r=0
        jumps=0

        while r<n-1 : # Time : O(n) -> while only checking n, and we go go evry term each time , so time O(N) , space : O(1)
            # Farthest i can move 
            farthest=0

            for i in range(l,r+1): 
                farthest=max(i+nums[i],farthest)
            l=r+1
            r=farthest
            jumps+=1
        
        return jumps