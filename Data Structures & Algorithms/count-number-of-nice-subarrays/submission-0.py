class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        prefix_counts = defaultdict(int)
        prefix_counts[0] = 1
        prefix_odds = 0
        res = 0

        for num in nums:
            if num % 2 == 1:
                prefix_odds += 1
            
            res += prefix_counts[prefix_odds - k]
            prefix_counts[prefix_odds] += 1
        
        return res
