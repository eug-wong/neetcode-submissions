class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        heap = []
        heapq.heapify(heap)
        i = 0

        for i in range(1, len(heights)):
            climb = heights[i] - heights[i - 1]
            if climb > 0:
                heapq.heappush(heap, climb)
            
                if len(heap) > ladders:
                    bricks -= heapq.heappop(heap)
                if bricks < 0:
                    return i - 1
        
        return i
            
            

