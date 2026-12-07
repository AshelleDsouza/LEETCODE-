class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        count = 0

        for i in range(len(hamsters)):
            if hamsters[i] == 'H':

                if i > 0 and hamsters[i - 1] == 'B':
                    continue

                if i + 1 < len(hamsters) and hamsters[i + 1] == '.':
                    hamsters[i + 1] = 'B'
                    count += 1

                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters[i - 1] = 'B'
                    count += 1

                else:
                    return -1

        return count