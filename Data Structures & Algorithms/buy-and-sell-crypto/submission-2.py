class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        

        for i in range(len(prices)):
            r = len(prices) - 1
            while i < r:
                potentialProfit = prices[r] - prices[i]
                if potentialProfit > profit:
                    profit = potentialProfit
                r -= 1
        return profit
            

        

        