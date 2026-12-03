class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        ht = {}

        for num in nums:
            ht[num] = 1

        keys = list(ht.keys())
        print(keys)
        for i in range(len(keys) - 1):
            if keys[i + 1] != keys[i] + 1 and keys[i + 1] > 0 and ht.get(keys[i] + 1) != 1:

                return keys[i] + 1
        
        return 1
