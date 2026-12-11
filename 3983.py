
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        i = 0
        j = 0
        replacement = 0

        while i < len(s) and j < len(t):

            if s[i] == t[j]:
                i += 1
                j += 1

            else:
                if replacement == 0:
                    replacement += 1
                    i += 1
                    j += 1
                else:
                    j += 1

        return i == len(s)
