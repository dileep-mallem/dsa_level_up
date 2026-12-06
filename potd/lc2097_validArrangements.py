from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        count={}
        d=defaultdict(list)

        for i,v in pairs : 
            count[i]=count.get(i,0) + 1
            count[v]=count.get(v,0) - 1
            d[i].append(v)
        
        result=[]

        def valid(start: int) -> None:
            while d[start]:
                next_node = d[start].pop()
                valid(next_node)
                result.append([start, next_node])
            

        start_node = pairs[0][0]
        for i,v in count.items() : 
            if v==1 : # Start Pair 
                start_node=i
                break 

        valid(start_node)

        return result[::-1]

