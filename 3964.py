class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        covered = [False] * n

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                for j in range(left, right + 1):
                    covered[j] = True

        ans = 0
        i = 0

        while i < n:
            if covered[i]:
                i += 1
            else:
                ans += 1
                i += 3

        return ans