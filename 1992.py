
class Solution:
    def findFarmland(self, land):
        m = len(land)
        n = len(land[0])

        ans = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:

                    r1 = i
                    c1 = j

                    r2 = i
                    c2 = j

                    # Find bottom row
                    while r2 + 1 < m and land[r2 + 1][j] == 1:
                        r2 += 1

                    # Find right column
                    while c2 + 1 < n and land[i][c2 + 1] == 1:
                        c2 += 1

                    # Store coordinates
                    ans.append([r1, c1, r2, c2])

                    # Mark the entire group as visited
                    for x in range(r1, r2 + 1):
                        for y in range(c1, c2 + 1):
                            land[x][y] = 0

        return ans
