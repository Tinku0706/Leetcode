class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        cur_prof=total_prof=0
        buy=prices[0]
        for i in range(1,len(prices)):
            if prices[i]<prices[i-1]:
                buy=prices[i]
                total_prof+=cur_prof
                cur_prof=0
            else:
                cur_prof=max(cur_prof,prices[i]-buy)
        total_prof+=cur_prof
        return total_prof
        