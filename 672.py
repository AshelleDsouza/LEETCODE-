
class Solution:
    def flipLights(self, n: int, presses: int) -> int:

        n = min(n, 6)
        seen = set()

        for mask in range(16):

            count = bin(mask).count('1')

            if count <= presses and (presses - count) % 2 == 0:

                bulbs = []

                for i in range(n):

                    status = 1

                    if mask & 1:
                        status ^= 1

                    if mask & 2 and (i + 1) % 2 == 0:
                        status ^= 1

                    if mask & 4 and (i + 1) % 2 == 1:
                        status ^= 1

                    if mask & 8 and (i + 1) % 3 == 1:
                        status ^= 1

                    bulbs.append(status)

                seen.add(tuple(bulbs))

        return len(seen)
