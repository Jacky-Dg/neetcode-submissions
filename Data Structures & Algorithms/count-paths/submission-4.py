from functools import cache
class Solution:
    @cache
    def uniquePaths(self, m: int, n: int) -> int:
        if m == 1 or n == 1:
            return 1
        
        return 1 + self.uniquePaths(m, n - 1) + self.uniquePaths(m - 1, n)
        