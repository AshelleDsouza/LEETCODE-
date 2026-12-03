
class Solution:
    def maxProfit(self, prices):
        minPrice = prices[0]
        profit = 0

        for i in range(1, len(prices)):
            if prices[i] < minPrice:
                minPrice = prices[i]
            else:
                profit = max(profit, prices[i] - minPrice)

        return profit
