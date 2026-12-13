class Solution:
    def replaceDigits(self, s: str) -> str:

        # def shift(c : chr , x : int) :
        #     return chr(ord(c)+x)

        l=list(s)

        for i in range(1,len(l),2) : 
            # l[i]=shift(l[i-1],int(l[i]))
            l[i]=chr(ord(l[i-1])+int(l[i]))
        
        return "".join(l)