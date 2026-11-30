class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        five,ten=0,0

        for i in range(len(bills)) : 
            if bills[i]==5 : 
                five += 1
            elif bills[i]==10 :
                if five==0 :
                    return False 
                ten +=1 
                five -= 1 
            else : # 20 
                if ten>0 and five>0 :
                    ten -= 1
                    five -= 1
                elif five >=3 : 
                    five -= 3 
                else : 

                    return False 
        return True