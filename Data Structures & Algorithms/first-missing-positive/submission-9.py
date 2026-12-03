class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.sort()
        m = 1

        for i in range(len(nums) - 1):
            if nums[i + 1] == nums[i] + 1 and nums[i + 1] > 0:
                m = nums[i + 1]
        
        return m

