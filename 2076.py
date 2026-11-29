class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            a = find(u)
            b = find(v)

            if a == b:
                ans.append(True)
                continue

            valid = True

            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (rx == a and ry == b) or (rx == b and ry == a):
                    valid = False
                    break

            if valid:
                parent[a] = b
                ans.append(True)
            else:
                ans.append(False)

        return ans