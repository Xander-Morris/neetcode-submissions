from functools import cache

class Solution:
    def decodeString(self, s: str) -> str:
        @cache
        def _traverse(i):
            res = []
            k = 0
            
            while i < len(s):
                if s[i].isdigit():
                    # Build multi-digit numbers (e.g., "12" -> 12)
                    k = k * 10 + int(s[i])
                elif s[i] == "[":
                    # Decode the inside, get back the substring and the index after ']'
                    decoded, i = _traverse(i + 1)
                    res.append(decoded * k)
                    k = 0
                elif s[i] == "]":
                    # Stop this group and hand control back to the caller
                    return "".join(res), i
                else:
                    res.append(s[i])
                i += 1
            
            return "".join(res), i

        return _traverse(0)[0]