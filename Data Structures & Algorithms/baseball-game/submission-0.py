class Solution:
    def calPoints(self, operations: List[str]) -> int:
        result = deque()
        i = 0

        for op in operations:
            if op == '+':
                result.append(result[i - 1] + result[i - 2])
            elif op == 'C':
                result.pop()
            elif op == 'D':
                result.append(2 * result[-1])
            else:
                result.append(int(op))

            i += 1
        
        return sum(result)