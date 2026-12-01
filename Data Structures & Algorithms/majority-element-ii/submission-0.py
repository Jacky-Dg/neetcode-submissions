class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        ht = {}
        target = len(nums) // 3

        for num in nums:
            ht[num] = ht.get(num, 0) + 1
        
        sol = []
        for k, v in ht.items():
            if v > target:
                sol.append(k)
        
        return sol


