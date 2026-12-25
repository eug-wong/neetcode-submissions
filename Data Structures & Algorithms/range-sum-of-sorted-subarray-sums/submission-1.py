class Solution:
    def rangeSum(self, nums: List[int], n: int, left: int, right: int) -> int:
        # [2 3 5]
        # 
        prefix = [0]
        for i in range(n):
            prefix.append(prefix[-1] + nums[i])
        
        prefix = prefix[1: ]
        sums = prefix
        for i in range(n):
            for j in range(i + 1, n):
                sums.append(prefix[j] - prefix[i])
        
        sums.sort()
        return sum(sums[left - 1: right]) % 1000000007