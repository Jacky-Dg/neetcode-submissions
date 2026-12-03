class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.sort()
        m = 1

        for i in range(len(nums)):
            if nums[i + 1] == nums[i] + 1:
                m = nums[i + 1]
        
        return m

