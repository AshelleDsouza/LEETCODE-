
class Solution:
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count(grid):
            total = 0

            dp = [[0] * n for _ in range(m)]

            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if grid[i][j] == 1:
                        if i == m - 1 or j == 0 or j == n - 1:
                            dp[i][j] = 1
                        else:
                            dp[i][j] = 1 + min(
                                dp[i + 1][j - 1],
                                dp[i + 1][j],
                                dp[i + 1][j + 1]
                            )

                        total += dp[i][j] - 1

            return total

        # Count normal pyramids
        ans = count(grid)

        # Reverse the grid to count inverse pyramids
        grid.reverse()

        ans += count(grid)

        return ans
