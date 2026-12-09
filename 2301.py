class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        graph = {}

        for old, new in mappings:
            graph.setdefault(old, set()).add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if sub[j] != s[i + j] and s[i + j] not in graph.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False