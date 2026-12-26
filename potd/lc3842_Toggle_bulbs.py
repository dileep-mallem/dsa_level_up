class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        # bulbs.sort()
        # res=[]
        # d={}
        # for i in bulbs :
        #     d[i]=0
        
        # for i in bulbs :
        #     if d[i]==0 : 
        #         d[i]=1
        #     else :
        #         d[i]=0 
        
        # for i,v in d.items() : 
        #     if v==1 :
        #         res.append(i)
        
        # return res
        
        state=[0]*101

        for b in bulbs :
            state[b] ^= 1 # toggle bn 0 and 1 
        return [i for i,v in enumerate(state) if v==1]