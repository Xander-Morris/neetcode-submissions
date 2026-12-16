class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        res = 0
        subs = []
        sub = []

        def _form_subs(i: int):
            if i == len(nums):
                subs.append(sub.copy())  
                return

            sub.append(nums[i])
            _form_subs(i + 1)
            sub.pop()
            _form_subs(i + 1)

        _form_subs(0)

        for sub in subs:
            if len(sub) == 0:
                continue
                
            xor = sub[0]

            for i in range(1, len(sub)):
                xor ^= sub[i]
            
            res += xor
        
        return res 