class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            for i in range(n):
                if not (mask & (1 << i)) and (pre[i] & mask) == pre[i]:
                    new_mask = mask | (1 << i)
                    dp[new_mask] = max(
                        dp[new_mask],
                        dp[mask] + score[i] * pos
                    )

        return dp[(1 << n) - 1]