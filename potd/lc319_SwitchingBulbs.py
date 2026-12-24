import math
class Solution:
    def bulbSwitch(self, n: int) -> int:
        # if n==0 or n==1 :
        #     return n 
        
        # res=[1]*n 

        # for i in range(1,n) : 
        #     size=i+1
        #     j=i
        #     while j < n : 
        #         if res[j]==1 :
        #             res[j]=0
        #         else :
        #             res[j]=1
        #         j=j+size
        
        # return res.count(1)

        


        return math.isqrt(n)  # Or int(n ** 0.5)