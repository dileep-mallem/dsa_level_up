# bill = [ 5,5,5,10,20] ->Denomination , true for this if lemonade coset $5
# bill = [ 5,5,10,10,20]   , False , cost for last custome 20 , ineed to return 15 
# But i have onky 2 10's and no 5's  the possibilty fr 15 is (5+5+5 or 10+5) which i dont have ither .So false 

# 5 -> + 
# 10 -> (-5) , (+10)
# 20 -> -(10,5) , -(5,5,5) , + 20 

# boll func (arr) : 
#     five = 0 , ten=0 
    # for (i-0 to n)
    # if arr[i]==5 five = five + 1 
    # else if (arr[i]==5 ): 
    #     if five : 
    #         five -= 1 
    #         ten += 1
    #     return Flase 
    # else : 
    #     if (ten & five) : 
    #         ten -=1 
    #         five -=1
    #     else if (five >= 3) : 
    #         five -=3 
    #     else :
    #         return Flase 
    # return True 



