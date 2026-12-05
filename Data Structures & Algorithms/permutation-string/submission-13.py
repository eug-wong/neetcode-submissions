class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        set1 = Counter(s1)
        set2 = Counter(s2[0: len(s1)])
        k = len(s1)
        if set1 == set2:
            return True


        while k < len(s2):
            set2[s2[k]] += 1
            set2[s2[k - len(s1)]] -= 1
            if set2[s2[k - len(s1)]] == 0:
                del set2[s2[k - len(s1)]]

            if set1 == set2:
                return True

            k += 1
        
        return False
        
