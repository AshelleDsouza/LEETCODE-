
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()

        n = len(nums)
        k = 100000

        pairs = [
            nums[0] * nums[1],
            nums[0] * nums[n - 1],
            nums[n - 2] * nums[n - 1],
            nums[1] * nums[n - 2]
        ]

        return max(max(pairs) * k, -min(pairs) * k)
