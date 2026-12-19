class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hm = {0: 1}
        s, c = 0, 0

        for num in nums:
            s += num
            
            c += hm.get(s - k, 0)
            
            hm[s] = hm.get(s, 0) + 1
        
        return c




            
            