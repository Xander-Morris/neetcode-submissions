MIN = pow(-2, 31)
MAX = pow(2, 31) - 1

class Solution:
    def reverse(self, x: int) -> int:
        s = str(x)[::-1]

        if s[-1] == '-':
            s = s[:-1]
            s = '-' + s
            
        i = int(s)

        return i if MIN < i < MAX else 0