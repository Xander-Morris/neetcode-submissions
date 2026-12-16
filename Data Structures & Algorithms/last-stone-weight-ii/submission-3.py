from functools import cache

class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        stone_sum = sum(stones)
        target = stone_sum // 2

        @cache
        def _traverse(i, cur_sum):
            if cur_sum >= target or i == len(stones):
                return abs(cur_sum - (stone_sum - cur_sum))
            
            return min(
                _traverse(i + 1, cur_sum),
                _traverse(i + 1, cur_sum + stones[i])
            )

        return _traverse(0, 0)