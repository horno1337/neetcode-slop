class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheapest = prices[0]
        cheapestday = 0
        maxprof = 0

        for n in range(len(prices)):
            if prices[n] <= cheapest:
                cheapest = prices[n]
                x = n
                while x < len(prices):
                    if prices[x]-cheapest > maxprof:
                        maxprof = prices[x]-cheapest
                    x+=1
        return maxprof

