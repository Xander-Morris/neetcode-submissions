from functools import cache

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        @cache
        def _traverse(i, j, k):
            if k == len(s3):
                return i == len(s1) and j == len(s2)
            
            if i < len(s1) and s1[i] == s3[k]:
                if _traverse(i + 1, j, k + 1):
                    return True
            
            if j < len(s2) and s2[j] == s3[k]:
                if _traverse(i, j + 1, k + 1):
                    return True

            return False
        
        return _traverse(0, 0, 0)