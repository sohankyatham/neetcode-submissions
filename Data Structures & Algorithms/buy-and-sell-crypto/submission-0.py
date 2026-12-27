class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        best = 0

        # Buy low and sell high
        for i in range(len(prices)):    # i = the sell day
            if prices[i] < prices[left]:
                left = i                # new low, buy here instead
            else:
                best = max(best, prices[i]-prices[left])    # profit if sold today
        return best
