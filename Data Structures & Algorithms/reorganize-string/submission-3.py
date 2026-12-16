from collections import Counter
from functools import cache

class Solution:
    def reorganizeString(self, s: str) -> str:
        count = Counter(s)
        path = []

        @cache
        def _traverse(remaining):
            if remaining == 0:
                return True

            if max(count.values()) > (remaining + 1) // 2:
                return False

            for c, v in sorted(count.items(), key=lambda x: -x[1]):
                if v <= 0 or (path and c == path[-1]):
                    continue

                path.append(c)
                count[c] -= 1

                if _traverse(remaining - 1):
                    return True

                count[c] += 1
                path.pop()

            return False

        return "".join(path) if _traverse(len(s)) else ""