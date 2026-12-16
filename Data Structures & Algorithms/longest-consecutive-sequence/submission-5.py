class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        
        if len(nums) == 0:
            return 0 

        res = 1
        seq = {}

        for num in nums:
            add = seq[num - 1] if num - 1 in seq else 0
            seq[num] = max(seq.get(num, 0), 1 + add)
            res = max(res, seq[num])

        return res