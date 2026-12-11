from functools import cache

class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        @cache
        def _traverse(i, m, is_alice):
            if i >= len(piles):
                return 0

            res = 0 if is_alice else float('inf')

            for length in range(1, (2 * m) + 1):
                nm = max(m, length)

                if is_alice:
                    s = sum(piles[i:i+length])
                    res = max(res, s + _traverse(i + length, nm, not is_alice))
                else:
                    res = min(res, _traverse(i + length, nm, not is_alice))

            return res
        
        return _traverse(0, 1, True)