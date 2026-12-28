class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = [0] * (len(cost) + 1)
        one, two = 0, 1

        for i in range(2, len(cost) + 1):
            dp[i] = min(dp[i - 1] + cost[two], dp[i - 2] + cost[one])
            one, two = one + 1, two + 1
        return dp[len(cost)]





        