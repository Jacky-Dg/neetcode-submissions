from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache
        def robHelper(i: int) -> int:
            if i >= len(nums):
                return 0
            
            return nums[i] + max(robHelper(i + 2), robHelper(i + 3))

        return max(robHelper(0), robHelper(1))