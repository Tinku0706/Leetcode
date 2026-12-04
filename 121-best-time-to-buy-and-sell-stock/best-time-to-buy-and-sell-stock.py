class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy=prices[0]
        res=profit=0
        for i in range(1,len(prices)):
            if prices[i]<buy:
                buy=prices[i]
            else:
                profit=max(profit,prices[i]-buy)
        return profit
        