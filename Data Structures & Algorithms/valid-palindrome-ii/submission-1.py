class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        count = 0
        while l < r and r != l:
            if s[l] != s[r]:
                count += 1
            l += 1
            r -= 1

        return count < 2