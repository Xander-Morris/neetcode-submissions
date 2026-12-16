class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []

        for i in range(n + 1):
            b = bin(i)
            res.append(sum(1 if b[j] == '1' else 0 for j in range(len(b))))

        return res