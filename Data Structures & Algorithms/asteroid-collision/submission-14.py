class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        s_a = []
        s_c = []

        for asteroid in asteroids:
            if s_a and s_a[-1] > 0 and asteroid < 0:
                s_c.append(asteroid)

                while s_a and s_a[-1] > 0 and s_c:
                    if s_a[-1] < abs(s_c[-1]):
                        s_a.pop()
                    elif s_a[-1] == abs(s_c[-1]):
                        s_a.pop()
                        s_c.pop()
                    else:
                        s_c.pop()
                
                if s_c:
                    s_a.append(asteroid)
                    s_c.pop()


            else:
                s_a.append(asteroid)
        
        return s_a