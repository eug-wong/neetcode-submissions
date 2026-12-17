class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupings = defaultdict(list)
        for s in strs:
            chars = [0] * 26
            for c in s:
                chars[ord(c) - 97] += 1
            
            groupings[tuple(chars)].append(s)
        
        return list(groupings.values())