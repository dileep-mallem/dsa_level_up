class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        result=float('inf')
        r2=float('inf')
        for i in range(n) : 
            if s[i]==s[n-i-1] : 
                result=min(result,i)    
            
        return result if result!=r2 else -1