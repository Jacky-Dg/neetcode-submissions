class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freqs = Counter(nums)

        return max(freqs)