class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.sort()
        m = 1

        for i in range(len(nums) - 1):
            if nums[i] == m:
                m += 1
            else:
                break
        
        return m

