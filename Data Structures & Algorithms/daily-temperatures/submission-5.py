class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        s_temp = []
        s_ind = []

        for i, temp in enumerate(temperatures):
            while s_temp and s_temp[-1] < temp:
                s_temp.pop()

                res[s_ind[-1]] = i - s_ind[-1]
                s_ind.pop()

            s_ind.append(i)
            s_temp.append(temp)               
            i += 1

        return res