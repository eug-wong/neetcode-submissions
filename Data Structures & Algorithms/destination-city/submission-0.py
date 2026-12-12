from collections import defaultdict
class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        cities = set()
        outdegrees = defaultdict(int)
        for s, d in paths:
            outdegrees[s] += 1
            cities.add(s)
            cities.add(d)
        
        for city in cities:
            if city not in outdegrees.keys():
                return city
        
        return ""
