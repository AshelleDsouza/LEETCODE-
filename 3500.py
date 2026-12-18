class Solution:
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for j in range(1, n + 1):
            for i in range(j):
                current = (
                    dp[i]
                    + prefix_nums[j] * (prefix_cost[j] - prefix_cost[i])
                    + k * (prefix_cost[n] - prefix_cost[i])
                )

                dp[j] = min(dp[j], current)

        return dp[n]