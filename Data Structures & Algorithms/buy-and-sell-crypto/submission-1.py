class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0] 
        maxProfit = 0

        for price in prices:
            if buy > price : buy = price

            print(buy)

            if maxProfit < price - buy: 
                maxProfit = price - buy

        return maxProfit