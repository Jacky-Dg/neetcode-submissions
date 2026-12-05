class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        def stairHelper(costI: int, cost: List[int]) -> int:
            if costI >= len(cost):
                return 0
            
            return cost[costI] + min(stairHelper(costI + 1, cost), stairHelper(costI + 2, cost))
        
        return min(stairHelper(0, cost), stairHelper(1, cost))