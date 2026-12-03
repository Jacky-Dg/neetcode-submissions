class Solution:
    def validPalindrome(self, s: str) -> bool:
        if s == s[::-1]:
            return True
            
        l, r = 0, len(s) - 1
        count = 0
        while l < r:
            if s[l] != s[r]:
                count += 1
                if s[l + 1] == s[r]:
                    l += 1
                elif s[l] == s[r - 1]:
                    r -= 1
                else:
                    return False
            
            else:
                l += 1
                r -= 1

        return count < 2