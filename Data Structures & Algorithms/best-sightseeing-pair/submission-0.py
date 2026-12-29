class Solution:
    def maxScoreSightseeingPair(self, values: List[int]) -> int:
        best_so_far = float('-inf')
        res = 0
        for i in range(len(values) - 1, -1, -1):
            res = max(res, best_so_far + i + values[i])
            best_so_far = max(best_so_far, values[i] - i)
        
        return res
