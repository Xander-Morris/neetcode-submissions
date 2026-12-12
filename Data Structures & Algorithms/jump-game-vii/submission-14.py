from collections import deque

class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        q = deque([0])
        visited = set([0])

        while q:
            for _ in range(len(q)):
                i = q.popleft()

                if i == len(s) - 1:
                    return True
                if i > len(s) - 1:
                    continue
                if i + minJump > len(s) - 1:
                    continue
                
                for j in range(i + minJump, min(i + maxJump, len(s) - 1) + 1):
                    if s[j] == '0':
                        if j in visited:
                            continue

                        visited.add(j)
                        q.append(j)

        return False