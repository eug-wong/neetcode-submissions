class Solution:
    def largestSubmatrix(self, matrix: List[List[int]]) -> int:
        # at most 100,000 cells
        heights = [0] * len(matrix[0])
        res = 0
        for row in matrix:
            for i, col in enumerate(row):
                if col == 1:
                    heights[i] += 1
                else:
                    heights[i] = 0
            
            copy = sorted(heights)[::-1]
            for i, height in enumerate(copy):
                res = max(res, height * (i + 1))
        
        return res