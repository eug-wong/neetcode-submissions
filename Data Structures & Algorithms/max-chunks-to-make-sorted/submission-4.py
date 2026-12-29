class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        chunks = 0
        maximum = -1
        for i, num in enumerate(arr):
            maximum = max(maximum, num)
            if maximum == i:
                chunks += 1
                maximum = -1
                print("chunking at", i)
 
        
        return chunks
