class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        s = []
        s.append(asteroids[0])

        for i in range(1, len(asteroids)):
            if (s[-1] < 0 and asteroids[i] > 0) or (s[-1] > 0 and asteroids[i] < 0):
                if abs(s[-1]) < abs(asteroids[i]):
                    s.pop()
                    s.append(asteroids[i])
                elif abs(s[-1]) == abs(asteroids[i]):
                    s.pop()
            else:
                s.append(asteroids[i])

        return s