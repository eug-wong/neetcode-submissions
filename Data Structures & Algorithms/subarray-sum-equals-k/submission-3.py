class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = [0]
        for num in nums:
            prefix.append(prefix[-1] + num)
        
        prefix = prefix[1: ]
        freq = defaultdict(int)
        freq[0] = 1
        res = 0
        for pre in prefix:
            res += freq[pre - k]
            freq[pre] += 1
        
        return res