class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        l, r = 0, 1
        res = []

        while l < len(temperatures):
            while r != len(temperatures) and temperatures[l] >= temperatures[r]:
                r += 1
            
            if r == len(temperatures):
                res.append(0)
            else:
                res.append(r - l)
            
            l += 1
            r = l + 1

        return res
