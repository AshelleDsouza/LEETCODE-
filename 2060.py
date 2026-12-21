
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        from functools import lru_cache

        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):

            # Both strings are completely processed
            if i == n and j == m:
                return diff == 0

            # Process digits in s1
            if i < n and s1[i].isdigit():
                num = 0

                while i < n and s1[i].isdigit():
                    num = num * 10 + int(s1[i])

                    if dfs(i + 1, j, diff + num):
                        return True

                    i += 1

                return False

            # Process digits in s2
            if j < m and s2[j].isdigit():
                num = 0

                while j < m and s2[j].isdigit():
                    num = num * 10 + int(s2[j])

                    if dfs(i, j + 1, diff - num):
                        return True

                    j += 1

                return False

            # Both positions contain letters
            if diff == 0:
                if i < n and j < m and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)

            # s1 has extra unmatched characters
            if diff > 0 and j < m:
                return dfs(i, j + 1, diff - 1)

            # s2 has extra unmatched characters
            if diff < 0 and i < n:
                return dfs(i + 1, j, diff + 1)

            return False

        return dfs(0, 0, 0)
