class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        localmin = prices[0] 
        localmax = prices[0]  
        maxProfit = 0

        for i in prices:
            if localmin > i : 
                localmin = i
                localmax = i
            if localmax < i : localmax = i 
            if maxProfit < (localmax - localmin): 
                maxProfit = (localmax - localmin)

            print(localmin)
            print(localmax)
            print(maxProfit)
            print("Next")

        return maxProfit