class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:        
        # Sort array in des order based on p x[1] 

        boxTypes.sort(key=lambda x : x[1], reverse =True)
        result=0
        for i in range(len(boxTypes)) : 
            if truckSize > 0 and boxTypes[i][0] <= truckSize : 
                truckSize -= boxTypes[i][0]
                result += boxTypes[i][0]*boxTypes[i][1]
            elif truckSize > 0 : 
                result += truckSize*boxTypes[i][1]
                truckSize=0
            else : 
                break
        
        return result