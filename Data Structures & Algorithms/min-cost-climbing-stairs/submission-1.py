from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        @cache
        def stairHelper(costI: int) -> int:
            if costI >= len(cost):
                return 0
            
            return cost[costI] + min(stairHelper(costI + 1), stairHelper(costI + 2))
        
        return min(stairHelper(0), stairHelper(1))