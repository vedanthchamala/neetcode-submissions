class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        prof = 0
        b = 0
        for s in range(1, len(prices)):
            if prices[s] < prices[b]:
                b = s
                continue
            prof = max(prices[s] - prices[b], prof)
        return prof


        