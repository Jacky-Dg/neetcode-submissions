class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        s = []

        for asteroid in asteroids:
            if asteroid > 0:
                s.append(asteroid)
            
            elif s and s[-1] > 0:
                while s and s[-1] > 0:
                    if s[-1] < abs(asteroid):
                        s.pop()
                        if not s or s[-1] < 0:
                            s.append(asteroid)
                    elif s[-1] == abs(asteroid):
                        s.pop()
                        break;
                    else:
                        break;
                

            else:
                s.append(asteroid)
        
        return s