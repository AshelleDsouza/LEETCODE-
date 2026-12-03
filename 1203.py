from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_degree = [0] * n
        group_degree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_degree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_degree[group[i]] += 1

        def topo(graph, degree, size):
            q = deque()

            for i in range(size):
                if degree[i] == 0:
                    q.append(i)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    degree[nei] -= 1

                    if degree[nei] == 0:
                        q.append(nei)

            return order if len(order) == size else []

        group_order = topo(group_graph, group_degree, m)

        if not group_order:
            return []

        item_order = topo(item_graph, item_degree, n)

        if not item_order:
            return []

        groups = defaultdict(list)

        for item in item_order:
            groups[group[item]].append(item)

        ans = []

        for g in group_order:
            ans.extend(groups[g])

        return ans