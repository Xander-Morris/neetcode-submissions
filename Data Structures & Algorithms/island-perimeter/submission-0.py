from collections import deque 

class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] != 1:
                    continue
                
                res = 0
                q = deque([(r, c)])
                visited = set([(r, c)])

                while q:
                    tr, tc = q.popleft()

                    for dr, dc in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
                        nr, nc = tr + dr, tc + dc

                        if nr not in range(len(grid)) or nc not in range(len(grid[nr])):
                            res += 1
                            continue
                        if grid[nr][nc] != 1:
                            res += 1
                            continue
                        if (nr, nc) in visited:
                            continue
                        
                        visited.add((nr, nc))
                        q.append((nr, nc))

                return res