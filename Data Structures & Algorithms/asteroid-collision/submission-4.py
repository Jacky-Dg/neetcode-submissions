class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        s = []

        for asteroid in asteroids:
            if s:
                if s[-1] > 0 and asteroid < 0:
                    if s[-1] < abs(asteroid):
                        s.pop()
                        s.append(asteroid)
                    elif s[-1] == abs(asteroid):
                        s.pop()
                else:
                    s.append(asteroid)
            else:
                s.append(asteroid)
        
        return s