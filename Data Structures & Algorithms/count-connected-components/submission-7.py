class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parents = [x for x in range(n)]
        rank = [1 for _ in range(n)]
        # do some path compression here..
        def find_parent(x):
            while parents[x] != x:
                x = parents[x]
            
            return x
        
        res = n
        for s, d in edges:
            ps = find_parent(s)
            pd = find_parent(d)
            if ps != pd:
                res -= 1
            else:
                continue
            if rank[ps] > rank[pd]:
                parents[pd] = ps
                rank[ps] += rank[pd]
            else:
                parents[ps] = pd
                rank[pd] += rank[ps]
        
        return res