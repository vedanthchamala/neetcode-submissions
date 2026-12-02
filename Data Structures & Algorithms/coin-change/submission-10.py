class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        amts = [float('inf')] * (amount + 1)
        amts[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if amount - coin >= 0:
                    amts[i] = min(1 + amts[i - coin], amts[i])
        return amts[amount] if amts[amount] != float('inf') else -1

        