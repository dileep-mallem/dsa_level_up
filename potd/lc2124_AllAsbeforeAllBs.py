class Solution:
    def checkString(self, s: str) -> bool:
        # return "ba" not in s # o(n)
        # return list(s) == sorted(s) n logn 

        # Last char of 'a'
        ac=-1
        bc=-1
        con=0
        for i in range(len(s)): #O(n)
            if s[i]=='a':
                ac=i
            else :
                if con==0:
                    bc=i
                    con=1
                else :
                    continue
        if ac==-1 or bc==-1 :
            return True
