from typing import List


class Solution:
    def maxProfit(k: int, prices: List[int]) -> int:
        n = len(prices)
        if n == 0 or k == 0:
            return 0
        max_trade = n // 2
        if k >= max_trade:
            res = 0
            for i in range(1, n):
                if prices[i] > prices[i - 1]:
                    res += prices[i] - prices[i - 1]
            return res
        dp = [[0, float('-inf')] for _ in range(k + 1)]
        for price in prices:
            for j in range(k, 0, -1):
                dp[j][0] = max(dp[j][0], dp[j-1][1] + price)
                dp[j][1] = max(dp[j][1], dp[j][0] - price)
        return dp[k][0]