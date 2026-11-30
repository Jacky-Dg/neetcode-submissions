class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        ht = {}

        for i in range(1, len(nums) + 2):
            ht[i] = 1
        
        print(ht)
        
        for num in nums:
            ht[num] = ht.get(num, 1) + 1

        fil = {k: v for k, v in ht.items() if v == 1}
        print(fil)

        return min(fil)