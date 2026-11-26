class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n<10 :
            return False
        if n==10:
            return True 

        f=0
        i=10

        while n>=i and i>0 :
            n-=i
            f=1-f
            i-=1
        return f==1