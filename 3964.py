class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        cover = 0
        i = 0

        while i < n:
            cover += diff[i]

            if cover > 0:
                i += 1
            else:
                ans += 1
                cover += 1
                diff[i] += 1
                diff[min(n, i + 3)] -= 1
                i += 1

        return ans