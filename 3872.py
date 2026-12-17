
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]
        m = len(diff)

        left = [1] * m
        right = [1] * m

        # Consecutive equal differences from left
        for i in range(1, m):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        # Consecutive equal differences from right
        for i in range(m - 2, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = 3

        # Case 1: Extend an existing run by changing an endpoint
        for i in range(m):
            ans = max(ans, min(n, left[i] + 2))

        # Case 2 and Case 3: Change an interior element
        for i in range(1, n - 1):

            bridge = nums[i + 1] - nums[i - 1]

            L = i - 2
            R = i + 1

            # Extend using the left side
            if L >= 0 and bridge == 2 * diff[L]:
                ans = max(ans, left[L] + 3)

            # Extend using the right side
            if R < m and bridge == 2 * diff[R]:
                ans = max(ans, right[R] + 3)

            # Extend using both sides
            if (L >= 0 and R < m
                    and diff[L] == diff[R]
                    and bridge == 2 * diff[L]):

                ans = max(ans, left[L] + right[R] + 3)

        return min(ans, n)
