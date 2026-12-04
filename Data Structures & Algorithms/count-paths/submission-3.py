from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @cache
        def uniqueHelper(m: int, n: int) -> int:
            if m == 1 or n == 1:
                return 0
            
            return 1 + uniqueHelper(m, n - 1) + uniqueHelper(m - 1, n)
        
        return 1 + uniqueHelper(m, n)