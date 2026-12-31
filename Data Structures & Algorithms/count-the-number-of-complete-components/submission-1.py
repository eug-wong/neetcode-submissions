class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range(n)]
        size = [1] * n
        edge_count = [0] * n
        def find_parent(i):
            while i != parent[i]:
                parent[i] = parent[parent[i]]
                i = parent[i]

            return parent[i]
        
        for edge in edges:
            n1, n2 = edge
            p1, p2 = find_parent(n1), find_parent(n2)
            s1, s2 = size[p1], size[p2]
            if p1 == p2:
                edge_count[p1] += 1
            else:
                if s1 > s2:
                    size[p1] += size[p2]
                    parent[p2] = parent[p1]
                    edge_count[p1] += edge_count[p2] + 1
                else:
                    size[p2] += size[p1]
                    parent[p1] = parent[p2]
                    edge_count[p2] += edge_count[p1] + 1
        
        res = 0
        for i in range(n):
            if parent[i] == i and edge_count[i] == size[i] * (size[i] - 1) // 2:
                res += 1

        return res
