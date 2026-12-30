class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}

        for i in arr : 
            freq[i]=freq.get(i,0) + 1 
        
        count=0
        res=""
        for i,v in freq.items() : 
            if v==1 : 
                count +=1 
            
                if count == k : 
                    return i 
        
        return ""