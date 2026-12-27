class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque([])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append([i, j])

        time = 0
        while q:
            n = len(q)
            rotted = False
            for _ in range(n):
                i, j = q.popleft()
                for d in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
                    new_i, new_j = i + d[0], j + d[1]
                    if 0 <= new_i < len(grid) and 0 <= new_j < len(grid[0]) and grid[new_i][new_j] == 1:
                        rotted = True
                        grid[new_i][new_j] = 2
                        q.append([new_i, new_j])
            
            if rotted:
                time += 1

        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1

        return time

