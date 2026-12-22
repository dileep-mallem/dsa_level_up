class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}

        for i in s : 
            d[i]=d.get(i,0)+1
        if len(d) <= k:
            return 0
        freq = sorted(d.values())
        return sum(freq[:len(d)-k])